from __future__ import annotations

import hashlib
import json
import pathlib
import re
import shutil
import subprocess
from collections.abc import Mapping
from datetime import date
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

CATALOG_FILES = {
    "roadmap": "roadmap.json",
    "quality-gates": "quality-gates.json",
    "human-decisions": "human-decisions.json",
    "evidence-index": "evidence-index.json",
}
SCHEMA_FILES = {name: f"{name}.schema.json" for name in CATALOG_FILES}
ACTIVE_STATUSES = {"in_progress", "accepted"}
BLOCKING_EVIDENCE = {
    "planned",
    "pending_human",
    "stale",
    "rejected",
    "superseded",
}
BLOCKING_DECISIONS = {"unresolved", "pending_evidence", "rejected", "expired", "superseded"}
CANONICAL_HEADINGS = (
    "Objective",
    "Required dependencies",
    "Optional dependencies",
    "External and human gates",
    "Environment, provider, and spend boundary",
    "Scope",
    "Explicit non-goals",
    "Security, privacy, and tenant impact",
    "Required work method",
    "Quantitative exit gates",
    "Required evidence",
    "Rollback and disable path",
    "Ownership and acceptance",
)
METADATA_FIELDS = (
    "Stable ID",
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
)
ID_LINE = re.compile(r"^- `([^`]+)` (?:—|â€”) (\S.*)$")


def _json_no_duplicates(path: pathlib.Path) -> object:
    def hook(pairs: list[tuple[str, object]]) -> dict[str, object]:
        result: dict[str, object] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=hook)


def _iso_date(value: object, label: str, errors: list[str]) -> date | None:
    if not isinstance(value, str):
        errors.append(f"{label}: expected ISO date")
        return None
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        errors.append(f"{label}: invalid ISO date")
        return None
    if parsed.isoformat() != value:
        errors.append(f"{label}: date must use YYYY-MM-DD")
        return None
    return parsed


def _records(document: object, key: str) -> list[dict[str, Any]]:
    if not isinstance(document, dict):
        return []
    value = document.get(key)
    if not isinstance(value, list):
        return []
    return [record for record in value if isinstance(record, dict)]


def _unique_index(
    records: list[dict[str, Any]], key: str, catalog: str, errors: list[str]
) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for record in records:
        value = record.get(key)
        if not isinstance(value, str):
            continue
        if value in result:
            errors.append(f"{catalog}: duplicate ID {value}")
        else:
            result[value] = record
    return result


def _flatten_decisions(
    decisions: list[dict[str, Any]], errors: list[str]
) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for parent in decisions:
        parent_id = parent.get("id")
        if isinstance(parent_id, str):
            if parent_id in result:
                errors.append(f"human-decisions: duplicate ID {parent_id}")
            else:
                result[parent_id] = parent
        instances = parent.get("instances")
        if not isinstance(instances, list):
            continue
        for instance in instances:
            if not isinstance(instance, dict):
                continue
            instance_id = instance.get("id")
            if not isinstance(instance_id, str):
                continue
            if instance_id in result:
                errors.append(
                    f"human-decisions: parent/instance collision or duplicate {instance_id}"
                )
            else:
                result[instance_id] = instance
            if isinstance(parent_id, str) and not instance_id.startswith(f"{parent_id}:"):
                errors.append(
                    f"human-decisions: instance {instance_id} is not scoped below {parent_id}"
                )
    return result


def _schema_errors(name: str, document: object, schema: object, errors: list[str]) -> None:
    if not isinstance(schema, dict):
        errors.append(f"{name}: schema is not an object")
        return
    try:
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
    except Exception as error:  # jsonschema raises several schema subclasses
        errors.append(f"{name}: invalid schema ({type(error).__name__})")
        return
    for error in sorted(validator.iter_errors(document), key=lambda item: list(item.absolute_path)):
        location = ".".join(str(part) for part in error.absolute_path) or "<root>"
        errors.append(f"{name}:{location}: {error.message}")


