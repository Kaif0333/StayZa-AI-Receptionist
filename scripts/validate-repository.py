from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys
import urllib.parse
from dataclasses import dataclass

import yaml
from jsonschema import Draft202012Validator
from master_bible_hash import MasterBibleHashContractError, find_current_hash_mismatches
from repository_files import RepositoryFileContractError, candidate_repository_files
from roadmap_contract import collect_roadmap_errors

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST_RELATIVE_PATH = pathlib.Path("machine/documentation-manifest.json")
ALLOWLIST_RELATIVE_PATH = pathlib.Path("machine/validation-allowlist.json")
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "app://", "plugin://")
PROTECTED_REWRITE_PATHS = (
    "docs/08-roadmap/milestones/MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM.md",
    "docs/implementation/plans/MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md",
    "docs/implementation/evidence/milestone-00/",
    "docs/08-roadmap/milestones/MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC.md",
    "docs/implementation/plans/MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md",
    "docs/implementation/evidence/milestone-01/",
    "docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md",
)
REWRITE_RULES = {
    "PLACEHOLDER-TBD": re.compile(r"\bTBD\b"),
    "PLACEHOLDER-TODO": re.compile(r"\bTODO\b"),
    "PLACEHOLDER-FIXME": re.compile(r"\bFIXME\b"),
    "FAKE-EVIDENCE": re.compile(r"\b(?:fake|placeholder) evidence\b", re.IGNORECASE),
    "UNSUPPORTED-COMPLETION": re.compile(
        r"\b(?:all tests pass|production[- ]ready|evidence:\s*verified)\b",
        re.IGNORECASE,
    ),
    "STALE-LANGUAGE": re.compile(
        r'"enabled_languages"\s*:\s*\[\s*"en-IN"\s*,\s*"hi-IN"\s*,\s*"te-IN"\s*\]'
    ),
}


class UniqueKeySafeLoader(yaml.SafeLoader):
    """Repository-local safe YAML loader that rejects duplicate and merge keys."""


def _construct_unique_mapping(
    loader: UniqueKeySafeLoader, node: yaml.nodes.MappingNode, deep: bool = False
) -> dict[object, object]:
    mapping: dict[object, object] = {}
    for key_node, value_node in node.value:
        if key_node.tag == "tag:yaml.org,2002:merge":
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                "YAML merge keys are not permitted",
                key_node.start_mark,
            )
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"duplicate key {key}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeySafeLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)


@dataclass(frozen=True)
class AllowlistEntry:
    path: str
    line_number: int
    line_sha256: str
    rule_id: str
    rationale: str
    owner: str
    revalidation_trigger: str


def load_json_no_duplicates(path: pathlib.Path) -> object:
    def object_pairs(pairs: list[tuple[str, object]]) -> dict[str, object]:
        result: dict[str, object] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=object_pairs)


def _safe_relative_path(raw_path: object) -> pathlib.PurePosixPath | None:
    if not isinstance(raw_path, str) or not raw_path or "\\" in raw_path or "\x00" in raw_path:
        return None
    if raw_path.startswith("/") or re.match(r"^[A-Za-z]:", raw_path) or ":" in raw_path:
        return None
    path = pathlib.PurePosixPath(raw_path)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        return None
    return path


def validate_json(root: pathlib.Path, paths: list[pathlib.Path]) -> list[str]:
    errors: list[str] = []
    for relative_path in paths:
        if relative_path.suffix.lower() != ".json":
            continue
        try:
            load_json_no_duplicates(root / relative_path)
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
            errors.append(f"{relative_path.as_posix()}: invalid JSON ({type(error).__name__})")
    return errors


def validate_yaml(root: pathlib.Path, paths: list[pathlib.Path]) -> list[str]:
    errors: list[str] = []
    for relative_path in paths:
        if relative_path.suffix.lower() not in {".yaml", ".yml"}:
            continue
        try:
            yaml.load(
                (root / relative_path).read_text(encoding="utf-8-sig"),
                Loader=UniqueKeySafeLoader,  # noqa: S506 -- subclass of yaml.SafeLoader
            )
        except (OSError, UnicodeError, yaml.YAMLError, TypeError, ValueError) as error:
            detail = " ".join(str(error).split()) if str(error) else type(error).__name__
            errors.append(f"{relative_path.as_posix()}: invalid YAML ({detail})")
    return errors


def validate_json_schemas(root: pathlib.Path, paths: list[pathlib.Path]) -> list[str]:
    errors: list[str] = []
    for relative_path in paths:
        if not relative_path.name.endswith(".schema.json"):
            continue
        try:
            schema = load_json_no_duplicates(root / relative_path)
            if not isinstance(schema, dict):
                raise ValueError("schema must be an object")
            Draft202012Validator.check_schema(schema)
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError, TypeError) as error:
            errors.append(
                f"{relative_path.as_posix()}: invalid Draft 2020-12 schema ({type(error).__name__})"
            )
        except Exception as error:  # jsonschema schema subclasses vary by keyword
            errors.append(
                f"{relative_path.as_posix()}: invalid Draft 2020-12 schema ({type(error).__name__})"
            )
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


