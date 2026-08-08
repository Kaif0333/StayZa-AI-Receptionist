from __future__ import annotations

import re
import ssl
from datetime import UTC, datetime, timedelta
from pathlib import Path

import httpx
import pytest
import stayza.infrastructure.database as database_module
from fastapi import FastAPI
from pydantic import BaseModel, SecretStr, ValidationError
from stayza.auth.csrf import create_csrf_token, validate_csrf_token
from stayza.auth.jwt import generate_ed25519_key_files
from stayza.auth.mfa import generate_mfa_key_file
from stayza.auth.notifier import CapturingAuthNotifier
from stayza.config import Settings
from stayza.main import create_app

ALLOWED_ORIGIN = "http://localhost:3001"
EVIL_ORIGIN = "https://evil.example"
REQUEST_ID_PATTERN = re.compile(r"^req_[0-9a-f]{32}$")
TRACE_ID_PATTERN = re.compile(r"^trace_[0-9a-f]{32}$")


class ProductionReadyTestNotifier(CapturingAuthNotifier):
    production_ready = True


class MutationBody(BaseModel):
    display_name: str


def application_with_test_routes() -> FastAPI:
    application = create_app()

    @application.post("/api/v1/_test/mutation", include_in_schema=False)
    async def mutation(body: MutationBody) -> dict[str, str]:
        return {"display_name": body.display_name}

    @application.get("/api/v1/_test/failure", include_in_schema=False)
    async def failure() -> None:
        raise RuntimeError("postgresql://user:secret@private.example internal stack")

    return application


async def issue_csrf(client: httpx.AsyncClient) -> str:
    response = await client.get(
        "/api/v1/security/csrf",
        headers={"Origin": ALLOWED_ORIGIN},
    )
    assert response.status_code == 200
    token = response.json()["csrf_token"]
    assert isinstance(token, str)
    return token


@pytest.mark.unit
@pytest.mark.asyncio
async def test_versioned_api_and_openapi_error_contract_are_present() -> None:
    application = create_app()
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1")

    assert response.status_code == 200
    assert response.json() == {"service": "stayza-backend", "version": "v1"}
    schema = application.openapi()
    assert "/api/v1" in schema["paths"]
    assert "/api/v1/security/csrf" in schema["paths"]
    assert "/api/v1/auth/register" in schema["paths"]
    assert "/api/v1/auth/verify" in schema["paths"]
    assert "ErrorEnvelope" in schema["components"]["schemas"]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_request_context_and_security_headers_cover_success_and_errors() -> None:
    application = create_app()
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        success = await client.get("/api/v1")
        missing = await client.get("/api/v1/not-present")
        propagated = await client.get(
            "/api/v1",
            headers={
                "X-Request-ID": "req_client_12345678",
                "X-Trace-ID": "trace_aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
            },
        )
        rejected_identifiers = await client.get(
            "/api/v1",
            headers={
                "X-Request-ID": f"req_{'a' * 65}",
                "X-Trace-ID": "not-a-valid-trace",
            },
        )

    for response in (success, missing):
        assert REQUEST_ID_PATTERN.fullmatch(response.headers["x-request-id"])
        assert TRACE_ID_PATTERN.fullmatch(response.headers["x-trace-id"])
        assert response.headers["x-content-type-options"] == "nosniff"
        assert response.headers["x-frame-options"] == "DENY"
        assert response.headers["referrer-policy"] == "no-referrer"
        assert response.headers["cache-control"] == "no-store"
        assert response.headers["content-security-policy"] == (
            "default-src 'none'; frame-ancestors 'none'; base-uri 'none'"
        )
    assert missing.status_code == 404
    assert missing.json()["error"]["code"] == "RESOURCE_NOT_FOUND"
    assert propagated.headers["x-request-id"] == "req_client_12345678"
    assert propagated.headers["x-trace-id"] == "trace_aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    assert REQUEST_ID_PATTERN.fullmatch(rejected_identifiers.headers["x-request-id"])
    assert TRACE_ID_PATTERN.fullmatch(rejected_identifiers.headers["x-trace-id"])


