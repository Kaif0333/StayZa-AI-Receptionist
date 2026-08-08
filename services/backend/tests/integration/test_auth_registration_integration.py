from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from typing import Any

import httpx
import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine, async_sessionmaker
from stayza.auth.notifier import CapturingAuthNotifier
from stayza.auth.repository import AuthRepository
from stayza.auth.verification_delivery import (
    VerificationDeliveryCipher,
    VerificationDeliveryProcessor,
)
from stayza.auth.verification_resend import (
    VerificationResendCommandCipher,
    VerificationResendCommandProcessor,
)
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.infrastructure.redis import create_redis_client
from stayza.main import create_app

ALLOWED_ORIGIN = "http://localhost:3001"
GENERIC_REGISTRATION_RESPONSE = {
    "status": "accepted",
    "message": "If these details can be used, verification instructions will be sent.",
}


async def reset_auth_rows() -> None:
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


async def reset_auth_rate_limits() -> None:
    client = create_redis_client(get_settings().redis_url)
    try:
        keys = [key async for key in client.scan_iter(match="stayza:auth:*")]
        if keys:
            await client.delete(*keys)
    finally:
        await client.aclose()


@pytest.fixture(autouse=True)
async def clean_registration_rows() -> AsyncIterator[None]:
    await reset_auth_rows()
    await reset_auth_rate_limits()
    try:
        yield
    finally:
        await reset_auth_rows()
        await reset_auth_rate_limits()


@asynccontextmanager
async def registration_client(
    notifier: CapturingAuthNotifier,
) -> AsyncIterator[httpx.AsyncClient]:
    application = create_app(auth_notifier=notifier)
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    try:
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            yield client
    finally:
        await application.state.database_engine.dispose()


async def issue_csrf(client: httpx.AsyncClient) -> str:
    response = await client.get(
        "/api/v1/security/csrf",
        headers={"Origin": ALLOWED_ORIGIN},
    )
    assert response.status_code == 200
    return str(response.json()["csrf_token"])


def build_resend_processors(
    notifier: CapturingAuthNotifier,
) -> tuple[
    AsyncEngine,
    VerificationResendCommandProcessor,
    VerificationDeliveryProcessor,
]:
    settings = get_settings()
    engine = create_database_engine(settings.database_url)
    session_factory = async_sessionmaker(engine, expire_on_commit=False)
    command_cipher = VerificationResendCommandCipher.from_key_paths(
        key_paths=settings.mfa_key_paths,
        active_key_id=settings.mfa_active_key_id,
    )
    delivery_cipher = VerificationDeliveryCipher.from_key_paths(
        key_paths=settings.mfa_key_paths,
        active_key_id=settings.mfa_active_key_id,
    )
    delivery_processor = VerificationDeliveryProcessor(
        session_factory=session_factory,
        cipher=delivery_cipher,
        notifier=notifier,
        process_inline=True,
    )
    command_processor = VerificationResendCommandProcessor(
        session_factory=session_factory,
        command_cipher=command_cipher,
        delivery_cipher=delivery_cipher,
        delivery_processor=delivery_processor,
        verification_token_pepper=settings.verification_token_pepper.get_secret_value(),
        verification_token_ttl_seconds=settings.verification_token_ttl_seconds,
    )
    return engine, command_processor, delivery_processor


async def process_resend_commands(notifier: CapturingAuthNotifier) -> int:
    engine, command_processor, _delivery_processor = build_resend_processors(notifier)
    try:
        completed = await command_processor.process_pending(limit=25)
        return completed
    finally:
        await engine.dispose()


async def resend_command_snapshot() -> list[dict[str, Any]]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            rows = (
                await connection.execute(
                    text(
                        "SELECT id, encrypted_payload, encryption_key_id, status, "
                        "attempt_count, last_error_code FROM auth_verification_resend_commands "
                        "ORDER BY created_at, id"
                    )
                )
            ).mappings()
            return [dict(row) for row in rows]
    finally:
        await engine.dispose()


