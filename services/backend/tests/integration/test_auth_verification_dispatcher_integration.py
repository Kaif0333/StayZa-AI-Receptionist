from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator
from pathlib import Path

import httpx
import pytest
import stayza.config as config_module
from pydantic import SecretStr
from sqlalchemy import text
from stayza.auth.jwt import generate_ed25519_key_files
from stayza.auth.mfa import generate_mfa_key_file
from stayza.auth.notifier import CapturingAuthNotifier, VerificationDelivery
from stayza.auth.verification_delivery import VerificationDeliveryProcessor
from stayza.config import Settings, get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.infrastructure.redis import create_redis_client
from stayza.main import create_app

ALLOWED_ORIGIN = "https://hotel.stayza.example.com"
MARKETING_ORIGIN = "https://stayza.example.com"
ADMIN_ORIGIN = "https://admin.stayza.example.com"


class ProductionReadyCapturingAuthNotifier(CapturingAuthNotifier):
    production_ready = True

    def __init__(self) -> None:
        super().__init__()
        self.delivery_recorded = asyncio.Event()

    async def send_verification(self, delivery: VerificationDelivery) -> None:
        await super().send_verification(delivery)
        self.delivery_recorded.set()


def non_local_settings(tmp_path: Path) -> Settings:
    local = get_settings()
    jwt_private_key = tmp_path / "jwt-private.pem"
    jwt_public_key = tmp_path / "jwt-public.pem"
    mfa_key = tmp_path / "mfa-aes.key"
    generate_ed25519_key_files(jwt_private_key, jwt_public_key)
    generate_mfa_key_file(mfa_key)
    return Settings(
        app_env="staging",
        public_marketing_url=MARKETING_ORIGIN,
        public_hotel_url=ALLOWED_ORIGIN,
        public_admin_url=ADMIN_ORIGIN,
        public_api_url="https://api.stayza.example.com",
        browser_cookie_site_domain="stayza.example.com",
        cors_allowed_origins=(MARKETING_ORIGIN, ALLOWED_ORIGIN, ADMIN_ORIGIN),
        csrf_signing_key="dispatcher-test-csrf-key-with-at-least-32-bytes",
        password_pepper=SecretStr("dispatcher-test-password-pepper-with-at-least-32-bytes"),
        verification_token_pepper=SecretStr(
            "dispatcher-test-verification-pepper-with-at-least-32-bytes"
        ),
        session_token_pepper=SecretStr("dispatcher-test-session-pepper-with-at-least-32-bytes"),
        rate_limit_pepper=SecretStr("dispatcher-test-rate-limit-pepper-with-at-least-32-bytes"),
        mfa_recovery_pepper=SecretStr("dispatcher-test-mfa-recovery-pepper-with-at-least-32-bytes"),
        mfa_challenge_pepper=SecretStr(
            "dispatcher-test-mfa-challenge-pepper-with-at-least-32-bytes"
        ),
        mfa_active_key_id="dispatcher-test-mfa-key",
        mfa_key_paths={"dispatcher-test-mfa-key": mfa_key},
        jwt_active_key_id="dispatcher-test-jwt-key",
        jwt_private_key_path=jwt_private_key,
        jwt_public_keys={"dispatcher-test-jwt-key": jwt_public_key},
        database_url=local.database_url,
        redis_url=local.redis_url,
        verification_delivery_poll_interval_seconds=0.1,
    )


async def reset_auth_state() -> None:
    settings = get_settings()
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(
                text(
                    "TRUNCATE TABLE audit_events, auth_verification_outbox, membership_roles, "
                    "auth_verification_resend_commands, memberships, organizations, "
                    "verification_tokens, users CASCADE"
                )
            )
    finally:
        await engine.dispose()
    redis = create_redis_client(settings.redis_url)
    try:
        keys = [key async for key in redis.scan_iter(match="stayza:auth:*")]
        if keys:
            await redis.delete(*keys)
    finally:
        await redis.aclose()


@pytest.fixture(autouse=True)
async def clean_auth_state() -> AsyncIterator[None]:
    await reset_auth_state()
    try:
        yield
    finally:
        await reset_auth_state()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_local_lifespan_does_not_start_delivery_dispatcher() -> None:
    application = create_app(get_settings())

    async with application.router.lifespan_context(application):
        assert application.state.verification_delivery_dispatcher_task is None
        assert application.state.verification_resend_command_task is not None


@pytest.mark.integration
@pytest.mark.asyncio
async def test_local_lifespan_resend_worker_reaches_capturing_notifier() -> None:
    notifier = CapturingAuthNotifier()
    settings = get_settings().model_copy(
        update={"verification_delivery_poll_interval_seconds": 0.1}
    )
    application = create_app(settings, auth_notifier=notifier)
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)

    async with application.router.lifespan_context(application):
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            csrf = await client.get(
                "/api/v1/security/csrf",
                headers={"Origin": "http://localhost:3001"},
            )
            assert csrf.status_code == 200
            headers = {
                "Origin": "http://localhost:3001",
                "X-CSRF-Token": str(csrf.json()["csrf_token"]),
            }
            registered = await client.post(
                "/api/v1/auth/register",
                headers=headers,
                json={
                    "organization_name": "Local Resend Test Hotel",
                    "email": "local-resend-owner@example.com",
                    "password": "A unique local resend integration passphrase",
                },
            )
            assert registered.status_code == 202
            assert len(notifier.deliveries) == 1

            resent = await client.post(
                "/api/v1/auth/verification/resend",
                headers=headers,
                json={"identifier": "local-resend-owner@example.com"},
            )
            assert resent.status_code == 202
            for _ in range(40):
                if len(notifier.deliveries) == 2:
                    break
                await asyncio.sleep(0.05)

    assert len(notifier.deliveries) == 2


