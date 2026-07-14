from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
from typing import Any

MANIFEST_RELATIVE_PATH = pathlib.PurePosixPath("machine/documentation-manifest.json")
BRAND_MANIFEST_RELATIVE_PATH = pathlib.PurePosixPath("packages/brand/manifest.json")


class ManifestContractError(RuntimeError):
    """Raised when repository state cannot produce a trustworthy manifest."""


def discover_repository_files(root: pathlib.Path) -> list[pathlib.PurePosixPath]:
    git = shutil.which("git")
    if git is None:
        raise ManifestContractError("git is required to refresh the documentation manifest")
    try:
        result = subprocess.run(  # noqa: S603 - absolute executable and constant arguments
            [git, "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            cwd=root,
            check=True,
            capture_output=True,
        )
    except subprocess.CalledProcessError as error:
        raise ManifestContractError("git could not enumerate repository files") from error

    paths: set[pathlib.PurePosixPath] = set()
    for raw_path in result.stdout.split(b"\0"):
        if not raw_path:
            continue
        relative_path = pathlib.PurePosixPath(
            raw_path.decode("utf-8", errors="surrogateescape").replace("\\", "/")
        )
        if relative_path == MANIFEST_RELATIVE_PATH or ".git" in relative_path.parts:
            continue
        paths.add(relative_path)
    return sorted(paths, key=lambda path: path.as_posix())


def validate_present_brand_assets(root: pathlib.Path) -> None:
    brand_manifest_path = root.joinpath(*BRAND_MANIFEST_RELATIVE_PATH.parts)
    try:
        brand_manifest = json.loads(brand_manifest_path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise ManifestContractError("packages/brand/manifest.json is not readable JSON") from error

    assets = brand_manifest.get("assets")
    if not isinstance(assets, list):
        raise ManifestContractError("packages/brand/manifest.json must contain an assets list")
    brand_root = brand_manifest_path.parent
    for asset in assets:
        if not isinstance(asset, dict) or asset.get("present") is not True:
            continue
        raw_path = asset.get("path")
        if not isinstance(raw_path, str) or not raw_path:
            raise ManifestContractError("a declared present brand asset has no valid path")
        relative_path = pathlib.PurePosixPath(raw_path.replace("\\", "/"))
        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise ManifestContractError(f"declared brand asset path is unsafe: {raw_path}")
        if not brand_root.joinpath(*relative_path.parts).is_file():
            display_path = f"packages/brand/{relative_path.as_posix()}"
            raise ManifestContractError(f"declared present brand asset is missing: {display_path}")


def read_manifest(manifest_path: pathlib.Path) -> dict[str, Any]:
    try:
        document = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise ManifestContractError(
            "machine/documentation-manifest.json is not readable JSON"
        ) from error
    if not isinstance(document, dict):
        raise ManifestContractError("machine/documentation-manifest.json must be an object")
    for required_key in ("pack", "version", "received_manifest_notes", "known_missing_artifacts"):
        if required_key not in document:
            raise ManifestContractError(f"documentation manifest is missing {required_key}")
    if not isinstance(document["received_manifest_notes"], list):
        raise ManifestContractError("received_manifest_notes must remain a list")
    if not isinstance(document["known_missing_artifacts"], list):
        raise ManifestContractError("known_missing_artifacts must remain a list")
    return document


def build_manifest(root: pathlib.Path, current: dict[str, Any]) -> dict[str, Any]:
    entries: list[dict[str, str | int]] = []
    for relative_path in discover_repository_files(root):
        absolute_path = root.joinpath(*relative_path.parts)
        if not absolute_path.is_file():
            raise ManifestContractError(
                f"repository file disappeared during refresh: {relative_path.as_posix()}"
            )
        content = absolute_path.read_bytes()
        entries.append(
            {
                "path": relative_path.as_posix(),
                "size_bytes": len(content),
                "sha256": hashlib.sha256(content).hexdigest(),
            }
        )

    refreshed = dict(current)
    refreshed["last_verified"] = dt.datetime.now(dt.UTC).date().isoformat()
    refreshed["self_entry_excluded"] = True
    refreshed["file_count_excluding_manifest"] = len(entries)
    refreshed["files"] = entries
    return refreshed


def serialize_manifest(document: dict[str, Any]) -> bytes:
    return (json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def refresh(root: pathlib.Path, *, check: bool) -> int:
    root = root.resolve()
    manifest_path = root.joinpath(*MANIFEST_RELATIVE_PATH.parts)
    current = read_manifest(manifest_path)
    validate_present_brand_assets(root)
    expected = serialize_manifest(build_manifest(root, current))
    existing = manifest_path.read_bytes()

    if check:
        if existing != expected:
            print(
                "Documentation manifest is out of date; run the refresh script.",
                file=sys.stderr,
            )
            return 1
        print("Documentation manifest check passed.")
        return 0

    if existing == expected:
        print("Documentation manifest is already current.")
        return 0
    manifest_path.write_bytes(expected)
    print(f"Documentation manifest refreshed with {len(expected)} serialized bytes.")
    return 0


def parse_arguments(arguments: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Refresh the StayZa documentation manifest.")
    parser.add_argument("--check", action="store_true", help="Check without changing the manifest.")
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parents[1],
        help=argparse.SUPPRESS,
    )
    return parser.parse_args(arguments)


def main(arguments: list[str] | None = None) -> int:
    options = parse_arguments(arguments)
    try:
        return refresh(options.root, check=options.check)
    except ManifestContractError as error:
        print(f"Documentation manifest refresh failed: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
