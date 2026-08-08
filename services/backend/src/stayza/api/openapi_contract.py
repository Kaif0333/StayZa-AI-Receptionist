from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from stayza.common.errors import IMPLEMENTED_ERROR_SPECS
from stayza.tenancy.permissions import PermissionCode

AuthenticationMode = Literal[
    "public",
    "public-or-session-cookie",
    "session-cookie",
    "refresh-cookie",
    "mfa-challenge-cookie",
]
TenantScope = Literal["none", "organization", "property"]


@dataclass(frozen=True, slots=True)
class OperationContract:
    authentication: AuthenticationMode
    tenant_scope: TenantScope = "none"
    permissions: tuple[PermissionCode, ...] = ()
    error_codes: tuple[str, ...] = ()
    idempotency_key: bool = False


def _contract(
    authentication: AuthenticationMode,
    *,
    tenant_scope: TenantScope = "none",
    permissions: tuple[PermissionCode, ...] = (),
    errors: tuple[str, ...] = (),
    idempotency_key: bool = False,
) -> OperationContract:
    shared = ("VALIDATION_ERROR", "INTERNAL_ERROR")
    return OperationContract(
        authentication=authentication,
        tenant_scope=tenant_scope,
        permissions=permissions,
        error_codes=tuple(dict.fromkeys((*errors, *shared))),
        idempotency_key=idempotency_key,
    )


_CSRF = ("CSRF_INVALID",)
_SESSION = ("AUTHENTICATION_REQUIRED", "AUTH_SESSION_EXPIRED", "AUTH_SESSION_REVOKED")
_TENANT = (*_SESSION, "RESOURCE_NOT_FOUND", "PERMISSION_DENIED")
_AUTH_FLOW_ERRORS = ("AUTH_RATE_LIMITED", "PROVIDER_TEMPORARILY_UNAVAILABLE")

