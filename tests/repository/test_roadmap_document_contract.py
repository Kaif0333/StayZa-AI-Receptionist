from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
METRIC_FIELDS = (
    "Numerator",
    "Denominator",
    "Source",
    "Baseline method",
    "Minimum sample",
    "Owner",
    "Decision action",
)


class RoadmapDocumentContractTest(unittest.TestCase):
    def _metric_rows(self, document: str, heading: str) -> dict[str, dict[str, str]]:
        section_marker = f"## {heading}"
        self.assertIn(section_marker, document)
        section = document.split(section_marker, maxsplit=1)[1].split("\n## ", maxsplit=1)[0]
        table_lines = [line for line in section.splitlines() if line.startswith("|")]
        self.assertGreaterEqual(len(table_lines), 3, heading)

        header = [cell.strip() for cell in table_lines[0].strip("|").split("|")]
        self.assertEqual(header, ["Metric", *METRIC_FIELDS], heading)

        rows: dict[str, dict[str, str]] = {}
        for line in table_lines[2:]:
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            self.assertEqual(len(cells), len(header), f"{heading}: {line}")
            metric = cells[0]
            self.assertTrue(metric, f"{heading}: metric name is empty")
            self.assertNotIn(metric, rows, f"{heading}: duplicate metric {metric}")
            values = dict(zip(METRIC_FIELDS, cells[1:], strict=True))
            for field, value in values.items():
                self.assertTrue(value, f"{heading}: {metric} has no {field}")
            rows[metric] = values
        return rows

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
        self.assertIn("Evidence status: unverified", metrics)

    def test_every_named_metric_has_complete_seven_field_contract(self) -> None:
        metrics = (
            ROOT / "docs/01-product/GOALS_AND_SUCCESS_METRICS.md"
        ).read_text(encoding="utf-8")
        expected_metrics = {
            "M02 discovery and commercial samples": (
                "Owner/manager discovery",
                "Front-desk workflow",
                "Operational baseline",
                "Same-wedge intent",
                "Technical pilotability",
            ),
            "Safety and quality metrics retained": (
                "Critical-field correctness after explicit confirmation",
                "Incorrect confirmed bookings in the release suite",
                "Online payment confirmation without verified provider state",
                "Confirmed room overlap",
                "Native voice rating before profile activation",
                "Median first response audio",
                "95th percentile first response audio",
                "Controlled transfer success",
                "Safe recovery path",
            ),
            "Funnel, cost, and commercial metrics": (
                "Qualified enquiries",
                "Confirmed bookings",
                "AI-to-WhatsApp completion",
                "Human recovery completion",
                "Transfer outcomes",
                "Cost per connected minute",
                "Cost per confirmed booking",
                "Contribution per property",
                "Onboarding effort",
                "Support effort",
                "Continuation",
                "Renewal",
                "Staff satisfaction",
            ),
        }
        for heading, expected in expected_metrics.items():
            with self.subTest(heading=heading):
                rows = self._metric_rows(metrics, heading)
                self.assertEqual(tuple(rows), expected)

    def test_metric_contract_preserves_authoritative_targets_and_samples(self) -> None:
        metrics = (
            ROOT / "docs/01-product/GOALS_AND_SUCCESS_METRICS.md"
        ).read_text(encoding="utf-8")
        discovery = self._metric_rows(metrics, "M02 discovery and commercial samples")
        expected_m02_samples = {
            "Owner/manager discovery": "15–20 interviews",
            "Front-desk workflow": "5–8 observations",
            "Operational baseline": "at least five baseline properties",
            "Same-wedge intent": "three same-wedge LOIs",
            "Technical pilotability": (
                "at least two properties pilotable without a new complex inventory "
                "integration"
            ),
        }
        for metric, sample in expected_m02_samples.items():
            with self.subTest(metric=metric):
                self.assertEqual(discovery[metric]["Minimum sample"], sample)

        safety = self._metric_rows(metrics, "Safety and quality metrics retained")
        preserved_values = {
            "Critical-field correctness after explicit confirmation": (
                "At least 99%",
                "at least 500 utterances",
                "at least 100 complete booking conversations",
            ),
            "Incorrect confirmed bookings in the release suite": ("Zero",),
            "Online payment confirmation without verified provider state": ("Zero",),
            "Confirmed room overlap": ("Zero",),
            "Native voice rating before profile activation": (
                "At least 4.3/5",
                "at least 20 native speakers per language",
            ),
            "Median first response audio": ("at or below 1.2 seconds",),
            "95th percentile first response audio": ("at or below 2.5 seconds",),
            "Controlled transfer success": (
                "At least 95%",
                "at least 50 controlled attempts",
            ),
        }
        for metric, values in preserved_values.items():
            row_text = " ".join(safety[metric].values())
            for value in values:
                with self.subTest(metric=metric, value=value):
                    self.assertIn(value, row_text)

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
