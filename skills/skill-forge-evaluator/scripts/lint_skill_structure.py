#!/usr/bin/env python3
"""Lint Codex skill structure and trigger metadata."""

from __future__ import annotations

import re
import sys
from pathlib import Path


NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}[a-z0-9]$")
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|XXX)\b|\[TODO", re.IGNORECASE)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text

    raw = text[4:end].strip().splitlines()
    body = text[end + 4 :]
    data: dict[str, str] = {}
    for line in raw:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data, body


def lint_skill(path: Path) -> list[str]:
    issues: list[str] = []
    skill_name = path.name

    if not NAME_RE.match(skill_name):
        issues.append(f"Invalid skill name: {skill_name}")

    skill_md = path / "SKILL.md"
    if not skill_md.exists():
        return issues + ["Missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    frontmatter, body = parse_frontmatter(text)

    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if not name:
        issues.append("Missing frontmatter name")
    elif name != skill_name:
        issues.append(f"Frontmatter name must match folder name: {skill_name}")
    if not NAME_RE.match(name):
        issues.append(f"Invalid frontmatter name: {name}")

    if not description:
        issues.append("Missing frontmatter description")
    elif len(description.split()) < 12:
        issues.append("Description is too short; include what it does and when to use it")

    if PLACEHOLDER_RE.search(text):
        issues.append("Placeholder found in SKILL.md")

    if len(body.strip().split()) < 15:
        issues.append("SKILL.md body is too thin to guide an agent")

    openai_yaml = path / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        issues.append("Missing agents/openai.yaml")
    else:
        yaml_text = openai_yaml.read_text(encoding="utf-8")
        if f"${skill_name}" not in yaml_text:
            issues.append(f"agents/openai.yaml default_prompt should mention ${skill_name}")

    return issues


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: lint_skill_structure.py <skill-directory>")
        return 2

    path = Path(argv[1])
    if not path.exists() or not path.is_dir():
        print(f"Skill directory not found: {path}")
        return 2

    issues = lint_skill(path)
    if issues:
        print("Skill lint failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Skill lint passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
