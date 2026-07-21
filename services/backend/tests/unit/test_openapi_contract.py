from __future__ import annotations

import json
from pathlib import Path

import yaml  # type: ignore[import-untyped]  # PyYAML does not bundle type stubs.
from stayza.api.openapi_contract import OPERATION_CONTRACTS, build_openapi_schema
from stayza.common.errors import IMPLEMENTED_ERROR_SPECS
from stayza.main import create_app
from stayza.tenancy.permissions import PermissionCode

ROOT = Path(__file__).resolve().parents[4]
OPENAPI_ARTIFACT = ROOT / "docs" / "api" / "openapi.json"


def test_openapi_artifact_is_deterministic_and_current() -> None:
    first = build_openapi_schema(create_app())
    second = build_openapi_schema(create_app())

    assert json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True)
    assert json.loads(OPENAPI_ARTIFACT.read_text(encoding="utf-8")) == first


def test_every_v1_operation_has_security_and_authority_metadata() -> None:
    schema = build_openapi_schema(create_app())
    documented = {
        (method.upper(), path)
        for path, item in schema["paths"].items()
        if path.startswith("/api/v1")
        for method in item
        if method in {"get", "post", "put", "patch", "delete"}
    }

    assert documented == set(OPERATION_CONTRACTS)
    permission_codes = {permission.value for permission in PermissionCode}
    implemented_errors = {spec.code: spec for spec in IMPLEMENTED_ERROR_SPECS}
    assert len(implemented_errors) == len(IMPLEMENTED_ERROR_SPECS)
    for key, contract in OPERATION_CONTRACTS.items():
        operation = schema["paths"][key[1]][key[0].lower()]
        assert operation["x-stayza-authentication"] == contract.authentication
        assert operation["x-stayza-tenant-scope"] == contract.tenant_scope
        assert set(operation["x-stayza-permissions"]) <= permission_codes
        assert set(operation["x-stayza-error-codes"]) <= set(implemented_errors)
        assert operation["x-stayza-idempotency-key"] is contract.idempotency_key
        for code in operation["x-stayza-error-codes"]:
            response = operation["responses"][str(implemented_errors[code].status_code)]
            assert response["content"]["application/json"]["schema"] == {
                "$ref": "#/components/schemas/ErrorEnvelope"
            }
        parameter_names = {
            parameter["name"].lower() for parameter in operation.get("parameters", [])
        }
        assert "x-organization-id" not in parameter_names
        assert "x-property-id" not in parameter_names


def test_machine_error_and_permission_catalogs_match_runtime_contracts() -> None:
    error_catalog = yaml.safe_load(
        (ROOT / "machine" / "api-error-catalog.yaml").read_text(encoding="utf-8")
    )
    errors = {item["code"]: item for item in error_catalog["errors"]}
    implemented = {spec.code: spec for spec in IMPLEMENTED_ERROR_SPECS}

    assert {item["implementation_status"] for item in errors.values()} <= {
        "implemented",
        "reserved",
    }
    assert {
        code for code, item in errors.items() if item["implementation_status"] == "implemented"
    } == set(implemented)
    for code, spec in implemented.items():
        assert errors[code]["http"] == spec.status_code
        assert errors[code]["retryable"] is spec.retryable
        assert errors[code]["message"] == spec.message

    required_approved_codes = {
        "AUTH_VERIFICATION_REQUIRED",
        "AUTH_MFA_INVALID",
        "CSRF_VALIDATION_FAILED",
        "SUPPORT_GRANT_REQUIRED",
        "SUPPORT_GRANT_EXPIRED",
    }
    assert required_approved_codes <= set(errors)
    human_catalog = (ROOT / "docs" / "03-architecture" / "API_ERROR_CATALOG.md").read_text(
        encoding="utf-8"
    )
    for item in errors.values():
        assert f"`{item['code']}`" in human_catalog
        assert item["message"] in human_catalog

    permission_catalog = yaml.safe_load(
        (ROOT / "machine" / "roles-permissions.yaml").read_text(encoding="utf-8")
    )
    assert set(permission_catalog["permissions"]) == {
        permission.value for permission in PermissionCode
    }


def test_milestone_one_machine_traceability_covers_contract_boundaries() -> None:
    raw = json.loads(
        (ROOT / "machine" / "requirements-traceability.json").read_text(encoding="utf-8")
    )
    # Schema v2: wrapped object with a "requirements" array; each entry has
    # "requirement" (str) and "milestone_ids" (list of milestone ID strings).
    items = raw["requirements"] if isinstance(raw, dict) else raw
    milestone_one_requirements = {
        item["requirement"] for item in items if "M01" in item.get("milestone_ids", [])
    }

    assert {
        "Tenant isolation",
        "Secure authentication and revocable sessions",
        "Permission-based tenant RBAC",
        "Time-bounded support access",
        "Append-only redacted audit evidence",
        "Deterministic OpenAPI and typed cookie client",
    } <= milestone_one_requirements