def _dependency_errors(
    milestone_index: dict[str, dict[str, Any]],
    stage_order: dict[str, int],
    errors: list[str],
) -> None:
    graph: dict[str, list[str]] = {}
    for milestone_id, milestone in milestone_index.items():
        dependencies: list[str] = []
        for field in ("required_dependencies", "optional_dependencies"):
            values = milestone.get(field)
            if not isinstance(values, list):
                continue
            for dependency in values:
                if not isinstance(dependency, str):
                    continue
                dependencies.append(dependency)
                if dependency == milestone_id:
                    errors.append(f"roadmap:{milestone_id}: self dependency {dependency}")
                target = milestone_index.get(dependency)
                if target is None:
                    errors.append(f"roadmap:{milestone_id}: unknown dependency {dependency}")
                    continue
                source_order = stage_order.get(str(milestone.get("stage")))
                target_order = stage_order.get(str(target.get("stage")))
                if (
                    source_order is not None
                    and target_order is not None
                    and target_order > source_order
                ):
                    errors.append(f"roadmap:{milestone_id}: forward-stage dependency {dependency}")
        graph[milestone_id] = dependencies

    state: dict[str, int] = {}
    stack: list[str] = []

    def visit(node: str) -> None:
        state[node] = 1
        stack.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in graph:
                continue
            if state.get(neighbor, 0) == 0:
                visit(neighbor)
            elif state.get(neighbor) == 1:
                start = stack.index(neighbor)
                cycle = [*stack[start:], neighbor]
                errors.append(f"roadmap: dependency cycle {' -> '.join(cycle)}")
        stack.pop()
        state[node] = 2

    for node in sorted(graph):
        if state.get(node, 0) == 0:
            visit(node)


def _is_expired(
    record: Mapping[str, object], as_of_date: date, label: str, errors: list[str]
) -> bool:
    raw_expiry = record.get("expires_at")
    if raw_expiry is None:
        return False
    expiry = _iso_date(raw_expiry, f"{label}.expires_at", errors)
    return expiry is not None and expiry < as_of_date


def _validate_verified_evidence_ids(
    record: Mapping[str, object],
    evidence_index: dict[str, dict[str, Any]],
    as_of_date: date,
    label: str,
    errors: list[str],
) -> None:
    evidence_ids = record.get("evidence_ids")
    if not isinstance(evidence_ids, list) or not evidence_ids:
        errors.append(f"{label}: missing evidence")
        return
    for evidence_id in evidence_ids:
        evidence = evidence_index.get(str(evidence_id))
        if evidence is None:
            errors.append(f"{label}: unknown evidence {evidence_id}")
            continue
        if evidence.get("status") != "verified":
            errors.append(f"{label}: unverified evidence {evidence_id}")
            continue
        if _is_expired(evidence, as_of_date, f"evidence-index:{evidence_id}", errors):
            errors.append(f"{label}: expired evidence {evidence_id}")


def _validate_security_review(
    decision: dict[str, Any],
    evidence_index: dict[str, dict[str, Any]],
    as_of_date: date,
    errors: list[str],
) -> None:
    if decision.get("id") != "HUM-M16-SECURITY-ACCEPTANCE" or decision.get("status") != "accepted":
        return
    review = decision.get("security_review")
    if not isinstance(review, dict):
        errors.append("human-decisions:HUM-M16-SECURITY-ACCEPTANCE: missing security_review")
        return
    for risk in review.get("residual_risks", []):
        if not isinstance(risk, dict):
            continue
        risk_id = str(risk.get("id"))
        if risk.get("disposition") == "block":
            errors.append(f"human-decisions:{risk_id}: blocking residual risk")
        if _is_expired(risk, as_of_date, f"human-decisions:{risk_id}", errors):
            errors.append(f"human-decisions:{risk_id}: expired risk disposition")
        if risk.get("disposition") == "time_bounded_acceptance" and risk.get("expires_at") is None:
            errors.append(f"human-decisions:{risk_id}: time-bounded risk lacks expiry")
        _validate_verified_evidence_ids(
            risk, evidence_index, as_of_date, f"human-decisions:{risk_id}", errors
        )
    for control in review.get("compensating_controls", []):
        if not isinstance(control, dict):
            continue
        control_id = str(control.get("id"))
        if control.get("status") != "verified":
            errors.append(f"human-decisions:{control_id}: control is not verified")
        if _is_expired(control, as_of_date, f"human-decisions:{control_id}", errors):
            errors.append(f"human-decisions:{control_id}: expired control")
        _validate_verified_evidence_ids(
            control, evidence_index, as_of_date, f"human-decisions:{control_id}", errors
        )
    for exception in review.get("exceptions", []):
        if not isinstance(exception, dict):
            continue
        exception_id = str(exception.get("id"))
        if _is_expired(exception, as_of_date, f"human-decisions:{exception_id}", errors):
            errors.append(f"human-decisions:{exception_id}: expired exception")
        _validate_verified_evidence_ids(
            exception,
            evidence_index,
            as_of_date,
            f"human-decisions:{exception_id}",
            errors,
        )


