from __future__ import annotations

import pathlib
import re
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

    def test_public_experience_is_no_login_and_lead_data_is_minimized(self) -> None:
        ia = (ROOT / "docs/02-design/INFORMATION_ARCHITECTURE.md").read_text(
            encoding="utf-8"
        )
        copy = (ROOT / "docs/02-design/CONTENT_DESIGN_AND_COPY.md").read_text(
            encoding="utf-8"
        )
        prd = (ROOT / "docs/01-product/PRD.md").read_text(encoding="utf-8")
        self.assertIn("No login is required", ia)
        self.assertIn("Login routes existing customers", ia)
        self.assertIn("Synthetic demonstration", copy)
        self.assertIn("consented business-contact lead data", prd)
        self.assertIn("must never collect guest or hotel-operational data", prd)
        self.assertIn("manual/internal task path", prd)
        for control in (
            "encryption",
            "abuse controls",
            "retention/deletion",
            "export/backup",
            "monitoring",
            "hard spend cap",
            "manual fallback",
        ):
            self.assertIn(control, prd)
        self.assertIn("Milestone 2 remains unaccepted", prd)

    def test_current_public_price_values_remain_visible_hypotheses(self) -> None:
        pricing = (
            ROOT / "docs/01-product/PRICING_BILLING_AND_UNIT_ECONOMICS.md"
        ).read_text(encoding="utf-8")
        for value in (
            "₹4,999",
            "₹9,999",
            "₹19,999",
            "150",
            "14-day",
            "₹16/min",
            "₹15/min",
            "₹14/min",
        ):
            with self.subTest(value=value):
                self.assertIn(value, pricing)
        self.assertIn("commercial hypotheses", pricing)
        self.assertIn("does not authorize automatic production activation", pricing)

    def test_launch_wedge_is_explicitly_a_discovery_hypothesis(self) -> None:
        charter = (ROOT / "docs/01-product/PRODUCT_CHARTER.md").read_text(
            encoding="utf-8"
        )
        metrics = (
            ROOT / "docs/01-product/GOALS_AND_SUCCESS_METRICS.md"
        ).read_text(encoding="utf-8")
        self.assertIn("candidate launch wedge", charter)
        self.assertIn("15–50 rooms", charter)
        self.assertIn("not a validated public market claim", charter)
        for evidence in (
            "current-alternative and competitor",
            "geographic focus",
            "language pair",
        ):
            self.assertIn(evidence, charter)
        for field in (
            "Numerator",
            "Denominator",
            "Source",
            "Baseline method",
            "Minimum sample",
            "Owner",
            "Decision action",
        ):
            self.assertIn(field, metrics)

    def test_human_requirement_matrix_preserves_all_stable_ids(self) -> None:
        matrix = (
            ROOT / "docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md"
        ).read_text(encoding="utf-8")
        requirement_ids = re.findall(r"\| (REQ-\d{3}) \|", matrix)
        self.assertEqual(
            requirement_ids,
            [f"REQ-{number:03d}" for number in range(1, 22)],
        )
        for milestone in ("M02", "M03", "M10", "M16", "M17"):
            self.assertIn(milestone, matrix)
        self.assertIn("planned and unverified", matrix)

if __name__ == "__main__":
    unittest.main()
