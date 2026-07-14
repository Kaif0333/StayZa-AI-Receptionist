from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from typing import Any

import httpx
import pytest
from sqlalchemy import text
from stayza.auth.notifier import CapturingAuthNotifier
from stayza.config import get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.main import create_app

ALLOWED_ORIGIN = "http://localhost:3001"
GENERIC_REGISTRATION_RESPONSE = {
    "status": "accepted",
    "message": "If these details can be used, verification instructions will be sent.",
}


async def reset_auth_rows() -> None:
    engine = create_database_engine(get_settings().migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(
                text(
                    "TRUNCATE TABLE audit_events, membership_roles, memberships, organizations, "
                    "verification_tokens, users CASCADE"
                )
            )
    finally:
        await engine.dispose()


@pytest.fixture(autouse=True)
async def clean_registration_rows() -> AsyncIterator[None]:
    await reset_auth_rows()
    try:
        yield
    finally:
        await reset_auth_rows()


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
    engine = create_database_engine(get_settings().migration_database_url)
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


@pytest.mark.integration
@pytest.mark.asyncio
async def test_phone_only_registration_normalizes_and_verifies_the_phone_identifier() -> None:
    notifier = CapturingAuthNotifier()
    payload = registration_payload(email=None, phone="98765 43210")
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        registered = await post_registration(client, csrf_token, payload)
        assert registered.status_code == 202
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
async def test_delivery_failure_rolls_back_every_registration_row_without_secret_logs(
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

    assert response.status_code == 503
    assert response.json()["error"]["code"] == "PROVIDER_TEMPORARILY_UNAVAILABLE"
    snapshot = await database_snapshot()
    assert snapshot["user"] is None
    assert snapshot["organization"] is None
    assert snapshot["tokens"] == []
    rendered = f"{response.text}\n{caplog.text}".lower()
    assert "rollback-secret@ocean-view.example.com" not in rendered
    assert "never log this unique password phrase" not in rendered


@pytest.mark.integration
@pytest.mark.asyncio
async def test_expired_verification_and_internal_role_injection_do_not_activate_or_create() -> None:
    notifier = CapturingAuthNotifier()
    async with registration_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        registered = await post_registration(client, csrf_token)
        assert registered.status_code == 202
        raw_token = notifier.deliveries[0].token

        owner_engine = create_database_engine(get_settings().migration_database_url)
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
