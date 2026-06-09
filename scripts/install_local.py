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


def copy_skill(source: Path, target_root: Path, *, force: bool) -> str:
    destination = target_root / source.name
    existed = destination.exists()
    if existed:
        if not force:
            return "skipped"
        shutil.rmtree(destination)
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache")
    shutil.copytree(source, destination, ignore=ignore)
    return "overwritten" if existed else "installed"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=DEFAULT_TARGET, help="Install target directory")
    parser.add_argument("--dry-run", action="store_true", help="Report what would be installed")
    parser.add_argument("--force", action="store_true", help="Overwrite existing installed skills")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skills = skill_dirs()
    if not skills:
        print(json.dumps({"error": "No skills found", "source": str(SOURCE)}, indent=2))
        return 1

    installed: list[str] = []
    skipped: list[str] = []
    overwritten: list[str] = []

    if not args.dry_run:
        args.target.mkdir(parents=True, exist_ok=True)
        for skill in skills:
            action = copy_skill(skill, args.target, force=args.force)
            if action == "installed":
                installed.append(skill.name)
            elif action == "overwritten":
                overwritten.append(skill.name)
            else:
                skipped.append(skill.name)
    else:
        for skill in skills:
            destination = args.target / skill.name
            if destination.exists():
                skipped.append(skill.name)
            else:
                installed.append(skill.name)

    report = {
        "dry_run": bool(args.dry_run),
        "force": bool(args.force),
        "installed": installed,
        "overwritten": overwritten,
        "skipped": skipped,
        "source": str(SOURCE),
        "target": str(args.target),
        "skills": [skill.name for skill in skills],
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
