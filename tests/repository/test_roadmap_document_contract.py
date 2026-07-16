from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class RoadmapDocumentContractTest(unittest.TestCase):
    def test_master_bible_contains_revenue_gated_delivery_contract(self) -> None:
        bible = (
            ROOT / "docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md"
        ).read_text(encoding="utf-8")
        required = (
            "candidate launch wedge",
            "COM-M2-ICP",
            "COM-M2-LOI",
            "COM-D-FUNDS",
            "125% of the P90 30-day",
            "Automatic reservation confirmation is permitted only",
            "Pre-revenue public",
            "QG-M03-IMPORT-MALWARE-SAFETY",
            "QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "HUM-M16-SECURITY-ACCEPTANCE",
            "EVID-M03-IMPORT-MALWARE-SAFETY",
            "EVID-M07-WEBHOOK-SECURITY-SIMULATOR",
            "EVID-M09-PROMPT-TOOL-REGRESSION",
            "EVID-M12-WEBHOOK-SECURITY-REAL-SLICE",
            "EVID-M12-LLM-PROVIDER-ACTIVATION",
            "EVID-M15-N8N-HARDENING",
            "EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "EVID-M16-DAST-API-SECURITY",
            "EVID-M16-CI-TRUST-BOUNDARY",
            "EVID-M16-UPLOAD-MALWARE-REVALIDATION",
            "EVID-M16-RISK-ACCEPTANCE",
            "Milestone 22 — Future-module portfolio gate",
        )
        for text in required:
            with self.subTest(text=text):
                self.assertIn(text, bible)

    def test_historical_milestone_status_is_not_rewritten(self) -> None:
        status = (ROOT / "docs/implementation/status.md").read_text(encoding="utf-8")
        self.assertIn("Milestone 1 acceptance is pending", status)


if __name__ == "__main__":
    unittest.main()
