from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MILESTONES = ROOT / "docs/08-roadmap/milestones"
ROADMAP = ROOT / "docs/08-roadmap/ROADMAP.md"

EXPECTED_M02_M10 = {
    "MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md": (
        "M02",
        ("M01",),
        ("HUM-M1-ACCESSIBILITY", "COM-M2-ICP", "COM-M2-LOI"),
    ),
    "MILESTONE_03_PROPERTY_AND_COMMERCIAL_CONFIGURATION.md": (
        "M03",
        ("M02",),
        (),
    ),
    "MILESTONE_04_AVAILABILITY_AND_QUOTATION_TRUTH.md": ("M04", ("M03",), ()),
    "MILESTONE_05_HOLDS_RESERVATIONS_OUTBOX_AND_WORKERS.md": (
        "M05",
        ("M04",),
        (),
    ),
    "MILESTONE_06_GUIDED_ONBOARDING_AND_ESSENTIAL_HOTEL_WORKSPACE.md": (
        "M06",
        ("M05",),
        (),
    ),
    "MILESTONE_07_GUEST_PAYMENT_AND_MOBILE_BOOKING.md": ("M07", ("M05",), ()),
    "MILESTONE_08_MESSAGING_AND_WHATSAPP_CONTINUATION.md": (
        "M08",
        ("M07",),
        (),
    ),
    "MILESTONE_09_SYNTHETIC_VOICE_FOUNDATION_AND_EVALUATION_SYSTEM.md": (
        "M09",
        ("M04", "M05", "M08"),
        (),
    ),
    "MILESTONE_10_USAGE_COST_PLANS_AND_PLATFORM_BILLING_FOUNDATION.md": (
        "M10",
        ("M07", "M08", "M09"),
        (),
    ),
}

REQUIRED_HEADINGS = (
    "## Objective",
    "## Required dependencies",
    "## Optional dependencies",
    "## External and human gates",
    "## Environment, provider, and spend boundary",
    "## Scope",
    "## Explicit non-goals",
    "## Security, privacy, and tenant impact",
    "## Required work method",
    "## Quantitative exit gates",
    "## Required evidence",
    "## Rollback and disable path",
    "## Ownership and acceptance",
)

OLD_M02_M10_NAMES = (
    "MILESTONE_02_PUBLIC_WEBSITE_AND_LEAD_PILOT_FLOW.md",
    "MILESTONE_03_HOTEL_ONBOARDING.md",
    "MILESTONE_04_ROOMS_RATES_POLICIES_AND_AVAILABILITY.md",
    "MILESTONE_05_HOLDS_AND_RESERVATIONS.md",
    "MILESTONE_06_GUEST_PAYMENTS_AND_PLATFORM_BILLING.md",
    "MILESTONE_07_HOTEL_DASHBOARD.md",
    "MILESTONE_08_VOICE_FOUNDATION.md",
    "MILESTONE_09_LANGUAGE_FLOWS_AND_EVALUATION.md",
    "MILESTONE_10_TELEPHONY_AND_HUMAN_TRANSFER.md",
)

EXPECTED_M02_PUBLIC_ROUTES = (
    "/",
    "/product",
    "/features",
    "/solutions/[property-type]",
    "/how-it-works",
    "/pricing",
    "/demo",
    "/founding-hotels",
    "/pilot",
    "/security",
    "/resources",
    "/faq",
    "/contact",
    "/help",
    "/privacy",
    "/terms",
    "/get-started",
)