def validate_documents(
    roadmap: object,
    schemas: Mapping[str, object],
    quality: object,
    decisions: object,
    evidence: object,
    *,
    as_of_date: date,
) -> list[str]:
    """Validate catalog structure and cross-document semantics without filesystem access."""

    errors: list[str] = []
    documents = {
        "roadmap": roadmap,
        "quality-gates": quality,
        "human-decisions": decisions,
        "evidence-index": evidence,
    }
    for name, document in documents.items():
        schema = schemas.get(name)
        if schema is None:
            errors.append(f"{name}: missing schema")
        else:
            _schema_errors(name, document, schema, errors)

    catalog_dates: dict[str, object] = {}
    for name, document in documents.items():
        if isinstance(document, dict):
            catalog_dates[name] = document.get("as_of_date")
    if len(set(catalog_dates.values())) > 1:
        errors.append(f"catalogs: as_of_date snapshot skew {catalog_dates}")

    stages = _records(roadmap, "stages")
    milestones = _records(roadmap, "milestones")
    gates = _records(quality, "gates")
    decision_parents = _records(decisions, "decisions")
    evidence_records = _records(evidence, "evidence")
    stage_index = _unique_index(stages, "id", "roadmap stages", errors)
    milestone_index = _unique_index(milestones, "stable_id", "roadmap milestones", errors)
    gate_index = _unique_index(gates, "id", "quality-gates", errors)
    decision_index = _flatten_decisions(decision_parents, errors)
    evidence_index = _unique_index(evidence_records, "id", "evidence-index", errors)

    stage_order: dict[str, int] = {}
    seen_orders: dict[int, str] = {}
    for stage_id, stage in stage_index.items():
        order = stage.get("order")
        if not isinstance(order, int):
            continue
        if order in seen_orders:
            errors.append(
                f"roadmap stages: duplicate order {order} for {seen_orders[order]} and {stage_id}"
            )
        else:
            seen_orders[order] = stage_id
        stage_order[stage_id] = order
    _dependency_errors(milestone_index, stage_order, errors)

    for milestone_id, milestone in milestone_index.items():
        stage = milestone.get("stage")
        if stage not in stage_index:
            errors.append(f"roadmap:{milestone_id}: unknown stage {stage}")
        status = milestone.get("status")
        required_dependencies = milestone.get("required_dependencies", [])
        if status in ACTIVE_STATUSES and isinstance(required_dependencies, list):
            for dependency_id in required_dependencies:
                dependency = milestone_index.get(str(dependency_id))
                if dependency is not None and dependency.get("status") != "accepted":
                    errors.append(
                        f"roadmap:{milestone_id}: required dependency "
                        f"{dependency_id} is not accepted"
                    )

        structured_tables = milestone.get("structured_tables", [])
        for table_index, table in enumerate(
            structured_tables if isinstance(structured_tables, list) else [], start=1
        ):
            if not isinstance(table, dict):
                continue
            columns = table.get("columns")
            rows = table.get("rows")
            if not isinstance(columns, list) or not isinstance(rows, list):
                continue
            for row_index, row in enumerate(rows, start=1):
                if isinstance(row, list) and len(row) != len(columns):
                    errors.append(
                        f"roadmap:{milestone_id}: structured table {table_index} "
                        f"row {row_index} has {len(row)} cells; expected {len(columns)}"
                    )

        decision_ids = milestone.get("human_external_decisions", [])
        funding_gate = milestone.get("funding_gate")
        if isinstance(funding_gate, str):
            decision_ids = (
                [*decision_ids, funding_gate] if isinstance(decision_ids, list) else [funding_gate]
            )
        elif status in ACTIVE_STATUSES and milestone.get("spend_class") != "zero_recurring":
            errors.append(f"roadmap:{milestone_id}: active funded work has no funding gate")
        for decision_id in decision_ids if isinstance(decision_ids, list) else []:
            decision = decision_index.get(str(decision_id))
            if decision is None:
                errors.append(f"roadmap:{milestone_id}: unknown decision {decision_id}")
                continue
            if milestone_id not in decision.get("blocked_milestones", []):
                errors.append(
                    f"roadmap:{milestone_id}: decision {decision_id} lacks reverse milestone link"
                )
            if status in ACTIVE_STATUSES:
                decision_status = decision.get("status")
                if decision_status in BLOCKING_DECISIONS or decision_status != "accepted":
                    errors.append(
                        f"roadmap:{milestone_id}: {decision_status} decision "
                        f"{decision_id} blocks activation"
                    )
                if _is_expired(decision, as_of_date, f"human-decisions:{decision_id}", errors):
                    errors.append(f"roadmap:{milestone_id}: expired decision {decision_id}")

        gate_ids = milestone.get("quantitative_exit_gates", [])
        for gate_id in gate_ids if isinstance(gate_ids, list) else []:
            gate = gate_index.get(str(gate_id))
            if gate is None:
                errors.append(f"roadmap:{milestone_id}: unknown gate {gate_id}")
            elif milestone_id not in gate.get("applicability", []):
                errors.append(f"roadmap:{milestone_id}: gate {gate_id} lacks reverse applicability")

        milestone_evidence = milestone.get("evidence_ids", [])
        statuses: list[str] = []
        if status in ACTIVE_STATUSES and (
            not isinstance(milestone_evidence, list) or not milestone_evidence
        ):
            errors.append(f"roadmap:{milestone_id}: active milestone is missing evidence")
        for evidence_id in milestone_evidence if isinstance(milestone_evidence, list) else []:
            record = evidence_index.get(str(evidence_id))
            if record is None:
                errors.append(f"roadmap:{milestone_id}: unknown evidence {evidence_id}")
                continue
            if milestone_id not in record.get("milestone_ids", []):
                errors.append(f"roadmap:{milestone_id}: evidence {evidence_id} lacks reverse link")
            evidence_status = str(record.get("status"))
            statuses.append(evidence_status)
            expired = _is_expired(record, as_of_date, f"evidence-index:{evidence_id}", errors)
            if status in ACTIVE_STATUSES and (evidence_status in BLOCKING_EVIDENCE or expired):
                errors.append(
                    f"roadmap:{milestone_id}: {evidence_status} evidence "
                    f"{evidence_id} is not verified/current"
                )
        if status == "awaiting_human_acceptance" and "pending_human" not in statuses:
            errors.append(
                f"roadmap:{milestone_id}: awaiting human acceptance lacks pending_human evidence"
            )

    for gate_id, gate in gate_index.items():
        applicability = gate.get("applicability", [])
        for milestone_id in applicability if isinstance(applicability, list) else []:
            milestone = milestone_index.get(str(milestone_id))
            if milestone is None:
                errors.append(f"quality-gates:{gate_id}: unknown milestone {milestone_id}")
            elif gate_id not in milestone.get("quantitative_exit_gates", []):
                errors.append(
                    f"quality-gates:{gate_id}: milestone {milestone_id} lacks reverse gate link"
                )
        threshold = gate.get("threshold")
        if gate.get("comparator") == "range" and isinstance(threshold, dict):
            minimum = threshold.get("minimum")
            maximum = threshold.get("maximum")
            if (
                isinstance(minimum, (int, float))
                and isinstance(maximum, (int, float))
                and minimum > maximum
            ):
                errors.append(f"quality-gates:{gate_id}: range minimum exceeds maximum")
        required_evidence = (
            list(gate.get("evidence_ids", [])) if isinstance(gate.get("evidence_ids"), list) else []
        )
        if gate.get("comparator") == "all" and isinstance(threshold, dict):
            required_evidence.extend(threshold.get("required_evidence_ids", []))
        for evidence_id in required_evidence:
            record = evidence_index.get(str(evidence_id))
            if record is None:
                errors.append(f"quality-gates:{gate_id}: unknown evidence {evidence_id}")
            elif gate_id not in record.get("gate_ids", []):
                errors.append(
                    f"quality-gates:{gate_id}: evidence {evidence_id} lacks reverse gate link"
                )

    for decision_id, decision in decision_index.items():
        if decision.get("status") == "accepted":
            _validate_verified_evidence_ids(
                decision,
                evidence_index,
                as_of_date,
                f"human-decisions:{decision_id}",
                errors,
            )
        for milestone_id in decision.get("blocked_milestones", []):
            milestone = milestone_index.get(str(milestone_id))
            if milestone is None:
                errors.append(f"human-decisions:{decision_id}: unknown milestone {milestone_id}")
            elif decision_id not in milestone.get(
                "human_external_decisions", []
            ) and decision_id != milestone.get("funding_gate"):
                errors.append(
                    f"human-decisions:{decision_id}: milestone {milestone_id} "
                    "lacks reverse decision link"
                )
        for evidence_id in decision.get("evidence_ids", []):
            record = evidence_index.get(str(evidence_id))
            if record is None:
                errors.append(f"human-decisions:{decision_id}: unknown evidence {evidence_id}")
            elif decision_id not in record.get("decision_ids", []):
                errors.append(
                    f"human-decisions:{decision_id}: evidence {evidence_id} "
                    "lacks reverse decision link"
                )
        _validate_security_review(decision, evidence_index, as_of_date, errors)

    for evidence_id, record in evidence_index.items():
        for milestone_id in record.get("milestone_ids", []):
            if milestone_id not in milestone_index:
                errors.append(f"evidence-index:{evidence_id}: unknown milestone {milestone_id}")
        for gate_id in record.get("gate_ids", []):
            if gate_id not in gate_index:
                errors.append(f"evidence-index:{evidence_id}: unknown gate {gate_id}")
        for decision_id in record.get("decision_ids", []):
            if decision_id not in decision_index:
                errors.append(f"evidence-index:{evidence_id}: unknown decision {decision_id}")
        superseded_by = record.get("superseded_by")
        if isinstance(superseded_by, str):
            if superseded_by == evidence_id:
                errors.append(f"evidence-index:{evidence_id}: cannot supersede itself")
            elif superseded_by not in evidence_index:
                errors.append(
                    f"evidence-index:{evidence_id}: unknown superseded_by {superseded_by}"
                )

    return sorted(set(errors))


