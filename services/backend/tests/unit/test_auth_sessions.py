from __future__ import annotations

import uuid
from datetime import UTC, datetime, timedelta
from pathlib import Path

import jwt
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from fastapi import Response
from pydantic import SecretStr
from stayza.auth.cookies import clear_session_cookies, set_session_cookies
from stayza.auth.jwt import JwtService, JwtValidationError
from stayza.auth.rate_limit import fingerprint_dimension
from stayza.auth.schemas import RefreshRequest
from stayza.auth.sessions import create_refresh_token, hash_refresh_token, refresh_token_session_id
from stayza.config import Settings

TOKEN_PEPPER = "unit-session-token-pepper-with-at-least-32-bytes"


@pytest.mark.unit
def test_refresh_request_requires_one_explicit_supported_audience() -> None:
    assert RefreshRequest.model_validate({"audience": "app"}).audience == "app"
    assert RefreshRequest.model_validate({"audience": "admin"}).audience == "admin"
    for body in ({}, {"audience": "marketing"}, {"audience": "app", "extra": True}):
        with pytest.raises(ValueError):
            RefreshRequest.model_validate(body)


@pytest.mark.unit
def test_public_application_origins_are_normalized_and_distinct() -> None:
    settings = Settings(
        public_marketing_url="HTTP://LOCALHOST:3000",
        public_hotel_url="HTTP://LOCALHOST:3001",
        public_admin_url="HTTP://LOCALHOST:3002",
        public_api_url="HTTP://LOCALHOST:8000",
    )
    assert settings.public_marketing_url == "http://localhost:3000"
    assert settings.public_hotel_url == "http://localhost:3001"
    assert settings.public_admin_url == "http://localhost:3002"
    assert settings.public_api_url == "http://localhost:8000"

    with pytest.raises(ValueError, match="distinct origins"):
        Settings(public_admin_url="http://localhost:3001")


def jwt_service() -> tuple[JwtService, bytes, bytes]:
    private_key = Ed25519PrivateKey.generate()
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    public_pem = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    service = JwtService(
        private_key_pem=private_pem,
        public_keys={"test-2026-07": public_pem},
        active_key_id="test-2026-07",
        issuer="https://api.stayza.test",
        access_ttl=timedelta(minutes=10),
        leeway=timedelta(seconds=5),
    )
    return service, private_pem, public_pem


@pytest.mark.unit
def test_access_jwt_requires_fixed_eddsa_identity_session_and_time_claims() -> None:
    service, _private_pem, _public_pem = jwt_service()
    now = datetime(2026, 7, 15, 8, 0, tzinfo=UTC)
    user_id = uuid.uuid4()
    session_id = uuid.uuid4()

    token = service.issue_access_token(
        user_id=user_id,
        session_id=session_id,
        audience="app",
        now=now,
    )
    claims = service.decode_access_token(token, audience="app", now=now)

    assert claims.user_id == user_id
    assert claims.session_id == session_id
    assert claims.audience == "app"
    assert claims.expires_at == now + timedelta(minutes=10)
    assert jwt.get_unverified_header(token) == {
        "alg": "EdDSA",
        "kid": "test-2026-07",
        "typ": "JWT",
    }
    unverified = jwt.decode(token, options={"verify_signature": False})
    assert "permissions" not in unverified
    assert "roles" not in unverified
    assert set(unverified) == {"aud", "exp", "iat", "iss", "jti", "nbf", "sid", "sub"}


@pytest.mark.unit
def test_access_jwt_rejects_audience_expiry_unknown_key_algorithm_and_missing_claims() -> None:
    service, private_pem, _public_pem = jwt_service()
    now = datetime(2026, 7, 15, 8, 0, tzinfo=UTC)
    token = service.issue_access_token(
        user_id=uuid.uuid4(),
        session_id=uuid.uuid4(),
        audience="app",
        now=now,
    )

    with pytest.raises(JwtValidationError):
        service.decode_access_token(token, audience="admin", now=now)
    with pytest.raises(JwtValidationError):
        service.decode_access_token(token, audience="app", now=now + timedelta(minutes=11))

    unknown_key = jwt.encode(
        {
            "aud": "app",
            "exp": now + timedelta(minutes=10),
            "iat": now,
            "iss": "https://api.stayza.test",
            "jti": str(uuid.uuid4()),
            "nbf": now,
            "sid": str(uuid.uuid4()),
            "sub": str(uuid.uuid4()),
        },
        private_pem,
        algorithm="EdDSA",
        headers={"kid": "unknown", "typ": "JWT"},
    )
    missing_session = jwt.encode(
        {
            "aud": "app",
            "exp": now + timedelta(minutes=10),
            "iat": now,
            "iss": "https://api.stayza.test",
            "jti": str(uuid.uuid4()),
            "nbf": now,
            "sub": str(uuid.uuid4()),
        },
        private_pem,
        algorithm="EdDSA",
        headers={"kid": "test-2026-07", "typ": "JWT"},
    )
    for invalid in (unknown_key, missing_session, "not-a-jwt"):
        with pytest.raises(JwtValidationError):
            service.decode_access_token(invalid, audience="app", now=now)