def registration_payload(**overrides: object) -> dict[str, object]:
    payload: dict[str, object] = {
        "organization_name": "Ocean View Resort",
        "email": "owner@ocean-view.example.com",
        "password": "A unique hotel owner passphrase 2026",
    }
    payload.update(overrides)
    return payload


async def post_registration(
    client: httpx.AsyncClient,
    csrf_token: str,
    payload: dict[str, object] | None = None,
) -> httpx.Response:
    return await client.post(
        "/api/v1/auth/register",
        headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
        json=payload or registration_payload(),
    )


async def database_snapshot() -> dict[str, Any]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            user = (
                (
                    await connection.execute(
                        text(
                            "SELECT id, email_canonical, phone_canonical, password_hash, status, "
                            "email_verified_at, phone_verified_at FROM users"
                        )
                    )
                )
                .mappings()
                .one_or_none()
            )
            organization = (
                (
                    await connection.execute(
                        text("SELECT id, created_by_user_id, status, slug FROM organizations")
                    )
                )
                .mappings()
                .one_or_none()
            )
            membership = (
                (
                    await connection.execute(
                        text(
                            "SELECT id, organization_id, user_id, status, joined_at "
                            "FROM memberships"
                        )
                    )
                )
                .mappings()
                .one_or_none()
            )
            role = (
                (
                    await connection.execute(
                        text(
                            "SELECT roles.code, roles.is_internal FROM membership_roles "
                            "JOIN roles ON roles.id = membership_roles.role_id"
                        )
                    )
                )
                .mappings()
                .one_or_none()
            )
            tokens = (
                (
                    await connection.execute(
                        text(
                            "SELECT identifier_kind, token_hash, expires_at, consumed_at "
                            "FROM verification_tokens ORDER BY identifier_kind"
                        )
                    )
                )
                .mappings()
                .all()
            )
            audit_count = (
                await connection.execute(text("SELECT count(*) FROM audit_events"))
            ).scalar_one()
            return {
                "user": user,
                "organization": organization,
                "membership": membership,
                "role": role,
                "tokens": tokens,
                "audit_count": audit_count,
            }
    finally:
        await engine.dispose()


async def outbox_snapshot() -> list[dict[str, Any]]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            rows = (
                await connection.execute(
                    text(
                        "SELECT verification_token_id, identifier_kind, encrypted_payload, "
                        "encryption_key_id, status, attempt_count, available_at, delivered_at, "
                        "last_error_code FROM auth_verification_outbox ORDER BY created_at, id"
                    )
                )
            ).mappings()
            return [dict(row) for row in rows]
    finally:
        await engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_registration_and_verification_bootstrap_owner_atomically() -> None:
    notifier = CapturingAuthNotifier()
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        registered = await post_registration(client, csrf_token)

        assert registered.status_code == 202
        assert registered.json() == GENERIC_REGISTRATION_RESPONSE
        assert len(notifier.deliveries) == 1
        raw_token = notifier.deliveries[0].token
        before = await database_snapshot()
        assert before["user"]["email_canonical"] == "owner@ocean-view.example.com"
        assert before["user"]["phone_canonical"] is None
        assert before["user"]["password_hash"].startswith("$argon2id$")
        assert before["user"]["status"] == "pending_verification"
        assert before["organization"]["created_by_user_id"] == before["user"]["id"]
        assert before["organization"]["status"] == "pending_verification"
        assert before["membership"]["status"] == "pending_verification"
        assert before["role"] == {"code": "ORG_OWNER", "is_internal": False}
        assert len(before["tokens"]) == 1
        assert bytes(before["tokens"][0]["token_hash"]) != raw_token.encode()
        assert before["audit_count"] == 1
        outbox = await outbox_snapshot()
        assert len(outbox) == 1
        assert outbox[0]["identifier_kind"] == "email"
        assert outbox[0]["status"] == "delivered"
        assert outbox[0]["attempt_count"] == 1
        assert outbox[0]["delivered_at"] is not None
        assert bytes(outbox[0]["encrypted_payload"]) == b"redacted"
        assert outbox[0]["encryption_key_id"] == "redacted"
        assert b"owner@ocean-view.example.com" not in bytes(outbox[0]["encrypted_payload"])
        assert raw_token.encode() not in bytes(outbox[0]["encrypted_payload"])

        verified = await client.post(
            "/api/v1/auth/verify",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
            json={"token": raw_token},
        )
        replay = await client.post(
            "/api/v1/auth/verify",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
            json={"token": raw_token},
        )

    assert verified.status_code == 200
    assert verified.json() == {"status": "verified"}
    assert replay.status_code == 400
    assert replay.json()["error"]["code"] == "AUTH_VERIFICATION_INVALID"
    after = await database_snapshot()
    assert after["user"]["status"] == "active"
    assert after["user"]["email_verified_at"] is not None
    assert after["organization"]["status"] == "active"
    assert after["membership"]["status"] == "active"
    assert after["membership"]["joined_at"] is not None
    assert after["tokens"][0]["consumed_at"] is not None
    assert after["audit_count"] == 2


