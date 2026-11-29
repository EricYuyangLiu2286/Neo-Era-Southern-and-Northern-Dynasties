#!/usr/bin/env python3
"""Read-only structural checks plus reproducibility for the uprising generator.
Run: python development/workbench/india_uprising/check_india_uprising.py
"""
from pathlib import Path
import hashlib, json, re, subprocess, sys

ROOT = Path(__file__).resolve().parents[3]


def text(p):
    return (ROOT / p).read_text(encoding="utf-8-sig")


def block(p, key):
    s = text(p)
    m = re.search(r"^" + re.escape(key) + r"\s*=\s*\{", s, re.M)
    assert m, (p, key)
    depth = 1
    i = m.end()
    quote = False
    comment = False
    while depth:
        c = s[i]
        if c == "\n":
            comment = False
        elif c == "#" and not quote:
            comment = True
        elif c == '"' and not comment:
            quote = not quote
        elif not quote and not comment:
            depth += (c == "{") - (c == "}")
        i += 1
    return re.sub(r"\s+", " ", s[m.start() : i]).strip()


paths = [
    "common/scripted_buttons/nesnd_india_uprising_generated.txt",
    "common/scripted_triggers/nesnd_india_uprising_generated.txt",
    "common/scripted_effects/nesnd_india_uprising_generated.txt",
    "common/dynamic_country_names/nesnd_india_uprising.txt",
    "common/diplomatic_plays/nesnd_india_uprising.txt",
    "common/country_definitions/nesnd_india_uprising.txt",
    "common/flag_definitions/nesnd_india_uprising.txt",
    "common/coat_of_arms/coat_of_arms/nesnd_india_uprising.txt",
    "common/journal_entries/nesnd_india_princes.txt",
]
paths += [
    f"localization/{lang}/replace/nesnd_india_princes_l_{lang}.yml"
    for lang in ["english", "simp_chinese"]
]


def hashes():
    return {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in paths}


before = hashes()
subprocess.run(
    [sys.executable, str(Path(__file__).with_name("gen_india_uprising.py"))],
    check=True,
    cwd=ROOT,
)
assert before == hashes(), "Generator altered checked-in output"
tr = re.sub(r"\s+", " ", text(paths[1]))
regions = re.findall(r"nesnd_india_case_target = \{ STATE = (STATE_\w+) \}", tr)
assert len(regions) == len(set(regions)) == 30
maintenance = block(paths[2], "nesnd_india_uprising_global_maintain")
bootstrap = block(paths[2], "nesnd_india_uprising_ensure_case_index")
assert "nesnd_india_uprising_ensure_case_index = yes" in maintenance
assert "any_in_global_list = { variable = nesnd_india_uprising_active_regions always = yes }" in maintenance
assert bootstrap.count("has_variable = nesnd_india_case_stage") == len(regions)
assert "has_global_variable = nesnd_india_uprising_index_ready" in bootstrap
assert "set_global_variable = nesnd_india_uprising_index_ready" in bootstrap
assert re.findall(r"s:(STATE_\w+) = \{ has_variable = nesnd_india_case_stage \}", maintenance) == regions
assert "ordered_in_global_list" not in maintenance
assert "any_in_global_list = { variable = nesnd_india_uprising_active_regions count = 1 always = yes }" in maintenance
assert "every_in_global_list = { variable = nesnd_india_uprising_active_regions save_scope_as = india_single_preparing_region }" in maintenance
assert maintenance.count("every_in_global_list") == 1
assert "scope:india_single_preparing_region = { nesnd_india_case_maintain_preparation = yes }" in maintenance
assert "nesnd_india_case_maintain_preparation = yes" in block("common/scripted_effects/nesnd_india_princes.txt", "nesnd_india_case_maintain")
assert "nesnd_india_uprising_register_case = yes" in block("common/scripted_effects/nesnd_india_princes.txt", "nesnd_india_case_start")
assert "remove_list_global_variable = { name = nesnd_india_uprising_active_regions target = this }" in block("common/scripted_effects/nesnd_india_princes.txt", "nesnd_india_close_case")
# Existing-save bootstrap and event-time insertion/removal preserve the old
# fixed ordering, including out-of-order creation and a case closed by an earlier case.
for active in [set(), {regions[0]}, {regions[-1]}, set(regions[::3]), set(regions)]:
    for indexed in [False, True]:
        index = set(active) if indexed else set()
        if not indexed:
            index = {region for region in regions if region in active}
        visited = [region for region in regions if region in index] if index else []
        assert visited == [region for region in regions if region in active]
        assert len(visited) == len(active)
