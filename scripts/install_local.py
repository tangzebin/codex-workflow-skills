#!/usr/bin/env python3
"""Install repository skills into a local Codex skills directory."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"
DEFAULT_TARGET = Path.home() / ".agents" / "skills"


def skill_dirs() -> list[Path]:
    return sorted(path for path in SOURCE.iterdir() if path.is_dir() and (path / "SKILL.md").exists())


def copy_skill(source: Path, target_root: Path) -> None:
    destination = target_root / source.name
    if destination.exists():
        shutil.rmtree(destination)
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache")
    shutil.copytree(source, destination, ignore=ignore)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=DEFAULT_TARGET, help="Install target directory")
    parser.add_argument("--dry-run", action="store_true", help="Report what would be installed")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skills = skill_dirs()
    if not skills:
        print(json.dumps({"error": "No skills found", "source": str(SOURCE)}, indent=2))
        return 1

    if not args.dry_run:
        args.target.mkdir(parents=True, exist_ok=True)
        for skill in skills:
            copy_skill(skill, args.target)

    report = {
        "dry_run": bool(args.dry_run),
        "source": str(SOURCE),
        "target": str(args.target),
        "skills": [skill.name for skill in skills],
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