@pytest.mark.unit
@pytest.mark.asyncio
async def test_validation_and_unhandled_errors_are_normalized_without_secrets(
    caplog: pytest.LogCaptureFixture,
) -> None:
    application = application_with_test_routes()
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        csrf_token = await issue_csrf(client)
        validation = await client.post(
            "/api/v1/_test/mutation",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
            json={"display_name": 42},
        )
        failure = await client.get("/api/v1/_test/failure", headers={"Origin": ALLOWED_ORIGIN})

    assert validation.status_code == 422
    assert validation.json()["error"]["code"] == "VALIDATION_ERROR"
    assert validation.json()["error"]["field_errors"] == [
        {
            "code": "string_type",
            "field": "body.display_name",
            "message": "Enter a valid value.",
        }
    ]
    assert failure.status_code == 500
    assert failure.json()["error"]["code"] == "INTERNAL_ERROR"
    assert failure.headers["access-control-allow-origin"] == ALLOWED_ORIGIN
    rendered = f"{failure.text}\n{caplog.text}".lower()
    for forbidden in ("postgresql://", "secret@", "traceback", "internal stack"):
        assert forbidden not in rendered


@pytest.mark.unit
@pytest.mark.asyncio
async def test_cors_is_exact_credentialed_and_never_wildcarded() -> None:
    application = application_with_test_routes()
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        allowed = await client.options(
            "/api/v1/_test/mutation",
            headers={
                "Origin": ALLOWED_ORIGIN,
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type,x-csrf-token",
            },
        )
        denied = await client.options(
            "/api/v1/_test/mutation",
            headers={
                "Origin": EVIL_ORIGIN,
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type,x-csrf-token",
            },
        )
        hostile_boundary = await client.options(
            "/api/v1/_test/mutation",
            headers={
                "Origin": f"{ALLOWED_ORIGIN}.evil.example",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type,x-csrf-token",
            },
        )
        simple = await client.get("/api/v1", headers={"Origin": ALLOWED_ORIGIN})

    assert allowed.status_code == 200
    assert allowed.headers["access-control-allow-origin"] == ALLOWED_ORIGIN
    assert allowed.headers["access-control-allow-credentials"] == "true"
    assert "*" not in allowed.headers["access-control-allow-methods"]
    assert "*" not in allowed.headers["access-control-allow-headers"]
    assert denied.status_code == 400
    assert "access-control-allow-origin" not in denied.headers
    assert hostile_boundary.status_code == 400
    assert "access-control-allow-origin" not in hostile_boundary.headers
    assert simple.headers["access-control-allow-origin"] == ALLOWED_ORIGIN
    assert simple.headers["access-control-expose-headers"] == "X-Request-ID, X-Trace-ID"


@pytest.mark.unit
def test_cors_configuration_rejects_wildcards_and_insecure_production_origins() -> None:
    with pytest.raises(ValidationError):
        Settings(cors_allowed_origins=("*",))

    with pytest.raises(ValidationError):
        Settings(
            app_env="production",
            public_marketing_url="https://stayza.example",
            csrf_signing_key="production-test-key-with-at-least-32-bytes",
            cors_allowed_origins=("http://app.stayza.example",),
        )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_csrf_rejects_missing_invalid_origin_and_authenticated_missing_tokens() -> None:
    application = application_with_test_routes()
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        missing = await client.post(
            "/api/v1/_test/mutation",
            headers={"Origin": ALLOWED_ORIGIN},
            json={"display_name": "StayZa"},
        )
        client.cookies.set("stayza_access", "simulated-auth-cookie")
        authenticated_missing = await client.post(
            "/api/v1/_test/mutation",
            headers={"Origin": ALLOWED_ORIGIN},
            json={"display_name": "StayZa"},
        )
        token = await issue_csrf(client)
        invalid_origin = await client.post(
            "/api/v1/_test/mutation",
            headers={"Origin": EVIL_ORIGIN, "X-CSRF-Token": token},
            json={"display_name": "StayZa"},
        )
        missing_origin = await client.post(
            "/api/v1/_test/mutation",
            headers={"X-CSRF-Token": token},
            json={"display_name": "StayZa"},
        )

    for response in (missing, authenticated_missing, invalid_origin, missing_origin):
        assert response.status_code == 403
        assert response.json()["error"]["code"] == "CSRF_INVALID"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_csrf_issuance_rejects_disallowed_origins_without_setting_cookies() -> None:
    transport = httpx.ASGITransport(app=create_app())
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get(
            "/api/v1/security/csrf",
            headers={"Origin": EVIL_ORIGIN},
        )

    assert response.status_code == 403
    assert response.json()["error"]["code"] == "CSRF_INVALID"
    assert response.headers.get_list("set-cookie") == []