def _safe_relative_path(raw_path: object) -> pathlib.PurePosixPath | None:
    if not isinstance(raw_path, str) or not raw_path or "\\" in raw_path or "\x00" in raw_path:
        return None
    if raw_path.startswith(("/", "//")) or re.match(r"^[A-Za-z]:", raw_path) or ":" in raw_path:
        return None
    path = pathlib.PurePosixPath(raw_path)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        return None
    return path


def collect_roadmap_errors(root: pathlib.Path, *, as_of_date: date | None = None) -> list[str]:
    """Load catalogs and add filesystem/date/digest checks without raising on bad input."""

    root = root.resolve()
    errors: list[str] = []
    schemas: dict[str, object] = {}
    documents: dict[str, object] = {}
    for name, filename in SCHEMA_FILES.items():
        path = root / "machine" / filename
        try:
            schemas[name] = _json_no_duplicates(path)
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
            errors.append(f"machine/{filename}: invalid JSON ({type(error).__name__})")
    for name, filename in CATALOG_FILES.items():
        path = root / "machine" / filename
        try:
            documents[name] = _json_no_duplicates(path)
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
            errors.append(f"machine/{filename}: invalid JSON ({type(error).__name__})")
    if errors:
        return sorted(errors)

    roadmap = documents["roadmap"]
    validation_date = as_of_date
    if validation_date is None:
        raw_date = roadmap.get("as_of_date") if isinstance(roadmap, dict) else None
        validation_date = _iso_date(raw_date, "roadmap.as_of_date", errors)
    if validation_date is None:
        return sorted(errors)
    errors.extend(
        validate_documents(
            roadmap,
            schemas,
            documents["quality-gates"],
            documents["human-decisions"],
            documents["evidence-index"],
            as_of_date=validation_date,
        )
    )

    tracked: set[str] | None = None
    try:
        git_executable = shutil.which("git")
        if git_executable is None:
            raise FileNotFoundError("git executable not found")
        result = subprocess.run(  # noqa: S603 -- fixed git argv, shell disabled
            [git_executable, "ls-files", "-z"],
            cwd=root,
            check=True,
            capture_output=True,
            timeout=10,
        )
        tracked = {item.decode("utf-8") for item in result.stdout.split(b"\0") if item}
    except (OSError, subprocess.SubprocessError, UnicodeError):
        errors.append("evidence-index: git could not enumerate tracked evidence")

    seen_paths: dict[str, str] = {}
    for record in _records(documents["evidence-index"], "evidence"):
        evidence_id = str(record.get("id"))
        raw_path = record.get("path")
        if raw_path is None:
            continue
        relative = _safe_relative_path(raw_path)
        if relative is None:
            errors.append(f"evidence-index:{evidence_id}: unsafe evidence path")
            continue
        normalized = relative.as_posix().casefold()
        if normalized in seen_paths:
            errors.append(
                f"evidence-index:{evidence_id}: duplicate evidence path "
                f"with {seen_paths[normalized]}"
            )
        else:
            seen_paths[normalized] = evidence_id
        candidate = root.joinpath(*relative.parts)
        try:
            resolved = candidate.resolve(strict=True)
            resolved.relative_to(root)
        except (OSError, ValueError):
            errors.append(f"evidence-index:{evidence_id}: missing or escaping evidence path")
            continue
        if candidate.is_symlink() or not resolved.is_file():
            errors.append(f"evidence-index:{evidence_id}: evidence path is not a regular file")
            continue
        if tracked is not None and relative.as_posix() not in tracked:
            errors.append(f"evidence-index:{evidence_id}: evidence path is not tracked")
        raw_digest = record.get("sha256")
        if not isinstance(raw_digest, str) or not re.fullmatch(r"[0-9a-f]{64}", raw_digest):
            errors.append(f"evidence-index:{evidence_id}: malformed lowercase SHA-256")
        elif hashlib.sha256(resolved.read_bytes()).hexdigest() != raw_digest:
            errors.append(f"evidence-index:{evidence_id}: SHA-256 mismatch")
        verified_at = (
            _iso_date(
                record.get("verified_at"), f"evidence-index:{evidence_id}.verified_at", errors
            )
            if record.get("verified_at") is not None
            else None
        )
        current_as_of = (
            _iso_date(
                record.get("current_as_of"), f"evidence-index:{evidence_id}.current_as_of", errors
            )
            if record.get("current_as_of") is not None
            else None
        )
        catalog_date = _iso_date(
            documents["evidence-index"].get("as_of_date"),  # type: ignore[union-attr]
            "evidence-index.as_of_date",
            errors,
        )
        if verified_at and current_as_of and verified_at > current_as_of:
            errors.append(f"evidence-index:{evidence_id}: verified_at is after current_as_of")
        if current_as_of and catalog_date and current_as_of > catalog_date:
            errors.append(f"evidence-index:{evidence_id}: current_as_of is after catalog date")
    return sorted(set(errors))