def validate_markdown_links(root: pathlib.Path, paths: list[pathlib.Path]) -> list[str]:
    errors: list[str] = []
    for relative_path in paths:
        if relative_path.suffix.lower() != ".md":
            continue
        source = root / relative_path
        try:
            content = source.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as error:
            errors.append(
                f"{relative_path.as_posix()}: unreadable Markdown ({type(error).__name__})"
            )
            continue
        for line_number, line in enumerate(content.splitlines(), start=1):
            for match in MARKDOWN_LINK.finditer(line):
                target = normalize_link_target(match.group(1))
                if target is None:
                    continue
                resolved = (source.parent / pathlib.PurePosixPath(target)).resolve()
                try:
                    resolved.relative_to(root.resolve())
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


def validate_manifest(root: pathlib.Path, candidate_paths: list[pathlib.Path]) -> list[str]:
    errors: list[str] = []
    document = load_json_no_duplicates(root / MANIFEST_RELATIVE_PATH)
    if not isinstance(document, dict):
        return ["machine/documentation-manifest.json: manifest must be an object"]
    entries = document.get("files")
    if not isinstance(entries, list):
        return ["machine/documentation-manifest.json: files must be a list"]
    if document.get("self_entry_excluded") is not True:
        errors.append("machine/documentation-manifest.json: self_entry_excluded must be true")
    if document.get("file_count_excluding_manifest") != len(entries):
        errors.append("machine/documentation-manifest.json: file count does not match entries")
    if not all(isinstance(entry, dict) for entry in entries):
        return [*errors, "machine/documentation-manifest.json: every entry must be an object"]
    paths = [entry.get("path") for entry in entries]
    if not all(isinstance(path, str) for path in paths):
        return [*errors, "machine/documentation-manifest.json: every entry needs a string path"]
    typed_paths = [str(path) for path in paths]
    if typed_paths != sorted(typed_paths):
        errors.append("machine/documentation-manifest.json: paths are not ordinally sorted")
    if len(typed_paths) != len(set(typed_paths)):
        errors.append("machine/documentation-manifest.json: duplicate file paths")
    if MANIFEST_RELATIVE_PATH.as_posix() in typed_paths:
        errors.append("machine/documentation-manifest.json: manifest must exclude itself")
    expected_paths = {
        path.as_posix()
        for path in candidate_paths
        if path.as_posix() != MANIFEST_RELATIVE_PATH.as_posix()
    }
    declared_paths = set(typed_paths)
    for missing in sorted(expected_paths - declared_paths):
        errors.append(f"{missing}: candidate file is missing from documentation manifest")
    for unexpected in sorted(declared_paths - expected_paths):
        errors.append(f"{unexpected}: manifest entry is not a repository candidate file")
    for entry in entries:
        entry_path = entry.get("path")
        if entry_path not in expected_paths:
            continue
        relative_path = pathlib.Path(str(entry_path))
        path = root / relative_path
        if not path.is_file():
            errors.append(f"{relative_path.as_posix()}: declared manifest file is missing")
            continue
        content = path.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        if len(content) != entry.get("size_bytes") or digest != entry.get("sha256"):
            errors.append(f"{relative_path.as_posix()}: size or SHA-256 differs from manifest")
    return errors


def load_validation_allowlist(
    root: pathlib.Path, path: pathlib.Path
) -> tuple[list[AllowlistEntry], list[str]]:
    errors: list[str] = []
    try:
        document = load_json_no_duplicates(path)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
        return [], [f"{path.name}: invalid allowlist ({type(error).__name__})"]
    if not isinstance(document, dict) or set(document) != {"entries"}:
        return [], [f"{path.name}: allowlist must contain only entries"]
    records = document.get("entries")
    if not isinstance(records, list):
        return [], [f"{path.name}: entries must be a list"]
    entries: list[AllowlistEntry] = []
    seen: set[tuple[str, int, str]] = set()
    required = {
        "path",
        "line_number",
        "line_sha256",
        "rule_ids",
        "rationale",
        "owner",
        "revalidation_trigger",
    }
    for index, record in enumerate(records):
        label = f"{path.name}:entries[{index}]"
        if not isinstance(record, dict) or set(record) != required:
            errors.append(f"{label}: fields must exactly match the allowlist contract")
            continue
        relative = _safe_relative_path(record.get("path"))
        line_number = record.get("line_number")
        line_digest = record.get("line_sha256")
        rule_ids = record.get("rule_ids")
        text_fields = ("rationale", "owner", "revalidation_trigger")
        if relative is None:
            errors.append(f"{label}: unsafe path")
            continue
        if not isinstance(line_number, int) or isinstance(line_number, bool) or line_number < 1:
            errors.append(f"{label}: invalid line_number")
            continue
        if not isinstance(line_digest, str) or re.fullmatch(r"[0-9a-f]{64}", line_digest) is None:
            errors.append(f"{label}: invalid line_sha256")
            continue
        if not isinstance(rule_ids, list) or len(rule_ids) != 1 or rule_ids[0] not in REWRITE_RULES:
            errors.append(f"{label}: rule_ids must name exactly one configured rule")
            continue
        if any(
            not isinstance(record.get(field), str) or not str(record[field]).strip()
            for field in text_fields
        ):
            errors.append(f"{label}: rationale, owner, and revalidation_trigger are required")
            continue
        key = (relative.as_posix(), line_number, str(rule_ids[0]))
        if key in seen:
            errors.append(f"{label}: duplicate allowlist entry")
            continue
        seen.add(key)
        entries.append(
            AllowlistEntry(
                path=relative.as_posix(),
                line_number=line_number,
                line_sha256=line_digest,
                rule_id=str(rule_ids[0]),
                rationale=str(record["rationale"]),
                owner=str(record["owner"]),
                revalidation_trigger=str(record["revalidation_trigger"]),
            )
        )
    return entries, errors


