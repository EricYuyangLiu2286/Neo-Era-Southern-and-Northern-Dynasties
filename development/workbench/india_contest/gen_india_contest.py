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
REGIONS = "STATE_CEYLON STATE_CIRCARS STATE_MYSORE STATE_TRAVANCORE STATE_MADRAS STATE_HYDERABAD STATE_KURNOOL STATE_BOMBAY STATE_GUJARAT STATE_SINDH STATE_CENTRAL_PROVINCES STATE_AWADH STATE_MALWA STATE_AGRA STATE_BUNDELKHAND STATE_BIHAR STATE_EAST_BENGAL STATE_WEST_BENGAL STATE_ASSAM STATE_ORISSA STATE_PUNJAB STATE_HILL_PUNJAB STATE_DELHI STATE_RAJPUTANA STATE_KASHMIR STATE_BALUCHISTAN STATE_QUETTA STATE_NORTHERN_BALUCHISTAN STATE_PASHTUNISTAN STATE_PEGU".split()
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
    # Regenerate the marked section while preserving other trigger definitions.
    p = ROOT / "common/scripted_triggers/nesnd_india_core.txt"
    t = p.read_text(encoding="utf-8-sig")
    marker = "# BEGIN India optimization shared definitions"
    shared = (
        marker
        + "\n"
        + """nesnd_india_subcontinent_region = { OR = {
"""
        + "".join("    this = s:" + s + "\n" for s in REGIONS)
        + """    }
}
nesnd_india_capital_in_subcontinent = { capital ?= { state_region = { nesnd_india_subcontinent_region = yes NOT = { this = s:STATE_PEGU } } } }
nesnd_india_mughal_side = { OR = { has_variable = nesnd_india_mughal_court c:MUG ?= this was_formed_from = MUG } }
nesnd_india_french_side = { OR = { c:FRA ?= this was_formed_from = FRA } }
# GAME cultures use multiple heritages, grouped under South Asian.
nesnd_india_heritage_country = { any_primary_culture = { has_discrimination_trait_group = heritage_group_south_asian } }
# END India optimization shared definitions
"""
    )
    end = "# END India optimization shared definitions"
    if marker in t:
        first = t.index(marker)
        last = t.index(end, first) + len(end)
        t = t[:first] + shared.rstrip("\n") + t[last:]
    else:
        t = t.rstrip() + "\n\n" + shared
    write("common/scripted_triggers/nesnd_india_core.txt", t)
    values = HEADER
    for key, where in [
        (
            "nesnd_india_main_regions",
            "state_region = { nesnd_india_subcontinent_region = yes }",
        ),
        ("nesnd_india_main_regions_anywhere", ""),
    ]:
        metric = "nesnd_india_contest_provinces" if where else "num_provinces"
        values += f"""# Direct ownership, unique largest state; the saved scope is the candidate state.
{key} = {{
 value = 0
 every_scope_state = {{
  limit = {{ {where} {metric} > 0 }}
  save_temporary_scope_as = india_direct_state
  if = {{ limit = {{ NOT = {{ state_region = {{ any_scope_state = {{ NOT = {{ this = scope:india_direct_state }} {metric} >= scope:india_direct_state.{metric} }} }} }} }}
   add = 1
  }}
 }}
}}
"""
    values += """# State scope. Andaman x67520F, Nicobar xB030A0; mainland Pegu contributes zero.
nesnd_india_contest_provinces = {
 value = num_provinces
 if = { limit = { state_region = s:STATE_PEGU }
  value = 0
  if = { limit = { this = p:x67520F.state } add = 1 }
  if = { limit = { this = p:xB030A0.state } add = 1 }
 }
}
nesnd_india_contest_regions = { value = 0 if = { limit = { has_variable = nesnd_india_contest_regions } value = var:nesnd_india_contest_regions } }
nesnd_india_contest_independents = { value = 0 every_country = { limit = { is_subject = no nesnd_india_contest_participant = yes } add = 1 } }
# Culture target is saved before evaluating this state-weighted total.
nesnd_india_contest_culture_population = {
 value = 0
 every_state_region = { limit = { nesnd_india_subcontinent_region = yes }
  every_scope_state = { limit = { nesnd_india_contest_land = yes }
   add = { value = "culture_percent_state(scope:india_culture)" multiply = state_population }
  }
 }
}
"""
    write("common/script_values/nesnd_india_contest.txt", values)
    buttons = HEADER
    for s in REGIONS:
        k = "nesnd_india_contest_claim_" + s
        visibility = (
            "nesnd_india_contest_claim_islands = yes"
            if s == "STATE_PEGU"
            else f"OR = {{ s:{s} = {{ any_neighbouring_state = {{ owner = root }} }} s:{s} = {{ any_scope_state = {{ owner = root }} }} }}\n  NOT = {{ country_or_subject_owns_entire_state_region = {s} }}"
        )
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
        marker = " # BEGIN generated claims"
        end = " # END generated claims"
        before, separator, generated = text.partition(marker)
        after = generated.partition(end)[2] if end in generated else ""
        lines = []
        for region in REGIONS:
            state_name = state_names[region]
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
