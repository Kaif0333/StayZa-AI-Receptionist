from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import pathlib
import re
import shutil
import subprocess
import sys
from collections import Counter
from typing import NamedTuple

REPOSITORY_ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from scripts.repository_files import (  # noqa: E402
    RepositoryFileContractError,
    candidate_repository_files,
)


class ScannerContractError(ValueError):
    """Raised when scanner inputs or Git output cannot be trusted."""


class Finding(NamedTuple):
    path: pathlib.Path
    line: int
    pattern: str
    fingerprint: str = ""
    scope: str = "working-tree"
    origin: str = ""


class AllowlistEntry(NamedTuple):
    rule: str
    path: str
    fingerprint: str
    reason: str
    reviewer: str
    expires_on: dt.date


PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "private-key",
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    ),
    ("github-token", re.compile(r"(?<![A-Za-z0-9])gh[pousr]_[A-Za-z0-9]{36,255}")),
    (
        "github-fine-grained-token",
        re.compile(r"(?<![A-Za-z0-9])github_pat_[A-Za-z0-9_]{50,255}"),
    ),
    ("aws-access-key", re.compile(r"(?<![A-Z0-9])AKIA[A-Z0-9]{16}(?![A-Z0-9])")),
    (
        "openai-api-key",
        re.compile(r"(?<![A-Za-z0-9])sk-(?:proj|svcacct)-[A-Za-z0-9_-]{20,}"),
    ),
    (
        "stripe-secret-key",
        re.compile(r"(?<![A-Za-z0-9])(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{20,}"),
    ),
    ("google-api-key", re.compile(r"(?<![A-Za-z0-9])AIza[0-9A-Za-z_-]{35}")),
    ("slack-token", re.compile(r"(?<![A-Za-z0-9])xox[baprs]-[0-9A-Za-z-]{10,}")),
    ("twilio-api-key", re.compile(r"(?<![A-Fa-f0-9])SK[A-Fa-f0-9]{32}(?![A-Fa-f0-9])")),
)

