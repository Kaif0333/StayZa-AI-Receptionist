from __future__ import annotations

import pathlib
import re
import shutil
import subprocess

DRIVE_PREFIX = re.compile(r"^[A-Za-z]:")


class RepositoryFileContractError(RuntimeError):
    """Raised when Git cannot provide a safe repository-file inventory."""


def _safe_relative_path(root: pathlib.Path, raw_path: bytes) -> tuple[str, pathlib.Path]:
    try:
        decoded = raw_path.decode("utf-8")
    except UnicodeDecodeError as error:
        raise RepositoryFileContractError("Git returned a non-UTF-8 repository path") from error
    normalized = decoded.replace("\\", "/")
    if (
        not normalized
        or normalized.startswith("/")
        or DRIVE_PREFIX.match(normalized)
        or any(part in {"", ".", ".."} for part in normalized.split("/"))
    ):
        raise RepositoryFileContractError(f"Git returned an unsafe repository path: {decoded!r}")

    relative = pathlib.PurePosixPath(normalized)
    if ".git" in relative.parts:
        raise RepositoryFileContractError(f"Git returned a metadata path: {decoded!r}")

    candidate = root.joinpath(*relative.parts)
    try:
        candidate.resolve(strict=False).relative_to(root)
    except ValueError as error:
        raise RepositoryFileContractError(
            f"Git returned a repository-escaping path: {decoded!r}"
        ) from error
    return relative.as_posix(), candidate


def candidate_repository_files(root: pathlib.Path) -> list[pathlib.Path]:
    """Return safe tracked and non-ignored untracked repository files."""

    root = root.resolve()
    git = shutil.which("git")
    if git is None:
        raise RepositoryFileContractError("git is required to enumerate repository files")
    try:
        result = subprocess.run(  # noqa: S603 - resolved executable and constant arguments
            [git, "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            cwd=root,
            check=True,
            capture_output=True,
        )
    except (OSError, subprocess.SubprocessError) as error:
        raise RepositoryFileContractError("git could not enumerate repository files") from error

    candidates: dict[str, pathlib.Path] = {}
    for raw_path in result.stdout.split(b"\0"):
        if not raw_path:
            continue
        normalized, candidate = _safe_relative_path(root, raw_path)
        if normalized in candidates:
            raise RepositoryFileContractError(
                f"Git returned a duplicate repository path: {normalized}"
            )
        candidates[normalized] = candidate
    return [candidates[path] for path in sorted(candidates)]