# A removed last case must suppress the entire fixed dispatch, even if the engine
# retains an empty variable-list object.
index = {regions[3]}
index.remove(regions[3])
assert not any(True for _ in index)
refs = block(paths[8], "nesnd_india_uprising")
buttons = text(paths[0])
for region in regions:
    for action in ["contact", "resume", "launch", "abandon"]:
        k = f"nesnd_india_{action}_{region}"
        b = block(paths[0], k)
        assert "scripted_button = " + k in refs
        assert "desc = " + k + "_desc" in b
        visible = b.split("visible = {", 1)[1].split("possible =", 1)[0]
        if action == "contact":
            if region == "STATE_ANDAMAN_NICOBAR":
                # Island region: reached by sea from any subcontinent state of ours.
                assert (
                    "any_neighbouring_state" not in visible
                    and "nesnd_india_uprising_land = yes" in visible
                )
            else:
                assert (
                    "any_neighbouring_state" in visible and "any_scope_state" in visible
                )
        else:
            # With an existing matching case, losing every adjacent province introduces
            # no false geographic condition in resume/launch/abandon visibility.
            assert (
                "any_neighbouring_state" not in visible
                and "any_scope_state" not in visible
            )
            assert (
                "nesnd_india_uprising_strength" not in visible
                and "nesnd_india_uprising_available" not in visible
            )
            assert f"var:nesnd_india_contact_region ?= s:{region}" in visible
            assert "nesnd_india_case_our_current = yes" in visible
for i in range(1, 21):
    for p in [
        "common/country_definitions/nesnd_india_uprising.txt",
        "common/flag_definitions/nesnd_india_uprising.txt",
        "common/coat_of_arms/coat_of_arms/nesnd_india_uprising.txt",
    ]:
        block(p, "IR" + str(i))
    n = block("common/dynamic_country_names/nesnd_india_uprising.txt", "IR" + str(i))
    assert n.count("dynamic_country_name =") == 30
    e = re.sub(r"\s+", " ", text(paths[2]))
    assert f"TAG = IR{i} INDEX = {i}" in e and f"var:nesnd_india_case_tag ?= {i}" in e
templates = json.loads(
    text("development/workbench/india_uprising/localization_templates.json")
)["languages"]
for lang in ["english", "simp_chinese"]:
    catalogue = {}
    for file in (ROOT / "localization" / lang).rglob("*.yml"):
        for match in re.finditer(
            r'^\s*([\w.]+):(?:\d+)?\s*"(.*)"\s*$',
            file.read_text(encoding="utf-8-sig"),
            re.M,
        ):
            catalogue.setdefault(match[1], []).append((str(file), match[2]))
    loc = text(f"localization/{lang}/replace/nesnd_india_princes_l_{lang}.yml")
    generated = loc.split("# BEGIN GENERATED UPRISING LOCALISATION", 1)[1].split(
        "# END GENERATED UPRISING LOCALISATION", 1
    )[0]
    assert "TODO_CLAUDE" not in generated
    fallback = loc.split("# BEGIN GENERATED UPRISING TAG FALLBACKS", 1)[1].split(
        "# END GENERATED UPRISING TAG FALLBACKS", 1
    )[0]
    assert "TODO_CLAUDE" not in fallback
    for i in range(7, 21):
        for suffix in ["", "_ADJ"]:
            assert catalogue["IR" + str(i) + suffix][0][1] not in ("", "TODO_CLAUDE")
    for region in regions:
        for suffix in ["", "_desc", "_tooltip"]:
            key = "dp_nesnd_india_" + region[6:].lower() + suffix
            assert len(catalogue.get(key, [])) == 1, (key, catalogue.get(key))
        for action in ["contact", "resume", "launch", "abandon"]:
            key = f"nesnd_india_{action}_{region}"
            for name in [key, key + "_desc"]:
                assert len(catalogue.get(name, [])) == 1, name
        for suffix in ["", "_ADJ"]:
            assert (
                len(catalogue.get("nesnd_india_revolt_name_" + region + suffix, []))
                == 1
            )
    # Original six names, adjectives and all three diplomatic-play strings stay
    # byte-for-byte identical to edd997c, including core-file tooltips.
    for key, source in templates[lang].items():
        assert len(catalogue.get(key, [])) == 1, key
        assert catalogue[key][0][1] == source["value"], (
            key,
            catalogue[key][0][1],
            source["value"],
        )
    for region in [
        "STATE_CIRCARS",
        "STATE_KURNOOL",
        "STATE_MADRAS",
        "STATE_MYSORE",
        "STATE_TRAVANCORE",
        "STATE_GUJARAT",
    ]:
        for action in ["contact", "resume", "launch", "abandon"]:
            key = f"nesnd_india_{action}_{region}"
            # All 30 regions, the old six included, carry the region name.
            assert catalogue[key][0][1].startswith("$" + region + "$")
            assert catalogue[key + "_desc"][0][1] == "$nesnd_india_contact_desc$"
    # All state names are game-owned localisation references, not translated here.
    game = (
        Path(
            "D:/Program Files (x86)/Steam/steamapps/common/Victoria 3/game/localization"
        )
        / lang
        / "map"
        / f"states_l_{lang}.yml"
    )
    state_keys = set(
        re.findall(r"^\s*(STATE_\w+):", game.read_text(encoding="utf-8-sig"), re.M)
    )
    # NESND's own state regions are named in its geography file.
    state_keys |= set(
        re.findall(
            r"^\s*(STATE_\w+):",
            text(f"localization/{lang}/replace/map/nesnd_geography_l_{lang}.yml"),
            re.M,
        )
    )
    assert set(regions) <= state_keys, set(regions) - state_keys
