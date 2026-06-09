#!/usr/bin/env python3
"""Package the Codex plugin into a zip archive with a SHA256 checksum."""

from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIST = ROOT / "dist"
INCLUDE_PATHS = [
    ".codex-plugin",
    "skills",
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "CHANGELOG.md",
    "registry.json",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dist-dir", type=Path, default=DEFAULT_DIST)
    parser.add_argument("--name", default="codex-workflow-skills")
    return parser.parse_args()


def read_version() -> str:
    manifest = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
    return manifest["version"]


def iter_files() -> list[Path]:
    files = []
    for raw in INCLUDE_PATHS:
        path = ROOT / raw
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            files.extend(sorted(item for item in path.rglob("*") if item.is_file()))
    return sorted(files)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def package_plugin(dist_dir: Path, name: str) -> dict:
    version = read_version()
    dist_dir.mkdir(parents=True, exist_ok=True)
    zip_path = dist_dir / f"{name}-{version}.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in iter_files():
            archive.write(path, path.relative_to(ROOT).as_posix())

    digest = sha256_file(zip_path)
    checksum_path = zip_path.with_suffix(zip_path.suffix + ".sha256")
    checksum_path.write_text(f"{digest}  {zip_path.name}\n", encoding="utf-8")
    return {
        "zip_path": str(zip_path),
        "checksum_path": str(checksum_path),
        "sha256": digest,
        "version": version,
        "file_count": len(iter_files()),
    }


def main() -> int:
    args = parse_args()
    print(json.dumps(package_plugin(args.dist_dir, args.name), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