def _parse_table(
    lines: list[str], start: int, path: pathlib.Path
) -> tuple[list[str], list[list[str]], int]:
    table_lines: list[str] = []
    index = start
    while index < len(lines) and lines[index].startswith("|"):
        table_lines.append(lines[index])
        index += 1
    if len(table_lines) < 3:
        raise ValueError(f"{path}:{start + 1}: malformed Markdown table")
    columns = [cell.strip() for cell in table_lines[0].strip("|").split("|")]
    if not columns or any(not cell for cell in columns) or len(set(columns)) != len(columns):
        raise ValueError(f"{path}:{start + 1}: blank or duplicate table header")
    separators = [cell.strip() for cell in table_lines[1].strip("|").split("|")]
    if len(separators) != len(columns) or any(
        not re.fullmatch(r":?-{3,}:?", cell) for cell in separators
    ):
        raise ValueError(f"{path}:{start + 2}: malformed table separator")
    rows: list[list[str]] = []
    for offset, line in enumerate(table_lines[2:], start=2):
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != len(columns) or any(not cell for cell in cells):
            raise ValueError(f"{path}:{start + offset + 1}: ragged or blank table row")
        rows.append(cells)
    return columns, rows, index


def _section(lines: list[str], heading: str) -> list[str]:
    marker = f"## {heading}"
    start = lines.index(marker) + 1
    end = next(
        (index for index in range(start, len(lines)) if lines[index].startswith("## ")), len(lines)
    )
    return lines[start:end]


