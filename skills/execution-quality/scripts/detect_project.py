#!/usr/bin/env python3
"""Detect project type and likely verification commands."""

from __future__ import annotations

import json
import sys
from pathlib import Path


NODE_LOCKS = [
    ("pnpm-lock.yaml", "pnpm"),
    ("yarn.lock", "yarn"),
    ("bun.lockb", "bun"),
    ("bun.lock", "bun"),
    ("package-lock.json", "npm"),
]

NODE_FRAMEWORKS = {
    "@angular/core": "angular",
    "astro": "astro",
    "next": "nextjs",
    "nuxt": "nuxt",
    "react": "react",
    "svelte": "svelte",
    "vite": "vite",
    "vue": "vue",
}


def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def node_package_manager(root: Path) -> str:
    for filename, manager in NODE_LOCKS:
        if (root / filename).exists():
            return manager
    return "npm"


def command_for(manager: str, script_name: str) -> str:
    if manager == "npm":
        return f"npm run {script_name}" if script_name not in {"test", "start"} else f"npm {script_name}"
    return f"{manager} {script_name}"


def detect_node(root: Path, report: dict) -> None:
    package_json = root / "package.json"
    if not package_json.exists():
        return

    data = read_json(package_json)
    manager = node_package_manager(root)
    scripts = data.get("scripts", {}) if isinstance(data.get("scripts"), dict) else {}
    deps = {}
    for key in ("dependencies", "devDependencies", "peerDependencies"):
        value = data.get(key, {})
        if isinstance(value, dict):
            deps.update(value)

    frameworks = [label for package, label in NODE_FRAMEWORKS.items() if package in deps]
    report["frameworks"].extend(framework for framework in frameworks if framework not in report["frameworks"])
    report["ecosystems"].append(
        {
            "type": "node",
            "package_manager": manager,
            "scripts": sorted(scripts),
        }
    )

    for script in ("test", "typecheck", "lint", "build"):
        if script in scripts:
            report["suggested_commands"].append(command_for(manager, script))


def detect_python(root: Path, report: dict) -> None:
    if not any((root / name).exists() for name in ("pyproject.toml", "requirements.txt", "setup.py")):
        return

    report["ecosystems"].append({"type": "python"})
    if (root / "pyproject.toml").exists():
        report["suggested_commands"].extend(["python -m pytest", "python -m build"])
    elif (root / "requirements.txt").exists():
        report["suggested_commands"].append("python -m pytest")


def detect_rust(root: Path, report: dict) -> None:
    if (root / "Cargo.toml").exists():
        report["ecosystems"].append({"type": "rust"})
        report["suggested_commands"].extend(["cargo test", "cargo clippy", "cargo build"])


def detect_go(root: Path, report: dict) -> None:
    if (root / "go.mod").exists():
        report["ecosystems"].append({"type": "go"})
        report["suggested_commands"].extend(["go test ./...", "go vet ./..."])


def detect_project(root: Path) -> dict:
    report = {
        "root": str(root.resolve()),
        "ecosystems": [],
        "frameworks": [],
        "suggested_commands": [],
    }
    detect_node(root, report)
    detect_python(root, report)
    detect_rust(root, report)
    detect_go(root, report)
    report["suggested_commands"] = list(dict.fromkeys(report["suggested_commands"]))
    return report


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path.cwd()
    if not root.exists() or not root.is_dir():
        print(json.dumps({"error": f"Directory not found: {root}"}, indent=2))
        return 2

    print(json.dumps(detect_project(root), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
