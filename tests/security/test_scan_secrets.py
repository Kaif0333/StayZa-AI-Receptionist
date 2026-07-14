from __future__ import annotations

import contextlib
import importlib.util
import io
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCANNER_PATH = ROOT / "scripts" / "security" / "scan-secrets.py"


def load_scanner() -> object:
    spec = importlib.util.spec_from_file_location("stayza_secret_scanner", SCANNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {SCANNER_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SecretScannerTest(unittest.TestCase):
    def test_detects_every_supported_synthetic_secret(self) -> None:
        scanner = load_scanner()
        synthetic_secrets = {
            "private-key": "-----BEGIN " + "PRIVATE KEY-----",
            "github-token": "gh" + "p_" + "A" * 40,
            "github-fine-grained-token": "github_" + "pat_" + "A" * 30 + "_" + "B" * 30,
            "aws-access-key": "AK" + "IA" + "A" * 16,
            "openai-api-key": "sk-" + "proj-" + "A" * 24,
            "stripe-secret-key": "sk_" + "live_" + "A" * 24,
            "google-api-key": "AI" + "za" + "A" * 35,
            "slack-token": "xo" + "xb-" + "1234567890-ABCDEFGHIJ",
            "twilio-api-key": "S" + "K" + "A1" * 16,
        }

        content = "\n".join(synthetic_secrets.values())
        findings = scanner.scan_text(pathlib.Path("synthetic.txt"), content)

        self.assertEqual({finding.pattern for finding in findings}, set(synthetic_secrets))
        self.assertEqual([finding.line for finding in findings], list(range(1, 10)))

    def test_report_never_prints_the_matched_secret(self) -> None:
        scanner = load_scanner()
        secret = "sk_" + "test_" + "B" * 24

        with tempfile.TemporaryDirectory() as temporary_directory:
            path = pathlib.Path(temporary_directory) / "fixture.env"
            path.write_text(f"STRIPE_KEY={secret}\n", encoding="utf-8")
            findings = scanner.scan_file(pathlib.Path(temporary_directory), path)

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            scanner.report_findings(findings)

        self.assertEqual(len(findings), 1)
        self.assertNotIn(secret, output.getvalue())
        self.assertIn("fixture.env:1:stripe-secret-key", output.getvalue())


if __name__ == "__main__":
    unittest.main()
