from __future__ import annotations

import copy
import hashlib
import json
import pathlib
import tempfile
import unittest
from datetime import date

from jsonschema import Draft202012Validator

from scripts.roadmap_contract import (
    collect_roadmap_errors,
    parse_milestone_contract,
    validate_documents,
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCHEMA_NAMES = ("roadmap", "quality-gates", "human-decisions", "evidence-index")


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

    def test_duplicate_ids_and_unknown_references_fail(self) -> None:
        bundle = valid_bundle()
        bundle[0]["stages"].append(copy.deepcopy(bundle[0]["stages"][0]))  # type: ignore[union-attr,index]
        record = bundle[0]["milestones"][0]  # type: ignore[index]
        record["required_dependencies"] = ["M99"]
        record["quantitative_exit_gates"] = ["QG-MISSING"]
        record["human_external_decisions"] = ["HUM-MISSING"]
        record["evidence_ids"] = ["EVID-MISSING"]
        errors = self.validate(bundle)
        for token in ("duplicate", "M99", "QG-MISSING", "HUM-MISSING", "EVID-MISSING"):
            self.assertTrue(any(token in error for error in errors), token)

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


if __name__ == "__main__":
    unittest.main()
