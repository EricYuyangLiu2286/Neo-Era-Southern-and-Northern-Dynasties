"""Inventory runtime iterators in the India project and check the reviewed world-search budget."""
import argparse
from collections import Counter
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
THEME = re.compile(r"^nesnd_(?:india|mug(?:_|$)|tianzhu|small_)")
ITERATOR = re.compile(r"^(?:any|every|ordered|random)_[a-z_]+$|^while$")
WORLD = re.compile(r"^(?:any|every|ordered|random)_(?:country|state_region|state|province|strategic_region|market|pop|building|character|culture|diplomatic_play)$")
RUNTIME = (
    "events", "common/on_actions", "common/decisions", "common/journal_entries",
    "common/scripted_triggers", "common/scripted_effects", "common/script_values",
    "common/scripted_buttons", "common/scripted_progress_bars", "common/diplomatic_plays",
    "common/scripted_guis", "common/customizable_localization", "common/dynamic_country_names",
)

# (file stem, enclosing definition, iterator): maximum number of sites and justification.
EXCEPTIONS = {
    ("nesnd_india_identity_lists", "nesnd_india_identity_ensure_lists", "every_country"): (1, "One-time bootstrap for current and pre-index saves. Formation, rank, and ownership changes maintain the lists afterwards."),
    ("nesnd_india_empire", "nesnd_mug_france", "any_country"): (1, "Third-party ownership of Mughal GDP may belong to any country, even after its investment treaty ends. Only reached after the French 33% test."),
    ("nesnd_india_empire", "nesnd_mug_famine_refused", "ordered_country"): (1, "Once on eligible refusal, find the best foreign migration host regardless of continent. Live cultural communities and migration eligibility determine the candidates."),
    ("nesnd_india_princes", "nesnd_india_case_create_play", "random_diplomatic_play"): (1, "Only on creation. The effect returns no play scope. Later steps read the saved play."),
}


def inventory(root, parse):
    from bisect import bisect_left

    rows = []
    files = set()
    definitions = 0
    for folder in RUNTIME:
        for path in sorted((root / folder).rglob("*.txt")):
            source = path.read_text(encoding="utf-8-sig")
            themed_file = bool(THEME.match(path.stem))
            if not themed_file and not re.search(r"(?m)^\s*nesnd_(?:india|mug_|tianzhu|small_)", source):
                continue
            newlines = [m.start() for m in re.finditer("\n", source)]
            for definition in parse(source).children:
                name = definition.key or ""
                if not (themed_file or THEME.match(name)):
                    continue
                files.add(path.relative_to(root).as_posix())
                definitions += 1

                def visit(node, stack):
                    key = node.key or ""
                    if node.children is not None and ITERATOR.fullmatch(key) and key not in {"random_list", "random_events"}:
                        rows.append((path.relative_to(root).as_posix(), name,
                                     bisect_left(newlines, node.start) + 1, key, " > ".join(stack)))
                        stack = (*stack, key)
                    for child in node.children or ():
                        visit(child, stack)

                visit(definition, ())
    return files, definitions, rows


def cached_read_violations(root, parse):
    """Follow named triggers/values from map colors, membership and cached journal thresholds."""
    from collections import defaultdict

    helpers = defaultdict(list)
    for directory in ("scripted_triggers", "script_values"):
        for path in (root / "common" / directory).rglob("*.txt"):
            source = path.read_text(encoding="utf-8-sig")
            # Parse only files with referenced definitions, avoiding unrelated Paradox syntax.
            for match in re.finditer(r"(?m)^([a-zA-Z_][a-zA-Z0-9_]*)\s*=", source):
                helpers[match[1]].append(path)
    trees = {}

    def definition(path, key):
        if path not in trees:
            trees[path] = parse(path.read_text(encoding="utf-8-sig"))
        return trees[path].get(key)

    je = definition(root / "common/journal_entries/nesnd_india_contest.txt", "nesnd_india_contest")
    pending = [(k, je.get(k)) for k in ("map_color", "should_be_involved")]
    for key in ("nesnd_india_main_regions", "nesnd_india_main_regions_anywhere",
                "nesnd_india_contest_regions", "nesnd_india_contest_independents",
                "nesnd_india_rivalry_partitioned"):
        if key not in helpers:
            raise ValueError(f"Required cache reader is missing: {key}")
        pending.extend((key, definition(path, key)) for path in helpers[key])
    visited = set()
    failures = []
    while pending:
        caller, block = pending.pop()
        if block is None:
            raise ValueError(f"Missing UI or cache block: {caller}")
        if id(block) in visited:
            continue
        visited.add(id(block))
        for node in block.walk():
            key = node.key or ""
            if ITERATOR.fullmatch(key) and node.children is not None:
                failures.append(f"{caller} evaluates {key} in a cached/UI read")
            tokens = [key.split(".")[-1]]
            if key in {"value", "add", "subtract", "divide", "multiply", "min", "max"}:
                tokens.extend(re.findall(r"\b[A-Za-z_]\w*\b", node.value or ""))
            for symbol in tokens:
                for path in helpers.get(symbol, ()):
                    target = definition(path, symbol)
                    if target:
                        pending.append((caller + " > " + symbol, target))
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--parser-dir", type=Path,
                        default=Path.home() / ".codex/skills/nesnd-victoria3/tools/lib")
    parser.add_argument("--inventory", action="store_true", help="print every site, including local iterators")
    args = parser.parse_args()
    sys.path.insert(0, str(args.parser_dir))
    from pdx import parse

    files, definitions, rows = inventory(args.root, parse)
    totals = Counter()
    failures = cached_read_violations(args.root, parse)
    for path, name, line, key, parents in rows:
        if args.inventory:
            print(f"{path}:{line}\t{name}\t{key}\t{parents}")
        if not WORLD.fullmatch(key):
            continue
        rule = (Path(path).stem, name, key)
        totals[rule] += 1
        limit, _ = EXCEPTIONS.get(rule, (0, "unreviewed"))
        if totals[rule] > limit or parents:
            failures.append(f"{path}:{line} {name} {parents} {key}")
    print(f"{len(files)} runtime files, {definitions} definitions, {len(rows)} iterator sites, "
          f"{sum(totals.values())} reviewed or flagged world sites.")
    for failure in failures:
        print("Unbudgeted or nested world search:", failure, file=sys.stderr)
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
