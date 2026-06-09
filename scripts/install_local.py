#!/usr/bin/env python3
"""Install repository skills into a local Codex skills directory."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"
DEFAULT_TARGET = Path.home() / ".agents" / "skills"
DEFAULT_BACKUP_DIR = Path.home() / ".agents" / "skills-backups"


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


def installed_skill_names(target: Path) -> list[str]:
    if not target.exists():
        return []
    return sorted(
        path.name for path in target.iterdir() if path.is_dir() and (path / "SKILL.md").exists()
    )


def available_skill_names() -> list[str]:
    return [skill.name for skill in skill_dirs()]


def backup_skills(target: Path, backup_dir: Path) -> tuple[Path, list[str]]:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup_path = backup_dir / f"skills-backup-{stamp}"
    backup_path.mkdir(parents=True, exist_ok=False)
    backed_up = []
    for name in installed_skill_names(target):
        shutil.copytree(target / name, backup_path / name)
        backed_up.append(name)
    return backup_path, backed_up


def restore_skills(backup_path: Path, target: Path) -> list[str]:
    if not backup_path.exists() or not backup_path.is_dir():
        raise FileNotFoundError(f"Backup directory not found: {backup_path}")
    target.mkdir(parents=True, exist_ok=True)
    restored = []
    for source in sorted(path for path in backup_path.iterdir() if path.is_dir()):
        destination = target / source.name
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(source, destination)
        restored.append(source.name)
    return restored


def uninstall_skills(target: Path, *, force: bool) -> tuple[list[str], list[str]]:
    names = installed_skill_names(target)
    managed = [name for name in names if (SOURCE / name / "SKILL.md").exists()]
    if force:
        for name in managed:
            shutil.rmtree(target / name)
        return managed, []
    return [], managed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=DEFAULT_TARGET, help="Install target directory")
    parser.add_argument("--dry-run", action="store_true", help="Report what would be installed")
    parser.add_argument("--force", action="store_true", help="Overwrite existing installed skills")
    parser.add_argument("--list", action="store_true", help="List available and installed skills")
    parser.add_argument("--backup", action="store_true", help="Back up installed skills and exit")
    parser.add_argument("--backup-dir", type=Path, default=DEFAULT_BACKUP_DIR, help="Backup root directory")
    parser.add_argument("--restore", type=Path, help="Restore skills from a backup directory")
    parser.add_argument("--uninstall", action="store_true", help="Uninstall this repository's managed skills")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skills = skill_dirs()
    if not skills:
        print(json.dumps({"error": "No skills found", "source": str(SOURCE)}, indent=2))
        return 1

    if args.list:
        report = {
            "action": "list",
            "available": available_skill_names(),
            "installed": installed_skill_names(args.target),
            "target": str(args.target),
        }
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0

    if args.backup:
        backup_path, backed_up = backup_skills(args.target, args.backup_dir)
        report = {
            "action": "backup",
            "backed_up": backed_up,
            "backup_path": str(backup_path),
            "target": str(args.target),
        }
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0

    if args.restore:
        try:
            restored = restore_skills(args.restore, args.target)
        except FileNotFoundError as exc:
            print(json.dumps({"error": str(exc), "action": "restore"}, indent=2))
            return 1
        report = {
            "action": "restore",
            "restored": restored,
            "backup_path": str(args.restore),
            "target": str(args.target),
        }
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0

    if args.uninstall:
        uninstalled, would_uninstall = uninstall_skills(args.target, force=args.force)
        report = {
            "action": "uninstall",
            "force": bool(args.force),
            "target": str(args.target),
            "uninstalled": uninstalled,
            "would_uninstall": would_uninstall,
        }
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0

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
        "action": "install",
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
