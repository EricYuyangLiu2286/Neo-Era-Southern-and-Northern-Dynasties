#!/usr/bin/env python3
"""Generate India contest region definitions, direct values and claim buttons. Rerunnable."""
from pathlib import Path
import re
import sys
import json

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "development/workbench"))
from india_script_format import format_script

GAME = Path("D:/Program Files (x86)/Steam/steamapps/common/Victoria 3/game")
def read_regions():
    source = (ROOT / "common/scripted_triggers/nesnd_india_core.txt").read_text(encoding="utf-8-sig")
    source = re.sub(r"#[^\n]*", "", source)
    match = re.search(r"\bnesnd_india_subcontinent_region\s*=\s*\{", source)
    if not match:
        raise ValueError("Missing authoritative subcontinent region trigger")
    start = match.end()
    depth = 1
    end = start
    while depth and end < len(source):
        depth += (source[end] == "{") - (source[end] == "}")
        end += 1
    if depth:
        raise ValueError("Unclosed subcontinent region trigger")
    regions = re.findall(r"\bthis\s*=\s*s:(STATE_\w+)", source[start:end-1])
    if not regions or len(regions) != len(set(regions)):
        raise ValueError("Empty or duplicate subcontinent region list")
    return regions


REGIONS = read_regions()
HEADER = "# 由生成器生成，不要手改。 development/workbench/india_contest/gen_india_contest.py\n"


def write(path, text):
    if Path(path).suffix == ".txt":
        text = format_script(text)
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(
        ("\ufeff" + text.replace("\r\n", "\n").replace("\n", "\r\n")).encode("utf-8")
    )


def read_loc(path):
    result = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        match = re.match(r'\s*([\w.]+):(?:\d+)?\s*("(?:\\.|[^"\\])*")', line)
        if match:
            result[match[1]] = json.loads(match[2])
    return result


