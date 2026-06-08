#!/usr/bin/env python3
"""Validate every skill in this repository."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
LOCAL_LINTER = SKILLS_DIR / "skill-forge-evaluator" / "scripts" / "lint_skill_structure.py"
RESOURCE_LINK_CHECKER = ROOT / "scripts" / "check_resource_links.py"
PLUGIN_MANIFEST_CHECKER = ROOT / "scripts" / "check_plugin_manifest.py"
QUICK_VALIDATE_CANDIDATES = [
    Path.home() / ".codex" / "skills" / ".system" / "skill-creator" / "scripts" / "quick_validate.py",
    Path.home() / ".codex" / "skills" / "skill-creator" / "scripts" / "quick_validate.py",
]


def run(command: list[str]) -> tuple[int, str]:
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
    output = (result.stdout + result.stderr).strip()
    return result.returncode, output


def skill_dirs() -> list[Path]:
    if not SKILLS_DIR.exists():
        return []
    return sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())


def find_quick_validate() -> Path | None:
    for candidate in QUICK_VALIDATE_CANDIDATES:
        if candidate.exists():
            return candidate
    return None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--strict-official",
        action="store_true",
        help="Fail when the official skill-creator quick validator is unavailable or cannot run.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skills = skill_dirs()
    if not skills:
        print("No skills found.")
        return 1

    failures: list[str] = []
    quick_validate = find_quick_validate()

    if (ROOT / ".codex-plugin" / "plugin.json").exists():
        code, output = run([sys.executable, str(PLUGIN_MANIFEST_CHECKER), str(ROOT)])
        if code != 0:
            failures.append(f"plugin manifest failed\n{output}")

    for skill in skills:
        print(f"Validating {skill.relative_to(ROOT)}")

        code, output = run([sys.executable, str(LOCAL_LINTER), str(skill)])
        if code != 0:
            failures.append(f"{skill.name}: local lint failed\n{output}")

        code, output = run([sys.executable, str(RESOURCE_LINK_CHECKER), str(skill)])
        if code != 0:
            failures.append(f"{skill.name}: resource link check failed\n{output}")

        if quick_validate:
            code, output = run([sys.executable, str(quick_validate), str(skill)])
            if code != 0:
                if "No module named 'yaml'" in output:
                    message = "quick_validate.py skipped; PyYAML is not installed"
                    print(f"  {message}")
                    if args.strict_official:
                        failures.append(f"{skill.name}: {message}")
                else:
                    failures.append(f"{skill.name}: quick_validate failed\n{output}")
        else:
            message = "quick_validate.py not found; skipped official validator"
            print(f"  {message}")
            if args.strict_official:
                failures.append(f"{skill.name}: {message}")

    if failures:
        print("\nValidation failed:")
        for failure in failures:
            print(f"\n{failure}")
        return 1

    print("\nValidation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