@pytest.mark.integration
@pytest.mark.asyncio
async def test_non_local_lifespan_dispatches_pending_verification_and_stops(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # This test needs non-local worker scheduling against the isolated local
    # integration database. Managed-target validation has dedicated unit
    # coverage and remains active in every application/runtime path.
    monkeypatch.setattr(
        config_module,
        "validate_runtime_database_configuration",
        lambda **_values: None,
    )
    monkeypatch.setattr(
        config_module,
        "validate_nonlocal_redis_configuration",
        lambda **_values: None,
    )
    notifier = ProductionReadyCapturingAuthNotifier()
    application = create_app(non_local_settings(tmp_path), auth_notifier=notifier)
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    dispatcher_task: asyncio.Task[None] | None = None

    async with application.router.lifespan_context(application):
        dispatcher_task = application.state.verification_delivery_dispatcher_task
        assert dispatcher_task is not None
        assert not dispatcher_task.done()
        async with httpx.AsyncClient(
            transport=transport, base_url="https://api.stayza.example.com"
        ) as client:
            csrf = await client.get(
                "/api/v1/security/csrf",
                headers={"Origin": ALLOWED_ORIGIN},
            )
            assert csrf.status_code == 200
            registered = await client.post(
                "/api/v1/auth/register",
                headers={
                    "Origin": ALLOWED_ORIGIN,
                    "X-CSRF-Token": str(csrf.json()["csrf_token"]),
                },
                json={
                    "organization_name": "Dispatcher Test Hotel",
                    "email": "dispatcher-owner@example.com",
                    "password": "A unique dispatcher integration passphrase",
                },
            )
            assert registered.status_code == 202
            await asyncio.wait_for(notifier.delivery_recorded.wait(), timeout=3)

    assert dispatcher_task is not None
    assert dispatcher_task.cancelled()
    assert application.state.verification_delivery_dispatcher_task is None
    assert len(notifier.deliveries) == 1

    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            status = (
                await connection.execute(text("SELECT status FROM auth_verification_outbox"))
            ).scalar_one()
    finally:
        await engine.dispose()
    assert status == "delivered"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_expired_delivery_worker_cannot_finalize_a_newer_claim(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        config_module,
        "validate_runtime_database_configuration",
        lambda **_values: None,
    )
    monkeypatch.setattr(
        config_module,
        "validate_nonlocal_redis_configuration",
        lambda **_values: None,
    )
    application = create_app(
        non_local_settings(tmp_path),
        auth_notifier=ProductionReadyCapturingAuthNotifier(),
    )
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    processor: VerificationDeliveryProcessor = application.state.verification_delivery_processor

    try:
        async with httpx.AsyncClient(
            transport=transport,
            base_url="https://api.stayza.example.com",
        ) as client:
            csrf = await client.get(
                "/api/v1/security/csrf",
                headers={"Origin": ALLOWED_ORIGIN},
            )
            registered = await client.post(
                "/api/v1/auth/register",
                headers={
                    "Origin": ALLOWED_ORIGIN,
                    "X-CSRF-Token": str(csrf.json()["csrf_token"]),
                },
                json={
                    "organization_name": "Claim Fence Test Hotel",
                    "email": "claim-fence-owner@example.com",
                    "password": "A unique claim fence integration passphrase",
                },
            )
            assert registered.status_code == 202

        first_consumed, first_claim = await processor._claim(delivery_id=None)
        assert first_consumed is True
        assert first_claim is not None

        engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with engine.begin() as connection:
                await connection.execute(
                    text(
                        "UPDATE auth_verification_outbox "
                        "SET lease_expires_at = now() - interval '1 second' "
                        "WHERE id = :delivery_id"
                    ),
                    {"delivery_id": first_claim.delivery_id},
                )
        finally:
            await engine.dispose()

        second_consumed, second_claim = await processor._claim(delivery_id=None)
        assert second_consumed is True
        assert second_claim is not None
        assert second_claim.delivery_id == first_claim.delivery_id
        assert second_claim.attempt_count == first_claim.attempt_count + 1

        await processor._finish_success(first_claim)

        engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with engine.connect() as connection:
                active = (
                    (
                        await connection.execute(
                            text(
                                "SELECT status, attempt_count, encrypted_payload "
                                "FROM auth_verification_outbox WHERE id = :delivery_id"
                            ),
                            {"delivery_id": first_claim.delivery_id},
                        )
                    )
                    .mappings()
                    .one()
                )
        finally:
            await engine.dispose()
        assert active["status"] == "processing"
        assert active["attempt_count"] == second_claim.attempt_count
        assert bytes(active["encrypted_payload"]) != b"redacted"

        await processor._finish_success(second_claim)

        engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with engine.connect() as connection:
                terminal = (
                    (
                        await connection.execute(
                            text(
                                "SELECT status, encrypted_payload FROM auth_verification_outbox "
                                "WHERE id = :delivery_id"
                            ),
                            {"delivery_id": first_claim.delivery_id},
                        )
                    )
                    .mappings()
                    .one()
                )
        finally:
            await engine.dispose()
        assert terminal["status"] == "delivered"
        assert bytes(terminal["encrypted_payload"]) == b"redacted"
    finally:
        await application.state.database_engine.dispose()
