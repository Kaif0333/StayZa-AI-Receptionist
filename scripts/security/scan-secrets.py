from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import subprocess
import sys
from typing import NamedTuple


class Finding(NamedTuple):
    path: pathlib.Path
    line: int
    pattern: str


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


def scan_text(path: pathlib.Path, content: str) -> list[Finding]:
    findings: list[Finding] = []
    for line_number, line in enumerate(content.splitlines(), start=1):
        for pattern_name, pattern in PATTERNS:
            if pattern.search(line):
                findings.append(Finding(path=path, line=line_number, pattern=pattern_name))
    return findings


def scan_file(root: pathlib.Path, path: pathlib.Path) -> list[Finding]:
    relative_path = path.relative_to(root)
    if path.is_symlink() or not path.is_file():
        return []
    content = path.read_text(encoding="utf-8", errors="ignore")
    return scan_text(relative_path, content)


def tracked_files(root: pathlib.Path) -> list[pathlib.Path]:
    git = shutil.which("git")
    if git is None:
        raise RuntimeError("git is required for tracked-file secret scanning")
    result = subprocess.run(  # noqa: S603 - absolute executable and constant arguments
        [git, "ls-files", "-z"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    return [
        root / pathlib.Path(entry.decode("utf-8", errors="surrogateescape"))
        for entry in result.stdout.split(b"\0")
        if entry
    ]


def scan_repository(root: pathlib.Path) -> list[Finding]:
    findings: list[Finding] = []
    for path in tracked_files(root):
        findings.extend(scan_file(root, path))
    return sorted(
        findings, key=lambda finding: (finding.path.as_posix(), finding.line, finding.pattern)
    )


def report_findings(findings: list[Finding]) -> None:
    for finding in findings:
        print(f"{finding.path.as_posix()}:{finding.line}:{finding.pattern}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scan tracked files for secret formats.")
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parents[2],
        help="repository root (defaults to the scanner's repository)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        findings = scan_repository(args.root.resolve())
    except (OSError, RuntimeError, subprocess.SubprocessError):
        print("Secret scan failed while enumerating tracked files.", file=sys.stderr)
        return 2
    report_findings(findings)
    if findings:
        print(f"Secret scan failed with {len(findings)} finding(s).", file=sys.stderr)
        return 1
    print("Secret scan passed: no supported secret patterns found in tracked files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
