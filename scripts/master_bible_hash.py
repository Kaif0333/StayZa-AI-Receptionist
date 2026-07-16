from __future__ import annotations

import hashlib
import json
import pathlib
import re
from dataclasses import dataclass

MASTER_BIBLE = pathlib.PurePosixPath(
    "docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md"
)
INVENTORY = pathlib.PurePosixPath("machine/master-bible-hash-inventory.json")
DRIVE_PREFIX = re.compile(r"^[A-Za-z]:")
CURRENT_MARKER = re.compile(
    r"(?P<prefix>\*\*(?:Current approved )?Master Bible SHA-256:\*\* `)"
    r"(?P<digest>[0-9a-f]{64})(?P<suffix>`)"
)


class MasterBibleHashContractError(RuntimeError):
    """Raised when checksum declarations cannot be validated safely."""


@dataclass(frozen=True)
class HashInventory:
    current: tuple[pathlib.Path, ...]
    historical: tuple[pathlib.Path, ...]


@dataclass(frozen=True)
class MarkerUpdate:
    relative: str
    path: pathlib.Path
    content: bytes


def calculate_master_bible_sha256(root: pathlib.Path) -> str:
    root = root.resolve()
    path = root.joinpath(*MASTER_BIBLE.parts)
    try:
        content = path.read_bytes()
    except OSError as error:
        raise MasterBibleHashContractError("the Master Bible is not readable") from error
    return hashlib.sha256(content).hexdigest()


def _validated_inventory_path(
    root: pathlib.Path,
    raw_path: object,
    *,
    seen: set[str],
) -> tuple[str, pathlib.Path]:
    if not isinstance(raw_path, str) or not raw_path:
        raise MasterBibleHashContractError("hash inventory entries must be non-empty strings")
    normalized = raw_path.replace("\\", "/")
    if (
        normalized.startswith("/")
        or DRIVE_PREFIX.match(normalized)
        or any(part in {"", ".", ".."} for part in normalized.split("/"))
    ):
        raise MasterBibleHashContractError(f"unsafe hash inventory path: {raw_path}")
    relative = pathlib.PurePosixPath(normalized)
    normalized = relative.as_posix()
    if normalized in seen:
        raise MasterBibleHashContractError(f"duplicate hash inventory path: {normalized}")
    seen.add(normalized)
    if relative.suffix.lower() != ".md":
        raise MasterBibleHashContractError(f"hash inventory path is not Markdown: {normalized}")

    path = root.joinpath(*relative.parts)
    try:
        path.resolve(strict=False).relative_to(root)
    except ValueError as error:
        raise MasterBibleHashContractError(
            f"hash inventory path escapes the repository: {normalized}"
        ) from error
    if not path.is_file():
        raise MasterBibleHashContractError(f"hash inventory file is missing: {normalized}")
    return normalized, path


def load_hash_inventory(root: pathlib.Path) -> HashInventory:
    root = root.resolve()
    inventory_path = root.joinpath(*INVENTORY.parts)
    try:
        document = json.loads(inventory_path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise MasterBibleHashContractError(
            "Master Bible hash inventory is not readable JSON"
        ) from error
    if not isinstance(document, dict):
        raise MasterBibleHashContractError("Master Bible hash inventory must be an object")
    if set(document) != {"current", "historical"}:
        raise MasterBibleHashContractError(
            "Master Bible hash inventory must contain only current and historical"
        )
    if not isinstance(document["current"], list) or not isinstance(document["historical"], list):
        raise MasterBibleHashContractError("hash inventory groups must be lists")

    seen: set[str] = set()
    groups: dict[str, tuple[pathlib.Path, ...]] = {}
    for group in ("current", "historical"):
        entries: list[tuple[str, pathlib.Path]] = []
        for raw_path in document[group]:
            entries.append(_validated_inventory_path(root, raw_path, seen=seen))
        normalized = [relative for relative, _path in entries]
        if normalized != sorted(normalized):
            raise MasterBibleHashContractError(f"hash inventory {group} paths are not sorted")
        groups[group] = tuple(path for _relative, path in entries)
    return HashInventory(current=groups["current"], historical=groups["historical"])


def current_marker_files(root: pathlib.Path) -> list[pathlib.Path]:
    return list(load_hash_inventory(root).current)


def _read_utf8(path: pathlib.Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        raise MasterBibleHashContractError(
            f"hash marker file is not readable UTF-8: {path}"
        ) from error


def _discover_current_marker_paths(root: pathlib.Path) -> set[str]:
    candidates = [root / "README.md", *sorted((root / "docs").rglob("*.md"))]
    discovered: set[str] = set()
    for path in candidates:
        if path.is_file() and CURRENT_MARKER.search(_read_utf8(path)):
            discovered.add(path.relative_to(root).as_posix())
    return discovered


def _normalized_marker_content(content: str, expected: str) -> bytes:
    lines = content.splitlines()
    normalized_lines: list[str] = []
    marker_count = 0
    for line in lines:
        matches = list(CURRENT_MARKER.finditer(line))
        marker_count += len(matches)
        if matches:
            line = CURRENT_MARKER.sub(
                lambda match: f"{match.group('prefix')}{expected}{match.group('suffix')}",
                line,
            ).rstrip()
        normalized_lines.append(line)
    if marker_count != 1:
        raise MasterBibleHashContractError("expected exactly one current hash marker")
    trailing_newline = content.endswith(("\n", "\r"))
    normalized = "\n".join(normalized_lines) + ("\n" if trailing_newline else "")
    return normalized.encode("utf-8")


def _prepare_marker_updates(root: pathlib.Path) -> tuple[HashInventory, list[MarkerUpdate]]:
    root = root.resolve()
    inventory = load_hash_inventory(root)
    current_relatives = {path.relative_to(root).as_posix() for path in inventory.current}
    historical_relatives = {path.relative_to(root).as_posix() for path in inventory.historical}
    unregistered = sorted(
        _discover_current_marker_paths(root) - current_relatives - historical_relatives
    )
    if unregistered:
        raise MasterBibleHashContractError(f"unregistered current hash marker: {unregistered[0]}")

    expected = calculate_master_bible_sha256(root)
    updates: list[MarkerUpdate] = []
    marker_errors: list[str] = []
    for path in inventory.current:
        relative = path.relative_to(root).as_posix()
        content = _read_utf8(path)
        try:
            normalized = _normalized_marker_content(content, expected)
        except MasterBibleHashContractError:
            marker_errors.append(f"{relative}: expected exactly one current hash marker")
            continue
        if path.read_bytes() != normalized:
            updates.append(MarkerUpdate(relative=relative, path=path, content=normalized))
    if marker_errors:
        raise MasterBibleHashContractError("; ".join(marker_errors))
    return inventory, updates


def find_current_hash_mismatches(root: pathlib.Path) -> list[str]:
    root = root.resolve()
    try:
        _inventory, updates = _prepare_marker_updates(root)
    except MasterBibleHashContractError:
        raise
    return [f"{update.relative}: stale or non-canonical Master Bible SHA-256" for update in updates]


def refresh_current_hash_marker_paths(root: pathlib.Path) -> list[str]:
    """Refresh current declarations after validating every inventory entry."""

    _inventory, updates = _prepare_marker_updates(root.resolve())
    for update in updates:
        update.path.write_bytes(update.content)
    return [update.relative for update in updates]


def refresh_current_hash_markers(root: pathlib.Path) -> int:
    return len(refresh_current_hash_marker_paths(root))