def _protected_from_rewrite(path: str) -> bool:
    return any(
        path == protected.rstrip("/") or path.startswith(protected)
        for protected in PROTECTED_REWRITE_PATHS
    )


def validate_rewrite_guards(
    root: pathlib.Path,
    paths: list[pathlib.Path],
    allowlist: list[AllowlistEntry],
) -> list[str]:
    errors: list[str] = []
    allowlist_index = {(entry.path, entry.line_number, entry.rule_id): entry for entry in allowlist}
    used: set[tuple[str, int, str]] = set()
    for relative_path in paths:
        relative = relative_path.as_posix()
        if relative == ALLOWLIST_RELATIVE_PATH.as_posix():
            continue
        if _protected_from_rewrite(relative):
            continue
        if relative_path.suffix.lower() not in {".md", ".json", ".yaml", ".yml"}:
            continue
        try:
            lines = (root / relative_path).read_text(encoding="utf-8-sig").splitlines()
        except (OSError, UnicodeError) as error:
            errors.append(f"{relative}: rewrite scan failed ({type(error).__name__})")
            continue
        for line_number, line in enumerate(lines, start=1):
            line_hash = hashlib.sha256(line.encode("utf-8")).hexdigest()
            for rule_id, pattern in REWRITE_RULES.items():
                if pattern.search(line) is None:
                    continue
                key = (relative, line_number, rule_id)
                entry = allowlist_index.get(key)
                if entry is None:
                    errors.append(f"{relative}:{line_number}: {rule_id} is not allowlisted")
                elif entry.line_sha256 != line_hash:
                    errors.append(f"{relative}:{line_number}: {rule_id} allowlist entry is stale")
                else:
                    used.add(key)
    for key, entry in sorted(allowlist_index.items()):
        candidate = root.joinpath(*pathlib.PurePosixPath(entry.path).parts)
        if not candidate.is_file():
            errors.append(f"{entry.path}:{entry.line_number}: allowlist path is missing")
        elif key not in used:
            errors.append(
                f"{entry.path}:{entry.line_number}: unused allowlist entry for {entry.rule_id}"
            )
    return errors


def main() -> int:
    try:
        absolute_paths = candidate_repository_files(ROOT)
        paths = [path.relative_to(ROOT) for path in absolute_paths]
        allowlist, allowlist_errors = load_validation_allowlist(
            ROOT, ROOT / ALLOWLIST_RELATIVE_PATH
        )
        errors = [
            *validate_json(ROOT, paths),
            *validate_yaml(ROOT, paths),
            *validate_json_schemas(ROOT, paths),
            *allowlist_errors,
            *validate_rewrite_guards(ROOT, paths, allowlist),
            *validate_markdown_links(ROOT, paths),
            *validate_manifest(ROOT, paths),
            *find_current_hash_mismatches(ROOT),
            *collect_roadmap_errors(ROOT),
        ]
    except (
        OSError,
        RuntimeError,
        TypeError,
        ValueError,
        json.JSONDecodeError,
        yaml.YAMLError,
        MasterBibleHashContractError,
        RepositoryFileContractError,
    ):
        print("Repository validation could not complete.", file=sys.stderr)
        return 2
    if errors:
        for error in sorted(set(errors)):
            print(error, file=sys.stderr)
        print(f"Repository validation failed with {len(set(errors))} error(s).", file=sys.stderr)
        return 1
    print(
        "Repository validation passed: JSON/YAML/schema, rewrite guards, links, "
        "manifest, Bible hashes, and roadmap catalogs are consistent."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
