from __future__ import annotations

import unicodedata
import uuid
from pathlib import Path

import pytest
from pwdlib import PasswordHash
from pwdlib.hashers.argon2 import Argon2Hasher
from pydantic import SecretStr, ValidationError
from stayza.auth.identifiers import IdentifierError, canonicalize_email, canonicalize_phone
from stayza.auth.notifier import LocalSimulatorAuthNotifier
from stayza.auth.passwords import PasswordManager, PasswordPolicyError, validate_password
from stayza.auth.schemas import RegistrationRequest
from stayza.auth.tokens import (
    create_verification_token,
    hash_token,
    verification_token_organization,
)
from stayza.config import Settings
from stayza.main import create_app

PASSWORD_PEPPER = "unit-password-pepper-with-at-least-32-bytes"
TOKEN_PEPPER = "unit-token-pepper-with-at-least-32-bytes"


@pytest.mark.unit
def test_email_and_indian_phone_identifiers_are_canonicalized() -> None:
    assert canonicalize_email("  OWNER@Example.COM ") == "owner@example.com"
    assert canonicalize_phone("98765 43210") == "+919876543210"
    assert canonicalize_phone("+91 (98765) 43210") == "+919876543210"
    assert canonicalize_phone("0044 20 7946 0958") == "+442079460958"


@pytest.mark.unit
@pytest.mark.parametrize(
    ("canonicalizer", "value"),
    [
        (canonicalize_email, "not-an-email"),
        (canonicalize_email, "owner@example.com\nBCC:attacker@example.com"),
        (canonicalize_phone, "+91 123"),
        (canonicalize_phone, "+91 98765 43210 ext 5"),
    ],
)
def test_invalid_identifiers_fail_closed(canonicalizer: object, value: str) -> None:
    with pytest.raises(IdentifierError):
        canonicalizer(value)  # type: ignore[operator]


@pytest.mark.unit
def test_password_policy_accepts_unicode_spaces_and_no_composition_rule() -> None:
    password = "correct horse बैटरी staple"
    normalized = validate_password(password)

    assert normalized == unicodedata.normalize("NFC", password)
    assert validate_password("this is a long lowercase passphrase")


@pytest.mark.unit
@pytest.mark.parametrize(
    ("password", "code"),
    [
        ("short password", "PASSWORD_TOO_SHORT"),
        ("a" * 129, "PASSWORD_TOO_LONG"),
        ("passwordpassword", "PASSWORD_BLOCKLISTED"),
        ("StayZa", "PASSWORD_TOO_SHORT"),
    ],
)
def test_password_policy_rejects_length_and_blocklist_failures(password: str, code: str) -> None:
    with pytest.raises(PasswordPolicyError) as captured:
        validate_password(password)

    assert captured.value.code == code


@pytest.mark.unit
def test_password_policy_blocks_exact_context_values_without_substring_rules() -> None:
    with pytest.raises(PasswordPolicyError, match="different password") as captured:
        validate_password("ocean view resort", context_values=("Ocean View Resort",))
    assert captured.value.code == "PASSWORD_BLOCKLISTED"

    assert validate_password("ocean view resort has a long unique phrase")


@pytest.mark.unit
def test_argon2id_hashes_are_salted_peppered_and_upgradeable() -> None:
    password = "A long multilingual पासवर्ड phrase"
    current = PasswordManager(PASSWORD_PEPPER)
    first = current.hash(password)
    second = current.hash(password)

    assert first.startswith("$argon2id$v=19$m=19456,t=2,p=1$")
    assert first != second
    assert current.verify_and_update(password, first) == (True, None)
    assert PasswordManager("different-pepper-with-at-least-32-bytes").verify_and_update(
        password, first
    ) == (False, None)

    legacy = PasswordManager(
        PASSWORD_PEPPER,
        password_hash=PasswordHash([Argon2Hasher(memory_cost=7168, time_cost=2, parallelism=1)]),
    )
    legacy_hash = legacy.hash(password)
    valid, upgraded_hash = current.verify_and_update(password, legacy_hash)
    assert valid is True
    assert upgraded_hash is not None
    assert upgraded_hash.startswith("$argon2id$v=19$m=19456,t=2,p=1$")


@pytest.mark.unit
def test_verification_tokens_are_scoped_hashed_and_purpose_bound() -> None:
    organization_id = uuid.uuid4()
    token = create_verification_token(organization_id)

    assert verification_token_organization(token) == organization_id
    assert verification_token_organization(f"{token}tampered") is None
    verification_hash = hash_token(token, "registration-verification", TOKEN_PEPPER)
    assert len(verification_hash) == 32
    assert verification_hash != token.encode()
    assert verification_hash != hash_token(token, "password-reset", TOKEN_PEPPER)


@pytest.mark.unit
def test_public_registration_schema_rejects_internal_role_injection() -> None:
    with pytest.raises(ValidationError):
        RegistrationRequest.model_validate(
            {
                "organization_name": "Ocean View Resort",
                "email": "owner@example.com",
                "password": "a sufficiently long passphrase",
                "role": "STAYZA_ADMIN",
            }
        )


@pytest.mark.unit
@pytest.mark.parametrize(
    ("email", "phone"),
    [
        (None, None),
        ("owner@example.com", "+919876543210"),
    ],
)
def test_public_registration_schema_requires_exactly_one_identifier(
    email: str | None,
    phone: str | None,
) -> None:
    with pytest.raises(ValidationError, match="exactly one"):
        RegistrationRequest.model_validate(
            {
                "organization_name": "Ocean View Resort",
                "email": email,
                "phone": phone,
                "password": "a sufficiently long passphrase",
            }
        )


@pytest.mark.unit
@pytest.mark.parametrize(
    ("email", "phone"),
    [
        ("owner@example.com", None),
        (None, "+919876543210"),
    ],
)
def test_public_registration_schema_accepts_one_identifier(
    email: str | None,
    phone: str | None,
) -> None:
    request = RegistrationRequest.model_validate(
        {
            "organization_name": "Ocean View Resort",
            "email": email,
            "phone": phone,
            "password": "a sufficiently long passphrase",
        }
    )

    assert request.email == email
    assert request.phone == phone


@pytest.mark.unit
def test_production_app_fails_closed_without_an_approved_notifier() -> None:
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
        mfa_key_paths={"production-mfa-key": Path("/production/secrets/mfa-aes.key")},
        jwt_active_key_id="production-test-key",
        jwt_private_key_path=Path("/production/secrets/jwt-private.pem"),
        jwt_public_keys={"production-test-key": Path("/production/secrets/jwt-public.pem")},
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

    with pytest.raises(ValueError, match="approved auth notifier"):
        create_app(settings)


@pytest.mark.unit
@pytest.mark.asyncio
async def test_local_app_uses_a_clearly_labeled_non_delivery_simulator() -> None:
    application = create_app()
    try:
        assert isinstance(application.state.auth_notifier, LocalSimulatorAuthNotifier)
        assert application.state.auth_notifier.production_ready is False
    finally:
        await application.state.database_engine.dispose()