@pytest.mark.integration
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "payload",
    [
        registration_payload(email=None),
        registration_payload(phone="+919876543210"),
    ],
    ids=["missing-identifier", "multiple-identifiers"],
)
async def test_registration_rejects_missing_or_multiple_identifiers_without_bootstrap(
    payload: dict[str, object],
) -> None:
    notifier = CapturingAuthNotifier()
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        response = await post_registration(client, csrf_token, payload)

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"
    assert notifier.deliveries == []
    snapshot = await database_snapshot()
    assert snapshot["user"] is None
    assert snapshot["organization"] is None
    assert snapshot["membership"] is None
    assert snapshot["tokens"] == []
    assert snapshot["audit_count"] == 0


@pytest.mark.integration
@pytest.mark.asyncio
async def test_duplicate_registration_is_generic_and_concurrency_safe() -> None:
    notifier = CapturingAuthNotifier()
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        first, second = await asyncio.gather(
            post_registration(client, csrf_token),
            post_registration(client, csrf_token),
        )

    assert first.status_code == second.status_code == 202
    assert first.json() == second.json() == GENERIC_REGISTRATION_RESPONSE
    assert len(notifier.deliveries) == 1
    snapshot = await database_snapshot()
    assert snapshot["user"] is not None
    assert snapshot["organization"] is not None
    assert len(snapshot["tokens"]) == 1
    assert len(await outbox_snapshot()) == 1


@pytest.mark.integration
@pytest.mark.asyncio
async def test_phone_only_registration_normalizes_and_verifies_the_phone_identifier() -> None:
    notifier = CapturingAuthNotifier()
    payload = registration_payload(email=None, phone="98765 43210")
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        registered = await post_registration(client, csrf_token, payload)
        assert registered.status_code == 202
        assert registered.json() == GENERIC_REGISTRATION_RESPONSE
        assert len(notifier.deliveries) == 1
        assert notifier.deliveries[0].identifier_kind == "phone"
        verified = await client.post(
            "/api/v1/auth/verify",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
            json={"token": notifier.deliveries[0].token},
        )

    assert verified.status_code == 200
    snapshot = await database_snapshot()
    assert snapshot["user"]["email_canonical"] is None
    assert snapshot["user"]["phone_canonical"] == "+919876543210"
    assert snapshot["user"]["phone_verified_at"] is not None