def _id_list(lines: list[str], heading: str, prefix: str) -> list[str]:
    section = _section(lines, heading)
    bullets = [line for line in section if line.startswith("- ")]
    if bullets == ["- None."]:
        return []
    if not bullets or "- None." in bullets:
        raise ValueError(f"{heading}: use either exact '- None.' or ID bullets")
    result: list[str] = []
    for line in bullets:
        match = ID_LINE.fullmatch(line)
        if match is None or not match.group(1).startswith(prefix):
            raise ValueError(f"{heading}: malformed ID bullet {line}")
        if match.group(1) in result:
            raise ValueError(f"{heading}: duplicate ID {match.group(1)}")
        result.append(match.group(1))
    return result


def _text_bullets(lines: list[str], heading: str) -> list[str]:
    bullets = [line[2:].strip() for line in _section(lines, heading) if line.startswith("- ")]
    if bullets == ["None."]:
        return ["None."]
    if not bullets or any(not bullet for bullet in bullets):
        raise ValueError(f"{heading}: requires non-empty bullets")
    return bullets


def parse_milestone_contract(path: pathlib.Path) -> dict[str, object]:
    """Strictly parse the canonical M02-M22 contract, including non-metadata tables."""

    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeError as error:
        raise ValueError(f"{path}: invalid UTF-8") from error
    if content.startswith("\ufeff"):
        raise ValueError(f"{path}: UTF-8 BOM is not allowed")
    lines = content.splitlines()
    if not lines:
        raise ValueError(f"{path}: empty contract")
    title_match = re.fullmatch(r"# Milestone (\d{1,2})(?::| —) (\S.*)", lines[0])
    if title_match is None:
        raise ValueError(f"{path}: malformed milestone H1")
    stable_id = f"M{int(title_match.group(1)):02d}"

    headings = [line[3:] for line in lines if line.startswith("## ")]
    if headings != list(CANONICAL_HEADINGS):
        raise ValueError(f"{path}: headings are missing, duplicated, unexpected, or out of order")

    table_start = next(
        (index for index, line in enumerate(lines) if line == "| Field | Value |"), -1
    )
    if table_start < 0:
        raise ValueError(f"{path}: missing metadata table")
    columns, rows, _ = _parse_table(lines, table_start, path)
    if columns != ["Field", "Value"]:
        raise ValueError(f"{path}: metadata columns must be Field and Value")
    if [row[0] for row in rows] != list(METADATA_FIELDS):
        raise ValueError(f"{path}: metadata fields are missing, duplicate, or unexpected")
    metadata = {row[0]: row[1] for row in rows}
    if metadata["Stable ID"] != stable_id:
        raise ValueError(f"{path}: H1 and Stable ID disagree")

    critical_path = metadata["Critical path"].strip("`").lower()
    if critical_path not in {"true", "false"}:
        raise ValueError(f"{path}: Critical path must be `true` or `false`")

    structured_tables: list[dict[str, object]] = []
    current_h2: str | None = None
    ordinals: dict[str, int] = {}
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            current_h2 = line[3:]
        if line.startswith("|"):
            parsed_columns, parsed_rows, next_index = _parse_table(lines, index, path)
            if index != table_start:
                if current_h2 is None:
                    raise ValueError(f"{path}:{index + 1}: table is outside an H2 section")
                ordinal = ordinals.get(current_h2, 0) + 1
                ordinals[current_h2] = ordinal
                structured_tables.append(
                    {
                        "section": current_h2,
                        "ordinal": ordinal,
                        "columns": parsed_columns,
                        "rows": parsed_rows,
                    }
                )
            index = next_index
            continue
        index += 1

    rollback = "\n".join(
        line for line in _section(lines, "Rollback and disable path") if line.strip()
    ).strip()
    if not rollback:
        raise ValueError(f"{path}: Rollback and disable path is empty")
    ownership = [
        line for line in _section(lines, "Ownership and acceptance") if line.startswith("- ")
    ]
    labels = ["- Owner:", "- Reviewers:", "- Acceptance authority:", "- Next milestone boundary:"]
    if len(ownership) != 4 or any(
        not ownership[index].startswith(label) for index, label in enumerate(labels)
    ):
        raise ValueError(f"{path}: ownership requires the exact four labels")
    owner = ownership[0].split(":", 1)[1].strip().removesuffix(".")
    reviewers = [
        item.strip().removesuffix(".") for item in ownership[1].split(":", 1)[1].split(",")
    ]
    if reviewers and reviewers[-1].startswith("and "):
        reviewers[-1] = reviewers[-1][len("and ") :]
    metadata_reviewers = [item.strip() for item in metadata["Reviewers"].split(";")]
    if owner != metadata["Owner"] or reviewers != metadata_reviewers:
        raise ValueError(f"{path}: metadata and ownership owner/reviewers disagree")

    funding = metadata["Funding gate"].strip("`")
    return {
        "stable_id": stable_id,
        "title": title_match.group(2),
        "stage": metadata["Stage"],
        "status": metadata["Status"].strip("`"),
        "type": metadata["Type"].strip("`"),
        "critical_path": critical_path == "true",
        "environment": metadata["Environment"].strip("`"),
        "provider_mode": metadata["Provider mode"].strip("`"),
        "spend_class": metadata["Spend class"].strip("`"),
        "funding_gate": None if funding == "None" else funding,
        "required_dependencies": _id_list(lines, "Required dependencies", "M"),
        "optional_dependencies": _id_list(lines, "Optional dependencies", "M"),
        "scope": _text_bullets(lines, "Scope"),
        "non_goals": _text_bullets(lines, "Explicit non-goals"),
        "security_privacy_tenant_impact": _text_bullets(
            lines, "Security, privacy, and tenant impact"
        ),
        "human_external_decisions": _id_list(lines, "External and human gates", ""),
        "quantitative_exit_gates": _id_list(lines, "Quantitative exit gates", "QG-"),
        "evidence_ids": _id_list(lines, "Required evidence", "EVID-"),
        "rollback_disable_path": rollback,
        "owner": owner,
        "reviewers": reviewers,
        "structured_tables": structured_tables,
    }
