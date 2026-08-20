from __future__ import annotations

import hashlib
import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class RoadmapGovernanceContractTest(unittest.TestCase):
    def test_cr0004_preserves_m02_m03_m04_and_preparation_boundaries(self) -> None:
        cr = (
            ROOT / "docs/00-governance/change-requests/CR-0004-assumption-gated-m03-preparation.md"
        ).read_text(encoding="utf-8")
        roadmap_document = (ROOT / "docs/08-roadmap/ROADMAP.md").read_text(encoding="utf-8")
        roadmap = json.loads((ROOT / "machine/roadmap.json").read_text(encoding="utf-8"))
        evidence = json.loads((ROOT / "machine/evidence-index.json").read_text(encoding="utf-8"))
        milestones = {record["stable_id"]: record for record in roadmap["milestones"]}
        evidence_by_id = {record["id"]: record for record in evidence["evidence"]}
        status_match = re.search(r"(?m)^- Status: `([^`]+)`$", cr)

        self.assertIsNotNone(status_match)
        self.assertIn(status_match.group(1), {"Accepted", "Implemented"})  # type: ignore[union-attr]
        self.assertEqual(milestones["M02"]["status"], "planned")
        self.assertEqual(milestones["M03"]["status"], "planned")
        self.assertEqual(milestones["M03"]["required_dependencies"], ["M02"])
        self.assertEqual(milestones["M03"]["human_external_decisions"], ["CR-0004"])
        self.assertEqual(milestones["M04"]["required_dependencies"], ["M03"])
        self.assertIn("EVID-M03-PREP-SYNTHETIC-CONFIGURATION", milestones["M03"]["evidence_ids"])
        self.assertNotIn("EVID-CR0004-SYNCHRONIZED-PROPAGATION", milestones["M03"]["evidence_ids"])
        self.assertEqual(
            evidence_by_id["EVID-M03-PREP-SYNTHETIC-CONFIGURATION"]["status"], "planned"
        )
        self.assertEqual(
            evidence_by_id["EVID-CR0004-SYNCHRONIZED-PROPAGATION"]["milestone_ids"], []
        )
        self.assertRegex(
            roadmap_document,
            r"(?m)^\| M03 \| B \| Planned \| M02 \| CR-0004 \|",
        )
        normalized = " ".join(cr.split())
        for marker in (
            "accept or promote Milestone 2 or Milestone 3",
            "begin Milestone 4",
            "use customer, candidate, guest, or hotel-operational data",
            "enable controlled imports",
            "live availability, rates, holds, reservations, payments",
            "change public website claims from synthetic/hypothesis to live or verified",
        ):
            self.assertIn(marker, normalized)

    def test_approved_design_and_accepted_governance_records_exist(self) -> None:
        design_path = (
            ROOT / "docs/superpowers/specs/2026-07-16-stayza-revenue-gated-roadmap-design.md"
        )
        design = design_path.read_text(encoding="utf-8")
        change = (
            ROOT
            / "docs"
            / "00-governance"
            / "change-requests"
            / "CR-0001-revenue-gated-roadmap-and-launch-sequencing.md"
        ).read_text(encoding="utf-8")
        adr = (
            ROOT / "docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md"
        ).read_text(encoding="utf-8")
        register = (ROOT / "docs/00-governance/change-requests/README.md").read_text(
            encoding="utf-8"
        )
        index = (ROOT / "DOCUMENTATION_INDEX.md").read_text(encoding="utf-8")
        normalized_change = " ".join(change.split())
        normalized_adr = " ".join(adr.split())
        design_digest = hashlib.sha256(design_path.read_bytes()).hexdigest()

        self.assertIn("Approved by the project owner on 16 July 2026", design)
        self.assertIn("## Status\n\nAccepted", change)
        self.assertIn("## Status\n\nAccepted", adr)
        self.assertIn(f"`sha256:{design_digest}`", change)
        for heading in (
            "## Problem",
            "## Current requirement",
            "## Proposed change",
            "## Reason",
            "## Alternatives",
            "## Product impact",
            "## Architecture impact",
            "## Security/privacy impact",
            "## Data migration",
            "## Rollback",
            "## Tests",
            "## Approval",
        ):
            self.assertIn(heading, change)
        for heading in (
            "## Context",
            "## Decision",
            "## Alternatives",
            "## Consequences",
            "## Security/privacy impact",
            "## Migration/rollback",
            "## Approval",
        ):
            self.assertIn(heading, adr)
        self.assertIn("two API/web instances", change)
        self.assertIn("n8n main/worker", change)
        self.assertIn("125% of the P90 30-day", normalized_change)
        self.assertIn("HUM-M16-SECURITY-ACCEPTANCE", change)
        self.assertIn(
            "`QG-M03-IMPORT-MALWARE-SAFETY` with comparator `all`",
            normalized_change,
        )
        self.assertIn(
            "`QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` with comparator `all`",
            normalized_change,
        )
        evidence_ownership = {
            "EVID-M03-IMPORT-MALWARE-SAFETY": "Milestone 3",
            "EVID-M07-WEBHOOK-SECURITY-SIMULATOR": "Milestone 7",
            "EVID-M09-PROMPT-TOOL-REGRESSION": "Milestone 9",
            "EVID-M12-WEBHOOK-SECURITY-REAL-SLICE": "Applicable Milestone 12 slice",
            "EVID-M12-LLM-PROVIDER-ACTIVATION": "Applicable Milestone 12 slice",
            "EVID-M15-N8N-HARDENING": "Milestone 15",
            "EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE": "Milestone 16",
            "EVID-M16-DAST-API-SECURITY": "Milestone 16",
            "EVID-M16-CI-TRUST-BOUNDARY": "Milestone 16",
            "EVID-M16-UPLOAD-MALWARE-REVALIDATION": "Milestone 16",
            "EVID-M16-RISK-ACCEPTANCE": "Milestone 16",
        }
        for evidence_id, owner in evidence_ownership.items():
            self.assertIn(f"| `{evidence_id}` | {owner} |", change)
        self.assertIn("No production deployment is authorized", adr)
        self.assertIn(
            "`COM-M2-ICP` and `COM-M2-LOI` both block Milestone 2 acceptance. "
            "Because Milestone 3 depends on accepted Milestone 2, `COM-M2-LOI` "
            "also blocks Milestone 3 entry.",
            normalized_change,
        )
        self.assertIn(
            "No live guest traffic, billable or otherwise, begins before the "
            "eligible-funding rule passes: eligible funding must cover setup plus "
            "125% of the P90 30-day incremental-cost forecast.",
            normalized_change,
        )
        self.assertIn(
            "Customer-funded staging itself uses approved test data only. Real guest "
            "or hotel-operational data may begin only in the paid supervised pilot "
            "after all applicable funding, legal, inventory-authority, provider, "
            "security, and go-live gates pass.",
            normalized_adr,
        )
        for marker in (
            "M2–M16 serial plan with M2–M22 dependency gates",
            "Milestone 1 remains `awaiting_human_acceptance`, and Milestone 2 "
            "product work must not start",
            "HUM-M1-ACCESSIBILITY",
            "15–50-room, single-property",
            "COM-M2-ICP",
            "COM-M2-LOI",
            "selected geography, language pair, buyer, champion, disqualifiers, "
            "current-alternative/competitor comparison, and baseline method",
            "15–20 owner/manager interviews",
            "5–8 front-desk observations",
            "sanitized baseline data from at least five candidate properties",
            "three same-wedge signed LOIs",
            "at least two properties pilotable without a new complex inventory integration",
            "COM-D-FUNDS",
            "LEGAL-D-ACTIVATION",
            "two additional qualified design-partner candidates",
            "a signed inventory-authority arrangement",
            "PROVIDER-D-ELIGIBILITY",
            "HUM-M16-GO-LIVE",
            "arrangements 1, 2, or 4",
            "Arrangement 3 always requires named staff approval",
            "one compact API/web deployment",
            "LEGAL-M15-N8N-LICENSE",
            "cleared, spendable cash net of GST liability, collection fees, "
            "expected credits or refunds, and refundable obligations",
            "native review and test callers",
            "approved bank transfer, UPI, invoice, or payment link",
            "Hotel merchant credentials never collect StayZa fees",
            "human-transfer success ≥95% over ≥50 controlled attempts",
            "zero silent loss",
            "one paid property for 14 days",
            "150 included live AI minutes",
            "two-to-three same-wedge hotels",
            "500–1,000 funded live minutes",
            "at least two renewals/second paid cycles/equivalent continuation orders",
            "average staff satisfaction ≥4/5",
            "M19/M20/M21 caps of at most five, ten, and twenty active hotels",
            "two consecutive green weeks",
            "forecast utilization below 60%",
            "positive projected cohort contribution",
            "freeze the minimum sample and numeric safety, retention, contribution, "
            "onboarding, support, reliability, and capacity thresholds",
            "owner, INR cap, expiry date, quota-alert path, and shutoff or fallback rule",
            "controlled imports remain disabled",
            "reviewed type and size controls",
            "private quarantine",
            "formula-injection controls",
            "required-evidence semantics",
            "This decision freezes no new numeric upload limit",
            "dependency, secret, SAST, DAST, API, container, and IaC checks",
            "CI trust boundaries",
            "SBOM and provenance",
            "artifact checksum, signature, and attestation verification",
            "webhook, SSRF, and replay defenses",
            "prompt and tool leakage controls",
            "incident/key-rotation readiness",
            "Unavailable required coverage blocks activation rather than creating a false pass",
            "Each evidence record remains `planned`",
            "Missing, rejected, expired, or stale blocking evidence",
            "an independent security reviewer",
            "Milestone 17 remains blocked unless both decisions are current and accepted",
            "public numeric pricing hypothetical and unchanged",
            "Record no data migration, production deployment, provider activation",
            "preserving all Milestone 0 and Milestone 1 history and evidence",
        ):
            self.assertIn(marker, normalized_change)
        self.assertIn("Project owner / responsible human", change)
        self.assertIn("16 July 2026", change)
        self.assertIn(
            "i accept everything and you have all my permissions so fastly complete "
            "this along simultaneously arrange files in structured way. complete this "
            "fastly and correctly in a single go. so, that we can actually start "
            "building the product ( coding ).",
            normalized_change,
        )

        for marker in (
            "Local -> CI -> Preview -> Pre-revenue public -> Customer-funded staging "
            "-> Paid supervised pilot -> Revenue scale",
            "Pre-revenue public stores only consented business-contact leads",
            "Real guest or hotel-operational data requires the customer-funded staging controls",
            "logical domain, cookie, audience, webhook, voice, and database "
            "boundaries remain mandatory",
            "Managed PostgreSQL backup/PITR",
            "private storage",
            "independently controllable voice worker",
            "n8n remains an internal non-authoritative automation engine",
            "Provider slices remain simulated until eligible funding",
            "This ADR selects no provider",
            "Keep the unchanged serial roadmap",
            "Use unsafe free-tier production",
            "Require an oversized first-pilot topology",
            "Deliver a manual-only product",
            "Tenant isolation, RBAC, audit, idempotency",
            "secret-manager injection",
            "data-use, retention, region, support, commercial, quota, payment-method, "
            "and exit terms",
            "rate and abuse controls",
        ):
            self.assertIn(marker, normalized_adr)

        self.assertIn("| CR-0001 | Accepted |", register)
        self.assertIn("`docs/00-governance/change-requests/`", index)

    def test_change_request_and_adr_are_accepted_together(self) -> None:
        change = (
            ROOT
            / "docs"
            / "00-governance"
            / "change-requests"
            / "CR-0001-revenue-gated-roadmap-and-launch-sequencing.md"
        ).read_text(encoding="utf-8")
        adr = (
            ROOT / "docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md"
        ).read_text(encoding="utf-8")
        log = (ROOT / "docs/00-governance/DECISION_LOG.md").read_text(encoding="utf-8")
        self.assertIn("## Status\n\nAccepted", change)
        self.assertIn("## Status\n\nAccepted", adr)
        self.assertIn(
            "| 0012 | Revenue-gated environment and provider promotion |",
            log.split("## Proposed decisions", 1)[0],
        )


if __name__ == "__main__":
    unittest.main()
