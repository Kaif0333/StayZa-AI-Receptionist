from __future__ import annotations

import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CR0004_PATH = (
    ROOT / "docs/00-governance/change-requests/CR-0004-assumption-gated-m03-preparation.md"
)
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
    def _table_rows(self, document: str, heading: str) -> tuple[list[str], list[dict[str, str]]]:
        section_marker = f"## {heading}"
        self.assertIn(section_marker, document)
        section = document.split(section_marker, maxsplit=1)[1].split("\n## ", maxsplit=1)[0]
        table_lines = [line for line in section.splitlines() if line.startswith("|")]
        self.assertGreaterEqual(len(table_lines), 3, heading)
        header = [cell.strip() for cell in table_lines[0].strip("|").split("|")]
        rows: list[dict[str, str]] = []
        for line in table_lines[2:]:
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            self.assertEqual(len(cells), len(header), f"{heading}: {line}")
            rows.append(dict(zip(header, cells, strict=True)))
        return header, rows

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

    def test_milestone_one_owner_attestation_promotes_status(self) -> None:
        status = (ROOT / "docs/implementation/status.md").read_text(encoding="utf-8")
        normalized = " ".join(status.split())
        self.assertIn("Milestone 1 and `HUM-M1-ACCESSIBILITY` are accepted", normalized)
        self.assertIn("`i accept it and i tested it also`", normalized)

    def test_public_experience_is_no_login_and_lead_data_is_minimized(self) -> None:
        ia = (ROOT / "docs/02-design/INFORMATION_ARCHITECTURE.md").read_text(encoding="utf-8")
        copy = (ROOT / "docs/02-design/CONTENT_DESIGN_AND_COPY.md").read_text(encoding="utf-8")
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
        pricing = (ROOT / "docs/01-product/PRICING_BILLING_AND_UNIT_ECONOMICS.md").read_text(
            encoding="utf-8"
        )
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
        charter = (ROOT / "docs/01-product/PRODUCT_CHARTER.md").read_text(encoding="utf-8")
        metrics = (ROOT / "docs/01-product/GOALS_AND_SUCCESS_METRICS.md").read_text(
            encoding="utf-8"
        )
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
        metrics = (ROOT / "docs/01-product/GOALS_AND_SUCCESS_METRICS.md").read_text(
            encoding="utf-8"
        )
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
        metrics = (ROOT / "docs/01-product/GOALS_AND_SUCCESS_METRICS.md").read_text(
            encoding="utf-8"
        )
        discovery = self._metric_rows(metrics, "M02 discovery and commercial samples")
        expected_m02_samples = {
            "Owner/manager discovery": "15–20 interviews",
            "Front-desk workflow": "5–8 observations",
            "Operational baseline": "at least five baseline properties",
            "Same-wedge intent": "three same-wedge LOIs",
            "Technical pilotability": (
                "at least two properties pilotable without a new complex inventory integration"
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
        matrix = (ROOT / "docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md").read_text(
            encoding="utf-8"
        )
        requirement_ids = re.findall(r"\| (REQ-\d{3}) \|", matrix)
        self.assertEqual(
            requirement_ids,
            [f"REQ-{number:03d}" for number in range(1, 22)],
        )
        for milestone in ("M02", "M03", "M10", "M16", "M17"):
            self.assertIn(milestone, matrix)
        self.assertIn("planned and unverified", matrix)

    def test_human_requirement_matrix_matches_machine_traceability(self) -> None:
        matrix = (ROOT / "docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md").read_text(
            encoding="utf-8"
        )
        machine = json.loads(
            (ROOT / "machine/requirements-traceability.json").read_text(encoding="utf-8")
        )

        def ids(value: str) -> list[str]:
            return re.findall(r"`([^`]+)`", value) if value != "None" else []

        lines = matrix.splitlines()
        requirement_header_line = (
            "| ID | Requirement | Milestones | Quality gates | Human/provider decisions | "
            "Evidence | Area | Verification | Implementation | Evidence state |"
        )
        requirement_start = lines.index(requirement_header_line)
        requirement_table = []
        while requirement_start < len(lines) and lines[requirement_start].startswith("|"):
            requirement_table.append(lines[requirement_start])
            requirement_start += 1
        requirement_header = [cell.strip() for cell in requirement_table[0].strip("|").split("|")]
        requirement_rows = [
            dict(
                zip(
                    requirement_header,
                    [cell.strip() for cell in line.strip("|").split("|")],
                    strict=True,
                )
            )
            for line in requirement_table[2:]
        ]
        self.assertEqual(
            requirement_header,
            [
                "ID",
                "Requirement",
                "Milestones",
                "Quality gates",
                "Human/provider decisions",
                "Evidence",
                "Area",
                "Verification",
                "Implementation",
                "Evidence state",
            ],
        )
        requirement_by_id = {record["id"]: record for record in machine["requirements"]}
        self.assertEqual(
            {row["ID"].strip("`") for row in requirement_rows},
            set(requirement_by_id),
        )
        for row in requirement_rows:
            record = requirement_by_id[row["ID"].strip("`")]
            with self.subTest(requirement=record["id"]):
                self.assertEqual(row["Requirement"], record["requirement"])
                self.assertEqual(ids(row["Milestones"]), record["milestone_ids"])
                self.assertEqual(ids(row["Quality gates"]), record["gate_ids"])
                self.assertEqual(ids(row["Human/provider decisions"]), record["decision_ids"])
                self.assertEqual(ids(row["Evidence"]), record["evidence_ids"])
                self.assertEqual(row["Area"], record["area"])
                self.assertEqual(row["Verification"], record["verification"])
                self.assertEqual(row["Implementation"], record["implementation_state"])
                self.assertEqual(row["Evidence state"], record["evidence_state"])

        _roadmap_header, roadmap_rows = self._table_rows(
            matrix, "Roadmap decision, gate, and evidence coverage"
        )
        roadmap_by_id = {
            record["milestone_id"]: record for record in machine["roadmap_contract_traceability"]
        }
        self.assertEqual({row["Milestone"].strip("`") for row in roadmap_rows}, set(roadmap_by_id))
        for row in roadmap_rows:
            record = roadmap_by_id[row["Milestone"].strip("`")]
            with self.subTest(milestone=record["milestone_id"]):
                self.assertEqual(ids(row["Decision IDs"]), record["decision_ids"])
                self.assertEqual(ids(row["Quality gate IDs"]), record["gate_ids"])
                self.assertEqual(ids(row["Evidence IDs"]), record["evidence_ids"])
                self.assertEqual(row["Implementation"], record["implementation_state"])
                self.assertEqual(row["Evidence state"], record["evidence_state"])

    def test_voice_work_is_synthetic_before_funded_provider_slices(self) -> None:
        spec = (ROOT / "docs/04-voice-ai/VOICE_AI_SPEC.md").read_text(encoding="utf-8")
        providers = (ROOT / "docs/03-architecture/PROVIDER_ADAPTERS.md").read_text(encoding="utf-8")
        self.assertIn("Milestone 9", spec)
        self.assertIn("synthetic and recorded-audio evaluation", spec)
        self.assertIn("licensed, manifest-hashed recorded fixtures", spec)
        self.assertIn("Milestone 12", providers)
        self.assertIn("independent funded adapter slice", providers)
        self.assertIn("PROVIDER-D-ELIGIBILITY", providers)
        self.assertIn("selects no production provider", providers)

    def test_m12_has_exactly_six_independent_real_provider_slices(self) -> None:
        providers = (ROOT / "docs/03-architecture/PROVIDER_ADAPTERS.md").read_text(encoding="utf-8")
        integrations = (ROOT / "docs/03-architecture/INTEGRATION_CONTRACTS.md").read_text(
            encoding="utf-8"
        )
        expected_slices = {
            "telephony-transfer",
            "streaming-stt",
            "exact-id-text-llm",
            "streaming-tts",
            "whatsapp",
            "property-payment",
        }
        _, slice_rows = self._table_rows(providers, "Milestone 12 independent funded slices")
        self.assertEqual(
            {row["Slice"].strip("`") for row in slice_rows},
            expected_slices,
        )
        self.assertEqual(len(slice_rows), 6)
        for slice_name in expected_slices:
            with self.subTest(slice_name=slice_name):
                self.assertIn(slice_name, providers)
                self.assertIn(slice_name, integrations)
        for field in (
            "activation owner",
            "INR cap",
            "expiry",
            "quota alert",
            "shutoff/fallback",
            "terms",
            "data region",
            "exact IDs",
            "normalized errors",
            "latency",
            "usage",
            "circuit state",
            "rollback",
            "evidence",
        ):
            with self.subTest(field=field):
                self.assertIn(field, providers)
                self.assertIn(field, integrations)
        self.assertIn("real email and SMS are not Milestone 12 slices", integrations)

    def test_provider_research_is_dated_candidate_only(self) -> None:
        matrix = (ROOT / "docs/04-voice-ai/STT_TTS_LLM_TELEPHONY.md").read_text(encoding="utf-8")
        for candidate in (
            "AssemblyAI",
            "Deepgram",
            "ElevenLabs",
            "Gemini",
            "Azure",
            "Google Chirp",
            "Cartesia",
            "Smallest",
            "OpenAI",
            "Anthropic",
            "Exotel",
        ):
            with self.subTest(candidate=candidate):
                self.assertIn(candidate, matrix)
        self.assertIn("checked_at: 2026-07-18", matrix)
        self.assertIn("candidate", matrix)
        self.assertIn("not_selected", matrix)
        self.assertIn("unknown_pending_revalidation", matrix)
        self.assertIn("simulator and licensed recorded fixtures", matrix)
        self.assertIn("₹0 incremental recurring spend", matrix)
        self.assertIn("free quota is not no-card or no-billing eligibility", matrix)
        self.assertIn("synthetic, non-sensitive data only", matrix)
        self.assertNotIn("Primary live conversation model", matrix)
        self.assertNotIn("Primary production candidate", matrix)
        expected_registers = {
            "Streaming STT candidate register": {
                "AssemblyAI Universal-3.5 Pro Realtime",
                "Deepgram Flux multilingual and Nova-3",
                "ElevenLabs Scribe v2 Realtime",
            },
            "Streaming TTS candidate register": {
                "Gemini 2.5 Flash TTS",
                "Azure Speech locale voices / Dragon HD",
                "Google Chirp 3 HD",
                "Cartesia current TTS models",
                "ElevenLabs current TTS models",
                "Smallest Lightning 3.1 Pro",
            },
            "Text-LLM candidate register": {
                "Gemini 3.5 Flash",
                "Gemini 3.1 Flash Lite",
                "OpenAI GPT-5.6 Terra/Luna candidate labels",
                "Anthropic Claude Sonnet 5 / Haiku 4.5 candidate labels",
            },
            "Telephony candidate register": {
                "Exotel AgentStream",
                "Exotel SIP capability",
            },
        }
        for heading, expected_names in expected_registers.items():
            with self.subTest(heading=heading):
                header, rows = self._table_rows(matrix, heading)
                name_field = header[0]
                self.assertEqual({row[name_field] for row in rows}, expected_names)
                self.assertTrue(rows)
                self.assertTrue(all(row["Lifecycle"] == "`candidate`" for row in rows))
                self.assertTrue(all(row["Selection"] == "`not_selected`" for row in rows))
                self.assertTrue(all(row["Checked at"] == "2026-07-18" for row in rows))

    def test_sarvam_is_only_an_optional_challenger(self) -> None:
        matrix = (ROOT / "docs/04-voice-ai/STT_TTS_LLM_TELEPHONY.md").read_text(encoding="utf-8")
        self.assertIn("Sarvam", matrix)
        self.assertIn("optional India-focused challenger", matrix)
        self.assertIn("blinded", matrix)
        self.assertIn("does not select or replace", matrix)

    def test_canonical_activation_flags_are_frozen_and_default_off(self) -> None:
        strategy = (ROOT / "docs/03-architecture/FEATURE_FLAG_STRATEGY.md").read_text(
            encoding="utf-8"
        )
        providers = (ROOT / "docs/03-architecture/PROVIDER_ADAPTERS.md").read_text(encoding="utf-8")
        rollout = (ROOT / "docs/04-voice-ai/LANGUAGE_ROLLOUT.md").read_text(encoding="utf-8")
        runtime = (ROOT / "docs/04-voice-ai/VOICE_RUNTIME_ARCHITECTURE.md").read_text(
            encoding="utf-8"
        )
        flags = (
            "voice.emergency_pause.global",
            "voice.property.enabled",
            "voice.language.en_in",
            "voice.language.hi_in",
            "voice.language.hinglish_en_hi",
            "voice.provider_route.telephony_transfer",
            "voice.provider_route.streaming_stt",
            "voice.provider_route.exact_id_text_llm",
            "voice.provider_route.streaming_tts",
            "voice.transfer.enabled",
            "messaging.whatsapp.real_enabled",
            "payments.property.real_enabled",
            "booking.auto_confirmation.enabled",
            "messaging.email.real_enabled",
            "messaging.sms.real_enabled",
        )
        for flag in flags:
            with self.subTest(flag=flag):
                self.assertIn(f"`{flag}`", strategy)
        for flag in flags[5:9]:
            self.assertIn(f"`{flag}`", providers)
        for flag in flags[2:5]:
            self.assertIn(f"`{flag}`", rollout)
        self.assertIn("`voice.emergency_pause.global`", runtime)
        self.assertIn("default `off`", strategy)
        self.assertIn("negative-polarity containment flag", strategy)
        self.assertIn("missing, stale, or unreadable state is treated as pause active", strategy)

    def test_language_profiles_release_independently_over_real_8khz_audio(self) -> None:
        rollout = (ROOT / "docs/04-voice-ai/LANGUAGE_ROLLOUT.md").read_text(encoding="utf-8")
        evaluation = (ROOT / "docs/04-voice-ai/VOICE_EVALUATION_PLAN.md").read_text(
            encoding="utf-8"
        )
        for profile in ("en-IN", "hi-IN", "Hinglish"):
            self.assertIn(profile, rollout)
        for disabled in ("Telugu", "Marathi", "Malayalam"):
            self.assertIn(f"{disabled}: disabled", rollout)
        flows = (ROOT / "docs/04-voice-ai/CONVERSATION_FLOWS.md").read_text(encoding="utf-8")
        self.assertNotIn('"enabled_languages":["en-IN","hi-IN","te-IN"]', flows)
        self.assertIn(
            "dataset and reviewer minima apply independently to each enabled routing profile",
            evaluation,
        )
        self.assertIn("real selected telephony route", evaluation)
        self.assertIn("8 kHz", evaluation)
        self.assertIn("95%", evaluation)
        self.assertIn("50 controlled attempts", evaluation)
        self.assertIn("zero silent loss", evaluation)

    def test_voice_release_thresholds_and_active_call_protection_are_preserved(
        self,
    ) -> None:
        evaluation = (ROOT / "docs/04-voice-ai/VOICE_EVALUATION_PLAN.md").read_text(
            encoding="utf-8"
        )
        budget = (ROOT / "docs/04-voice-ai/VOICE_COST_AND_LATENCY_BUDGET.md").read_text(
            encoding="utf-8"
        )
        for threshold in (
            "500 utterances",
            "100 complete booking conversations",
            "20 native reviewers",
            "4.3/5",
            "99%",
            "zero incorrect confirmed bookings",
            "1.2 seconds",
            "2.5 seconds",
        ):
            self.assertIn(threshold, evaluation)
        self.assertIn("active call is never cut", budget)
        self.assertIn("next new call or session", budget)

    def test_webhook_contracts_fail_closed_and_have_staged_evidence(self) -> None:
        webhooks = (ROOT / "docs/03-architecture/WEBHOOK_CONTRACTS.md").read_text(encoding="utf-8")
        for control in (
            "raw body",
            "signature verification before parsing",
            "timestamp and replay window",
            "deduplication and idempotency",
            "tenant, property, and provider binding",
            "key rotation",
            "body-size limit",
            "redirect",
            "DNS",
            "credentials in URLs",
            "private, loopback, link-local, or metadata IP",
        ):
            self.assertIn(control, webhooks)
        self.assertIn("`EVID-M07-WEBHOOK-SECURITY-SIMULATOR`", webhooks)
        self.assertIn("`EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`", webhooks)

    def test_webhook_intake_is_durable_before_success(self) -> None:
        webhooks = (ROOT / "docs/03-architecture/WEBHOOK_CONTRACTS.md").read_text(encoding="utf-8")
        self.assertIn("verified raw event", webhooks)
        self.assertIn("persisted before success", webhooks)
        self.assertIn("fail so the provider retries", webhooks)
        self.assertRegex(webhooks, r"compressed\s+and\s+decompressed")
        self.assertIn("retry and reconciliation horizon", webhooks)
        signature = webhooks.index("Perform signature verification before parsing business content")
        decompression = webhooks.index("bounded decompression before provider-schema parsing")
        parsing = webhooks.index("Parse and validate the provider-specific schema")
        durable_identity = webhooks.index("transactionally persist the verified raw event")
        self.assertLess(signature, decompression)
        self.assertLess(decompression, parsing)
        self.assertLess(parsing, durable_identity)
        self.assertIn("Header-carried event IDs may be checked earlier", webhooks)

    def test_prompt_and_tool_activation_requires_regression_evidence(self) -> None:
        policy = (ROOT / "docs/04-voice-ai/PROMPT_AND_GUARDRAIL_POLICY.md").read_text(
            encoding="utf-8"
        )
        registry = (ROOT / "docs/04-voice-ai/PROMPT_REGISTRY.md").read_text(encoding="utf-8")
        tools = (ROOT / "docs/04-voice-ai/TOOL_CONTRACTS.md").read_text(encoding="utf-8")
        for control in (
            "direct and indirect prompt injection",
            "tenant-bound context",
            "secret and PII exclusion",
            "output minimization",
            "provider retention and training terms",
            "redaction",
        ):
            self.assertIn(control, policy)
        for control in ("version", "rollback", "disable flag"):
            self.assertIn(control, registry)
        self.assertIn("`EVID-M09-PROMPT-TOOL-REGRESSION`", registry)
        for control in (
            "allowlist",
            "typed input and output schema",
            "service identity",
            "authorization",
            "idempotency",
            "bounded output",
        ):
            self.assertIn(control, tools)
        self.assertIn("`EVID-M12-LLM-PROVIDER-ACTIVATION`", tools)

    def test_voice_truth_is_session_bound_and_verified_before_tts(self) -> None:
        runtime = (ROOT / "docs/04-voice-ai/VOICE_RUNTIME_ARCHITECTURE.md").read_text(
            encoding="utf-8"
        )
        tools = (ROOT / "docs/04-voice-ai/TOOL_CONTRACTS.md").read_text(encoding="utf-8")
        self.assertIn("authenticated call-session context", runtime)
        self.assertIn(
            "STT -> text LLM -> deterministic speech-plan and fact verifier -> "
            "critical-response renderer -> streaming TTS",
            runtime,
        )
        self.assertIn("authoritative result identifier and version", runtime)
        self.assertIn("never from model-supplied scope", tools)
        self.assertIn("read -> prepare -> confirm -> commit", tools)
        self.assertIn("expiring server-derived hash", tools)

    def test_guest_specific_voice_flows_require_verified_caller_path(self) -> None:
        flows = (ROOT / "docs/04-voice-ai/VOICE_FLOW_CATALOG.md").read_text(encoding="utf-8")
        self.assertIn("caller ID is not authentication", flows)
        self.assertIn("generic non-enumerating response", flows)
        self.assertIn("approved verified channel or staffed verification path", flows)
        self.assertIn("does not add a paid OTP service", flows)
        self.assertIn("model-supplied WhatsApp number", flows)

    def test_voice_evaluation_assets_are_provenance_and_consent_bound(self) -> None:
        dataset = (ROOT / "docs/04-voice-ai/VOICE_DATASET_SPEC.md").read_text(encoding="utf-8")
        for control in (
            "provenance",
            "consent",
            "licence",
            "permitted use",
            "access boundary",
            "manifest hash",
            "retention and deletion",
        ):
            self.assertIn(control, dataset)
        self.assertIn("custom and cloned voices remain disabled", dataset)
        self.assertIn("speaker rights", dataset)
        self.assertIn("legal review", dataset)
        self.assertIn("TTS-slice eligibility", dataset)

    def test_required_m09_and_m12_security_evidence_stays_planned(self) -> None:
        documents = "\n".join(
            path.read_text(encoding="utf-8")
            for path in (
                ROOT / "docs/03-architecture/PROVIDER_ADAPTERS.md",
                ROOT / "docs/03-architecture/WEBHOOK_CONTRACTS.md",
                ROOT / "docs/04-voice-ai/PROMPT_REGISTRY.md",
                ROOT / "docs/04-voice-ai/TOOL_CONTRACTS.md",
                ROOT / "docs/04-voice-ai/VOICE_AI_SPEC.md",
            )
        )
        evidence_ids = (
            "EVID-M09-PROMPT-TOOL-REGRESSION",
            "EVID-M09-PROVIDER-FAILURE-SIMULATION",
            "EVID-M12-WEBHOOK-SECURITY-REAL-SLICE",
            "EVID-M12-LLM-PROVIDER-ACTIVATION",
        )
        for evidence_id in evidence_ids:
            with self.subTest(evidence_id=evidence_id):
                self.assertIn(f"`{evidence_id}`: `planned`", documents)
                evidence_lines = [line for line in documents.splitlines() if evidence_id in line]
                self.assertTrue(evidence_lines)
                self.assertFalse(
                    any("`verified`" in line for line in evidence_lines),
                    evidence_lines,
                )

    def test_first_pilot_architecture_does_not_require_early_n8n_or_scale_out(
        self,
    ) -> None:
        for relative in (
            "docs/03-architecture/SYSTEM_ARCHITECTURE.md",
            "docs/03-architecture/SUBDOMAIN_AND_NETWORK_ARCHITECTURE.md",
        ):
            document = (ROOT / relative).read_text(encoding="utf-8")
            with self.subTest(relative=relative):
                self.assertIn("n8n is not a first-pilot prerequisite", document)
                self.assertIn("compact compatible compute", document)
                self.assertIn("voice worker is independently controllable", document)
                self.assertNotIn("n8n Main + Workers", document)
                self.assertNotIn("At least two API/web instances", document)

    def test_n8n_is_not_required_for_public_leads_or_booking_truth(self) -> None:
        n8n = (ROOT / "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md").read_text(
            encoding="utf-8"
        )
        jobs = (ROOT / "docs/05-automation-messaging/BACKGROUND_JOBS.md").read_text(
            encoding="utf-8"
        )
        normalized_n8n = " ".join(n8n.split()).casefold()
        self.assertIn("milestone 15", normalized_n8n)
        self.assertIn("not required for milestone 2 lead intake", normalized_n8n)
        self.assertIn("minimal single-node", normalized_n8n)
        self.assertIn("queue mode only after measured", normalized_n8n)
        for forbidden_authority in (
            "lead acceptance",
            "availability",
            "reservation confirmation",
            "payment or refund truth",
            "permissions",
            "live-call decisions",
        ):
            self.assertIn(forbidden_authority, normalized_n8n)
        self.assertIn("Milestone 5", jobs)
        self.assertIn("transactional outbox", jobs)
        self.assertIn("Celery", jobs)

    def test_m15_n8n_activation_requires_accepted_foundations_and_current_funding(
        self,
    ) -> None:
        n8n = (ROOT / "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md").read_text(
            encoding="utf-8"
        )
        activation = " ".join(
            n8n.split("## Activation gates", maxsplit=1)[1].split("\n## ", maxsplit=1)[0].split()
        )

        for dependency in ("M05", "M08", "M11"):
            with self.subTest(dependency=dependency):
                self.assertRegex(
                    activation,
                    rf"`{dependency}`[^.]*explicitly accepted",
                )
        self.assertIn("current `COM-D-FUNDS`", activation)

    def test_n8n_internal_calls_and_result_callback_are_narrowly_authenticated(
        self,
    ) -> None:
        n8n = (ROOT / "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md").read_text(
            encoding="utf-8"
        )
        progression = " ".join(
            n8n.split("## Minimal deployment progression", maxsplit=1)[1]
            .split("\n## ", maxsplit=1)[0]
            .split()
        ).casefold()

        for control in (
            "service identity",
            "signed, short-lived, audience-bound token",
            "trace id",
            "network restriction",
            "authenticated, idempotent, non-authoritative result callback",
        ):
            with self.subTest(control=control):
                self.assertIn(control, progression)

        callback = progression.split("n8n returns execution results only through", maxsplit=1)[1]
        for callback_control in (
            "authenticated, idempotent, non-authoritative result callback",
            "service identity",
            "signed, short-lived, audience-bound token",
            "trace id",
            "network restriction",
            "reauthorizes any downstream work",
        ):
            with self.subTest(callback_control=callback_control):
                self.assertIn(callback_control, callback)

    def test_messaging_is_simulated_before_the_funded_real_slice(self) -> None:
        messaging = (ROOT / "docs/05-automation-messaging/WHATSAPP_EMAIL_SMS.md").read_text(
            encoding="utf-8"
        )
        normalized = " ".join(messaging.split()).casefold()
        self.assertIn("milestone 8", normalized)
        self.assertIn("deterministic simulators", normalized)
        self.assertIn("milestone 12", normalized)
        self.assertIn("provider-d-eligibility:whatsapp", normalized)
        self.assertIn("real email and sms remain disabled", normalized)
        for control in (
            "consent and opt-out",
            "duplicate prevention",
            "delivery status",
            "retention",
            "callback",
            "handoff",
            "fallback",
        ):
            self.assertIn(control, normalized)

    def test_m12_whatsapp_activation_requires_parent_child_funding_and_exact_evidence(
        self,
    ) -> None:
        messaging = (ROOT / "docs/05-automation-messaging/WHATSAPP_EMAIL_SMS.md").read_text(
            encoding="utf-8"
        )
        activation = " ".join(
            messaging.split("Milestone 12 may activate only", maxsplit=1)[1]
            .split("Real email and SMS", maxsplit=1)[0]
            .split()
        )

        for gate in (
            "current `COM-D-FUNDS`",
            "accepted parent `PROVIDER-D-ELIGIBILITY`",
            "accepted child `PROVIDER-D-ELIGIBILITY:whatsapp`",
            "verified `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`",
        ):
            with self.subTest(gate=gate):
                self.assertIn(gate, activation)

    def test_automation_docs_reject_positive_n8n_domain_authority_grants(self) -> None:
        documents = {
            relative: (ROOT / relative).read_text(encoding="utf-8")
            for relative in (
                "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md",
                "docs/05-automation-messaging/WHATSAPP_EMAIL_SMS.md",
                "docs/05-automation-messaging/WORKFLOW_CATALOG.md",
                "docs/06-security/VENDOR_AND_PROVIDER_RISK.md",
                "docs/06-security/COMPLIANCE_AND_LEGAL_GATES.md",
            )
        }

        required_denials = {
            "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md": (
                "n8n is optional infrastructure, not a domain authority",
                "it never owns lead acceptance",
            ),
            "docs/05-automation-messaging/WHATSAPP_EMAIL_SMS.md": (
                "never used as truth",
                "never confirm payment or booking",
            ),
            "docs/05-automation-messaging/WORKFLOW_CATALOG.md": (
                "no n8n workflow owns lead acceptance",
                "cannot change provider route or caps",
            ),
            "docs/06-security/VENDOR_AND_PROVIDER_RISK.md": (
                "no vendor or provider becomes selected, mandatory, production-ready, or enabled",
                "separate `legal-m15-n8n-license` approval",
                "verified `evid-m15-n8n-hardening`",
            ),
            "docs/06-security/COMPLIANCE_AND_LEGAL_GATES.md": (
                "only the named authorized human can accept a legal gate",
                "n8n remains disabled",
            ),
        }
        for relative, denials in required_denials.items():
            normalized = " ".join(documents[relative].split()).casefold()
            for denial in denials:
                with self.subTest(relative=relative, denial=denial):
                    self.assertIn(denial, normalized)

        positive_grant = re.compile(
            r"(?<!\bno )(?<!\bnot )(?<!\bnever )\bn8n(?:\s+workflows?)?\s+"
            r"(?:(?:may|can|will|must)\s+|is\s+(?:authorized|allowed|permitted)\s+to\s+)?"
            r"(?:own|control|confirm|verify|decide|approve|set|change|mutate|write(?:\s+to)?)\b"
            r"[^.]{0,160}\b(?:lead(?:\s+acceptance)?|booking(?:\s+(?:confirmation|state))?|"
            r"reservation(?:\s+confirmation)?|availability|inventory|payment(?:\s+(?:verification|state|truth))?|"
            r"refund(?:\s+(?:result|truth))?|permissions?|room\s+overlap|live-call\s+decisions?)\b",
            flags=re.IGNORECASE,
        )
        for relative, document in documents.items():
            normalized = " ".join(document.split())
            with self.subTest(relative=relative):
                self.assertIsNone(positive_grant.search(normalized))

    def test_n8n_activation_requires_hardening_and_restore_evidence(self) -> None:
        n8n = (ROOT / "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md").read_text(
            encoding="utf-8"
        )
        credentials = (
            ROOT / "docs/05-automation-messaging/N8N_CREDENTIAL_AND_LICENSE_POLICY.md"
        ).read_text(encoding="utf-8")
        normalized_n8n = " ".join(n8n.split())
        for control in (
            "network and admin isolation",
            "MFA or SSO where supported",
            "node and plugin allowlist",
            "community nodes",
            "workflow version",
            "signature or integrity",
            "execution-data redaction and retention",
            "egress allowlist",
            "sanitized authenticated inputs",
        ):
            self.assertIn(control, normalized_n8n)
        for control in ("encryption-key backup", "recovery", "restore drill"):
            self.assertIn(control, credentials)
        self.assertIn("`EVID-M15-N8N-HARDENING`: `planned`", n8n)
        self.assertIn("`LEGAL-M15-N8N-LICENSE`: `unresolved`", credentials)

    def test_workers_reauthorize_minimal_tenant_bound_replay(self) -> None:
        jobs = (ROOT / "docs/05-automation-messaging/BACKGROUND_JOBS.md").read_text(
            encoding="utf-8"
        )
        queue = (ROOT / "docs/05-automation-messaging/QUEUE_RETRY_AND_DLQ_POLICY.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("reauthorize at execution time", jobs)
        self.assertIn("minimum tenant-bound references", queue)
        self.assertIn("never secrets", queue)
        self.assertIn("fail closed", queue)
        self.assertIn("funding or evidence changes", queue)
        self.assertIn("Redis remains non-authoritative", queue)

    def test_environment_progression_and_data_boundaries_are_explicit(self) -> None:
        env = (ROOT / "docs/07-engineering/ENVIRONMENT_SETUP.md").read_text(encoding="utf-8")
        for name in (
            "Local",
            "CI",
            "Preview",
            "Pre-revenue public",
            "Customer-funded staging",
            "Paid supervised pilot",
            "Revenue scale",
        ):
            self.assertIn(name, env)
        self.assertIn("no production secrets", env)
        self.assertIn("no guest or hotel-operational data", env)

    def test_live_data_requires_backup_voice_isolation_and_funding(self) -> None:
        infra = (ROOT / "docs/07-engineering/DEPLOYMENT_AND_INFRASTRUCTURE.md").read_text(
            encoding="utf-8"
        )
        finops = (ROOT / "docs/07-engineering/FINOPS_AND_COST_CONTROLS.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("managed PostgreSQL", infra)
        self.assertIn("point-in-time recovery", infra)
        self.assertIn("independently controllable voice worker", infra)
        self.assertIn("compact first-pilot compute", infra)
        self.assertIn("Celery worker and Beat as separate processes", infra)
        self.assertIn("125% of the P90 30-day", finops)
        self.assertIn("active calls are never cut", finops)
        for field in (
            "activation owner",
            "INR cap",
            "expiry date",
            "quota alert",
            "shutoff/fallback",
        ):
            self.assertIn(field, finops)

    def test_each_milestone_owns_proportional_controls(self) -> None:
        dod = (ROOT / "docs/07-engineering/DEFINITION_OF_DONE.md").read_text(encoding="utf-8")
        for control in (
            "Security",
            "Privacy",
            "Tenant isolation",
            "Metering",
            "Observability",
            "Accessibility",
            "Rollback",
            "Evidence",
        ):
            self.assertIn(control, dod)

    def test_security_authorities_cover_tenant_incident_and_key_boundaries(self) -> None:
        architecture = (ROOT / "docs/06-security/SECURITY_ARCHITECTURE.md").read_text(
            encoding="utf-8"
        )
        tenancy = (ROOT / "docs/03-architecture/MULTI_TENANCY_AND_RBAC.md").read_text(
            encoding="utf-8"
        )
        incident = (ROOT / "docs/06-security/INCIDENT_RESPONSE.md").read_text(encoding="utf-8")
        keys = (ROOT / "docs/06-security/ACCESS_REVIEW_AND_KEY_ROTATION.md").read_text(
            encoding="utf-8"
        )
        for control in (
            "RLS",
            "object-storage isolation",
            "cross-tenant denial",
            "time-bounded support access",
            "separation of duties",
        ):
            self.assertIn(control, architecture + tenancy)
        for trigger in (
            "webhook replay",
            "prompt leakage",
            "cost abuse",
            "CI or supply-chain compromise",
            "n8n tampering",
            "telemetry compromise",
            "backup compromise",
        ):
            self.assertIn(trigger, incident)
        for control in (
            "rotation drill",
            "credential-compromise",
            "rollback",
            "evidence preservation",
        ):
            self.assertIn(control, keys + incident)

    def test_release_supply_chain_is_fail_closed_and_auditable(self) -> None:
        ci = (ROOT / "docs/07-engineering/CI_CD.md").read_text(encoding="utf-8")
        dependency = (ROOT / "docs/07-engineering/DEPENDENCY_AND_VERSION_POLICY.md").read_text(
            encoding="utf-8"
        )
        release = (ROOT / "docs/07-engineering/RELEASE_PROCESS.md").read_text(encoding="utf-8")
        combined = ci + dependency + release
        for control in (
            "immutable commit or digest",
            "least-privilege GITHUB_TOKEN",
            "untrusted fork",
            "cache poisoning",
            "SBOM",
            "provenance",
            "artifact checksum",
            "signature or attestation",
            "vulnerability remediation",
            "time-bounded risk exception",
        ):
            self.assertIn(control, combined)
        self.assertIn("`QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`", combined)

    def test_teammate_prs_secrets_and_onedrive_are_treated_as_untrusted(self) -> None:
        ci = (ROOT / "docs/07-engineering/CI_CD.md").read_text(encoding="utf-8")
        incident = (ROOT / "docs/06-security/INCIDENT_RESPONSE.md").read_text(encoding="utf-8")
        env = (ROOT / "docs/07-engineering/ENVIRONMENT_SETUP.md").read_text(encoding="utf-8")
        self.assertIn("every pull request is untrusted", ci)
        self.assertIn("same-repository teammate branch", ci)
        self.assertIn("revoke and rotate first", incident)
        self.assertIn("deleting the file or commit is not remediation", incident)
        self.assertIn("OneDrive-synced repository", env)
        self.assertIn("no production secrets or real guest data", env)

    def test_sensitive_actions_require_step_up_and_complete_tenant_scoping(self) -> None:
        tenancy = (ROOT / "docs/03-architecture/MULTI_TENANCY_AND_RBAC.md").read_text(
            encoding="utf-8"
        )
        for surface in (
            "Redis",
            "queue",
            "outbox",
            "inbox",
            "DLQ",
            "export",
            "feature flag",
            "provider",
            "storage",
            "support",
        ):
            self.assertIn(surface, tenancy)
        self.assertIn("recent step-up authentication", tenancy)

    def test_pilot_plan_keeps_m17_and_m18_as_separate_cohorts(self) -> None:
        pilot = (ROOT / "docs/08-roadmap/PILOT_PLAN.md").read_text(encoding="utf-8")
        m17 = pilot.split("## Milestone 17", maxsplit=1)[1].split("## Milestone 18", maxsplit=1)[0]
        m18 = pilot.split("## Milestone 18", maxsplit=1)[1]
        m17 = re.sub(r"\s+", " ", m17)
        m18 = re.sub(r"\s+", " ", m18)

        for value in ("one paid property", "14 days", "150 included live AI minutes"):
            self.assertIn(value, m17)
        for stage in ("staff test", "shadow/after-hours", "supervised"):
            self.assertIn(stage, m17)
        for value in (
            "2-3 same-wedge properties",
            "500–1,000 funded minutes",
            "at least two renewals",
            "4/5",
        ):
            self.assertIn(value, m18)
        self.assertIn("every property", m18)
        self.assertIn("non-negative contribution", m18)
        self.assertIn("frozen minimum sample", m18)
        self.assertIn("`EVID-M17-PAID-SUPERVISED-PILOT`", m17)
        self.assertIn("`EVID-M18-COMMERCIAL-VALIDATION`", m18)
        self.assertIn("Every early call is reviewed", m17)
        for stop_condition in (
            "wrong confirmed booking",
            "confirmed allocation overlap",
            "unverified payment confirmation",
            "tenant or security incident",
            "repeated hallucination",
            "stale inventory",
            "silent transfer loss",
            "unsafe latency or voice",
            "provider outage without an accepted fallback",
            "exceeded budget or quota",
            "support overload",
        ):
            self.assertIn(stop_condition, m17)

    def test_go_live_requires_distinct_current_acceptances_and_safe_inventory(self) -> None:
        checklist = (ROOT / "docs/08-roadmap/GO_LIVE_CHECKLIST.md").read_text(encoding="utf-8")
        checklist = re.sub(r"\s+", " ", checklist)
        for decision_id in (
            "HUM-M16-SECURITY-ACCEPTANCE",
            "HUM-M16-GO-LIVE",
        ):
            self.assertIn(f"`{decision_id}`", checklist)
        self.assertIn("distinct", checklist)
        self.assertIn("current and accepted", checklist)
        self.assertIn("two additional qualified design-partner candidates", checklist)
        self.assertIn("eligible pilot candidate", checklist)
        for control in (
            "executed paid-pilot order",
            "Cleared eligible funding",
            "Property-owned merchant verification",
            "Recording/privacy setup",
        ):
            self.assertIn(control, checklist)
        for arrangement in (
            "StayZa authoritative",
            "Transactional integration",
            "Reconciliation/manual approval",
            "Dedicated pilot inventory",
        ):
            self.assertIn(arrangement, checklist)
        self.assertIn("permanently `PENDING_APPROVAL`", checklist)
        self.assertIn("named property staff", checklist)
        self.assertIn("separate from the guest payment merchant", checklist)
        self.assertIn("verified settlement", checklist)

    def test_final_decision_register_has_only_authoritative_open_decisions(self) -> None:
        register = (ROOT / "docs/08-roadmap/FINAL_HUMAN_DECISION_REGISTER.md").read_text(
            encoding="utf-8"
        )
        required_columns = [
            "Decision ID",
            "Owner",
            "Approver",
            "Status",
            "Due date or milestone boundary",
            "Evidence",
            "Expiry/revalidation",
            "Blocked milestones",
            "Rollback consequence",
            "Decision wording",
        ]
        parent_header, parent_rows = self._table_rows(register, "Parent decisions")
        provider_header, provider_rows = self._table_rows(
            register, "Provider eligibility instances"
        )
        self.assertEqual(parent_header, required_columns)
        self.assertEqual(provider_header, required_columns)

        expected_parents = {
            "HUM-M1-ACCESSIBILITY",
            "COM-M2-ICP",
            "COM-M2-LOI",
            "CR-0004",
            "COM-D-FUNDS",
            "LEGAL-D-ACTIVATION",
            "PROVIDER-D-ELIGIBILITY",
            "LEGAL-M15-N8N-LICENSE",
            "HUM-M16-SECURITY-ACCEPTANCE",
            "HUM-M16-GO-LIVE",
        }
        expected_provider_instances = {
            "PROVIDER-D-ELIGIBILITY:telephony-transfer",
            "PROVIDER-D-ELIGIBILITY:streaming-stt",
            "PROVIDER-D-ELIGIBILITY:exact-id-llm",
            "PROVIDER-D-ELIGIBILITY:streaming-tts",
            "PROVIDER-D-ELIGIBILITY:whatsapp",
            "PROVIDER-D-ELIGIBILITY:property-payment",
        }
        self.assertEqual({row["Decision ID"] for row in parent_rows}, expected_parents)
        self.assertEqual({row["Decision ID"] for row in provider_rows}, expected_provider_instances)
        status_by_id = {row["Decision ID"]: row["Status"] for row in [*parent_rows, *provider_rows]}
        cr_match = re.search(r"(?m)^- Status: `([^`]+)`$", CR0004_PATH.read_text(encoding="utf-8"))
        self.assertIsNotNone(cr_match)
        cr_status = cr_match.group(1)  # type: ignore[union-attr]
        self.assertIn(cr_status, {"Accepted", "Implemented"})
        self.assertEqual(status_by_id["HUM-M1-ACCESSIBILITY"], "accepted")
        self.assertEqual(
            status_by_id["CR-0004"],
            "pending_evidence" if cr_status == "Accepted" else "accepted",
        )
        self.assertTrue(
            all(
                status == "unresolved"
                for decision_id, status in status_by_id.items()
                if decision_id not in {"HUM-M1-ACCESSIBILITY", "CR-0004"}
            )
        )
        for row in [*parent_rows, *provider_rows]:
            for column in required_columns[1:]:
                self.assertTrue(row[column], f"{row['Decision ID']} has no {column}")
        accessibility = next(
            row for row in parent_rows if row["Decision ID"] == "HUM-M1-ACCESSIBILITY"
        )
        self.assertIn("i accept milestone 1", accessibility["Evidence"])
        self.assertIn("i accept it and i tested it also", accessibility["Evidence"])
        self.assertIn("No route-level observations", accessibility["Decision wording"])
        self.assertIn("does not accept M2", accessibility["Decision wording"])

        security = next(
            row for row in parent_rows if row["Decision ID"] == "HUM-M16-SECURITY-ACCEPTANCE"
        )
        for evidence_id in (
            "EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "EVID-M16-DAST-API-SECURITY",
            "EVID-M16-CI-TRUST-BOUNDARY",
            "EVID-M16-UPLOAD-MALWARE-REVALIDATION",
            "EVID-M16-RISK-ACCEPTANCE",
        ):
            self.assertIn(evidence_id, security["Evidence"])
        self.assertIn("does not block M16 acceptance", security["Blocked milestones"])

    def test_m16_readiness_dossier_cannot_claim_a_pass(self) -> None:
        dossier = (ROOT / "docs/08-roadmap/PRODUCTION_READINESS_REVIEW.md").read_text(
            encoding="utf-8"
        )
        for gate_id in (
            "QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "QG-M16-INTEGRATED-LOAD",
            "QG-M16-RESTORE-OPERATIONS",
            "QG-M16-ACCESSIBILITY-CLIENTS",
            "QG-M16-DECISION-SEPARATION",
        ):
            self.assertIn(f"`{gate_id}`", dossier)
        for evidence_id in (
            "EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "EVID-M16-DAST-API-SECURITY",
            "EVID-M16-CI-TRUST-BOUNDARY",
            "EVID-M16-UPLOAD-MALWARE-REVALIDATION",
            "EVID-M16-RISK-ACCEPTANCE",
        ):
            self.assertIn(f"`{evidence_id}`", dossier)
        self.assertIn("Current result: `blocked / not assessed`", dossier)
        self.assertIn("No M16 gate currently passes", dossier)
        self.assertNotRegex(dossier, r"(?im)^Current result:\s*`?pass(?:ed)?`?")

        gate_header, gate_rows = self._table_rows(dossier, "Gate summary")
        self.assertEqual(
            gate_header,
            ["Gate ID", "Required result", "Current result", "Blocking behavior"],
        )
        for row in gate_rows:
            self.assertEqual(row["Current result"], "blocked / not assessed")
            self.assertIn("M16 acceptance", row["Blocking behavior"])

        assurance_header, assurance_rows = self._table_rows(dossier, "Exact M16 assurance matrix")
        self.assertEqual(
            assurance_header,
            [
                "Assurance row",
                "Required planned proof and blocking behavior",
                "Owning fixed evidence",
                "Current result",
            ],
        )
        self.assertEqual(
            {row["Assurance row"] for row in assurance_rows},
            {
                "Dependency security",
                "Secret security",
                "SAST",
                "DAST",
                "API security",
                "Container security",
                "IaC security",
                "SBOM",
                "Dependency provenance",
                "Artifact checksum",
                "Artifact signature",
                "Artifact attestation",
                "CI trust boundary",
                "CI cache poisoning",
                "Controlled-import malware revalidation",
                "Webhook security",
                "SSRF security",
                "Replay abuse",
                "Prompt leakage",
                "Quota abuse",
                "Insider abuse",
                "Supply-chain abuse",
                "n8n tampering",
                "Telemetry compromise",
                "Backup compromise",
                "Residual-risk acceptance",
            },
        )
        self.assertTrue(
            all(row["Current result"] == "blocked / not assessed" for row in assurance_rows)
        )

    def test_scaling_caps_and_thresholds_are_exact_and_frozen(self) -> None:
        scaling = (ROOT / "docs/08-roadmap/SCALING_TRIGGER_MATRIX.md").read_text(encoding="utf-8")
        for boundary, cap in (
            ("Before M19 acceptance", "at most 3 active properties"),
            ("After M19 acceptance", "at most 5 active properties"),
            ("After M20 acceptance", "at most 10 active properties"),
            ("After M21 acceptance", "at most 20 active properties"),
        ):
            self.assertIn(boundary, scaling)
            self.assertIn(cap, scaling)
        self.assertIn("strictly below 60%", scaling)
        self.assertIn("strictly greater than zero", scaling)
        self.assertIn("two consecutive green weeks", scaling)
        self.assertIn("frozen before observation", scaling)
        self.assertIn("Do not make speculative infrastructure or provider expansion", scaling)
        self.assertNotRegex(scaling, r"(?i)(?:>=|at least|greater than)\s*60%")

    def test_future_work_uses_one_module_and_the_exact_m22_cycle(self) -> None:
        future = "\n".join(
            (ROOT / relative).read_text(encoding="utf-8")
            for relative in (
                "docs/12-future/README.md",
                "docs/12-future/FUTURE_IMPLEMENTATION_SEQUENCE.md",
                "docs/12-future/PMS_OTA_INTEGRATION_SPEC.md",
            )
        )
        ordered_steps = (
            "discovery and willingness-to-pay",
            "scope and non-goals",
            "architecture and security",
            "simulator vertical slice",
            "funding gate",
            "paid supervised pilot",
            "evidence-controlled scale",
        )
        positions = [future.index(step) for step in ordered_steps]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("one module at a time", future)
        self.assertIn("narrow inventory-truth exception", future)
        self.assertIn("separately reviewed", future)
        self.assertIn("does not activate broad PMS/OTA integration", future)

    def test_quality_matrix_freezes_stable_ids_and_inherited_numeric_gates(self) -> None:
        matrix = (ROOT / "QUALITY_GATE_MATRIX.md").read_text(encoding="utf-8")
        header, rows = self._table_rows(matrix, "Frozen quality gates")
        self.assertEqual(
            header,
            [
                "Gate ID",
                "Comparator",
                "Threshold",
                "Minimum sample",
                "Required evidence",
                "Source",
                "Owner",
                "Applicability",
                "Expiry/revalidation",
                "Blocked on failure",
            ],
        )
        gate_ids = [row["Gate ID"].strip("`") for row in rows]
        self.assertEqual(len(gate_ids), len(set(gate_ids)))
        self.assertTrue(all(re.fullmatch(r"QG-[A-Z0-9-]+", gate_id) for gate_id in gate_ids))
        for row in rows:
            if row["Gate ID"].startswith("`QG-M16-"):
                self.assertIn("M16 acceptance", row["Blocked on failure"])
        for required in (
            "QG-M03-IMPORT-MALWARE-SAFETY",
            "QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "QG-M16-INTEGRATED-LOAD",
            "QG-M19-VOICE-UTILIZATION",
            "QG-M19-CONTRIBUTION-SUPPORT",
            "QG-INHERITED-API-AVAILABILITY",
            "QG-INHERITED-DASHBOARD-AVAILABILITY",
            "QG-INHERITED-VOICE-ANSWERING-AVAILABILITY",
            "QG-INHERITED-BACKUP-RPO",
            "QG-INHERITED-RESTORE-RTO",
        ):
            self.assertIn(required, gate_ids)
        for value in (
            "99%",
            "zero incorrect confirmed bookings",
            "zero allocation overlap",
            "zero unverified payment",
            "zero unauthorized refund",
            "zero direct LLM inventory mutation",
            "500 utterances",
            "100 complete booking conversations",
            "20 native reviewers",
            "4.3/5",
            "1.2 seconds",
            "2.5 seconds",
            "20 concurrent synthetic",
            "99.9% monthly",
            "99.5% monthly",
            "15 minutes",
            "4 hours",
            "70% / 85% / 100%",
            "95%",
            "50 controlled attempts",
            "zero silent loss",
        ):
            self.assertIn(value, matrix)

        governance_header, governance_rows = self._table_rows(matrix, "Gate governance")
        self.assertEqual(
            governance_header,
            ["Gate scope", "Owner", "Applicability", "Expiry/revalidation"],
        )
        self.assertGreaterEqual(len(governance_rows), 15)
        for row in governance_rows:
            for field in governance_header:
                self.assertTrue(row[field], f"Gate governance row has no {field}")

    def test_templates_separate_report_execution_from_evidence_state(self) -> None:
        templates = "\n".join(
            (ROOT / relative).read_text(encoding="utf-8")
            for relative in (
                "docs/10-templates/STATUS_TEMPLATE.md",
                "docs/10-templates/TEST_REPORT_TEMPLATE.md",
                "docs/10-templates/PILOT_REPORT_TEMPLATE.md",
                "docs/10-templates/PROVIDER_BENCHMARK_TEMPLATE.md",
            )
        )
        for field in (
            "Environment",
            "Data class",
            "Provider",
            "Spend",
            "Gate ID",
            "Evidence ID",
            "Threshold",
            "Deviation",
            "Approver",
        ):
            self.assertIn(field, templates)
        for evidence_state in ("verified", "pending-human", "planned"):
            self.assertIn(evidence_state, templates)
        self.assertIn("not-run", templates)
        self.assertIn("blocked", templates)
        self.assertIn("report execution states", templates)
        self.assertIn("must not be indexed as evidence states", templates)

    def test_planning_contract_preserves_active_status_and_hard_stops(self) -> None:
        prompt = (ROOT / "docs/09-prompts/MILESTONE_PLANNING_PROMPT.md").read_text(encoding="utf-8")
        plans = (ROOT / "docs/implementation/plans/README.md").read_text(encoding="utf-8")
        for requirement in (
            "one approved milestone at a time",
            "tests first",
            "environment, provider, data class, and spend boundary",
            "evidence state",
            "rollback",
            "hard stop",
        ):
            self.assertIn(requirement, prompt)
        precedence = (
            "Safety, legal, privacy, tenant isolation, booking integrity, and payment integrity",
            "The Master Product and Development Bible",
            "Approved ADRs",
            "Approved specification supplements",
            "Approved change requests",
            "active repository-specific milestone plan",
            "Other focused specifications",
            "Implemented tests and code",
            "Mockups and exploratory notes",
        )
        positions = [prompt.index(item) for item in precedence]
        self.assertEqual(positions, sorted(positions))
        normalized_plans = " ".join(plans.split())
        self.assertIn(
            "Milestone 1 and `HUM-M1-ACCESSIBILITY` are accepted",
            normalized_plans,
        )
        self.assertIn("Milestone 2 remains planned and unaccepted", normalized_plans)
        self.assertIn("dependency-driven", plans)

    def test_task10_docs_have_no_placeholder_or_completion_claims(self) -> None:
        targets = (
            "docs/08-roadmap/PILOT_PLAN.md",
            "docs/08-roadmap/PRODUCTION_READINESS_REVIEW.md",
            "docs/08-roadmap/GO_LIVE_CHECKLIST.md",
            "docs/08-roadmap/SCALING_TRIGGER_MATRIX.md",
            "docs/08-roadmap/CUSTOMER_ONBOARDING_AND_SUCCESS_PLAYBOOK.md",
            "docs/08-roadmap/POST_LAUNCH_OPERATIONS.md",
            "docs/08-roadmap/FINAL_HUMAN_DECISION_REGISTER.md",
            "docs/12-future/README.md",
            "docs/12-future/FUTURE_IMPLEMENTATION_SEQUENCE.md",
            "docs/12-future/PMS_OTA_INTEGRATION_SPEC.md",
            "docs/09-prompts/MILESTONE_PLANNING_PROMPT.md",
            "docs/10-templates/STATUS_TEMPLATE.md",
            "docs/10-templates/TEST_REPORT_TEMPLATE.md",
            "docs/10-templates/PILOT_REPORT_TEMPLATE.md",
            "docs/10-templates/PROVIDER_BENCHMARK_TEMPLATE.md",
            "docs/implementation/plans/README.md",
            "QUALITY_GATE_MATRIX.md",
        )
        for relative in targets:
            document = (ROOT / relative).read_text(encoding="utf-8")
            with self.subTest(relative=relative):
                self.assertNotRegex(document, r"(?i)\b(?:TODO|TBD|FIXME)\b")
                self.assertNotIn("M1 accepted", document)
                self.assertNotIn("M2 started", document)

    def test_current_status_accepts_milestone_one_but_not_milestone_two(self) -> None:
        status = (ROOT / "docs/implementation/status.md").read_text(encoding="utf-8")
        baseline = (ROOT / "docs/00-governance/EXECUTION_BASELINE.md").read_text(encoding="utf-8")
        self.assertIn(
            "Revenue-gated roadmap baseline: awaiting final responsible-human acceptance",
            status,
        )
        normalized_status = " ".join(status.split())
        normalized_baseline = " ".join(baseline.split())
        self.assertIn("Milestone 1 and `HUM-M1-ACCESSIBILITY` are accepted", normalized_status)
        self.assertIn("Milestone 2 remains **NOT ACCEPTED**", normalized_status)
        self.assertIn(
            "A pre-revenue public-marketing showcase is authorized and deployed",
            normalized_baseline,
        )
        self.assertIn("not a hotel-product production deployment", normalized_baseline)
        self.assertIn("final product go-live still requires", normalized_baseline)

    def test_redesign_candidate_report_has_required_sections_and_pending_decision(
        self,
    ) -> None:
        report = (ROOT / "docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md").read_text(
            encoding="utf-8"
        )
        for heading in (
            "## Scope",
            "## Authority and approvals",
            "## Commands and outcomes",
            "## M0/M1 preservation",
            "## Known pending gates",
            "## Rollback set",
            "## Reviewer decision",
        ):
            self.assertIn(heading, report)
        self.assertIn("Pending final responsible-human acceptance", report)

    def test_milestone_two_candidate_runtime_fails_closed_while_milestone_two_is_unaccepted(
        self,
    ) -> None:
        roadmap = json.loads((ROOT / "machine/roadmap.json").read_text(encoding="utf-8"))
        milestones = {item["stable_id"]: item for item in roadmap["milestones"]}
        self.assertEqual(milestones["M01"]["status"], "accepted")
        self.assertEqual(milestones["M02"]["status"], "planned")

        candidate_paths = (
            ROOT / "services/backend/src/stayza/leads",
            ROOT / "services/backend/alembic/versions/0006_business_leads.py",
        )
        for path in candidate_paths:
            with self.subTest(path=path.relative_to(ROOT).as_posix()):
                self.assertTrue(path.exists())

        config = (ROOT / "services/backend/src/stayza/config.py").read_text(encoding="utf-8")
        service = (ROOT / "services/backend/src/stayza/leads/service.py").read_text(
            encoding="utf-8"
        )
        router = (ROOT / "services/backend/src/stayza/leads/router.py").read_text(encoding="utf-8")
        self.assertIn("public_lead_intake_enabled: bool = False", config)
        self.assertIn("public_lead_operational_ready: bool = False", config)
        self.assertIn("not self._settings.public_lead_intake_ready", service)
        self.assertNotIn("n8n", service.casefold())
        self.assertNotIn("n8n", router.casefold())


if __name__ == "__main__":
    unittest.main()
