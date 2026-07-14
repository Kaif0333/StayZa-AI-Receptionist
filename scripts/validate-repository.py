from __future__ import annotations

import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "machine" / "documentation-manifest.json"
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "app://", "plugin://")


def tracked_files() -> list[pathlib.Path]:
    git = shutil.which("git")
    if git is None:
        raise RuntimeError("git is required for repository validation")
    result = subprocess.run(  # noqa: S603 - absolute executable and constant arguments
        [git, "ls-files", "-z"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    return [
        pathlib.Path(entry.decode("utf-8", errors="surrogateescape"))
        for entry in result.stdout.split(b"\0")
        if entry
    ]


def validate_json(paths: list[pathlib.Path]) -> list[str]:
    errors: list[str] = []
    for relative_path in paths:
        if relative_path.suffix.lower() != ".json":
            continue
        try:
            json.loads((ROOT / relative_path).read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            errors.append(f"{relative_path.as_posix()}: invalid JSON ({type(error).__name__})")
    return errors


def normalize_link_target(raw_target: str) -> str | None:
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        target = target[1 : target.index(">")]
    elif " " in target:
        target = target.split(" ", 1)[0]
    target = urllib.parse.unquote(target)
    if (
        not target
        or target.startswith(("#", "/", "{"))
        or target.lower().startswith(EXTERNAL_SCHEMES)
        or re.match(r"^[A-Za-z]:[\\/]", target)
    ):
        return None
    return target.split("#", 1)[0].split("?", 1)[0] or None


def validate_markdown_links(paths: list[pathlib.Path]) -> list[str]:
    errors: list[str] = []
    for relative_path in paths:
        if relative_path.suffix.lower() != ".md":
            continue
        source = ROOT / relative_path
        content = source.read_text(encoding="utf-8-sig")
        for line_number, line in enumerate(content.splitlines(), start=1):
            for match in MARKDOWN_LINK.finditer(line):
                target = normalize_link_target(match.group(1))
                if target is None:
                    continue
                resolved = (source.parent / pathlib.PurePosixPath(target)).resolve()
                try:
                    resolved.relative_to(ROOT)
                except ValueError:
                    errors.append(
                        f"{relative_path.as_posix()}:{line_number}: link escapes repository"
                    )
                    continue
                if not resolved.exists():
                    errors.append(
                        f"{relative_path.as_posix()}:{line_number}: missing link target {target}"
                    )
    return errors


def validate_manifest() -> list[str]:
    errors: list[str] = []
    document = json.loads(MANIFEST_PATH.read_text(encoding="utf-8-sig"))
    entries = document.get("files")
    if not isinstance(entries, list):
        return ["machine/documentation-manifest.json: files must be a list"]
    if document.get("self_entry_excluded") is not True:
        errors.append("machine/documentation-manifest.json: self_entry_excluded must be true")
    if document.get("file_count_excluding_manifest") != len(entries):
        errors.append("machine/documentation-manifest.json: file count does not match entries")

    paths = [entry.get("path") for entry in entries if isinstance(entry, dict)]
    if len(paths) != len(entries) or not all(isinstance(path, str) for path in paths):
        errors.append("machine/documentation-manifest.json: every entry needs a string path")
        return errors
    if paths != sorted(paths):
        errors.append("machine/documentation-manifest.json: paths are not ordinally sorted")
    if len(paths) != len(set(paths)):
        errors.append("machine/documentation-manifest.json: duplicate file paths")
    if "machine/documentation-manifest.json" in paths:
        errors.append("machine/documentation-manifest.json: manifest must exclude itself")

    for entry in entries:
        relative_path = pathlib.Path(entry["path"])
        path = ROOT / relative_path
        if not path.is_file():
            errors.append(f"{relative_path.as_posix()}: declared manifest file is missing")
            continue
        content = path.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        if len(content) != entry.get("size_bytes") or digest != entry.get("sha256"):
            errors.append(f"{relative_path.as_posix()}: size or SHA-256 differs from manifest")
    return errors


def main() -> int:
    try:
        paths = tracked_files()
        errors = [
            *validate_json(paths),
            *validate_markdown_links(paths),
            *validate_manifest(),
        ]
    except (OSError, RuntimeError, subprocess.SubprocessError, json.JSONDecodeError):
        print("Repository validation could not complete.", file=sys.stderr)
        return 2
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        print(f"Repository validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("Repository validation passed: JSON, links, and manifest are consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