@pytest.mark.unit
@pytest.mark.asyncio
async def test_csrf_valid_request_referer_fallback_and_old_binding_replay() -> None:
    application = application_with_test_routes()
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        first_token = await issue_csrf(client)
        valid = await client.post(
            "/api/v1/_test/mutation",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": first_token},
            json={"display_name": "StayZa"},
        )
        referer_fallback = await client.post(
            "/api/v1/_test/mutation",
            headers={"Referer": f"{ALLOWED_ORIGIN}/workspace", "X-CSRF-Token": first_token},
            json={"display_name": "StayZa"},
        )
        second_token = await issue_csrf(client)
        replay = await client.post(
            "/api/v1/_test/mutation",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": first_token},
            json={"display_name": "StayZa"},
        )
        current = await client.post(
            "/api/v1/_test/mutation",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": second_token},
            json={"display_name": "StayZa"},
        )

    assert valid.status_code == 200
    assert referer_fallback.status_code == 200
    assert replay.status_code == 403
    assert replay.json()["error"]["code"] == "CSRF_INVALID"
    assert current.status_code == 200


@pytest.mark.unit
@pytest.mark.asyncio
async def test_csrf_cookie_flags_separate_readable_token_from_http_only_binding() -> None:
    transport = httpx.ASGITransport(app=create_app())
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get(
            "/api/v1/security/csrf",
            headers={"Origin": ALLOWED_ORIGIN},
        )

    cookies = response.headers.get_list("set-cookie")
    binding_cookie = next(cookie for cookie in cookies if cookie.startswith("stayza_csrf_binding="))
    token_cookie = next(cookie for cookie in cookies if cookie.startswith("stayza_csrf="))
    assert "HttpOnly" in binding_cookie
    assert "HttpOnly" not in token_cookie
    for cookie in cookies:
        assert "Path=/" in cookie
        assert "SameSite=lax" in cookie
        assert "Secure" not in cookie
        assert "Domain=" not in cookie