@pytest.mark.unit
def test_jwt_service_fails_closed_when_active_public_key_does_not_match_private_key() -> None:
    _service, private_pem, _public_pem = jwt_service()
    other_private_key = Ed25519PrivateKey.generate()
    other_public_pem = other_private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )

    with pytest.raises(ValueError, match="must match"):
        JwtService(
            private_key_pem=private_pem,
            public_keys={"test-2026-07": other_public_pem},
            active_key_id="test-2026-07",
            issuer="https://api.stayza.test",
            access_ttl=timedelta(minutes=10),
            leeway=timedelta(seconds=5),
        )


@pytest.mark.unit
def test_refresh_tokens_are_random_lookup_scoped_purpose_bound_and_hashed_at_rest() -> None:
    session_id = uuid.uuid4()
    first = create_refresh_token(session_id)
    second = create_refresh_token(session_id)

    assert first != second
    assert refresh_token_session_id(first) == session_id
    assert refresh_token_session_id(f"{first}tampered") is None
    first_hash = hash_refresh_token(first, TOKEN_PEPPER)
    assert len(first_hash) == 32
    assert first_hash != first.encode()
    assert first_hash != hash_refresh_token(second, TOKEN_PEPPER)


@pytest.mark.unit
def test_session_cookies_are_http_only_host_scoped_and_cleared_consistently() -> None:
    settings = Settings()
    response = Response()
    set_session_cookies(
        response,
        settings,
        access_token="access-secret",
        refresh_token="refresh-secret",
        csrf_token="csrf-token",
        csrf_binding="session-binding",
    )

    cookies = response.headers.getlist("set-cookie")
    access = next(cookie for cookie in cookies if cookie.startswith("stayza_access="))
    refresh = next(cookie for cookie in cookies if cookie.startswith("stayza_refresh="))
    for cookie in (access, refresh):
        assert "HttpOnly" in cookie
        assert "Path=/" in cookie
        assert "SameSite=lax" in cookie
        assert "Domain=" not in cookie
        assert "Secure" not in cookie
    assert "access-secret" not in bytes(response.body).decode()
    assert "refresh-secret" not in bytes(response.body).decode()

    cleared = Response()
    clear_session_cookies(cleared, settings)
    cleared_headers = cleared.headers.getlist("set-cookie")
    assert any(
        cookie.startswith("stayza_access=") and "Max-Age=0" in cookie for cookie in cleared_headers
    )
    assert any(
        cookie.startswith("stayza_refresh=") and "Max-Age=0" in cookie for cookie in cleared_headers
    )


@pytest.mark.unit
def test_rate_limit_dimensions_are_pseudonymous_purpose_bound_and_never_raw() -> None:
    pepper = "rate-limit-pepper-with-at-least-32-bytes"
    email = "owner@example.com"
    ip_address = "203.0.113.10"

    identifier_key = fingerprint_dimension("login-identifier", email, pepper)
    ip_key = fingerprint_dimension("login-ip", ip_address, pepper)

    assert identifier_key != ip_key
    assert email not in identifier_key
    assert ip_address not in ip_key
    assert len(identifier_key) == len(ip_key) == 43


@pytest.mark.unit
def test_production_configuration_rejects_local_jwt_key_files() -> None:
    with pytest.raises(ValueError, match="cannot use local JWT key files"):
        Settings(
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
            mfa_challenge_pepper=SecretStr(
                "production-mfa-challenge-pepper-with-at-least-32-bytes"
            ),
            mfa_active_key_id="production-mfa-key",
            mfa_key_paths={"production-mfa-key": Path("/production/secrets/mfa-aes.key")},
            jwt_active_key_id="production-test-key",
            jwt_public_keys={"production-test-key": Path("/production/secrets/jwt-public.pem")},
            cors_allowed_origins=(
                "https://stayza.example.com",
                "https://app.stayza.example.com",
                "https://admin.stayza.example.com",
            ),
        )