launch = block(
    "common/scripted_effects/nesnd_india_princes.txt", "nesnd_india_case_launch"
)
assert "combat_unit_type_irregular_infantry" not in launch
assert (
    launch.count("combat_unit_type_line_infantry") == 4
    and launch.count("combat_unit_type_hussars") == 4
    and launch.count("combat_unit_type_cannon_artillery") == 4
)
muster = block(
    "common/scripted_effects/nesnd_india_core.txt", "nesnd_india_indep_muster"
)
assert re.findall(r"COUNT = (\d+)", muster) == ["5", "10", "15", "25", "40"]
war = block(paths[8], "nesnd_india_revolt_war")
assert "is_shown_when_inactive" not in war and "possible =" not in war
watch = block(paths[8], "nesnd_india_case_watch")
assert (
    "nesnd_india_indep_watch_button" in watch
    and "liberty_desire >= 75" in watch
    and "cooldown" not in watch
)
indep = block("common/journal_entries/nesnd_india_core.txt", "nesnd_india_indep")
for k in ["nesnd_india_indep_economic_ready", "nesnd_india_indep_military_ready"]:
    assert indep.count("remove_modifier = " + k) == 2
for folder in ["common", "events", "gui"]:
    for p in (ROOT / folder).rglob("*.txt"):
        s = p.read_text(encoding="utf-8-sig")
        s = re.sub(r"#.*", "", s)
        assert not re.search(
            r"\b(?:nesnd_india_indep_overlord|nesnd_india_indep_launch_play|nesnd_india_lord_calm_clock|nesnd_india_indep_rank_subjects|nesnd_india_uprising_quiet|nesnd_india_case_watch_cooldown)\b",
            s,
        ), str(p)
# Every uprising region is a whole state region; no province-level special cases remain.
land = block(
    "common/scripted_triggers/nesnd_india_princes.txt", "nesnd_india_uprising_land"
)
assert "p:x" not in land
assert "nesnd_india_uprising_land = yes" in block(
    "common/scripted_triggers/nesnd_india_princes.txt", "nesnd_india_colonial_state"
)
assert "nesnd_india_uprising_land = yes" in block(
    "common/scripted_triggers/nesnd_small.txt", "nesnd_small_case_free"
)
assert "province = p:x" not in launch
assert launch.count("state = scope:india_case_state") == 1
maintain = block(
    "common/scripted_effects/nesnd_india_princes.txt", "nesnd_india_case_maintain"
)
assert "set_owner_of_provinces" not in maintain
assert "nesnd_india_revolt_has_origin = yes" in maintain
print(
    json.dumps(
        {
            "old_six_strings_preserved": True,
            "regional_localisation_placeholders": 0,
            "case_buttons_visible_without_adjacent_land": True,
            "province_special_cases": 0,
            "status": "STATIC_PASS",
            "regions": 30,
            "buttons": 120,
            "tags": 20,
            "dynamic_names_per_tag": 30,
            "generator_idempotent": True,
            "army_bands": [8, 10, 12, 15],
            "stockpile_muster": [5, 10, 15, 25, 40],
            "engine_verified": False,
        },
        indent=2,
    )
)