@pytest.mark.unit
def test_csrf_token_is_bound_signed_and_expiring() -> None:
    key = "test-signing-key-with-at-least-32-bytes"
    issued_at = datetime(2026, 7, 14, tzinfo=UTC)
    token = create_csrf_token("binding-a", key, now=issued_at)

    assert validate_csrf_token(
        token,
        "binding-a",
        key,
        max_age=timedelta(hours=1),
        now=issued_at + timedelta(minutes=59),
    )
    assert not validate_csrf_token(
        token,
        "binding-b",
        key,
        max_age=timedelta(hours=1),
        now=issued_at + timedelta(minutes=1),
    )
    assert not validate_csrf_token(
        token,
        "binding-a",
        key,
        max_age=timedelta(hours=1),
        now=issued_at + timedelta(hours=2),
    )
    assert not validate_csrf_token(
        f"{token[:-1]}x",
        "binding-a",
        key,
        max_age=timedelta(hours=1),
        now=issued_at + timedelta(minutes=1),
    )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_production_responses_enable_hsts(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        database_module,
        "create_verified_tls_context",
        lambda _path: ssl.create_default_context(),
    )
    private_key = tmp_path / "production-private.pem"
    public_key = tmp_path / "production-public.pem"
    generate_ed25519_key_files(private_key, public_key)
    mfa_key = tmp_path / "production-mfa.key"
    generate_mfa_key_file(mfa_key)
    settings = Settings(
        app_env="production",
        public_marketing_url="https://stayza.example.com",
        public_hotel_url="https://app.stayza.example.com",
        public_admin_url="https://admin.stayza.example.com",
        public_api_url="https://api.stayza.example.com",
        browser_cookie_site_domain="stayza.example.com",
        csrf_signing_key="production-test-key-with-at-least-32-bytes",
        password_pepper=SecretStr("production-password-pepper-with-at-least-32-bytes"),
        verification_token_pepper=SecretStr("production-token-pepper-with-at-least-32-bytes"),
        session_token_pepper=SecretStr("production-session-pepper-with-at-least-32-bytes"),
        rate_limit_pepper=SecretStr("production-rate-limit-pepper-with-at-least-32-bytes"),
        mfa_recovery_pepper=SecretStr("production-mfa-recovery-pepper-with-at-least-32-bytes"),
        mfa_challenge_pepper=SecretStr("production-mfa-challenge-pepper-with-at-least-32-bytes"),
        mfa_active_key_id="production-mfa-key",
        mfa_key_paths={"production-mfa-key": mfa_key},
        jwt_active_key_id="production-test-key",
        jwt_private_key_path=private_key,
        jwt_public_keys={"production-test-key": public_key},
        cors_allowed_origins=(
            "https://stayza.example.com",
            "https://app.stayza.example.com",
            "https://admin.stayza.example.com",
        ),
        database_provider="supabase",
        database_runtime_connection_mode="session_pooler",
        database_tls_ca_path=Path("/production/secrets/stayza-postgres-ca.crt"),
        database_project_reference="projectref",
        database_url=(
            "postgresql+asyncpg://stayza_app.projectref:runtime-test-secret@"
            "aws-0-ap-south-1.pooler.supabase.com:5432/postgres"
        ),
        redis_url=(
            "rediss://default:production-test-redis-password@cache.stayza.example.com:6379/0"
        ),
    )
    transport = httpx.ASGITransport(
        app=create_app(settings, auth_notifier=ProductionReadyTestNotifier())
    )
    async with httpx.AsyncClient(
        transport=transport, base_url="https://api.stayza.example.com"
    ) as client:
        response = await client.get("/api/v1")
        csrf = await client.get(
            "/api/v1/security/csrf",
            headers={"Origin": "https://app.stayza.example.com"},
        )
        docs = await client.get("/docs")
        schema = await client.get("/openapi.json")

    assert response.headers["strict-transport-security"] == (
        "max-age=63072000; includeSubDomains; preload"
    )
    production_cookies = csrf.headers.get_list("set-cookie")
    assert any(cookie.startswith("__Host-stayza_csrf=") for cookie in production_cookies)
    assert any(cookie.startswith("__Host-stayza_csrf_binding=") for cookie in production_cookies)
    assert all("Secure" in cookie for cookie in production_cookies)
    assert all("Domain=" not in cookie for cookie in production_cookies)
    assert docs.status_code == 404
    assert schema.status_code == 404


@pytest.mark.unit
@pytest.mark.asyncio
async def test_local_api_documentation_is_available_under_a_scoped_policy() -> None:
    transport = httpx.ASGITransport(app=create_app())
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        docs = await client.get("/docs")

    assert docs.status_code == 200
    policy = docs.headers["content-security-policy"]
    assert "script-src https://cdn.jsdelivr.net" in policy
    assert "connect-src 'self'" in policy