@pytest.mark.integration
@pytest.mark.asyncio
async def test_delivery_failure_keeps_atomic_registration_and_retryable_outbox_without_secret_logs(
    caplog: pytest.LogCaptureFixture,
) -> None:
    notifier = CapturingAuthNotifier(fail_delivery=True)
    payload = registration_payload(
        email="rollback-secret@ocean-view.example.com",
        password="Never log this unique password phrase",
    )
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        response = await post_registration(client, csrf_token, payload)

    assert response.status_code == 202
    assert response.json() == GENERIC_REGISTRATION_RESPONSE
    snapshot = await database_snapshot()
    assert snapshot["user"] is not None
    assert snapshot["organization"] is not None
    assert len(snapshot["tokens"]) == 1
    outbox = await outbox_snapshot()
    assert len(outbox) == 1
    assert outbox[0]["status"] == "pending"
    assert outbox[0]["attempt_count"] == 1
    assert outbox[0]["last_error_code"] == "provider_unavailable"
    rendered = f"{response.text}\n{caplog.text}".lower()
    assert "rollback-secret@ocean-view.example.com" not in rendered
    assert "never log this unique password phrase" not in rendered


@pytest.mark.integration
@pytest.mark.asyncio
async def test_pending_delivery_can_be_retried_by_a_fresh_provider_worker() -> None:
    failing_notifier = CapturingAuthNotifier(fail_delivery=True)
    application = create_app(auth_notifier=failing_notifier)
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    recovery_notifier = CapturingAuthNotifier()
    try:
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            csrf_token = await issue_csrf(client)
            registered = await post_registration(client, csrf_token)
            assert registered.status_code == 202

            owner_engine = create_database_engine(get_migration_settings().migration_database_url)
            try:
                async with owner_engine.begin() as connection:
                    await connection.execute(
                        text(
                            "UPDATE auth_verification_outbox "
                            "SET available_at = now() WHERE status = 'pending'"
                        )
                    )
            finally:
                await owner_engine.dispose()

            recovery_processor = VerificationDeliveryProcessor(
                session_factory=application.state.database_session_factory,
                cipher=application.state.verification_delivery_cipher,
                notifier=recovery_notifier,
                process_inline=False,
            )
            assert await recovery_processor.process_pending(limit=5) == 1
            assert len(recovery_notifier.deliveries) == 1
            verified = await client.post(
                "/api/v1/auth/verify",
                headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
                json={"token": recovery_notifier.deliveries[0].token},
            )
            assert verified.status_code == 200
    finally:
        await application.state.database_engine.dispose()

    outbox = await outbox_snapshot()
    assert len(outbox) == 1
    assert outbox[0]["status"] == "delivered"
    assert outbox[0]["attempt_count"] == 2
    assert outbox[0]["last_error_code"] is None


@pytest.mark.integration
@pytest.mark.asyncio
async def test_verification_outbox_runtime_privileges_are_least_privilege() -> None:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            privileges = (
                await connection.execute(
                    text(
                        "SELECT "
                        "has_table_privilege('stayza_app', "
                        "'public.auth_verification_outbox', 'SELECT'), "
                        "has_table_privilege('stayza_app', "
                        "'public.auth_verification_outbox', 'INSERT'), "
                        "has_table_privilege('stayza_app', "
                        "'public.auth_verification_outbox', 'UPDATE'), "
                        "has_table_privilege('stayza_app', "
                        "'public.auth_verification_outbox', 'DELETE'), "
                        "has_table_privilege('public', "
                        "'public.auth_verification_outbox', 'SELECT')"
                    )
                )
            ).one()
    finally:
        await engine.dispose()

    assert tuple(privileges) == (True, True, True, False, False)


