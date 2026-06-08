#!/usr/bin/env python3
"""Validate this repository's Codex plugin manifest without third-party deps."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}[a-z0-9]$")
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\."
    r"(0|[1-9]\d*)\."
    r"(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)
REQUIRED_INTERFACE_FIELDS = [
    "displayName",
    "shortDescription",
    "longDescription",
    "developerName",
    "category",
]


def load_manifest(root: Path) -> tuple[dict | None, list[str]]:
    path = root / ".codex-plugin" / "plugin.json"
    if not path.exists():
        return None, ["Missing .codex-plugin/plugin.json"]
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return None, [f"plugin.json must be valid JSON: {exc}"]
    if not isinstance(payload, dict):
        return None, ["plugin.json must contain a JSON object"]
    return payload, []


def non_empty_string(payload: dict, key: str, issues: list[str], prefix: str = "") -> str | None:
    value = payload.get(key)
    label = f"{prefix}.{key}" if prefix else key
    if not isinstance(value, str) or not value.strip():
        issues.append(f"{label} must be a non-empty string")
        return None
    return value


def validate_manifest(root: Path) -> list[str]:
    manifest, issues = load_manifest(root)
    if manifest is None:
        return issues

    name = non_empty_string(manifest, "name", issues)
    if name and not NAME_RE.fullmatch(name):
        issues.append("name must be kebab-case")

    version = non_empty_string(manifest, "version", issues)
    if version and not SEMVER_RE.fullmatch(version):
        issues.append("version must use strict semver")

    non_empty_string(manifest, "description", issues)
    non_empty_string(manifest, "license", issues)

    author = manifest.get("author")
    if not isinstance(author, dict):
        issues.append("author must be an object")
    else:
        non_empty_string(author, "name", issues, "author")

    skills = manifest.get("skills")
    if skills != "./skills/":
        issues.append("skills must be ./skills/")
    elif not (root / "skills").is_dir():
        issues.append("skills path points to a missing directory")

    interface = manifest.get("interface")
    if not isinstance(interface, dict):
        issues.append("interface must be an object")
    else:
        for field in REQUIRED_INTERFACE_FIELDS:
            non_empty_string(interface, field, issues, "interface")
        prompts = interface.get("defaultPrompt")
        if not isinstance(prompts, list) or not prompts:
            issues.append("interface.defaultPrompt must be a non-empty array")
        elif len(prompts) > 3:
            issues.append("interface.defaultPrompt must contain at most 3 prompts")
        elif not all(isinstance(prompt, str) and prompt.strip() for prompt in prompts):
            issues.append("interface.defaultPrompt entries must be non-empty strings")
        capabilities = interface.get("capabilities")
        if not isinstance(capabilities, list) or not all(
            isinstance(item, str) and item.strip() for item in capabilities
        ):
            issues.append("interface.capabilities must be an array of strings")

    keywords = manifest.get("keywords")
    if keywords is not None and (
        not isinstance(keywords, list)
        or not all(isinstance(keyword, str) and keyword.strip() for keyword in keywords)
    ):
        issues.append("keywords must be an array of strings")

    return issues


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path.cwd()
    if not root.exists() or not root.is_dir():
        print(f"Plugin root not found: {root}")
        return 2

    issues = validate_manifest(root)
    if issues:
        print("Plugin manifest check failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Plugin manifest passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
