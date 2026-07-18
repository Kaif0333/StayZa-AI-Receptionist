from __future__ import annotations

import importlib.util
import pathlib
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

from scripts.repository_files import (
    RepositoryFileContractError,
    candidate_repository_files,
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCANNER_PATH = ROOT / "scripts" / "security" / "scan-secrets.py"


def load_scanner() -> object:
    spec = importlib.util.spec_from_file_location("stayza_candidate_scanner", SCANNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {SCANNER_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RepositoryCandidateFilesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temporary_directory.name).resolve()

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def mock_git_output(self, output: bytes) -> mock._patch:
        completed = subprocess.CompletedProcess(
            args=["git", "ls-files"],
            returncode=0,
            stdout=output,
            stderr=b"",
        )
        return mock.patch("scripts.repository_files.subprocess.run", return_value=completed)

    def test_returns_sorted_tracked_and_untracked_candidates(self) -> None:
        (self.root / "tracked.md").write_text("tracked\n", encoding="utf-8")
        (self.root / "untracked.md").write_text("untracked\n", encoding="utf-8")
        with self.mock_git_output(b"untracked.md\0tracked.md\0"):
            candidates = candidate_repository_files(self.root)

        self.assertEqual(
            [self.root / "tracked.md", self.root / "untracked.md"],
            candidates,
        )

    def test_real_git_enumeration_excludes_ignored_but_keeps_tracked_files(self) -> None:
        git = shutil.which("git")
        if git is None:
            self.fail("git is required for the candidate-file contract")
        subprocess.run([git, "init", "--quiet"], cwd=self.root, check=True)
        (self.root / ".gitignore").write_text("ignored.txt\n", encoding="utf-8")
        (self.root / "tracked.txt").write_text("tracked\n", encoding="utf-8")
        (self.root / "untracked.txt").write_text("untracked\n", encoding="utf-8")
        (self.root / "ignored.txt").write_text("ignored\n", encoding="utf-8")
        subprocess.run(
            [git, "add", "--", ".gitignore", "tracked.txt"],
            cwd=self.root,
            check=True,
        )

        relative = {
            candidate.relative_to(self.root).as_posix()
            for candidate in candidate_repository_files(self.root)
        }

        self.assertEqual({".gitignore", "tracked.txt", "untracked.txt"}, relative)

    def test_rejects_duplicate_absolute_traversing_and_escaping_git_paths(self) -> None:
        unsafe_outputs = {
            "duplicate": b"same.md\0same.md\0",
            "normalized duplicate": b"same/path.md\0same\\path.md\0",
            "posix absolute": b"/absolute.md\0",
            "drive absolute": b"C:\\absolute.md\0",
            "drive relative": b"C:relative.md\0",
            "drive alias attempt": b"safe.md\0C:safe.md\0",
            "unc absolute": b"\\\\server\\share\\absolute.md\0",
            "posix traversal": b"../outside.md\0",
            "windows traversal": b"..\\outside.md\0",
            "nested traversal": b"docs/../outside.md\0",
        }
        for name, output in unsafe_outputs.items():
            with self.subTest(case=name), self.mock_git_output(output):
                with self.assertRaises(RepositoryFileContractError):
                    candidate_repository_files(self.root)

    def test_git_failure_is_fail_closed(self) -> None:
        with mock.patch(
            "scripts.repository_files.subprocess.run",
            side_effect=subprocess.CalledProcessError(1, ["git", "ls-files"]),
        ):
            with self.assertRaises(RepositoryFileContractError):
                candidate_repository_files(self.root)

    def test_secret_scanner_consumes_shared_candidate_file_contract(self) -> None:
        scanner = load_scanner()
        secret = "sk_" + "test_" + "C" * 24
        path = self.root / "untracked.env"
        path.write_text(f"STRIPE_KEY={secret}\n", encoding="utf-8")
        original = scanner.candidate_repository_files
        scanner.candidate_repository_files = lambda _root: [path]
        try:
            findings = scanner.scan_repository(self.root)
        finally:
            scanner.candidate_repository_files = original

        self.assertEqual(1, len(findings))
        self.assertEqual(pathlib.Path("untracked.env"), findings[0].path)

    def test_secret_scanner_propagates_candidate_enumeration_failure(self) -> None:
        scanner = load_scanner()
        original = scanner.candidate_repository_files
        scanner.candidate_repository_files = lambda _root: (_ for _ in ()).throw(
            RepositoryFileContractError("unsafe candidate")
        )
        try:
            with self.assertRaises(RepositoryFileContractError):
                scanner.scan_repository(self.root)
        finally:
            scanner.candidate_repository_files = original


if __name__ == "__main__":
    unittest.main()
