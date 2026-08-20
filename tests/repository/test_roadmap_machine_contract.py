from __future__ import annotations

import copy
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest
from datetime import date, timedelta

from jsonschema import Draft202012Validator

from scripts.roadmap_contract import (
    collect_roadmap_errors,
    parse_milestone_contract,
    validate_documents,
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
CR0004_PATH = (
    ROOT / "docs/00-governance/change-requests/CR-0004-assumption-gated-m03-preparation.md"
)
SCHEMA_NAMES = ("roadmap", "quality-gates", "human-decisions", "evidence-index")
EXPECTED_DECISION_IDS = {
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
EXPECTED_PROVIDER_INSTANCE_IDS = {
    "PROVIDER-D-ELIGIBILITY:telephony-transfer",
    "PROVIDER-D-ELIGIBILITY:streaming-stt",
    "PROVIDER-D-ELIGIBILITY:exact-id-llm",
    "PROVIDER-D-ELIGIBILITY:streaming-tts",
    "PROVIDER-D-ELIGIBILITY:whatsapp",
    "PROVIDER-D-ELIGIBILITY:property-payment",
}
EXPECTED_RESERVATION_STATES = [
    "ENQUIRY",
    "QUOTED",
    "HELD",
    "PENDING_APPROVAL",
    "PAYMENT_PENDING",
    "CONFIRMED",
    "CHECKED_IN",
    "CHECKED_OUT",
    "CANCELLED",
    "NO_SHOW",
    "EXPIRED",
    "REJECTED",
]
EXPECTED_PAYMENT_STATES = [
    "CREATED",
    "PENDING",
    "AUTHORIZED",
    "CAPTURED",
    "FAILED",
    "EXPIRED",
    "PARTIALLY_REFUNDED",
    "REFUNDED",
    "DISPUTED",
]
EXPECTED_CALL_STATES = [
    "RINGING",
    "CONNECTED",
    "ACTIVE_AI",
    "HANDOFF_REQUESTED",
    "TRANSFERRED",
    "COMPLETED",
    "FAILED",
    "ABANDONED",
]
EXPECTED_SECURITY_EVIDENCE_IDS = {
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
}


def cr0004_lifecycle() -> tuple[str, date | None]:
    content = CR0004_PATH.read_text(encoding="utf-8")
    match = re.search(r"(?m)^- Status: `([^`]+)`$", content)
    if match is None or match.group(1) not in {"Accepted", "Implemented"}:
        raise AssertionError("CR-0004 must be coherently Accepted or Implemented")
    implementation_match = re.search(r"(?m)^- Implementation date: (.+)$", content)
    if implementation_match is None:
        raise AssertionError("CR-0004 must record an implementation date field")
    if match.group(1) == "Accepted":
        if implementation_match.group(1) != "Not recorded":
            raise AssertionError("Accepted CR-0004 must not claim an implementation date")
        return match.group(1), None
    try:
        implementation_date = date.fromisoformat(implementation_match.group(1))
    except ValueError as error:
        raise AssertionError("Implemented CR-0004 requires an ISO implementation date") from error
    return match.group(1), implementation_date


def load_schemas() -> dict[str, object]:
    return {
        name: json.loads((ROOT / f"machine/{name}.schema.json").read_text(encoding="utf-8"))
        for name in SCHEMA_NAMES
    }


def valid_bundle() -> tuple[dict[str, object], ...]:
    milestone = {
        "stable_id": "M00",
        "title": "Foundation",
        "stage": "A",
        "status": "accepted",
        "type": "foundation",
        "critical_path": True,
        "environment": "local",
        "provider_mode": "none",
        "spend_class": "zero_recurring",
        "funding_gate": None,
        "required_dependencies": [],
        "optional_dependencies": [],
        "scope": ["Foundation"],
        "non_goals": ["Production deployment"],
        "security_privacy_tenant_impact": ["Synthetic data only"],
        "human_external_decisions": [],
        "quantitative_exit_gates": ["QG-FOUNDATION"],
        "evidence_ids": ["EVID-M00"],
        "rollback_disable_path": "Revert the foundation change.",
        "owner": "Engineering owner",
        "reviewers": ["Product owner"],
        "structured_tables": [],
    }
    roadmap = {
        "schema_version": "2.0.0",
        "as_of_date": "2026-07-18",
        "stages": [{"id": "A", "title": "Foundation", "order": 1}],
        "milestones": [milestone],
    }
    quality = {
        "schema_version": "2.0.0",
        "as_of_date": "2026-07-18",
        "gates": [
            {
                "id": "QG-FOUNDATION",
                "status": "inherited_authoritative",
                "metric": "Foundation acceptance",
                "comparator": "eq",
                "threshold": {"value": 1, "unit": "boolean"},
                "minimum_sample": [
                    {
                        "measure": "acceptance checks",
                        "comparator": "gte",
                        "value": 1,
                        "unit": "checks",
                        "strata": [],
                    }
                ],
                "strata": [],
                "applicability": ["M00"],
                "source": "M00 contract",
                "owner": "Engineering owner",
                "blocking_behavior": "Block acceptance.",
                "evidence_ids": ["EVID-M00"],
                "revalidation_trigger": "M00 authority change",
            }
        ],
    }
    decisions = {
        "schema_version": "2.0.0",
        "as_of_date": "2026-07-18",
        "decisions": [],
    }
    evidence = {
        "schema_version": "2.0.0",
        "as_of_date": "2026-07-18",
        "evidence": [
            {
                "id": "EVID-M00",
                "status": "verified",
                "path": "docs/implementation/evidence/milestone-00/ACCEPTANCE_REPORT.md",
                "sha256": "0" * 64,
                "source": "M00 acceptance",
                "verified_at": "2026-07-14",
                "verified_by": "Project owner",
                "owner": "Engineering owner",
                "expires_at": None,
                "current_as_of": "2026-07-18",
                "revalidation_triggers": ["M00 authority change"],
                "rollback_disable_consequence": "Block M00 acceptance.",
                "status_reason": None,
                "superseded_by": None,
                "milestone_ids": ["M00"],
                "gate_ids": ["QG-FOUNDATION"],
                "decision_ids": [],
            }
        ],
    }
    return roadmap, quality, decisions, evidence


def decision_record(
    decision_id: str = "HUM-APPROVAL",
    *,
    evidence_ids: list[str] | None = None,
    blocked_milestones: list[str] | None = None,
    expires_at: str | None = None,
    security_review: dict[str, object] | None = None,
    instances: list[dict[str, object]] | None = None,
) -> dict[str, object]:
    return {
        "id": decision_id,
        "scope": "Activation",
        "status": "accepted",
        "owner": "Owner",
        "approver_role": "Project owner",
        "evidence_ids": ["EVID-M00"] if evidence_ids is None else evidence_ids,
        "blocked_milestones": [] if blocked_milestones is None else blocked_milestones,
        "decision_wording": "Approve activation.",
        "rollback_consequence": "Disable activation.",
        "revalidation_triggers": ["Material change"],
        "expires_at": expires_at,
        "due_date": None,
        "due_boundary": "Before milestone acceptance",
        "security_review": security_review,
        "instances": [] if instances is None else instances,
    }


def security_review() -> dict[str, object]:
    return {
        "residual_risks": [
            {
                "id": "RISK-ONE",
                "severity": "high",
                "description": "Residual risk.",
                "owner": "Security owner",
                "disposition": "time_bounded_acceptance",
                "evidence_ids": ["EVID-M00"],
                "expires_at": "2026-07-19",
                "revalidation_triggers": ["Threat model change"],
                "disable_consequence": "Disable the affected surface.",
            }
        ],
        "compensating_controls": [
            {
                "id": "CTRL-ONE",
                "description": "Compensating control.",
                "owner": "Security owner",
                "status": "verified",
                "evidence_ids": ["EVID-M00"],
                "expires_at": None,
                "revalidation_triggers": ["Control change"],
                "disable_consequence": "Disable the affected surface.",
            }
        ],
        "exceptions": [
            {
                "id": "EXC-ONE",
                "scope": "Exact reviewed scope",
                "rationale": "Time-bounded exception.",
                "owner": "Security owner",
                "approver": "Project owner",
                "evidence_ids": ["EVID-M00"],
                "expires_at": "2026-07-19",
                "revalidation_triggers": ["Exception scope change"],
                "disable_consequence": "Disable the exception.",
            }
        ],
    }


class RoadmapMachineContractTest(unittest.TestCase):
    def validate(self, bundle: tuple[dict[str, object], ...]) -> list[str]:
        return validate_documents(
            bundle[0],
            load_schemas(),
            bundle[1],
            bundle[2],
            bundle[3],
            as_of_date=date(2026, 7, 18),
        )

    def write_catalogs(self, root: pathlib.Path, bundle: tuple[dict[str, object], ...]) -> None:
        machine = root / "machine"
        machine.mkdir(parents=True, exist_ok=True)
        for name, schema in load_schemas().items():
            (machine / f"{name}.schema.json").write_text(json.dumps(schema), encoding="utf-8")
        for name, document in zip(SCHEMA_NAMES, bundle, strict=True):
            (machine / f"{name}.json").write_text(json.dumps(document), encoding="utf-8")

    def initialize_git(self, root: pathlib.Path, *tracked_paths: str) -> None:
        git_executable = shutil.which("git")
        if git_executable is None:
            self.fail("git is required for evidence tracking tests")
        subprocess.run(
            [git_executable, "init", "--quiet"],
            cwd=root,
            check=True,
            capture_output=True,
            timeout=10,
        )
        if tracked_paths:
            subprocess.run(
                [git_executable, "add", "--", *tracked_paths],
                cwd=root,
                check=True,
                capture_output=True,
                timeout=10,
            )

    def attach_decision(
        self,
        bundle: tuple[dict[str, object], ...],
        decision: dict[str, object],
        *,
        milestone_id: str | None = "M00",
    ) -> None:
        bundle[2]["decisions"].append(decision)  # type: ignore[union-attr]
        decision_id = str(decision["id"])
        if milestone_id is not None:
            bundle[0]["milestones"][0]["human_external_decisions"] = [decision_id]  # type: ignore[index]
            decision["blocked_milestones"] = [milestone_id]
        for evidence_id in decision["evidence_ids"]:  # type: ignore[union-attr]
            for record in bundle[3]["evidence"]:  # type: ignore[union-attr]
                if record["id"] == evidence_id:
                    record["decision_ids"] = [
                        *record["decision_ids"],  # type: ignore[misc]
                        decision_id,
                    ]

    def test_schemas_are_valid_draft_2020_12(self) -> None:
        for name, schema in load_schemas().items():
            with self.subTest(name=name):
                Draft202012Validator.check_schema(schema)

    def test_valid_bundle_passes_without_mutation(self) -> None:
        bundle = valid_bundle()
        before = copy.deepcopy(bundle)
        self.assertEqual(self.validate(bundle), [])
        self.assertEqual(bundle, before)

    def test_missing_field_and_nested_unknown_field_fail(self) -> None:
        bundle = valid_bundle()
        del bundle[0]["milestones"][0]["rollback_disable_path"]  # type: ignore[index]
        bundle[1]["gates"][0]["unexpected"] = True  # type: ignore[index]
        errors = self.validate(bundle)
        self.assertTrue(any("rollback_disable_path" in error for error in errors))
        self.assertTrue(any("unexpected" in error for error in errors))

    def test_accepted_milestone_and_decision_require_evidence(self) -> None:
        with self.subTest(record="milestone"):
            bundle = valid_bundle()
            bundle[0]["milestones"][0]["evidence_ids"] = []  # type: ignore[index]
            bundle[3]["evidence"][0]["milestone_ids"] = []  # type: ignore[index]
            errors = self.validate(bundle)
            self.assertTrue(
                any("M00" in error and "evidence" in error.lower() for error in errors), errors
            )

        with self.subTest(record="decision"):
            bundle = valid_bundle()
            decision = decision_record(evidence_ids=[])
            self.attach_decision(bundle, decision)
            errors = self.validate(bundle)
            self.assertTrue(
                any("HUM-APPROVAL" in error and "evidence" in error.lower() for error in errors),
                errors,
            )

    def test_m16_security_acceptance_requires_bounded_risk_and_nested_evidence(self) -> None:
        mutations = (
            ("residual risk expiry", "residual_risks", "expires_at", None),
            ("residual risk evidence", "residual_risks", "evidence_ids", []),
            ("control evidence", "compensating_controls", "evidence_ids", []),
            ("exception evidence", "exceptions", "evidence_ids", []),
        )
        for label, collection, field, value in mutations:
            with self.subTest(case=label):
                bundle = valid_bundle()
                review = security_review()
                review[collection][0][field] = value  # type: ignore[index]
                decision = decision_record("HUM-M16-SECURITY-ACCEPTANCE", security_review=review)
                self.attach_decision(bundle, decision)
                errors = self.validate(bundle)
                self.assertTrue(errors, label)
                self.assertTrue(
                    any(
                        field in error or "evidence" in error.lower() or "risk" in error.lower()
                        for error in errors
                    ),
                    errors,
                )

    def test_m16_nested_evidence_must_resolve_verified_and_current(self) -> None:
        for collection in ("residual_risks", "compensating_controls", "exceptions"):
            with self.subTest(collection=collection):
                bundle = valid_bundle()
                review = security_review()
                review[collection][0]["evidence_ids"] = ["EVID-MISSING"]  # type: ignore[index]
                decision = decision_record("HUM-M16-SECURITY-ACCEPTANCE", security_review=review)
                self.attach_decision(bundle, decision)
                errors = self.validate(bundle)
                self.assertTrue(any("EVID-MISSING" in error for error in errors), errors)

    def test_quality_gate_minimum_sample_is_nonempty_except_all(self) -> None:
        for comparator, threshold in (
            ("eq", {"value": 1, "unit": "boolean"}),
            (
                "range",
                {
                    "minimum": 1,
                    "maximum": 2,
                    "minimum_inclusive": True,
                    "maximum_inclusive": True,
                    "unit": "seconds",
                },
            ),
        ):
            with self.subTest(comparator=comparator):
                bundle = valid_bundle()
                gate = bundle[1]["gates"][0]  # type: ignore[index]
                gate["comparator"] = comparator
                gate["threshold"] = threshold
                gate["minimum_sample"] = []
                errors = self.validate(bundle)
                self.assertTrue(any("minimum_sample" in error for error in errors), errors)

        bundle = valid_bundle()
        gate = bundle[1]["gates"][0]  # type: ignore[index]
        gate["comparator"] = "all"
        gate["threshold"] = {"required_evidence_ids": ["EVID-M00"]}
        gate["minimum_sample"] = []
        self.assertEqual(self.validate(bundle), [])

        bundle = valid_bundle()
        gate = bundle[1]["gates"][0]  # type: ignore[index]
        gate["comparator"] = "all"
        gate["threshold"] = {"required_evidence_ids": ["EVID-M00"]}
        self.assertEqual(self.validate(bundle), [])

    def test_security_review_is_null_for_non_m16_parents_and_all_instances(self) -> None:
        with self.subTest(record="non-M16 parent"):
            bundle = valid_bundle()
            decision = decision_record(security_review=security_review())
            self.attach_decision(bundle, decision, milestone_id=None)
            errors = self.validate(bundle)
            self.assertTrue(any("security_review" in error for error in errors), errors)

        for parent_id, parent_review in (
            ("HUM-PROVIDER", None),
            ("HUM-M16-SECURITY-ACCEPTANCE", security_review()),
        ):
            with self.subTest(instance_parent=parent_id):
                bundle = valid_bundle()
                instance_id = f"{parent_id}:slice-a"
                instance = decision_record(instance_id, security_review=security_review())
                instance.pop("instances")
                parent = decision_record(
                    parent_id, security_review=parent_review, instances=[instance]
                )
                self.attach_decision(bundle, parent, milestone_id=None)
                bundle[3]["evidence"][0]["decision_ids"].append(instance_id)  # type: ignore[index,union-attr]
                errors = self.validate(bundle)
                self.assertTrue(any("security_review" in error for error in errors), errors)

    def test_machine_structured_table_rows_match_column_width(self) -> None:
        bundle = valid_bundle()
        bundle[0]["milestones"][0]["structured_tables"] = [  # type: ignore[index]
            {
                "section": "Scope",
                "ordinal": 1,
                "columns": ["Name", "Status"],
                "rows": [["Only one cell"]],
            }
        ]
        errors = self.validate(bundle)
        self.assertTrue(any("structured table" in error.lower() for error in errors), errors)

    def test_duplicate_ids_fail_for_every_catalog(self) -> None:
        cases = ("stage", "milestone", "gate", "decision", "evidence")
        for catalog in cases:
            with self.subTest(catalog=catalog):
                bundle = valid_bundle()
                if catalog == "stage":
                    bundle[0]["stages"].append(  # type: ignore[union-attr]
                        copy.deepcopy(bundle[0]["stages"][0])  # type: ignore[index]
                    )
                    identifier = "A"
                elif catalog == "milestone":
                    bundle[0]["milestones"].append(  # type: ignore[union-attr]
                        copy.deepcopy(bundle[0]["milestones"][0])  # type: ignore[index]
                    )
                    identifier = "M00"
                elif catalog == "gate":
                    bundle[1]["gates"].append(  # type: ignore[union-attr]
                        copy.deepcopy(bundle[1]["gates"][0])  # type: ignore[index]
                    )
                    identifier = "QG-FOUNDATION"
                elif catalog == "decision":
                    decision = decision_record()
                    self.attach_decision(bundle, decision, milestone_id=None)
                    bundle[2]["decisions"].append(copy.deepcopy(decision))  # type: ignore[union-attr]
                    identifier = "HUM-APPROVAL"
                else:
                    bundle[3]["evidence"].append(  # type: ignore[union-attr]
                        copy.deepcopy(bundle[3]["evidence"][0])  # type: ignore[index]
                    )
                    identifier = "EVID-M00"
                errors = self.validate(bundle)
                self.assertTrue(
                    any("duplicate" in error.lower() and identifier in error for error in errors),
                    errors,
                )

    def test_unknown_references_include_optional_dependency_and_funding_gate(self) -> None:
        bundle = valid_bundle()
        record = bundle[0]["milestones"][0]  # type: ignore[index]
        record["required_dependencies"] = ["M99"]
        record["optional_dependencies"] = ["M98"]
        record["quantitative_exit_gates"] = ["QG-MISSING"]
        record["human_external_decisions"] = ["HUM-MISSING"]
        record["evidence_ids"] = ["EVID-MISSING"]
        record["spend_class"] = "customer_funded"
        record["funding_gate"] = "HUM-FUNDING"
        errors = self.validate(bundle)
        for token in (
            "M99",
            "M98",
            "QG-MISSING",
            "HUM-MISSING",
            "EVID-MISSING",
            "HUM-FUNDING",
        ):
            self.assertTrue(any(token in error for error in errors), (token, errors))

    def test_self_cycle_and_forward_stage_dependencies_fail(self) -> None:
        bundle = valid_bundle()
        second = copy.deepcopy(bundle[0]["milestones"][0])  # type: ignore[index]
        second.update(
            {
                "stable_id": "M01",
                "title": "Second",
                "stage": "B",
                "status": "planned",
                "required_dependencies": ["M00"],
                "quantitative_exit_gates": [],
                "evidence_ids": [],
            }
        )
        bundle[0]["stages"].append({"id": "B", "title": "Second", "order": 2})  # type: ignore[union-attr]
        bundle[0]["milestones"].append(second)  # type: ignore[union-attr]
        bundle[0]["milestones"][0]["required_dependencies"] = ["M00", "M01"]  # type: ignore[index]
        errors = self.validate(bundle)
        self.assertTrue(any("self dependency" in error for error in errors))
        self.assertTrue(any("cycle" in error for error in errors))
        self.assertTrue(any("forward-stage" in error for error in errors))

    def test_status_and_expiry_gates_fail_closed(self) -> None:
        bundle = valid_bundle()
        decision = {
            "id": "HUM-APPROVAL",
            "scope": "Activation",
            "status": "accepted",
            "owner": "Owner",
            "approver_role": "Project owner",
            "evidence_ids": ["EVID-M00"],
            "blocked_milestones": ["M00"],
            "decision_wording": "Approve activation.",
            "rollback_consequence": "Disable activation.",
            "revalidation_triggers": ["Material change"],
            "expires_at": "2026-07-17",
            "due_date": None,
            "due_boundary": "Before M00 acceptance",
            "security_review": None,
            "instances": [],
        }
        bundle[2]["decisions"].append(decision)  # type: ignore[union-attr]
        bundle[0]["milestones"][0]["human_external_decisions"] = ["HUM-APPROVAL"]  # type: ignore[index]
        errors = self.validate(bundle)
        self.assertTrue(any("expired" in error and "HUM-APPROVAL" in error for error in errors))
        decision["expires_at"] = None
        decision["status"] = "unresolved"
        errors = self.validate(bundle)
        self.assertTrue(any("unresolved" in error for error in errors))

    def test_awaiting_human_acceptance_requires_pending_human_evidence(self) -> None:
        bundle = valid_bundle()
        bundle[0]["milestones"][0]["status"] = "awaiting_human_acceptance"  # type: ignore[index]
        errors = self.validate(bundle)
        self.assertTrue(any("pending_human" in error for error in errors), errors)

        evidence = bundle[3]["evidence"][0]  # type: ignore[index]
        evidence.update(
            {
                "status": "pending_human",
                "verified_at": None,
                "verified_by": None,
                "current_as_of": None,
                "status_reason": "Project owner must review the evidence.",
            }
        )
        self.assertEqual(self.validate(bundle), [])

    def test_decision_is_current_through_expiry_date_and_fails_after(self) -> None:
        bundle = valid_bundle()
        decision = decision_record(expires_at="2026-07-19")
        self.attach_decision(bundle, decision)
        self.assertEqual(self.validate(bundle), [])
        errors = validate_documents(
            bundle[0],
            load_schemas(),
            bundle[1],
            bundle[2],
            bundle[3],
            as_of_date=date(2026, 7, 20),
        )
        self.assertTrue(any("expired" in error for error in errors), errors)

    def test_collect_errors_returns_malformed_json_without_traceback(self) -> None:
        bundle = valid_bundle()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.write_catalogs(root, bundle)
            (root / "machine/roadmap.json").write_text("{", encoding="utf-8")
            errors = collect_roadmap_errors(root, as_of_date=date(2026, 7, 18))
        self.assertTrue(
            any("machine/roadmap.json: invalid JSON" in error for error in errors), errors
        )

    def test_collect_errors_accepts_safe_tracked_evidence(self) -> None:
        bundle = valid_bundle()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            target = root / "evidence.md"
            target.write_text("evidence\n", encoding="utf-8")
            evidence = bundle[3]["evidence"][0]  # type: ignore[index]
            evidence["path"] = "evidence.md"
            evidence["sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
            self.write_catalogs(root, bundle)
            self.initialize_git(root, "evidence.md")
            errors = collect_roadmap_errors(root, as_of_date=date(2026, 7, 18))
        self.assertEqual(errors, [])

    def test_collect_errors_rejects_unsafe_missing_and_untracked_paths(self) -> None:
        cases = (
            ("absolute", "C:/outside.md", False, "unsafe"),
            ("drive-relative", "C:outside.md", False, "unsafe"),
            ("traversal", "../outside.md", False, "unsafe"),
            ("backslash traversal", "..\\outside.md", False, "unsafe"),
            ("missing", "missing.md", False, "missing"),
            ("untracked", "evidence.md", True, "not tracked"),
        )
        for label, raw_path, create_file, expected in cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as directory:
                bundle = valid_bundle()
                root = pathlib.Path(directory)
                if create_file:
                    target = root / raw_path
                    target.write_text("evidence\n", encoding="utf-8")
                    digest = hashlib.sha256(target.read_bytes()).hexdigest()
                else:
                    digest = "0" * 64
                evidence = bundle[3]["evidence"][0]  # type: ignore[index]
                evidence["path"] = raw_path
                evidence["sha256"] = digest
                self.write_catalogs(root, bundle)
                self.initialize_git(root)
                errors = collect_roadmap_errors(root, as_of_date=date(2026, 7, 18))
                self.assertTrue(any(expected in error.lower() for error in errors), errors)

    def test_collect_errors_rejects_duplicate_and_bad_digest_evidence(self) -> None:
        for label in ("duplicate", "malformed", "uppercase", "mismatch"):
            with self.subTest(case=label), tempfile.TemporaryDirectory() as directory:
                bundle = valid_bundle()
                root = pathlib.Path(directory)
                target = root / "evidence.md"
                target.write_text("evidence\n", encoding="utf-8")
                digest = hashlib.sha256(target.read_bytes()).hexdigest()
                evidence = bundle[3]["evidence"][0]  # type: ignore[index]
                evidence["path"] = "evidence.md"
                evidence["sha256"] = digest
                if label == "duplicate":
                    duplicate = copy.deepcopy(evidence)
                    duplicate.update(
                        {
                            "id": "EVID-EXTRA",
                            "milestone_ids": [],
                            "gate_ids": [],
                            "decision_ids": [],
                        }
                    )
                    bundle[3]["evidence"].append(duplicate)  # type: ignore[union-attr]
                    expected = "duplicate evidence path"
                elif label == "malformed":
                    evidence["sha256"] = "bad"
                    expected = "sha"
                elif label == "uppercase":
                    evidence["sha256"] = digest.upper()
                    expected = "lowercase sha"
                else:
                    evidence["sha256"] = "0" * 64
                    expected = "sha-256 mismatch"
                self.write_catalogs(root, bundle)
                self.initialize_git(root, "evidence.md")
                errors = collect_roadmap_errors(root, as_of_date=date(2026, 7, 18))
                self.assertTrue(any(expected in error.lower() for error in errors), errors)

    def test_collect_errors_rejects_unsafe_evidence_dates(self) -> None:
        cases = (
            ("verified after current", "2026-07-19", "2026-07-18", "verified_at"),
            ("current after catalog", "2026-07-18", "2026-07-19", "catalog date"),
        )
        for label, verified_at, current_as_of, expected in cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as directory:
                bundle = valid_bundle()
                root = pathlib.Path(directory)
                target = root / "evidence.md"
                target.write_text("evidence\n", encoding="utf-8")
                evidence = bundle[3]["evidence"][0]  # type: ignore[index]
                evidence.update(
                    {
                        "path": "evidence.md",
                        "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                        "verified_at": verified_at,
                        "current_as_of": current_as_of,
                    }
                )
                self.write_catalogs(root, bundle)
                self.initialize_git(root, "evidence.md")
                errors = collect_roadmap_errors(root, as_of_date=date(2026, 7, 18))
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_collect_errors_rejects_unsafe_and_wrong_sha_paths(self) -> None:
        bundle = valid_bundle()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "machine").mkdir()
            for name, schema in load_schemas().items():
                (root / f"machine/{name}.schema.json").write_text(
                    json.dumps(schema), encoding="utf-8"
                )
            names = ("roadmap", "quality-gates", "human-decisions", "evidence-index")
            for name, document in zip(names, bundle, strict=True):
                (root / f"machine/{name}.json").write_text(json.dumps(document), encoding="utf-8")
            errors = collect_roadmap_errors(root, as_of_date=date(2026, 7, 18))
            self.assertTrue(any("missing" in error for error in errors))

            evidence = bundle[3]["evidence"][0]  # type: ignore[index]
            evidence["path"] = "../escape.md"
            (root / "machine/evidence-index.json").write_text(
                json.dumps(bundle[3]), encoding="utf-8"
            )
            errors = collect_roadmap_errors(root, as_of_date=date(2026, 7, 18))
            self.assertTrue(any("unsafe" in error for error in errors))

            target = root / "evidence.md"
            target.write_text("evidence\n", encoding="utf-8")
            evidence["path"] = "evidence.md"
            evidence["sha256"] = "0" * 64
            (root / "machine/evidence-index.json").write_text(
                json.dumps(bundle[3]), encoding="utf-8"
            )
            errors = collect_roadmap_errors(root, as_of_date=date(2026, 7, 18))
            self.assertTrue(any("SHA-256 mismatch" in error for error in errors))
            evidence["sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()

    def test_parser_preserves_structured_tables_and_rejects_ragged_rows(self) -> None:
        contract = """# Milestone 02 — Example

| Field | Value |
|---|---|
| Stable ID | M02 |
| Stage | A |
| Status | `planned` |
| Type | `example` |
| Critical path | `true` |
| Environment | `local` |
| Provider mode | `none` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Owner |
| Reviewers | Reviewer |

## Objective
Objective.
## Required dependencies
- None.
## Optional dependencies
- None.
## External and human gates
- None.
## Environment, provider, and spend boundary
Boundary.
## Scope
- Scope.
| Name | Status |
|---|---|
| Row | Planned |
## Explicit non-goals
- None.
## Security, privacy, and tenant impact
- Impact.
## Required work method
- Method.
## Quantitative exit gates
- None.
## Required evidence
- None.
## Rollback and disable path
Disable.
## Ownership and acceptance
- Owner: Owner.
- Reviewers: Reviewer.
- Acceptance authority: Project owner.
- Next milestone boundary: M03 blocked.
"""
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "M02.md"
            path.write_text(contract, encoding="utf-8")
            parsed = parse_milestone_contract(path)
            self.assertEqual(parsed["structured_tables"][0]["section"], "Scope")
            self.assertEqual(parsed["structured_tables"][0]["rows"], [["Row", "Planned"]])
            path.write_text(contract.replace("| Row | Planned |", "| Row |"), encoding="utf-8")
            with self.assertRaises(ValueError):
                parse_milestone_contract(path)

            duplicate_metadata = contract.replace(
                "| Stable ID | M02 |", "| Stable ID | M02 |\n| Stable ID | M02 |"
            )
            path.write_text(duplicate_metadata, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "metadata fields"):
                parse_milestone_contract(path)

            path.write_text(
                contract.replace("| Critical path | `true` |", "| Critical path | `maybe` |"),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Critical path"):
                parse_milestone_contract(path)

    def test_parser_accepts_every_real_m02_through_m22_contract(self) -> None:
        milestone_paths = sorted(
            path
            for path in (ROOT / "docs/08-roadmap/milestones").glob("MILESTONE_*.md")
            if 2 <= int(path.name.split("_")[1]) <= 22
        )
        self.assertEqual(len(milestone_paths), 21)
        for path in milestone_paths:
            with self.subTest(path=path.name):
                parsed = parse_milestone_contract(path)
                self.assertEqual(parsed["stable_id"], f"M{int(path.name.split('_')[1]):02d}")

    def test_m16_parser_includes_all_inherited_reliability_gates(self) -> None:
        path = (
            ROOT
            / "docs/08-roadmap/milestones/MILESTONE_16_INTEGRATED_PRODUCTION_READINESS_REVIEW.md"
        )
        parsed = parse_milestone_contract(path)
        self.assertEqual(
            parsed["quantitative_exit_gates"][:5],  # type: ignore[index]
            [
                "QG-INHERITED-API-AVAILABILITY",
                "QG-INHERITED-DASHBOARD-AVAILABILITY",
                "QG-INHERITED-VOICE-ANSWERING-AVAILABILITY",
                "QG-INHERITED-BACKUP-RPO",
                "QG-INHERITED-RESTORE-RTO",
            ],
        )

    def test_repository_machine_documents_are_consistent(self) -> None:
        self.assertEqual(collect_roadmap_errors(ROOT), [])

    def test_repository_catalogs_freeze_exact_boundaries_and_counts(self) -> None:
        roadmap = json.loads((ROOT / "machine/roadmap.json").read_text(encoding="utf-8"))
        quality = json.loads((ROOT / "machine/quality-gates.json").read_text(encoding="utf-8"))
        decisions = json.loads((ROOT / "machine/human-decisions.json").read_text(encoding="utf-8"))
        evidence = json.loads((ROOT / "machine/evidence-index.json").read_text(encoding="utf-8"))
        self.assertTrue(
            all(
                document["schema_version"] == "2.0.0"
                for document in (roadmap, quality, decisions, evidence)
            )
        )
        self.assertTrue(
            all(
                document["as_of_date"] == "2026-08-13"
                for document in (roadmap, quality, decisions, evidence)
            )
        )
        milestones = {record["stable_id"]: record for record in roadmap["milestones"]}
        self.assertEqual(set(milestones), {f"M{number:02d}" for number in range(23)})
        self.assertEqual(milestones["M00"]["status"], "accepted")
        self.assertEqual(milestones["M01"]["status"], "accepted")
        self.assertTrue(
            all(milestones[f"M{number:02d}"]["status"] == "planned" for number in range(2, 23))
        )
        self.assertEqual(len(quality["gates"]), 94)
        self.assertEqual(len({record["id"] for record in quality["gates"]}), 94)
        self.assertEqual(len(evidence["evidence"]), 65)
        self.assertEqual(len({record["id"] for record in evidence["evidence"]}), 65)

    def test_human_and_machine_m02_m22_contracts_are_exactly_equal(self) -> None:
        roadmap = json.loads((ROOT / "machine/roadmap.json").read_text(encoding="utf-8"))
        records = {record["stable_id"]: record for record in roadmap["milestones"]}
        paths = [
            path
            for path in sorted((ROOT / "docs/08-roadmap/milestones").glob("MILESTONE_*.md"))
            if 2 <= int(path.name.split("_")[1]) <= 22
        ]
        contracts = {
            parsed["stable_id"]: parsed
            for path in paths
            for parsed in (parse_milestone_contract(path),)
        }
        comparable = (
            "title",
            "stage",
            "status",
            "type",
            "critical_path",
            "environment",
            "provider_mode",
            "spend_class",
            "funding_gate",
            "required_dependencies",
            "optional_dependencies",
            "scope",
            "non_goals",
            "security_privacy_tenant_impact",
            "human_external_decisions",
            "quantitative_exit_gates",
            "evidence_ids",
            "rollback_disable_path",
            "owner",
            "reviewers",
            "structured_tables",
        )
        self.assertEqual(set(contracts), {f"M{number:02d}" for number in range(2, 23)})
        for stable_id, contract in contracts.items():
            for field in comparable:
                with self.subTest(stable_id=stable_id, field=field):
                    self.assertEqual(contract[field], records[stable_id][field])

    def test_decisions_and_provider_instances_match_current_state(self) -> None:
        document = json.loads((ROOT / "machine/human-decisions.json").read_text(encoding="utf-8"))
        records = {record["id"]: record for record in document["decisions"]}
        self.assertEqual(set(records), EXPECTED_DECISION_IDS)
        provider = records["PROVIDER-D-ELIGIBILITY"]
        instances = {record["id"]: record for record in provider["instances"]}
        self.assertEqual(set(instances), EXPECTED_PROVIDER_INSTANCE_IDS)
        self.assertEqual(records["HUM-M1-ACCESSIBILITY"]["status"], "accepted")
        self.assertIn(
            "`i accept milestone 1`",
            records["HUM-M1-ACCESSIBILITY"]["decision_wording"],
        )
        self.assertIn(
            "`i accept it and i tested it also`",
            records["HUM-M1-ACCESSIBILITY"]["decision_wording"],
        )
        self.assertTrue(
            all(
                record["status"] == "unresolved"
                for decision_id, record in records.items()
                if decision_id not in {"HUM-M1-ACCESSIBILITY", "CR-0004"}
            )
        )
        cr_status, implementation_date = cr0004_lifecycle()
        self.assertEqual(
            records["CR-0004"]["status"],
            "pending_evidence" if cr_status == "Accepted" else "accepted",
        )
        self.assertIn(
            "`i accept everything begin milestone 3`",
            records["CR-0004"]["decision_wording"],
        )
        self.assertEqual(
            records["CR-0004"]["evidence_ids"],
            ["EVID-CR0004-SYNCHRONIZED-PROPAGATION"],
        )
        self.assertTrue(all(record["status"] == "unresolved" for record in instances.values()))
        for record in [*records.values(), *instances.values()]:
            if record["id"] == "CR-0004":
                self.assertEqual(
                    record["expires_at"],
                    None
                    if implementation_date is None
                    else (implementation_date + timedelta(days=90)).isoformat(),
                )
            else:
                self.assertIsNone(record["expires_at"])
            self.assertTrue(record["owner"])
            self.assertTrue(record["approver_role"])
            self.assertTrue(record["due_date"] or record["due_boundary"])
            self.assertTrue(record["blocked_milestones"])
            self.assertTrue(record["decision_wording"])
            self.assertTrue(record["rollback_consequence"])
            self.assertTrue(record["revalidation_triggers"])

    def test_evidence_statuses_match_actual_m00_m01_and_planned_future(self) -> None:
        document = json.loads((ROOT / "machine/evidence-index.json").read_text(encoding="utf-8"))
        records = {record["id"]: record for record in document["evidence"]}
        m00 = [record for record in records.values() if record["milestone_ids"] == ["M00"]]
        m01 = [record for record in records.values() if record["milestone_ids"] == ["M01"]]
        future = [
            record
            for record in records.values()
            if record["milestone_ids"] and int(record["milestone_ids"][0][1:]) >= 2
        ]
        self.assertEqual(len(m00), 2)
        self.assertTrue(all(record["status"] == "verified" for record in m00))
        self.assertEqual(len(m01), 7)
        self.assertTrue(all(record["status"] == "verified" for record in m01))
        self.assertEqual(len(future), 54)
        future_by_id = {record["id"]: record for record in future}
        self.assertTrue(all(record["status"] == "planned" for record in future_by_id.values()))
        propagation = records["EVID-CR0004-SYNCHRONIZED-PROPAGATION"]
        cr_status, implementation_date = cr0004_lifecycle()
        self.assertEqual(
            propagation["status"],
            "pending_human" if cr_status == "Accepted" else "verified",
        )
        self.assertEqual(propagation["milestone_ids"], [])
        self.assertEqual(propagation["decision_ids"], ["CR-0004"])
        if cr_status == "Accepted":
            self.assertIsNone(propagation["verified_at"])
            self.assertIsNone(propagation["verified_by"])
            self.assertIsNone(propagation["current_as_of"])
        else:
            self.assertIsNotNone(implementation_date)
            self.assertEqual(propagation["verified_at"], implementation_date.isoformat())
            self.assertEqual(propagation["current_as_of"], implementation_date.isoformat())
            self.assertTrue(propagation["verified_by"])
        for record in records.values():
            if record["path"] is not None:
                path = ROOT / record["path"]
                self.assertTrue(path.is_file())
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), record["sha256"])
            if record["status"] == "planned":
                self.assertIsNone(record["path"])
                self.assertIsNone(record["sha256"])

        git_executable = shutil.which("git")
        self.assertIsNotNone(git_executable)
        tracked = subprocess.run(  # noqa: S603 -- resolved git executable, fixed argv
            [
                str(git_executable),
                "ls-files",
                "docs/implementation/evidence/milestone-00/*",
                "docs/implementation/evidence/milestone-01/*",
            ],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        substantive_paths = {
            line for line in tracked.stdout.splitlines() if line and not line.endswith("/.gitkeep")
        }
        indexed_paths = {record["path"] for record in [*m00, *m01] if record["path"] is not None}
        self.assertEqual(indexed_paths, substantive_paths)

    def test_required_evidence_quality_gates_are_fail_closed(self) -> None:
        quality = json.loads((ROOT / "machine/quality-gates.json").read_text(encoding="utf-8"))
        gates = {record["id"]: record for record in quality["gates"]}
        expected = {
            "QG-M03-IMPORT-MALWARE-SAFETY": ["EVID-M03-IMPORT-MALWARE-SAFETY"],
            "QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE": [
                "EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
                "EVID-M16-DAST-API-SECURITY",
                "EVID-M16-CI-TRUST-BOUNDARY",
                "EVID-M16-UPLOAD-MALWARE-REVALIDATION",
                "EVID-M16-RISK-ACCEPTANCE",
            ],
        }
        for gate_id, evidence_ids in expected.items():
            gate = gates[gate_id]
            self.assertEqual(gate["comparator"], "all")
            self.assertEqual(gate["threshold"]["required_evidence_ids"], evidence_ids)

    def test_accepted_quality_matrix_is_mirrored_without_threshold_drift(self) -> None:
        quality = json.loads((ROOT / "machine/quality-gates.json").read_text(encoding="utf-8"))
        gates = {record["id"]: record for record in quality["gates"]}
        comparator_map = {
            "all": "all",
            "equal": "eq",
            "at-least": "gte",
            "at-most": "lte",
            "below": "lt",
            "range": "range",
        }
        rows = []
        matrix = (ROOT / "QUALITY_GATE_MATRIX.md").read_text(encoding="utf-8")
        for line in matrix.split("## Gate governance", maxsplit=1)[0].splitlines():
            if line.startswith("| `QG-"):
                rows.append([cell.strip() for cell in line.strip("|").split("|")])
        self.assertEqual(len(rows), 50)
        for row in rows:
            gate_id = row[0].strip("`")
            with self.subTest(gate_id=gate_id):
                gate = gates[gate_id]
                self.assertEqual(gate["comparator"], comparator_map[row[1]])
                self.assertEqual(gate["metric"], row[2])
                self.assertEqual(
                    gate["evidence_ids"],
                    re.findall(r"EVID-[A-Z0-9]+(?:-[A-Z0-9]+)*", row[4]),
                )
                self.assertEqual(gate["source"], row[5])
                self.assertEqual(gate["owner"], row[6])
                self.assertIn(row[7], gate["strata"])
                self.assertTrue(gate["minimum_sample"])
                self.assertEqual(gate["revalidation_trigger"], row[8])
                self.assertEqual(gate["blocking_behavior"], row[9])

    def test_numeric_quality_thresholds_preserve_strict_comparators(self) -> None:
        quality = json.loads((ROOT / "machine/quality-gates.json").read_text(encoding="utf-8"))
        gates = {record["id"]: record for record in quality["gates"]}
        expected = {
            "QG-INHERITED-API-AVAILABILITY": ("gte", 99.9, "percent monthly availability"),
            "QG-INHERITED-DASHBOARD-AVAILABILITY": (
                "gte",
                99.5,
                "percent monthly availability",
            ),
            "QG-INHERITED-VOICE-ANSWERING-AVAILABILITY": (
                "gte",
                99.5,
                "percent monthly availability",
            ),
            "QG-INHERITED-BACKUP-RPO": ("lte", 15, "minutes"),
            "QG-INHERITED-RESTORE-RTO": ("lte", 4, "hours"),
            "QG-M19-VOICE-UTILIZATION": ("lt", 60, "percent forecast utilization"),
            "QG-M19-ACTIVATION-CAP": ("lte", 5, "active properties"),
            "QG-M20-ACTIVATION-CAP": ("lte", 10, "active properties"),
            "QG-M21-ACTIVATION-CAP": ("lte", 20, "active properties"),
        }
        for gate_id, (comparator, value, unit) in expected.items():
            with self.subTest(gate_id=gate_id):
                self.assertEqual(gates[gate_id]["comparator"], comparator)
                self.assertEqual(gates[gate_id]["threshold"], {"value": value, "unit": unit})
        self.assertIn("average at least 4.3/5", gates["QG-M13-PROFILE-QUALITY"]["metric"])
        self.assertIn(
            "At least 99% confirmed critical-field correctness",
            gates["QG-M09-CRITICAL-FIELD-CORRECTNESS"]["metric"],
        )
        self.assertIn("70% / 85% / 100%", gates["QG-M10-USAGE-ALERTS"]["metric"])
        profile_samples = gates["QG-M13-PROFILE-QUALITY"]["minimum_sample"]
        self.assertEqual([sample["value"] for sample in profile_samples], [500, 100, 20])
        transfer_samples = gates["QG-M13-TRANSFER"]["minimum_sample"]
        self.assertEqual(transfer_samples[0]["value"], 50)
        load_samples = gates["QG-M16-INTEGRATED-LOAD"]["minimum_sample"]
        self.assertEqual(load_samples[0]["value"], 20)
        self.assertEqual(
            gates["QG-M18-COHORT-BOUNDARY"]["threshold"],
            {
                "minimum": 2,
                "maximum": 3,
                "minimum_inclusive": True,
                "maximum_inclusive": True,
                "unit": "same-wedge properties",
            },
        )
        self.assertIn("every property", gates["QG-M18-CONTRIBUTION"]["strata"])

    def test_traceability_preserves_requirements_and_exact_security_evidence(self) -> None:
        traceability = json.loads(
            (ROOT / "machine/requirements-traceability.json").read_text(encoding="utf-8")
        )
        requirement_ids = {record["id"] for record in traceability["requirements"]}
        self.assertEqual(requirement_ids, {f"REQ-{number:03d}" for number in range(1, 22)})
        roadmap_ids = {
            record["milestone_id"] for record in traceability["roadmap_contract_traceability"]
        }
        self.assertEqual(roadmap_ids, {f"M{number:02d}" for number in range(23)})
        security_ids = {
            record["evidence_id"] for record in traceability["security_evidence_traceability"]
        }
        self.assertEqual(security_ids, EXPECTED_SECURITY_EVIDENCE_IDS)

        quality = json.loads((ROOT / "machine/quality-gates.json").read_text(encoding="utf-8"))
        decisions = json.loads((ROOT / "machine/human-decisions.json").read_text(encoding="utf-8"))
        evidence = json.loads((ROOT / "machine/evidence-index.json").read_text(encoding="utf-8"))
        gate_ids = {record["id"] for record in quality["gates"]}
        decision_ids = {record["id"] for record in decisions["decisions"]}
        decision_ids.update(
            instance["id"] for record in decisions["decisions"] for instance in record["instances"]
        )
        evidence_ids = {record["id"] for record in evidence["evidence"]}
        for family in (
            traceability["requirements"],
            traceability["roadmap_contract_traceability"],
            traceability["security_evidence_traceability"],
        ):
            for record in family:
                self.assertLessEqual(set(record.get("gate_ids", [])), gate_ids)
                self.assertLessEqual(set(record.get("decision_ids", [])), decision_ids)
                self.assertLessEqual(set(record.get("evidence_ids", [])), evidence_ids)

    def test_provider_catalog_is_candidate_only_and_slice_references_resolve(self) -> None:
        providers = json.loads((ROOT / "machine/provider-matrix.json").read_text(encoding="utf-8"))
        self.assertEqual(providers["schema_version"], "2.0.0")
        self.assertEqual(providers["as_of_date"], "2026-07-18")
        self.assertEqual(providers["selection_status"], "no_production_provider_selected")
        self.assertEqual(len(providers["providers"]), 20)

        quality = json.loads((ROOT / "machine/quality-gates.json").read_text(encoding="utf-8"))
        decisions = json.loads((ROOT / "machine/human-decisions.json").read_text(encoding="utf-8"))
        evidence = json.loads((ROOT / "machine/evidence-index.json").read_text(encoding="utf-8"))
        gate_ids = {record["id"] for record in quality["gates"]}
        decision_ids = {record["id"] for record in decisions["decisions"]}
        decision_ids.update(
            instance["id"] for record in decisions["decisions"] for instance in record["instances"]
        )
        evidence_ids = {record["id"] for record in evidence["evidence"]}
        activation_fields = (
            "activation_owner",
            "inr_cap",
            "activation_expiry",
            "quota_alert",
            "shutoff_fallback",
        )
        for provider in providers["providers"]:
            with self.subTest(provider=provider["id"]):
                self.assertEqual(provider["lifecycle_status"], "candidate")
                self.assertEqual(provider["selection_state"], "not_selected")
                self.assertEqual(provider["checked_at"], "2026-07-18")
                self.assertTrue(provider["official_sources"])
                self.assertTrue(
                    all(source.startswith("https://") for source in provider["official_sources"])
                )
                self.assertTrue(all(provider[field] for field in activation_fields))
                self.assertLessEqual(set(provider["quality_gate_ids"]), gate_ids)
                self.assertLessEqual(set(provider["decision_ids"]), decision_ids)
                self.assertLessEqual(set(provider["evidence_ids"]), evidence_ids)
        sarvam = [record for record in providers["providers"] if record["provider"] == "Sarvam"]
        self.assertEqual(len(sarvam), 1)
        self.assertEqual(sarvam[0]["role"], "optional_challenger")

    def test_real_provider_language_and_booking_flags_default_off(self) -> None:
        import yaml

        flags = yaml.safe_load((ROOT / "machine/feature-flags.yaml").read_text(encoding="utf-8"))[
            "flags"
        ]
        governed = [
            name
            for name in flags
            if name.startswith("provider.")
            or name.startswith("voice.language.")
            or name.startswith("booking.auto_confirm")
        ]
        self.assertTrue(governed)
        self.assertTrue(all(flags[name]["default"] is False for name in governed))
        self.assertFalse(flags["voice.property.enabled"]["default"])

    def test_state_lists_are_unchanged_while_guards_are_added(self) -> None:
        states = json.loads((ROOT / "machine/state-machines.json").read_text(encoding="utf-8"))
        self.assertEqual(states["reservation"]["states"], EXPECTED_RESERVATION_STATES)
        self.assertEqual(states["payment"]["states"], EXPECTED_PAYMENT_STATES)
        self.assertEqual(states["call"]["states"], EXPECTED_CALL_STATES)
        for machine in ("reservation", "payment", "call"):
            self.assertTrue(states[machine]["guards"])


if __name__ == "__main__":
    unittest.main()
