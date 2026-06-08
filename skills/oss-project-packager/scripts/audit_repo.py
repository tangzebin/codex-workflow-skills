#!/usr/bin/env python3
"""Audit a repository for basic open-source publish readiness."""

from __future__ import annotations

import json
import sys
from pathlib import Path


CORE_FILES = ["README.md", "LICENSE", ".gitignore"]


def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def audit_package_json(root: Path) -> list[str]:
    path = root / "package.json"
    if not path.exists():
        return []

    data = read_json(path)
    gaps = []
    for key in ("description", "license", "repository"):
        if not data.get(key):
            gaps.append(key)
    if not data.get("keywords"):
        gaps.append("keywords")
    return gaps


def audit_pyproject(root: Path) -> list[str]:
    path = root / "pyproject.toml"
    if not path.exists():
        return []

    text = path.read_text(encoding="utf-8", errors="replace")
    gaps = []
    for key in ("description", "license", "readme"):
        if key not in text:
            gaps.append(f"pyproject.{key}")
    return gaps


def audit_repo(root: Path) -> dict:
    missing_files = [name for name in CORE_FILES if not (root / name).exists()]
    optional_missing = [
        name
        for name in ("CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md")
        if not (root / name).exists()
    ]
    metadata_gaps = audit_package_json(root) + audit_pyproject(root)

    return {
        "root": str(root.resolve()),
        "missing_files": missing_files,
        "optional_missing_files": optional_missing,
        "metadata_gaps": metadata_gaps,
        "publish_ready": not missing_files and not metadata_gaps,
    }


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path.cwd()
    if not root.exists() or not root.is_dir():
        print(json.dumps({"error": f"Directory not found: {root}"}, indent=2))
        return 2

    report = audit_repo(root)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["publish_ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
