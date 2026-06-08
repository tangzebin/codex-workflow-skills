#!/usr/bin/env python3
"""Lint implementation specs produced by the idea-to-spec skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = {
    "problem",
    "goals",
    "non-goals",
    "requirements",
    "acceptance criteria",
    "risks",
    "implementation tasks",
    "verification",
}

VAGUE_PHRASES = {
    "better",
    "easy",
    "fast",
    "good",
    "intuitive",
    "nice",
    "polished",
    "robust",
    "simple",
    "user-friendly",
    "works well",
}

PLACEHOLDER_RE = re.compile(r"\b(TBD|TODO|FIXME|XXX)\b|\[TODO", re.IGNORECASE)
SECTION_RE = re.compile(r"^##\s+(.+?)\s*$")


def normalize_heading(heading: str) -> str:
    heading = heading.strip().lower()
    heading = re.sub(r"[^a-z0-9 -]", "", heading)
    heading = re.sub(r"\s+", " ", heading)
    return heading


def collect_sections(text: str) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in text.splitlines():
        match = SECTION_RE.match(line)
        if match:
            current = normalize_heading(match.group(1))
            sections.setdefault(current, [])
            continue
        if current:
            sections[current].append(line)
    return sections


def bullet_lines(lines: list[str]) -> list[str]:
    return [line.strip()[2:].strip() for line in lines if line.strip().startswith("- ")]


def is_vague_criterion(criterion: str) -> bool:
    lowered = criterion.lower().rstrip(".")
    if len(lowered.split()) < 5:
        return True
    if lowered in VAGUE_PHRASES:
        return True
    if any(lowered == phrase or lowered.endswith(f" {phrase}") for phrase in VAGUE_PHRASES):
        return True
    measurable_markers = [
        "given ",
        "when ",
        "then ",
        "at least",
        "no more than",
        "within ",
        "must ",
        "should ",
        "returns ",
        "displays ",
        "fails ",
        "passes ",
        "includes ",
        "lists ",
    ]
    return not any(marker in lowered for marker in measurable_markers)


def lint_spec(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    issues: list[str] = []
    sections = collect_sections(text)
    present = set(sections)

    for section in sorted(REQUIRED_SECTIONS - present):
        issues.append(f"Missing section: {section.title()}")

    if PLACEHOLDER_RE.search(text):
        issues.append("Placeholder found: remove TODO/TBD/FIXME markers before handoff")

    criteria = bullet_lines(sections.get("acceptance criteria", []))
    if not criteria:
        issues.append("Acceptance Criteria must include at least one bullet")
    for criterion in criteria:
        if is_vague_criterion(criterion):
            issues.append(f"Vague acceptance criterion: {criterion}")

    tasks = bullet_lines(sections.get("implementation tasks", []))
    verification = "\n".join(sections.get("verification", [])).strip()
    if tasks and not verification:
        issues.append("Implementation tasks need a Verification section")

    return issues


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: spec_lint.py <spec.md>")
        return 2

    path = Path(argv[1])
    if not path.exists():
        print(f"Spec file not found: {path}")
        return 2

    issues = lint_spec(path)
    if issues:
        print("Spec lint failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Spec lint passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
