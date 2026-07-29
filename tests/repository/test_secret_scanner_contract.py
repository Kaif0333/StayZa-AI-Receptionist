from __future__ import annotations

import contextlib
import datetime as dt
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
    def high_entropy_secret(marker: str = "") -> str:
        # Assemble the synthetic detector fixture at runtime so hosted secret
        # scanners do not mistake a committed test literal for a credential.
        return "".join(("v9K2xQ7m", "P4sN8cR5", marker, "tY1uL6wB", "3dF0hJ8z"))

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

    def test_fixture_words_do_not_bypass_high_entropy_detection(self) -> None:
        scanner = load_scanner()
        for marker in (
            "example",
            "fixture",
            "placeholder",
            "dummy",
            "sample",
            "unit",
            "test",
            "local",
            "excluded",
        ):
            secret = self.high_entropy_secret(marker)
            with self.subTest(marker=marker):
                findings = scanner.scan_text(
                    pathlib.Path("fixture.env"), f"service_secret={secret}\n"
                )
                self.assertEqual(["high-entropy-assignment"], [item.pattern for item in findings])

                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    scanner.report_findings(findings)
                self.assertNotIn(secret, output.getvalue())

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

    def test_expired_exact_allowlist_fails_closed_without_value_output(self) -> None:
        scanner = load_scanner()
        secret = self.high_entropy_secret()
        finding = scanner.scan_text(pathlib.Path("config.txt"), f"service_secret={secret}\n")[0]
        expired = dt.date.today() - dt.timedelta(days=1)
        with tempfile.TemporaryDirectory() as temporary_directory:
            allowlist_path = pathlib.Path(temporary_directory) / "allowlist.json"
            allowlist_path.write_text(
                json.dumps(
                    {
                        "entries": [
                            {
                                "rule": finding.pattern,
                                "path": finding.path.as_posix(),
                                "fingerprint": finding.fingerprint,
                                "reason": "Expired synthetic review",
                                "reviewer": "security-owner",
                                "expires_on": expired.isoformat(),
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaises(scanner.ScannerContractError) as raised:
                scanner.load_allowlist(allowlist_path)

        self.assertNotIn(secret, str(raised.exception))

    def test_exact_allowlist_does_not_hide_a_different_same_line_secret(self) -> None:
        scanner = load_scanner()
        reviewed_fixture = "ghp_" + "".join(
            ("A1b2C3d4", "E5f6G7h8", "I9j0K1l2", "M3n4O5p6", "Q7r8")
        )
        unreviewed_secret = self.high_entropy_secret()
        findings = scanner.scan_text(
            pathlib.Path("config.txt"),
            f"github_token={reviewed_fixture} service_secret={unreviewed_secret}\n",
        )
        self.assertEqual(
            {"github-token", "high-entropy-assignment"},
            {finding.pattern for finding in findings},
        )
        reviewed_finding = next(
            finding for finding in findings if finding.pattern == "github-token"
        )
        allowlist = (
            scanner.AllowlistEntry(
                rule=reviewed_finding.pattern,
                path=reviewed_finding.path.as_posix(),
                fingerprint=reviewed_finding.fingerprint,
                reason="Reviewed synthetic fixture",
                reviewer="security-owner",
                expires_on=dt.date.today() + dt.timedelta(days=1),
            ),
        )

        remaining = scanner.apply_allowlist(findings, allowlist)
        self.assertEqual(["high-entropy-assignment"], [finding.pattern for finding in remaining])
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            scanner.report_findings(remaining)
        self.assertNotIn(reviewed_fixture, output.getvalue())
        self.assertNotIn(unreviewed_secret, output.getvalue())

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

    def test_real_baseline_scan_detects_fixture_word_secret_without_value_output(self) -> None:
        scanner = load_scanner()
        git = scanner.shutil.which("git")
        self.assertIsNotNone(git, "Git is required for the baseline scanner contract")
        secret = self.high_entropy_secret("test")
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = pathlib.Path(temporary_directory)

            def run_git(*args: str) -> subprocess.CompletedProcess[str]:
                return subprocess.run(
                    [git, *args],
                    cwd=root,
                    check=True,
                    capture_output=True,
                    text=True,
                )

            run_git("init", "--quiet")
            run_git("config", "user.name", "StayZa Scanner Test")
            run_git("config", "user.email", "scanner-test@stayza.invalid")
            (root / "config.env").write_text("mode=baseline\n", encoding="utf-8")
            run_git("add", "config.env")
            run_git("commit", "--quiet", "-m", "baseline")
            baseline = run_git("rev-parse", "HEAD").stdout.strip()
            (root / "config.env").write_text(f"service_secret={secret}\n", encoding="utf-8")
            run_git("add", "config.env")
            run_git("commit", "--quiet", "-m", "candidate")

            findings = scanner.scan_baseline(root, baseline)

        self.assertEqual(1, len(findings))
        self.assertEqual("baseline", findings[0].scope)
        self.assertEqual(baseline[:40], findings[0].origin)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            scanner.report_findings(findings)
        self.assertNotIn(secret, output.getvalue())

    def test_unsafe_baseline_refs_fail_before_git_execution(self) -> None:
        scanner = load_scanner()
        for baseline in ("", "-HEAD", "origin/main HEAD", "origin/main\nHEAD"):
            with (
                self.subTest(baseline=baseline),
                mock.patch.object(scanner.subprocess, "run") as run,
            ):
                with self.assertRaises(scanner.ScannerContractError):
                    scanner.scan_baseline(pathlib.Path.cwd(), baseline)
                run.assert_not_called()

    def test_history_and_baseline_git_failures_raise_contract_error(self) -> None:
        scanner = load_scanner()
        failure = subprocess.CalledProcessError(128, ["git"], stderr="private diagnostic")
        with (
            mock.patch.object(scanner.shutil, "which", return_value="git"),
            mock.patch.object(scanner.subprocess, "run", side_effect=failure),
        ):
            with self.assertRaises(scanner.ScannerContractError):
                scanner.scan_history(pathlib.Path.cwd())
            with self.assertRaises(scanner.ScannerContractError):
                scanner.scan_baseline(pathlib.Path.cwd(), "origin/main")

    def test_cli_git_failure_returns_two_without_echoing_diagnostic(self) -> None:
        scanner = load_scanner()
        secret = self.high_entropy_secret()
        args = mock.Mock(
            root=pathlib.Path.cwd(),
            history=True,
            baseline=None,
            allowlist=None,
        )
        failure = subprocess.CalledProcessError(128, ["git"], stderr=secret)
        stdout = io.StringIO()
        stderr = io.StringIO()
        with (
            mock.patch.object(scanner, "parse_args", return_value=args),
            mock.patch.object(scanner.shutil, "which", return_value="git"),
            mock.patch.object(scanner.subprocess, "run", side_effect=failure),
            contextlib.redirect_stdout(stdout),
            contextlib.redirect_stderr(stderr),
        ):
            result = scanner.main()

        self.assertEqual(2, result)
        self.assertIn("failed closed", stderr.getvalue())
        self.assertNotIn(secret, stdout.getvalue())
        self.assertNotIn(secret, stderr.getvalue())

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