def main():
    global REGIONS
    REGIONS = read_regions()
    # Native geographic iterators include precisely these state regions, including the new island state.
    write("common/geographic_regions/nesnd_india_contest.txt", HEADER +
          'geographic_region_nesnd_india_contest = { short_key = "nesnd_india_contest" state_regions = {\n' +
          '\n'.join(REGIONS) + '\n} }\n')
    values = HEADER + """# Cached by the global monthly territory sweep; absent values mean zero until ready.
nesnd_india_main_regions = {
 value = 0
 if = { limit = { has_variable = nesnd_india_contest_cached_direct_regions }
  value = var:nesnd_india_contest_cached_direct_regions
 }
}
# Only Mughal countries refresh the worldwide direct-control count, in their own monthly pulse.
nesnd_india_main_regions_anywhere = {
 value = 0
 if = { limit = { nesnd_india_mughal_side = yes has_variable = nesnd_india_contest_cached_anywhere }
  value = var:nesnd_india_contest_cached_anywhere
 }
}
nesnd_india_contest_regions = {
 value = 0
 if = { limit = { has_variable = nesnd_india_contest_cached_regions }
  value = var:nesnd_india_contest_cached_regions
 }
}
nesnd_india_contest_independents = {
 value = 0
 if = { limit = { has_global_variable = nesnd_india_contest_cached_independents }
  value = global_var:nesnd_india_contest_cached_independents
 }
}

"""
    write("common/script_values/nesnd_india_contest.txt", values)
    buttons = HEADER
    for s in REGIONS:
        k = "nesnd_india_contest_claim_" + s
        # Island regions have no land neighbours; any subcontinent state of ours reaches them by sea.
        reach = (
            "any_scope_state = { nesnd_india_contest_land = yes }"
            if s == "STATE_ANDAMAN_NICOBAR"
            else f"s:{s} = {{ any_neighbouring_state = {{ owner = root }} }}"
        )
        visibility = f"OR = {{ {reach} s:{s} = {{ any_scope_state = {{ owner = root }} }} }}\n  NOT = {{ country_or_subject_owns_entire_state_region = {s} }}"
        buttons += f"""{k} = {{
 name = {k}
 desc = {k}_desc
 visible = {{
  NOT = {{ has_global_variable = nesnd_india_contest_declared }}
  {visibility}
  NOT = {{ has_claim = s:{s} }}
 }}
 possible = {{ custom_tooltip = {{ text = nesnd_india_contest_call_25_tt je:nesnd_india_contest_country ?= {{ scripted_bar_progress = {{ name = nesnd_india_contest_call_bar value >= 25 }} }} }} }}
 effect = {{
  s:{s} = {{ add_claim = root }}
  custom_tooltip = {{ text = nesnd_india_contest_call_minus_25_tt je:nesnd_india_contest_country ?= {{ add_progress = {{ name = nesnd_india_contest_call_bar value = -25 }} }} }}
 }}
 ai_chance = {{ value = 0
  if = {{ limit = {{ je:nesnd_india_contest_country ?= {{ scripted_bar_progress = {{ name = nesnd_india_contest_call_bar value >= 25 }} }} }} add = 10 }}
  if = {{ limit = {{ je:nesnd_india_contest_country ?= {{ scripted_bar_progress = {{ name = nesnd_india_contest_call_bar value >= 60 }} }} }} add = 20 }}
 }}
}}
"""
    write("common/scripted_buttons/nesnd_india_contest_claims.txt", buttons)
    p = ROOT / "common/journal_entries/nesnd_india_contest.txt"
    if p.exists():
        text = p.read_text(encoding="utf-8-sig")
        text = re.sub(
            r"# BEGIN claims.*?# END claims",
            "# BEGIN claims\n"
            + "".join(
                " scripted_button = nesnd_india_contest_claim_" + s + "\n"
                for s in REGIONS
            )
            + " # END claims",
            text,
            flags=re.S,
        )
        write(str(p.relative_to(ROOT)), text)
    for lang in ["simp_chinese", "english"]:
        p = ROOT / f"localization/{lang}/replace/nesnd_india_contest_l_{lang}.yml"
        if not p.exists():
            continue
        state_file = GAME / f"localization/{lang}/map/states_l_{lang}.yml"
        state_names = read_loc(state_file)
        templates = read_loc(
            ROOT / f"localization/{lang}/replace/nesnd_unification_contact_l_{lang}.yml"
        )
        name_template = templates["nesnd_uni_contact_STATE_GUIZHOU"]
        desc_template = templates["nesnd_uni_contact_STATE_GUIZHOU_out"]
        # Author permits replacing both shared geographical references, with no sentence rewriting.
        desc_template = desc_template.replace("中原", "印度次大陆").replace(
            "Central Plains", "Indian subcontinent"
        )
        text = p.read_text(encoding="utf-8-sig")
        label = "印度次大陆" if lang == "simp_chinese" else "Indian Subcontinent"
        geo_key = "geographic_region_nesnd_india_contest"
        if not re.search(r"^\s*" + geo_key + r":", text, flags=re.M):
            header, rest = text.split("\n", 1)
            text = header + "\n " + geo_key + ':0 ' + json.dumps(label, ensure_ascii=False) + "\n" + rest
        marker = " # BEGIN generated claims"
        end = " # END generated claims"
        before, separator, generated = text.partition(marker)
        after = generated.partition(end)[2] if end in generated else ""
        lines = []
        for region in REGIONS:
            if lang == "simp_chinese":
                texts = [("", f"宣称${region}$"), ("_desc", f"对${region}$提出[concept_claim]。")]
            else:
                texts = [("", f"Claim ${region}$"), ("_desc", f"Lay a [concept_claim] on ${region}$.")]
            for suffix, value in texts:
                key = f"nesnd_india_contest_claim_{region}{suffix}"
                lines.append(f" {key}:0 " + json.dumps(value, ensure_ascii=False))
        write(
            str(p.relative_to(ROOT)),
            before.rstrip()
            + "\n"
            + marker
            + "\n"
            + "\n".join(lines)
            + "\n"
            + end
            + after.rstrip()
            + "\n",
        )
    print("Generated", len(REGIONS), "regions; threshold", len(REGIONS) * 0.7)


if __name__ == "__main__":
    main()
