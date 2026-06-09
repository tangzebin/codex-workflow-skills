#!/usr/bin/env python3
"""Check static release-readiness requirements for this repository."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SEMVER_RE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")

REQUIRED_FILES = [
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "AGENTS.md",
    ".codex-plugin/plugin.json",
    ".github/workflows/validate.yml",
    ".github/workflows/scorecard.yml",
    ".github/dependabot.yml",
    ".github/release.yml",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/skill_request.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    "docs/INSTALL.md",
    "docs/RELEASE_CHECKLIST.md",
    "docs/SKILL_DESIGN.md",
    "registry.json",
    "scripts/package_plugin.py",
    "scripts/run_forward_tests.py",
]

REQUIRED_EXAMPLES = [
    "examples/idea-to-spec/sample-output.md",
    "examples/execution-quality/final-response.md",
    "examples/oss-project-packager/audit-output.json",
    "examples/skill-forge-evaluator/review-output.md",
]

REQUIRED_FORWARD_TESTS = [
    "forward-tests/idea-to-spec.md",
    "forward-tests/execution-quality.md",
    "forward-tests/oss-project-packager.md",
    "forward-tests/skill-forge-evaluator.md",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    return parser.parse_args()


def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def missing_paths(root: Path, paths: list[str]) -> list[str]:
    return [path for path in paths if not (root / path).exists()]


def check_plugin_version(root: Path, issues: list[str]) -> None:
    manifest = read_json(root / ".codex-plugin" / "plugin.json")
    version = manifest.get("version")
    if not isinstance(version, str) or SEMVER_RE.match(version) is None:
        issues.append(".codex-plugin/plugin.json version must use semver")


def check_readme(root: Path, issues: list[str]) -> None:
    readme = root / "README.md"
    if not readme.exists():
        return
    text = readme.read_text(encoding="utf-8", errors="replace")
    for phrase in ("Install Locally", "Validate", "Examples", "Which Skill"):
        if phrase not in text:
            issues.append(f"README.md missing section or phrase: {phrase}")
    zh_readme = root / "README.zh-CN.md"
    if zh_readme.exists():
        zh_text = zh_readme.read_text(encoding="utf-8", errors="replace")
        for phrase in ("本地安装", "验证", "示例输出", "质量保障"):
            if phrase not in zh_text:
                issues.append(f"README.zh-CN.md missing section or phrase: {phrase}")


def check_registry(root: Path, issues: list[str]) -> None:
    registry = read_json(root / "registry.json")
    skills = registry.get("skills")
    if not isinstance(skills, list) or not skills:
        issues.append("registry.json must list skills")
        return
    for skill in skills:
        if not isinstance(skill, dict):
            issues.append("registry.json skills must be objects")
            continue
        for key in ("name", "summary", "path", "trigger_examples", "validation"):
            if key not in skill:
                issues.append(f"registry skill entry missing key: {key}")


def build_report(root: Path) -> dict:
    issues = []
    for path in missing_paths(root, REQUIRED_FILES):
        issues.append(f"Missing required file: {path}")
    for path in missing_paths(root, REQUIRED_EXAMPLES):
        issues.append(f"Missing example file: {path}")
    for path in missing_paths(root, REQUIRED_FORWARD_TESTS):
        issues.append(f"Missing forward-test fixture: {path}")

    check_plugin_version(root, issues)
    check_readme(root, issues)
    check_registry(root, issues)

    return {
        "root": str(root),
        "release_ready": not issues,
        "issue_count": len(issues),
        "issues": issues,
    }


def print_text(report: dict) -> None:
    if report["release_ready"]:
        print("Release readiness check passed.")
        return
    print("Release readiness check failed:")
    for issue in report["issues"]:
        print(f"- {issue}")


def main() -> int:
    args = parse_args()
    report = build_report(args.root)
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print_text(report)
    return 0 if report["release_ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