REQUIRED_SCOPE_MARKERS = {
    "M02": (
        "Public route/page set",
        "complete public marketing surface requires no login",
        "Login only routes existing customers",
        "synthetic demonstration",
        "Founding Hotel application",
        "pricing hypotheses",
        "internal/manual task path",
        "consent-aware analytics",
        "low-bandwidth",
        "Cloud Light",
        "Warm Horizon Sunset",
        "Midnight Stay Dark",
        "vector recreation",
        "15–20 owner or manager interviews",
        "5–8 front-desk workflow observations",
        "five candidate properties",
        "current-alternative and competitor comparison",
        "geography",
        "language pair",
        "buyer",
        "champion",
        "disqualifiers",
        "three signed",
        "two technically pilotable",
        "encryption",
        "retention and deletion",
        "hard spend cap",
    ),
    "M03": (
        "organizations and properties",
        "buildings",
        "floors",
        "room types",
        "rooms",
        "amenities",
        "meal plans",
        "taxes",
        "policies",
        "knowledge",
        "property-local time",
        "bulk room generation",
        "controlled import",
        "autosave",
        "validation",
        "versions",
        "audit",
        "tenant isolation",
    ),
    "M04": (
        "room conditions",
        "time-bound blocks",
        "rate plans",
        "date rules",
        "tax",
        "policy",
        "availability search",
        "deterministic quote",
        "inventory-authority",
        "stale-data",
    ),
    "M05": (
        "enquiries",
        "quotes",
        "holds",
        "expiry",
        "approval",
        "reservations",
        "manual confirmation",
        "cancellation intake",
        "no-show",
        "check-in",
        "checkout",
        "room movement",
        "repair commands",
        "PostgreSQL exclusion",
        "idempotent commands",
        "transactional outbox",
        "Celery",
    ),
    "M06": (
        "configuration progress",
        "readiness",
        "front-desk overview",
        "room-status view",
        "bookings",
        "guests",
        "holds",
        "approvals",
        "handoffs",
        "payments",
        "urgent mobile actions",
        "internal-admin review",
        "change requests",
        "usability evidence",
        "WCAG 2.2 AA",
    ),
    "M07": (
        "PropertyPaymentProvider",
        "payment intent",
        "signed webhook",
        "idempotency",
        "amount",
        "currency",
        "property",
        "reconciliation",
        "expiry",
        "conflict",
        "invoice",
        "refund-request",
        "mobile-first booking review",
        "policy acceptance",
        "guest name",
        "change details",
        "staff help",
        "payment pending",
        "duplicate tap",
        "slow network",
        "no-WhatsApp",
    ),
    "M08": (
        "WhatsAppProvider",
        "email",
        "SMS",
        "deterministic simulators",
        "template",
        "localization",
        "consent",
        "opt-out",
        "delivery status",
        "retry",
        "duplicate prevention",
        "retention",
        "booking card",
        "payment continuation",
        "confirmation",
        "callback",
        "human handoff",
        "critical fallback",
    ),
    "M09": (
        "Pipecat",
        "Pipecat Flows",
        "telephony transport",
        "STT",
        "TTS",
        "LLM",
        "typed and authenticated internal tools",
        "session state",
        "VAD",
        "interruption",
        "clarification",
        "maximum-attempt",
        "fallback",
        "call evidence",
        "recorded-audio evaluation",
        "native-review",
        "tariffs",
        "quota exhaustion",
        "timeouts",
        "latency",
        "partial failure",
        "circuit",
    ),
    "M10": (
        "immutable usage",
        "telephony",
        "STT",
        "LLM",
        "TTS",
        "messaging",
        "storage",
        "retries",
        "infrastructure allocation",
        "cost attribution",
        "70%",
        "85%",
        "100%",
        "active-call protection",
        "next-session enforcement",
        "commercial-offer",
        "PlatformBillingProvider",
        "contribution",
        "provider-invoice reconciliation",
    ),
}


def section(content: str, heading: str, next_heading: str) -> str:
    return content.split(heading, 1)[1].split(next_heading, 1)[0]


def section_ids(content: str, heading: str, next_heading: str) -> set[str]:
    return set(
        re.findall(
            r"(?m)^- `([A-Z][A-Za-z0-9:-]+)`(?:\s+—.*)?$",
            section(content, heading, next_heading),
        )
    )


