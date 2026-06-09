#!/usr/bin/env python3
"""Validate and summarize forward-test fixtures."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FIXTURE_DIR = ROOT / "forward-tests"
REQUIRED_SECTIONS = [
    "Trigger Prompts",
    "Near-Miss Prompts",
    "Non-Trigger Prompts",
    "Pass Criteria",
]
SECTION_RE = re.compile(r"^##\s+(.+?)\s*$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture-dir", type=Path, default=DEFAULT_FIXTURE_DIR)
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    return parser.parse_args()


def slug_for(path: Path) -> str:
    return path.stem


def parse_sections(text: str) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in text.splitlines():
        match = SECTION_RE.match(line)
        if match:
            current = match.group(1).strip()
            sections.setdefault(current, [])
            continue
        if current:
            sections[current].append(line)
    return sections


def numbered_items(lines: list[str]) -> list[str]:
    items = []
    for line in lines:
        stripped = line.strip()
        if re.match(r"^\d+\.\s+", stripped):
            items.append(re.sub(r"^\d+\.\s+", "", stripped))
        elif stripped.startswith("- "):
            items.append(stripped[2:])
    return items


def evaluate_fixture(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    sections = parse_sections(text)
    issues = []
    counts = {}
    for section in REQUIRED_SECTIONS:
        if section not in sections:
            issues.append(f"Missing section: {section}")
            counts[section] = 0
            continue
        count = len(numbered_items(sections[section]))
        counts[section] = count
        if count == 0:
            issues.append(f"Section has no items: {section}")

    return {
        "path": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
        "counts": counts,
        "issues": issues,
    }


def build_report(fixture_dir: Path) -> dict:
    fixtures = {}
    issues = []
    paths = sorted(
        path for path in fixture_dir.glob("*.md") if path.name.lower() != "readme.md"
    )
    if not paths:
        issues.append(f"No fixture files found in {fixture_dir}")

    for path in paths:
        result = evaluate_fixture(path)
        fixtures[slug_for(path)] = result
        for issue in result["issues"]:
            issues.append(f"{slug_for(path)}: {issue}")

    return {
        "fixture_dir": str(fixture_dir),
        "fixture_count": len(paths),
        "fixtures": fixtures,
        "issue_count": len(issues),
        "issues": issues,
    }


def print_text(report: dict) -> None:
    print("Forward-test fixture report")
    print(f"Fixtures: {report['fixture_count']}")
    print(f"Issues: {report['issue_count']}")
    for name, fixture in report["fixtures"].items():
        print(f"- {name}: {sum(fixture['counts'].values())} checklist items")
    for issue in report["issues"]:
        print(f"  ! {issue}")


def main() -> int:
    args = parse_args()
    report = build_report(args.fixture_dir)
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print_text(report)
    return 0 if report["issue_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
