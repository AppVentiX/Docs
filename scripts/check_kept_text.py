"""Checks the text that the product owner decided for a page (scripts/kept-text.json).

A later edit must not undo such a decision silently. Each rule names a page, the text that must be
present or must not come back, and the finding that asks for it. A rule that does not hold fails the
run with the page, the rule and the finding.

    python scripts/check_kept_text.py              check the pages
    python scripts/check_kept_text.py --self-test  break each rule on a copy in memory: each must fail
    python scripts/check_kept_text.py --root DIR   check the pages under another folder (a copy)

Exit 0: every rule holds. Exit 1: a rule does not hold, or the rules file is wrong.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RULES = REPO / "scripts" / "kept-text.json"
FINDING = re.compile(r"^\d{8}-v\d+\.\d+\.\d+-\d{2}$")


def load(path: Path) -> list[dict]:
    """Reads the rules and refuses a rules file that is wrong."""
    data = json.loads(path.read_text(encoding="utf-8"))
    rules = data.get("rules")
    problems = []
    if not isinstance(rules, list) or not rules:
        problems.append("the file has no rules")
        rules = []
    seen = set()
    for i, rule in enumerate(rules):
        name = rule.get("id") or f"rule {i + 1}"
        for key in ("id", "finding", "page", "why"):
            if not isinstance(rule.get(key), str) or not rule[key].strip():
                problems.append(f"{name}: '{key}' is missing")
        if name in seen:
            problems.append(f"{name}: the id is used twice")
        seen.add(name)
        if isinstance(rule.get("finding"), str) and not FINDING.match(rule["finding"]):
            problems.append(f"{name}: the finding '{rule['finding']}' is not an ID such as 20261207-v0.3.3-05")
        if ("present" in rule) == ("absent" in rule):
            problems.append(f"{name}: give 'present' or 'absent', not both and not neither")
        if "absent" in rule and not rule.get("breaks_with"):
            problems.append(f"{name}: an 'absent' rule needs 'breaks_with', the text that --self-test puts in to break it")
        if rule.get("regex"):
            try:
                re.compile(rule.get("present") or rule.get("absent") or "")
            except re.error as error:
                problems.append(f"{name}: the pattern is not valid: {error}")
    if problems:
        raise SystemExit("kept-text: the rules file is wrong:\n  " + "\n  ".join(problems))
    return rules


def region(text: str, within: dict | None) -> tuple[int, int] | str:
    """The part of the page that a rule checks: all of it, or from the last 'from' marker to 'to'."""
    if not within:
        return 0, len(text)
    start = 0
    for marker in within["from"]:
        found = text.find(marker, start)
        if found < 0:
            return f"the marker {marker!r} is not on the page"
        start = found + len(marker)
    end = text.find(within["to"], start)
    if end < 0:
        return f"the end marker {within['to']!r} is not after {within['from'][-1]!r}"
    return start, end


def matches(rule: dict, part: str) -> bool:
    pattern = rule.get("present") or rule.get("absent")
    return re.search(pattern, part) is not None if rule.get("regex") else pattern in part


def check(rule: dict, text: str) -> str | None:
    """None when the rule holds, else why it does not."""
    span = region(text, rule.get("within"))
    if isinstance(span, str):
        return span
    part = text[span[0]:span[1]]
    where = " in the section" if rule.get("within") else ""
    if "present" in rule and not matches(rule, part):
        return f"this text is missing{where}: {rule['present']!r}"
    if "absent" in rule and matches(rule, part):
        at = re.search(rule["absent"], part).start() if rule.get("regex") else part.find(rule["absent"])
        line = part[part.rfind("\n", 0, at) + 1:].split("\n", 1)[0].strip()
        return f"this text came back{where}: {line!r}"
    return None


def broken(rule: dict, text: str) -> str:
    """A copy of the page that breaks the rule."""
    if "present" in rule:
        if rule.get("regex"):
            return re.sub(rule["present"], "", text)
        return text.replace(rule["present"], "")
    span = region(text, rule.get("within"))
    at = span[0] if isinstance(span, tuple) else len(text)
    return text[:at] + "\n" + rule["breaks_with"] + "\n" + text[at:]


def pages(rule: dict, root: Path) -> list[str] | str:
    """The pages of a rule: one page, or every page that a pattern such as docs/AppEngine/*.md matches, less 'except'."""
    if not any(char in rule["page"] for char in "*?["):
        return [rule["page"]]
    left_out = set(rule.get("except", []))
    found = sorted(path.relative_to(root).as_posix() for path in root.glob(rule["page"]) if path.is_file())
    found = [page for page in found if page not in left_out]
    return found or f"no page matches {rule['page']!r}"


def report(rule: dict, problem: str, page: str | None = None) -> str:
    return (f"FAIL {page or rule['page']}: rule '{rule['id']}' (finding {rule['finding']}): {problem}\n"
            f"     Why: {rule['why']}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=REPO, help="the folder that holds docs/ (default: this repository)")
    parser.add_argument("--rules", type=Path, default=RULES, help="the rules file (default: scripts/kept-text.json)")
    parser.add_argument("--self-test", action="store_true", help="break each rule on a copy in memory; each must fail")
    args = parser.parse_args()

    rules = load(args.rules)
    failures = []

    for rule in rules:
        names = pages(rule, args.root)
        if isinstance(names, str):
            failures.append(report(rule, names))
            continue
        held = True

        for name in names:
            page = args.root / name
            if not page.is_file():
                failures.append(report(rule, f"the page {page} does not exist", name))
                held = False
                continue
            text = page.read_text(encoding="utf-8")

            if args.self_test:
                # The rule must hold on the real page and fail on a copy that breaks it.
                if (problem := check(rule, text)) is not None:
                    failures.append(report(rule, "it does not hold on the real page: " + problem, name))
                    held = False
                elif check(rule, broken(rule, text)) is None:
                    failures.append(report(rule, "a copy that breaks it still passes: the rule checks nothing", name))
                    held = False
                continue

            if (problem := check(rule, text)) is not None:
                failures.append(report(rule, problem, name))

        if args.self_test and held:
            print(f"ok   {rule['id']}: holds on {len(names)} page(s), fails on a copy that breaks it")

    if failures:
        print("\n".join(failures), file=sys.stderr)
        print(f"kept-text: {len(failures)} failures in {len(rules)} rules. A rule is the product owner's decision: "
              "change the page back, or ask him before you change the rule.", file=sys.stderr)
        return 1

    print(f"kept-text: {len(rules)} rules hold" + (" and each fails on a copy that breaks it" if args.self_test else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