class RoadmapMilestoneContractTest(unittest.TestCase):
    def test_m02_m10_contracts_have_stable_metadata_and_ordered_headings(self) -> None:
        for filename, (stable_id, dependencies, gates) in EXPECTED_M02_M10.items():
            with self.subTest(filename=filename):
                content = (MILESTONES / filename).read_text(encoding="utf-8")
                self.assertIn(f"| Stable ID | {stable_id} |", content)
                for field in (
                    "Stage",
                    "Status",
                    "Type",
                    "Critical path",
                    "Environment",
                    "Provider mode",
                    "Spend class",
                    "Funding gate",
                    "Owner",
                    "Reviewers",
                ):
                    self.assertIn(f"| {field} |", content)
                self.assertIn("| Status | `planned` |", content)
                self.assertIn("| Spend class | `zero_recurring` |", content)
                self.assertIn("| Funding gate | None |", content)
                self.assertRegex(
                    content,
                    r"(?m)^\| Provider mode \| `(none|simulator|free_or_credit_feasibility)` \|$",
                )
                positions = [content.index(heading) for heading in REQUIRED_HEADINGS]
                self.assertEqual(positions, sorted(positions))
                self.assertEqual(
                    set(dependencies),
                    section_ids(
                        content,
                        "## Required dependencies",
                        "## Optional dependencies",
                    ),
                )
                self.assertEqual(
                    set(gates),
                    section_ids(
                        content,
                        "## External and human gates",
                        "## Environment, provider, and spend boundary",
                    ),
                )

    def test_each_contract_retains_approved_scope_and_has_planned_evidence(self) -> None:
        for filename, (stable_id, _dependencies, _gates) in EXPECTED_M02_M10.items():
            with self.subTest(filename=filename):
                content = (MILESTONES / filename).read_text(encoding="utf-8")
                for marker in REQUIRED_SCOPE_MARKERS[stable_id]:
                    self.assertIn(marker, content)
                evidence = section(
                    content,
                    "## Required evidence",
                    "## Rollback and disable path",
                )
                self.assertRegex(evidence, r"(?m)^- `EVID-M\d{2}-[A-Z0-9-]+` — planned:")

    def test_m03_imports_are_fail_closed_on_malware_safety_evidence(self) -> None:
        content = (
            MILESTONES / "MILESTONE_03_PROPERTY_AND_COMMERCIAL_CONFIGURATION.md"
        ).read_text(encoding="utf-8")
        for control in (
            "allowlisted file types",
            "per-type size limits",
            "private quarantine storage",
            "malware scanning before parsing or publication",
            "archive-bomb",
            "path traversal",
            "CSV/formula-injection",
            "tenant/property binding",
            "redacted audit",
            "safe deletion",
            "Unscanned",
            "scan-failed",
            "unsupported",
            "oversized",
            "malformed",
            "cross-tenant",
            "deletion-failed",
        ):
            self.assertIn(control, content)
        self.assertIn("`QG-M03-IMPORT-MALWARE-SAFETY`", content)
        self.assertIn("comparator `all`", content)
        self.assertIn("required-evidence semantics", content)
        self.assertIn("`EVID-M03-IMPORT-MALWARE-SAFETY`", content)
        self.assertIn("disabled until the required evidence is verified", content)
        self.assertIn("invents no numeric upload threshold", content)
        archive_line = next(
            line
            for line in content.splitlines()
            if "Canonicalize, normalize, and validate every archive entry" in line
        )
        canonical_clause = archive_line.split(";", 1)[0]
        self.assertEqual(
            canonical_clause,
            "- Canonicalize, normalize, and validate every archive entry before extraction",
        )
        self.assertIn(
            "reject the entire archive before extracting any entry",
            archive_line,
        )
        self.assertIn(
            "resolves outside the private quarantine root",
            archive_line,
        )

    def test_m02_public_surface_is_complete_and_requires_no_login(self) -> None:
        content = (
            MILESTONES
            / "MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md"
        ).read_text(encoding="utf-8")
        scope = section(content, "## Scope", "## Explicit non-goals")
        route_line = next(
            line for line in scope.splitlines() if line.startswith("- Public route/page set:")
        )
        routes = tuple(re.findall(r"`([^`]+)`", route_line))
        self.assertEqual(routes, EXPECTED_M02_PUBLIC_ROUTES)
        self.assertIn("The complete public marketing surface requires no login", scope)
        self.assertIn(
            "Login only routes existing customers to the authenticated hotel application",
            scope,
        )

    def test_m07_and_m09_own_their_security_evidence(self) -> None:
        expected = {
            "MILESTONE_07_GUEST_PAYMENT_AND_MOBILE_BOOKING.md": {
                "EVID-M07-WEBHOOK-SECURITY-SIMULATOR",
            },
            "MILESTONE_09_SYNTHETIC_VOICE_FOUNDATION_AND_EVALUATION_SYSTEM.md": {
                "EVID-M09-PROMPT-TOOL-REGRESSION",
            },
        }
        for filename, evidence_ids in expected.items():
            content = (MILESTONES / filename).read_text(encoding="utf-8")
            self.assertTrue(
                evidence_ids.issubset(
                    section_ids(
                        content,
                        "## Required evidence",
                        "## Rollback and disable path",
                    )
                )
            )

    def test_roadmap_is_dependency_driven_through_m22(self) -> None:
        content = ROADMAP.read_text(encoding="utf-8")
        self.assertIn("Milestone 0 | Accepted", content)
        self.assertIn("Milestone 1 | Implemented — awaiting human acceptance", content)
        self.assertIn("Milestone 2 product implementation remains blocked", content)
        self.assertIn("HUM-M1-ACCESSIBILITY", content)
        self.assertIn("COM-M2-ICP", content)
        self.assertIn("COM-M2-LOI", content)
        for stage in ("Stage A", "Stage B", "Stage C", "Stage D", "Stage E", "Stage F"):
            self.assertIn(stage, content)
        for milestone in range(23):
            self.assertIn(f"M{milestone:02d}", content)
        for gate in (
            "COM-D-FUNDS",
            "LEGAL-D-ACTIVATION",
            "two additional qualified design-partner candidates",
            "signed inventory-authority arrangement",
            "provider-slice eligibility",
        ):
            self.assertIn(gate, content)
        self.assertIn("Optional work may run in parallel", content)
        self.assertIn("acceptance gate cannot be bypassed", content)

    def test_old_m02_m10_contract_names_are_removed(self) -> None:
        for name in OLD_M02_M10_NAMES:
            self.assertFalse((MILESTONES / name).exists(), name)


if __name__ == "__main__":
    unittest.main()
