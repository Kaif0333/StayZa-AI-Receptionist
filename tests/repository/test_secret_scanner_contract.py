from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import pathlib
import re
import subprocess
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCANNER_PATH = ROOT / "scripts/security/scan-secrets.py"


def load_scanner() -> object:
    spec = importlib.util.spec_from_file_location("stayza_secret_contract", SCANNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {SCANNER_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SecretScannerContractTest(unittest.TestCase):
    @staticmethod
    def high_entropy_secret() -> str:
        return "v9K2xQ7mP4sN8cR5" + "tY1uL6wB3dF0hJ8z"

    def test_generalized_high_entropy_assignment_is_detected_without_value_output(self) -> None:
        scanner = load_scanner()
        secret = self.high_entropy_secret()
        findings = scanner.scan_text(pathlib.Path("config.txt"), f"service_secret={secret}\n")
        self.assertIn("high-entropy-assignment", {item.pattern for item in findings})
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            scanner.report_findings(findings)
        self.assertNotIn(secret, output.getvalue())
        self.assertRegex(findings[0].fingerprint, r"^[0-9a-f]{64}$")

    def test_allowlist_is_exact_reviewed_and_expiring(self) -> None:
        scanner = load_scanner()
        secret = self.high_entropy_secret()
        finding = scanner.scan_text(pathlib.Path("config.txt"), f"service_secret={secret}\n")[0]
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = pathlib.Path(temporary_directory)
            allowlist_path = root / "allowlist.json"
            allowlist_path.write_text(
                json.dumps(
                    {
                        "entries": [
                            {
                                "rule": finding.pattern,
                                "path": finding.path.as_posix(),
                                "fingerprint": finding.fingerprint,
                                "reason": "Synthetic test fixture",
                                "reviewer": "security-owner",
                                "expires_on": "2099-01-01",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            allowlist = scanner.load_allowlist(allowlist_path)
        self.assertTrue(scanner.is_allowlisted(finding, allowlist))
        changed_path = finding._replace(path=pathlib.Path("other.txt"))
        changed_rule = finding._replace(pattern="private-key")
        changed_fingerprint = finding._replace(fingerprint="0" * 64)
        self.assertFalse(scanner.is_allowlisted(changed_path, allowlist))
        self.assertFalse(scanner.is_allowlisted(changed_rule, allowlist))
        self.assertFalse(scanner.is_allowlisted(changed_fingerprint, allowlist))

    def test_allowlist_rejects_missing_review_fields_and_traversal(self) -> None:
        scanner = load_scanner()
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = pathlib.Path(temporary_directory) / "allowlist.json"
            for entry in (
                {"rule": "x", "path": "safe.txt", "fingerprint": "0" * 64},
                {
                    "rule": "x",
                    "path": "../unsafe.txt",
                    "fingerprint": "0" * 64,
                    "reason": "fixture",
                    "reviewer": "owner",
                    "expires_on": "2099-01-01",
                },
            ):
                with self.subTest(entry=entry):
                    path.write_text(json.dumps({"entries": [entry]}), encoding="utf-8")
                    with self.assertRaises(scanner.ScannerContractError):
                        scanner.load_allowlist(path)

            path.write_text(
                '{"entries": [], "entries": []}',
                encoding="utf-8",
            )
            with self.assertRaises(scanner.ScannerContractError):
                scanner.load_allowlist(path)

    def test_history_scan_detects_deleted_secret_and_never_reports_value(self) -> None:
        scanner = load_scanner()
        secret = self.high_entropy_secret()
        patch = (
            "commit:0123456789abcdef0123456789abcdef01234567\n"
            "diff --git a/removed.env b/removed.env\n"
            "--- a/removed.env\n"
            "+++ /dev/null\n"
            "@@ -1 +0,0 @@\n"
            f"-service_secret={secret}\n"
        )
        completed = subprocess.CompletedProcess(
            args=["git", "log"], returncode=0, stdout=patch, stderr=""
        )
        with mock.patch.object(scanner.subprocess, "run", return_value=completed):
            findings = scanner.scan_history(pathlib.Path.cwd())
        self.assertEqual(1, len(findings))
        self.assertEqual(pathlib.Path("removed.env"), findings[0].path)
        self.assertEqual("history", findings[0].scope)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            scanner.report_findings(findings)
        self.assertNotIn(secret, output.getvalue())
        self.assertIn("history", output.getvalue())

    def test_cli_exposes_history_baseline_and_allowlist_modes(self) -> None:
        scanner = load_scanner()
        parser = scanner.build_parser()
        args = parser.parse_args(
            ["--history", "--baseline", "origin/main", "--allowlist", "review.json"]
        )
        self.assertTrue(args.history)
        self.assertEqual("origin/main", args.baseline)
        self.assertEqual(pathlib.Path("review.json"), args.allowlist)

    def test_ci_isolates_untrusted_prs_and_scans_full_history(self) -> None:
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn("github.event.pull_request.number || github.ref", workflow)
        self.assertIn("cancel-in-progress: true", workflow)
        self.assertNotIn("pull_request_target", workflow)
        self.assertNotIn("${{ secrets.", workflow)
        self.assertEqual(
            workflow.count("uses: actions/checkout@"),
            workflow.count("persist-credentials: false"),
        )
        self.assertEqual(1, workflow.count("fetch-depth: 0"))
        self.assertIn("scan-secrets.py --history", workflow)
        action_refs = re.findall(r"uses: [^@\s]+@([^\s]+)", workflow)
        self.assertTrue(action_refs)
        self.assertTrue(all(re.fullmatch(r"[0-9a-f]{40}", ref) for ref in action_refs))

    def test_repository_governance_files_require_review_and_evidence(self) -> None:
        owners = (ROOT / ".github/CODEOWNERS").read_text(encoding="utf-8")
        template = (ROOT / ".github/pull_request_template.md").read_text(encoding="utf-8")
        dependabot = (ROOT / ".github/dependabot.yml").read_text(encoding="utf-8")
        self.assertIn("@Kaif0333", owners)
        for surface in ("/.github/", "/docs/06-security/", "/scripts/security/"):
            self.assertIn(surface, owners)
        for field in (
            "Security and privacy impact",
            "Tenant/property boundary",
            "Migration and rollback/disable path",
            "Evidence IDs",
            "untrusted",
        ):
            self.assertIn(field, template)
        for ecosystem in ("npm", "pip", "github-actions"):
            self.assertIn(f"package-ecosystem: {ecosystem}", dependabot)
        self.assertNotIn("auto-merge", dependabot)


if __name__ == "__main__":
    unittest.main()