OPERATION_CONTRACTS: dict[tuple[str, str], OperationContract] = {
    ("GET", "/api/v1"): _contract("public"),
    ("GET", "/api/v1/security/csrf"): _contract("public", errors=_CSRF),
    ("POST", "/api/v1/public/leads"): _contract(
        "public",
        errors=(
            *_CSRF,
            "REQUEST_REJECTED",
            "IDEMPOTENCY_CONFLICT",
            "RATE_LIMITED",
            "PROVIDER_TEMPORARILY_UNAVAILABLE",
        ),
        idempotency_key=True,
    ),
    ("POST", "/api/v1/public/analytics"): _contract(
        "public",
        errors=(
            *_CSRF,
            "REQUEST_REJECTED",
            "RATE_LIMITED",
            "PROVIDER_TEMPORARILY_UNAVAILABLE",
        ),
    ),
    ("POST", "/api/v1/admin/business-leads/{lead_id}/export"): _contract(
        "session-cookie",
        permissions=(PermissionCode.PLATFORM_USER_ADMIN,),
        errors=(
            *_CSRF,
            *_SESSION,
            "PERMISSION_DENIED",
            "RESOURCE_NOT_FOUND",
            "PROVIDER_TEMPORARILY_UNAVAILABLE",
        ),
    ),
    ("DELETE", "/api/v1/admin/business-leads/{lead_id}"): _contract(
        "session-cookie",
        permissions=(PermissionCode.PLATFORM_USER_ADMIN,),
        errors=(
            *_CSRF,
            *_SESSION,
            "PERMISSION_DENIED",
            "RESOURCE_NOT_FOUND",
            "PROVIDER_TEMPORARILY_UNAVAILABLE",
        ),
    ),
    ("POST", "/api/v1/admin/business-leads/retention/purge"): _contract(
        "session-cookie",
        permissions=(PermissionCode.PLATFORM_USER_ADMIN,),
        errors=(
            *_CSRF,
            *_SESSION,
            "PERMISSION_DENIED",
            "PROVIDER_TEMPORARILY_UNAVAILABLE",
        ),
    ),
    ("POST", "/api/v1/auth/register"): _contract("public", errors=(*_CSRF, *_AUTH_FLOW_ERRORS)),
    ("POST", "/api/v1/auth/verification/resend"): _contract(
        "public",
        errors=(*_CSRF, *_AUTH_FLOW_ERRORS),
    ),
    ("POST", "/api/v1/auth/verify"): _contract(
        "public", errors=(*_CSRF, "AUTH_VERIFICATION_INVALID")
    ),
    ("POST", "/api/v1/auth/login"): _contract(
        "public",
        errors=(*_CSRF, "AUTH_INVALID_CREDENTIALS", "AUTH_MFA_REQUIRED", *_AUTH_FLOW_ERRORS),
    ),
    ("POST", "/api/v1/auth/mfa/challenge"): _contract(
        "public",
        errors=(*_CSRF, "AUTH_INVALID_CREDENTIALS", "AUTH_MFA_REQUIRED", *_AUTH_FLOW_ERRORS),
    ),
    ("POST", "/api/v1/auth/mfa/verify"): _contract(
        "mfa-challenge-cookie", errors=(*_CSRF, "AUTH_MFA_REQUIRED", *_AUTH_FLOW_ERRORS)
    ),
    ("POST", "/api/v1/auth/mfa/enrollment"): _contract(
        "session-cookie", errors=(*_CSRF, *_SESSION, "AUTH_MFA_REQUIRED")
    ),
    ("POST", "/api/v1/auth/mfa/enrollment/confirm"): _contract(
        "session-cookie", errors=(*_CSRF, *_SESSION, "AUTH_MFA_REQUIRED", *_AUTH_FLOW_ERRORS)
    ),
    ("DELETE", "/api/v1/auth/mfa/enrollment"): _contract(
        "session-cookie", errors=(*_CSRF, *_SESSION, "AUTH_MFA_REQUIRED", *_AUTH_FLOW_ERRORS)
    ),
    ("POST", "/api/v1/auth/refresh"): _contract(
        "refresh-cookie",
        errors=(
            *_CSRF,
            "AUTHENTICATION_REQUIRED",
            "AUTH_SESSION_EXPIRED",
            "AUTH_SESSION_REVOKED",
            "AUTH_REFRESH_REUSE_DETECTED",
            *_AUTH_FLOW_ERRORS,
        ),
    ),
    ("POST", "/api/v1/auth/logout"): _contract(
        "refresh-cookie",
        errors=(*_CSRF, "AUTHENTICATION_REQUIRED", "PROVIDER_TEMPORARILY_UNAVAILABLE"),
    ),
    ("GET", "/api/v1/auth/session"): _contract("session-cookie", errors=_SESSION),
    ("GET", "/api/v1/auth/admin/session"): _contract("session-cookie", errors=_SESSION),
    ("GET", "/api/v1/auth/sessions"): _contract("session-cookie", errors=_SESSION),
    ("DELETE", "/api/v1/auth/sessions/{session_id}"): _contract(
        "session-cookie", errors=(*_CSRF, *_SESSION, "RESOURCE_NOT_FOUND")
    ),
    ("POST", "/api/v1/auth/forgot-password"): _contract(
        "public", errors=(*_CSRF, *_AUTH_FLOW_ERRORS)
    ),
    ("POST", "/api/v1/auth/reset-password"): _contract(
        "public", errors=(*_CSRF, "AUTH_RECOVERY_INVALID", *_AUTH_FLOW_ERRORS)
    ),
    ("GET", "/api/v1/organizations"): _contract("session-cookie", errors=_SESSION),
    ("GET", "/api/v1/organizations/{organization_id}"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.ORGANIZATION_VIEW,),
        errors=_TENANT,
    ),
    ("PATCH", "/api/v1/organizations/{organization_id}"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.ORGANIZATION_EDIT,),
        errors=(*_CSRF, *_TENANT, "VERSION_CONFLICT"),
    ),
    ("GET", "/api/v1/organizations/{organization_id}/memberships"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.TEAM_VIEW,),
        errors=_TENANT,
    ),
    ("POST", "/api/v1/organizations/{organization_id}/invitations"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.TEAM_INVITE,),
        errors=(*_CSRF, *_TENANT, "IDEMPOTENCY_CONFLICT"),
        idempotency_key=True,
    ),
    ("POST", "/api/v1/invitations/accept"): _contract(
        "public-or-session-cookie",
        errors=(*_CSRF, *_SESSION, "REQUEST_REJECTED", "AUTH_INVALID_CREDENTIALS"),
    ),
    ("PATCH", "/api/v1/memberships/{membership_id}"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.TEAM_SUSPEND,),
        errors=(*_CSRF, *_TENANT, "VERSION_CONFLICT"),
    ),
    ("PUT", "/api/v1/memberships/{membership_id}/roles"): _contract(
        "session-cookie",
        tenant_scope="property",
        permissions=(PermissionCode.TEAM_ASSIGN_ROLES,),
        errors=(*_CSRF, *_TENANT, "VERSION_CONFLICT"),
    ),
    ("DELETE", "/api/v1/memberships/{membership_id}"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.TEAM_SUSPEND,),
        errors=(*_CSRF, *_TENANT, "VERSION_CONFLICT"),
    ),
    ("GET", "/api/v1/organizations/{organization_id}/properties"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.PROPERTY_VIEW,),
        errors=_TENANT,
    ),
    ("POST", "/api/v1/organizations/{organization_id}/properties"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.PROPERTY_CREATE,),
        errors=(*_CSRF, *_TENANT),
    ),
    ("GET", "/api/v1/properties/{property_id}"): _contract(
        "session-cookie",
        tenant_scope="property",
        permissions=(PermissionCode.PROPERTY_VIEW,),
        errors=_TENANT,
    ),
    ("PATCH", "/api/v1/properties/{property_id}"): _contract(
        "session-cookie",
        tenant_scope="property",
        permissions=(PermissionCode.PROPERTY_EDIT,),
        errors=(*_CSRF, *_TENANT, "VERSION_CONFLICT"),
    ),
    ("GET", "/api/v1/organizations/{organization_id}/support-grants"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.SUPPORT_GRANT_ACCESS,),
        errors=_TENANT,
    ),
    ("POST", "/api/v1/organizations/{organization_id}/support-grants"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.SUPPORT_GRANT_ACCESS,),
        errors=(*_CSRF, *_TENANT, "IDEMPOTENCY_CONFLICT"),
        idempotency_key=True,
    ),
    ("DELETE", "/api/v1/support-grants/{grant_id}"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.SUPPORT_REVOKE_ACCESS,),
        errors=(*_CSRF, *_TENANT, "VERSION_CONFLICT"),
    ),
    ("GET", "/api/v1/organizations/{organization_id}/audit-events"): _contract(
        "session-cookie",
        tenant_scope="organization",
        permissions=(PermissionCode.AUDIT_VIEW,),
        errors=_TENANT,
    ),
}

