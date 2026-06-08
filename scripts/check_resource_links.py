#!/usr/bin/env python3
"""Check that resource paths mentioned by a skill exist."""

from __future__ import annotations

import re
import sys
from pathlib import Path


RESOURCE_RE = re.compile(r"(?<![\w/.-])((?:references|scripts|assets)/[A-Za-z0-9_./-]+)")


def strip_punctuation(path: str) -> str:
    return path.rstrip("`'\"),.;:")


def linked_resources(skill_md: str) -> list[str]:
    resources = []
    for match in RESOURCE_RE.finditer(skill_md):
        resource = strip_punctuation(match.group(1))
        if resource not in resources:
            resources.append(resource)
    return resources


def check_skill(skill_root: Path) -> list[str]:
    skill_md = skill_root / "SKILL.md"
    if not skill_md.exists():
        return ["Missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    issues = []
    for resource in linked_resources(text):
        if not (skill_root / resource).exists():
            issues.append(f"Missing resource: {resource}")
    return issues


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: check_resource_links.py <skill-directory>")
        return 2

    skill_root = Path(argv[1])
    if not skill_root.exists() or not skill_root.is_dir():
        print(f"Skill directory not found: {skill_root}")
        return 2

    issues = check_skill(skill_root)
    if issues:
        print("Resource link check failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Resource link check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