ASSIGNED_SECRET = re.compile(
    r"(?i)(?:secret|token|password|passwd|credential|api[_-]?key)"
    r"[A-Za-z0-9_.-]*\s*[:=]\s*[\"']?"
    r"(?P<value>[A-Za-z0-9_./+=:-]{20,})"
)
HUNK = re.compile(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")
SAFE_FINGERPRINT = re.compile(r"^[0-9a-f]{64}$")
DRIVE_PREFIX = re.compile(r"^[A-Za-z]:")


def _fingerprint(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _entropy(value: str) -> float:
    if not value:
        return 0.0
    counts = Counter(value)
    length = len(value)
    return -sum((count / length) * math.log2(count / length) for count in counts.values())


def _looks_like_high_entropy_secret(value: str) -> bool:
    # Fixture/example words never suppress detection; exceptions use the exact
    # rule/path/fingerprint allowlist after findings are collected.
    character_classes = sum(
        bool(re.search(pattern, value)) for pattern in (r"[a-z]", r"[A-Z]", r"[0-9]", r"[_./+=:-]")
    )
    return (
        len(value) >= 24
        and bool(re.search(r"[0-9]", value))
        and character_classes >= 3
        and _entropy(value) >= 4.0
    )


def scan_text(path: pathlib.Path, content: str) -> list[Finding]:
    findings: list[Finding] = []
    for line_number, line in enumerate(content.splitlines(), start=1):
        specialized_spans: list[tuple[int, int]] = []
        for pattern_name, pattern in PATTERNS:
            for match in pattern.finditer(line):
                specialized_spans.append(match.span())
                findings.append(
                    Finding(
                        path=path,
                        line=line_number,
                        pattern=pattern_name,
                        fingerprint=_fingerprint(match.group(0)),
                    )
                )
        for generic in ASSIGNED_SECRET.finditer(line):
            value_span = generic.span("value")
            if any(
                value_span[0] < specialized_end and specialized_start < value_span[1]
                for specialized_start, specialized_end in specialized_spans
            ):
                continue
            value = generic.group("value")
            if _looks_like_high_entropy_secret(value):
                findings.append(
                    Finding(
                        path=path,
                        line=line_number,
                        pattern="high-entropy-assignment",
                        fingerprint=_fingerprint(value),
                    )
                )
    return findings


def scan_file(root: pathlib.Path, path: pathlib.Path) -> list[Finding]:
    relative_path = path.relative_to(root)
    if path.is_symlink() or not path.is_file():
        return []
    content = path.read_text(encoding="utf-8", errors="ignore")
    return scan_text(relative_path, content)


def scan_repository(root: pathlib.Path) -> list[Finding]:
    root = root.resolve()
    findings: list[Finding] = []
    for path in candidate_repository_files(root):
        findings.extend(scan_file(root, path))
    return _sorted_unique(findings)


def _safe_relative_path(value: str) -> str:
    normalized = value.replace("\\", "/")
    pure = pathlib.PurePosixPath(normalized)
    if (
        not value
        or value.startswith(("/", "\\"))
        or DRIVE_PREFIX.match(value)
        or pure.is_absolute()
        or any(part in ("", ".", "..") for part in pure.parts)
    ):
        raise ScannerContractError("allowlist or history path is not repository-relative")
    return pure.as_posix()


def load_allowlist(path: pathlib.Path) -> tuple[AllowlistEntry, ...]:
    def reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
        result: dict[str, object] = {}
        for key, value in pairs:
            if key in result:
                raise ScannerContractError("duplicate key in secret allowlist")
            result[key] = value
        return result

    try:
        payload = json.loads(
            path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys
        )
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ScannerContractError("secret allowlist is unreadable") from exc
    if not isinstance(payload, dict) or set(payload) != {"entries"}:
        raise ScannerContractError("secret allowlist must contain only entries")
    raw_entries = payload["entries"]
    if not isinstance(raw_entries, list):
        raise ScannerContractError("secret allowlist entries must be a list")
    entries: list[AllowlistEntry] = []
    seen: set[tuple[str, str, str]] = set()
    today = dt.date.today()
    required = {"rule", "path", "fingerprint", "reason", "reviewer", "expires_on"}
    for raw in raw_entries:
        if not isinstance(raw, dict) or set(raw) != required:
            raise ScannerContractError("each allowlist entry needs exact review fields")
        if not all(isinstance(raw[field], str) and raw[field].strip() for field in required):
            raise ScannerContractError("allowlist review fields must be non-empty strings")
        relative = _safe_relative_path(raw["path"])
        fingerprint = raw["fingerprint"]
        if not SAFE_FINGERPRINT.fullmatch(fingerprint):
            raise ScannerContractError("allowlist fingerprint must be lowercase SHA-256")
        try:
            expires_on = dt.date.fromisoformat(raw["expires_on"])
        except ValueError as exc:
            raise ScannerContractError("allowlist expiry must be an ISO date") from exc
        if expires_on < today:
            raise ScannerContractError("expired secret allowlist entry")
        key = (raw["rule"], relative, fingerprint)
        if key in seen:
            raise ScannerContractError("duplicate secret allowlist entry")
        seen.add(key)
        entries.append(
            AllowlistEntry(
                rule=raw["rule"],
                path=relative,
                fingerprint=fingerprint,
                reason=raw["reason"],
                reviewer=raw["reviewer"],
                expires_on=expires_on,
            )
        )
    return tuple(entries)


def is_allowlisted(finding: Finding, allowlist: tuple[AllowlistEntry, ...]) -> bool:
    key = (finding.pattern, finding.path.as_posix(), finding.fingerprint)
    return any((entry.rule, entry.path, entry.fingerprint) == key for entry in allowlist)


def apply_allowlist(
    findings: list[Finding], allowlist: tuple[AllowlistEntry, ...]
) -> list[Finding]:
    return [finding for finding in findings if not is_allowlisted(finding, allowlist)]


def _path_from_diff_header(value: str) -> str | None:
    value = value.split("\t", 1)[0].strip()
    if value == "/dev/null":
        return None
    if value.startswith(("a/", "b/")):
        value = value[2:]
    return _safe_relative_path(value)


def _scan_patch(patch: str, *, scope: str, default_origin: str = "") -> list[Finding]:
    findings: list[Finding] = []
    origin = default_origin
    old_path: str | None = None
    new_path: str | None = None
    old_line = 0
    new_line = 0
    in_hunk = False
    for raw_line in patch.splitlines():
        if in_hunk and not raw_line.startswith(("commit:", "diff --git ", "@@ ")):
            if raw_line.startswith("\\ No newline"):
                continue
            if raw_line.startswith("-"):
                path_value = old_path or new_path
                line_number = old_line
                old_line += 1
            elif raw_line.startswith("+"):
                path_value = new_path or old_path
                line_number = new_line
                new_line += 1
            else:
                old_line += 1
                new_line += 1
                continue
            if path_value is not None:
                for finding in scan_text(pathlib.Path(path_value), raw_line[1:]):
                    findings.append(
                        finding._replace(
                            line=line_number,
                            scope=scope,
                            origin=origin[:40],
                        )
                    )
            continue
        if raw_line.startswith("commit:"):
            origin = raw_line.removeprefix("commit:").strip()
            in_hunk = False
            continue
        if raw_line.startswith("diff --git "):
            old_path = None
            new_path = None
            in_hunk = False
            continue
        if raw_line.startswith("--- "):
            old_path = _path_from_diff_header(raw_line[4:])
            continue
        if raw_line.startswith("+++ "):
            new_path = _path_from_diff_header(raw_line[4:])
            continue
        hunk = HUNK.match(raw_line)
        if hunk:
            old_line = int(hunk.group(1))
            new_line = int(hunk.group(2))
            in_hunk = True
            continue
    return _sorted_unique(findings)


def _run_git_patch(root: pathlib.Path, args: list[str]) -> str:
    git_executable = shutil.which("git")
    if git_executable is None:
        raise ScannerContractError("Git secret scan failed closed")
    try:
        completed = subprocess.run(  # noqa: S603 -- internal argv; baseline is validated
            [git_executable, *args],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ScannerContractError("Git secret scan failed closed") from exc
    return completed.stdout


def scan_history(root: pathlib.Path) -> list[Finding]:
    patch = _run_git_patch(
        root.resolve(),
        [
            "log",
            "--all",
            "--root",
            "--full-history",
            "--no-renames",
            "--format=commit:%H",
            "-p",
            "--unified=0",
            "--no-ext-diff",
            "--no-color",
        ],
    )
    return _scan_patch(patch, scope="history")


def scan_baseline(root: pathlib.Path, baseline: str) -> list[Finding]:
    if not baseline or baseline.startswith("-") or any(char.isspace() for char in baseline):
        raise ScannerContractError("baseline ref is unsafe")
    patch = _run_git_patch(
        root.resolve(),
        [
            "diff",
            "--no-renames",
            "--unified=0",
            "--no-ext-diff",
            "--no-color",
            f"{baseline}...HEAD",
        ],
    )
    return _scan_patch(patch, scope="baseline", default_origin=baseline)


def _sorted_unique(findings: list[Finding]) -> list[Finding]:
    unique = {
        (
            finding.path.as_posix(),
            finding.line,
            finding.pattern,
            finding.fingerprint,
            finding.scope,
            finding.origin,
        ): finding
        for finding in findings
    }
    return [unique[key] for key in sorted(unique)]


def report_findings(findings: list[Finding]) -> None:
    for finding in findings:
        origin = f":{finding.origin[:12]}" if finding.origin else ""
        print(
            f"{finding.scope}{origin}:{finding.path.as_posix()}:"
            f"{finding.line}:{finding.pattern}:{finding.fingerprint}"
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Scan repository candidates, a baseline diff, or Git history for secret formats "
            "without printing suspected values."
        )
    )
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=REPOSITORY_ROOT,
        help="repository root (defaults to the scanner's repository)",
    )
    parser.add_argument(
        "--history",
        action="store_true",
        help="scan added and removed lines across all reachable Git history",
    )
    parser.add_argument(
        "--baseline",
        help="also scan the merge-base diff from this trusted Git ref",
    )
    parser.add_argument(
        "--allowlist",
        type=pathlib.Path,
        help="reviewed exact-match JSON allowlist",
    )
    return parser


def parse_args() -> argparse.Namespace:
    return build_parser().parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    try:
        findings = scan_history(root) if args.history else scan_repository(root)
        if args.baseline:
            findings.extend(scan_baseline(root, args.baseline))
        findings = _sorted_unique(findings)
        if args.allowlist:
            findings = apply_allowlist(findings, load_allowlist(args.allowlist))
    except (OSError, RuntimeError, RepositoryFileContractError, ScannerContractError):
        print("Secret scan failed closed while reading trusted inputs.", file=sys.stderr)
        return 2
    report_findings(findings)
    if findings:
        print(f"Secret scan failed with {len(findings)} finding(s).", file=sys.stderr)
        return 1
    mode = "history" if args.history else "candidate files"
    print(f"Secret scan passed: no supported secret patterns found in {mode}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