@pytest.mark.integration
@pytest.mark.asyncio
@pytest.mark.parametrize("verification_choice", ("original", "resent"))
async def test_verification_resend_is_generic_and_adds_an_independently_valid_token(
    verification_choice: str,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    notifier = CapturingAuthNotifier()
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        registered = await post_registration(client, csrf_token)
        assert registered.status_code == 202
        original_token = notifier.deliveries[-1].token

        with monkeypatch.context() as request_path:
            request_path.setattr(
                AuthRepository,
                "pending_verification_identity",
                lambda *_args, **_kwargs: pytest.fail(
                    "The public resend path must not resolve account state"
                ),
            )
            resent = await client.post(
                "/api/v1/auth/verification/resend",
                headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
                json={"identifier": " OWNER@OCEAN-VIEW.EXAMPLE.COM "},
            )
            unknown = await client.post(
                "/api/v1/auth/verification/resend",
                headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
                json={"identifier": "unknown@example.com"},
            )

        assert resent.status_code == unknown.status_code == 202
        assert (
            resent.json()
            == unknown.json()
            == {
                "status": "accepted",
                "message": (
                    "If the account still needs verification, new instructions will be sent."
                ),
            }
        )
        assert len(notifier.deliveries) == 1
        before_processing = await database_snapshot()
        assert len(before_processing["tokens"]) == 1
        commands = await resend_command_snapshot()
        assert len(commands) == 2
        assert all(row["status"] == "pending" for row in commands)
        serialized_commands = b"".join(bytes(row["encrypted_payload"]) for row in commands)
        assert b"OWNER@OCEAN-VIEW.EXAMPLE.COM" not in serialized_commands
        assert b"unknown@example.com" not in serialized_commands
        assert "OWNER@OCEAN-VIEW.EXAMPLE.COM" not in caplog.text
        assert "unknown@example.com" not in caplog.text

        assert await process_resend_commands(notifier) == 2
        assert len(notifier.deliveries) == 2
        resent_token = notifier.deliveries[-1].token
        assert resent_token != original_token
        before_verification = await database_snapshot()
        assert len(before_verification["tokens"]) == 2
        assert all(token["consumed_at"] is None for token in before_verification["tokens"])
        assert all(row["status"] == "completed" for row in await resend_command_snapshot())

        selected_token = original_token if verification_choice == "original" else resent_token
        other_token = resent_token if verification_choice == "original" else original_token
        selected_verification = await client.post(
            "/api/v1/auth/verify",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
            json={"token": selected_token},
        )
        other_verification = await client.post(
            "/api/v1/auth/verify",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
            json={"token": other_token},
        )

    assert selected_verification.status_code == 200
    assert other_verification.status_code == 400
    assert other_verification.json()["error"]["code"] == "AUTH_VERIFICATION_INVALID"
    after_verification = await database_snapshot()
    assert all(token["consumed_at"] is not None for token in after_verification["tokens"])
    outbox = await outbox_snapshot()
    assert [row["status"] for row in outbox] == ["delivered", "delivered"]


@pytest.mark.integration
@pytest.mark.asyncio
async def test_verification_and_resend_race_serialize_without_deadlock_or_disclosure() -> None:
    notifier = CapturingAuthNotifier()
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        registered = await post_registration(client, csrf_token)
        assert registered.status_code == 202
        original_token = notifier.deliveries[-1].token

        resent, verified = await asyncio.wait_for(
            asyncio.gather(
                client.post(
                    "/api/v1/auth/verification/resend",
                    headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
                    json={"identifier": "owner@ocean-view.example.com"},
                ),
                client.post(
                    "/api/v1/auth/verify",
                    headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
                    json={"token": original_token},
                ),
            ),
            timeout=5,
        )

    assert resent.status_code == 202
    assert resent.json() == {
        "status": "accepted",
        "message": "If the account still needs verification, new instructions will be sent.",
    }
    assert verified.status_code == 200
    assert await process_resend_commands(notifier) == 1
    assert len(notifier.deliveries) == 1
    after_race = await database_snapshot()
    assert after_race["user"]["status"] == "active"
    assert all(token["consumed_at"] is not None for token in after_race["tokens"])


@pytest.mark.integration
@pytest.mark.asyncio
async def test_verification_resend_command_retries_and_cleans_up(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    notifier = CapturingAuthNotifier()
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        response = await client.post(
            "/api/v1/auth/verification/resend",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
            json={"identifier": "unknown-retry@example.com"},
        )
    assert response.status_code == 202

    engine, processor, _ = build_resend_processors(notifier)

    def fail_processing(_identifier: str) -> str | None:
        raise RuntimeError("synthetic processing failure")

    try:
        with monkeypatch.context() as processing:
            processing.setattr(processor, "_canonical_identifier", fail_processing)
            assert await processor.process_pending(limit=1) == 0

        rows = await resend_command_snapshot()
        assert len(rows) == 1
        assert rows[0]["status"] == "pending"
        assert rows[0]["attempt_count"] == 1
        assert rows[0]["last_error_code"] == "processing_error"

        owner_engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with owner_engine.begin() as connection:
                await connection.execute(
                    text(
                        "UPDATE auth_verification_resend_commands "
                        "SET available_at = now() - interval '1 second'"
                    )
                )
        finally:
            await owner_engine.dispose()

        assert await processor.process_pending(limit=1) == 1
        assert (await resend_command_snapshot())[0]["status"] == "completed"

        owner_engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with owner_engine.begin() as connection:
                await connection.execute(
                    text(
                        "UPDATE auth_verification_resend_commands "
                        "SET finished_at = TIMESTAMPTZ '2020-01-01 00:00:00+00'"
                    )
                )
        finally:
            await owner_engine.dispose()
        assert await processor.cleanup_finished(limit=10) == 1
        assert await resend_command_snapshot() == []
    finally:
        await engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_verification_resend_rate_limit_fails_closed_without_account_disclosure() -> None:
    identifier = "not-registered-rate-limit@example.com"
    notifier = CapturingAuthNotifier()
    settings = get_settings().model_copy(update={"auth_rate_limit_requests": 2})
    application = create_app(settings, auth_notifier=notifier)
    transport = httpx.ASGITransport(
        app=application,
        raise_app_exceptions=False,
        client=("198.51.100.42", 43123),
    )
    try:
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            csrf_token = await issue_csrf(client)
            responses = [
                await client.post(
                    "/api/v1/auth/verification/resend",
                    headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
                    json={"identifier": identifier},
                )
                for _ in range(3)
            ]
    finally:
        await application.state.database_engine.dispose()

    assert [response.status_code for response in responses] == [202, 202, 429]
    assert responses[-1].json()["error"]["code"] == "AUTH_RATE_LIMITED"
    assert notifier.deliveries == []


@pytest.mark.integration
@pytest.mark.asyncio
async def test_expired_verification_and_internal_role_injection_do_not_activate_or_create() -> None:
    notifier = CapturingAuthNotifier()
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        registered = await post_registration(client, csrf_token)
        assert registered.status_code == 202
        raw_token = notifier.deliveries[0].token

        owner_engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with owner_engine.begin() as connection:
                await connection.execute(
                    text("UPDATE verification_tokens SET expires_at = :expired"),
                    {"expired": datetime(2020, 1, 1, tzinfo=UTC)},
                )
        finally:
            await owner_engine.dispose()

        expired = await client.post(
            "/api/v1/auth/verify",
            headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
            json={"token": raw_token},
        )

    assert expired.status_code == 400
    assert expired.json()["error"]["code"] == "AUTH_VERIFICATION_INVALID"
    snapshot = await database_snapshot()
    assert snapshot["user"]["status"] == "pending_verification"
    assert snapshot["organization"]["status"] == "pending_verification"
    assert snapshot["membership"]["status"] == "pending_verification"

    await reset_auth_rows()
    second_notifier = CapturingAuthNotifier()
    async with registration_client(second_notifier) as client:
        csrf_token = await issue_csrf(client)
        injected = await post_registration(
            client,
            csrf_token,
            registration_payload(role="STAYZA_ADMIN"),
        )

    assert injected.status_code == 422
    assert await database_snapshot() == {
        "user": None,
        "organization": None,
        "membership": None,
        "role": None,
        "tokens": [],
        "audit_count": 0,
    }