_SECURITY_SCHEMES: dict[str, dict[str, str]] = {
    "CookieSession": {
        "type": "apiKey",
        "in": "cookie",
        "name": "stayza_access",
        "description": "HttpOnly access cookie; production uses the __Host-stayza_access name.",
    },
    "CookieRefresh": {
        "type": "apiKey",
        "in": "cookie",
        "name": "stayza_refresh",
        "description": "HttpOnly refresh cookie; production uses the __Host-stayza_refresh name.",
    },
    "MfaChallengeCookie": {
        "type": "apiKey",
        "in": "cookie",
        "name": "stayza_mfa_challenge",
        "description": "Short-lived HttpOnly admin pre-authentication challenge cookie.",
    },
}


def _security(authentication: AuthenticationMode) -> list[dict[str, list[str]]]:
    if authentication == "session-cookie":
        return [{"CookieSession": []}]
    if authentication == "refresh-cookie":
        return [{"CookieRefresh": []}]
    if authentication == "mfa-challenge-cookie":
        return [{"MfaChallengeCookie": []}]
    if authentication == "public-or-session-cookie":
        return [{}, {"CookieSession": []}]
    return []


def build_openapi_schema(app: FastAPI) -> dict[str, Any]:
    schema = get_openapi(
        title=app.title,
        version=app.version,
        openapi_version=app.openapi_version,
        summary=app.summary,
        description=app.description,
        routes=app.routes,
        webhooks=app.webhooks.routes,
        tags=app.openapi_tags,
        servers=app.servers,
        terms_of_service=app.terms_of_service,
        contact=app.contact,
        license_info=app.license_info,
        separate_input_output_schemas=app.separate_input_output_schemas,
        external_docs=getattr(app, "external_docs", None),
    )
    components = schema.setdefault("components", {})
    components.setdefault("securitySchemes", {}).update(_SECURITY_SCHEMES)
    schema["x-stayza-contract-version"] = "milestone-2-candidate"
    schema["x-stayza-client-tenant-ids-authoritative"] = False
    schema["x-stayza-implemented-error-codes"] = sorted(
        spec.code for spec in IMPLEMENTED_ERROR_SPECS
    )
    schema["x-stayza-permission-codes"] = sorted(permission.value for permission in PermissionCode)

    actual_operations: set[tuple[str, str]] = set()
    for path, path_item in schema["paths"].items():
        if not path.startswith("/api/v1"):
            continue
        for method in ("get", "post", "put", "patch", "delete"):
            operation = path_item.get(method)
            if operation is None:
                continue
            key = (method.upper(), path)
            actual_operations.add(key)
            contract = OPERATION_CONTRACTS.get(key)
            if contract is None:
                raise RuntimeError(f"Missing OpenAPI operation contract for {key[0]} {key[1]}")
            operation["security"] = _security(contract.authentication)
            operation["x-stayza-authentication"] = contract.authentication
            operation["x-stayza-tenant-scope"] = contract.tenant_scope
            operation["x-stayza-permissions"] = sorted(
                permission.value for permission in contract.permissions
            )
            operation["x-stayza-error-codes"] = sorted(contract.error_codes)
            operation["x-stayza-idempotency-key"] = contract.idempotency_key
            if method != "get":
                parameters = operation.setdefault("parameters", [])
                if not any(parameter.get("name") == "X-CSRF-Token" for parameter in parameters):
                    parameters.append(
                        {
                            "name": "X-CSRF-Token",
                            "in": "header",
                            "required": True,
                            "schema": {"type": "string"},
                            "description": (
                                "Signed double-submit CSRF token issued by the CSRF endpoint."
                            ),
                        }
                    )
            if contract.idempotency_key and not any(
                parameter.get("name") == "Idempotency-Key"
                for parameter in operation.get("parameters", [])
            ):
                raise RuntimeError(f"Idempotent operation lacks its required header: {key}")

    missing_routes = set(OPERATION_CONTRACTS) - actual_operations
    if missing_routes:
        formatted = ", ".join(f"{method} {path}" for method, path in sorted(missing_routes))
        raise RuntimeError(f"OpenAPI contracts reference missing routes: {formatted}")
    return schema
