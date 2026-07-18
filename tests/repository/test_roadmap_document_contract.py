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

    def test_historical_milestone_status_is_not_rewritten(self) -> None:
        status = (ROOT / "docs/implementation/status.md").read_text(encoding="utf-8")
        self.assertIn("Milestone 1 acceptance is pending", status)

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


if __name__ == "__main__":
    unittest.main()
