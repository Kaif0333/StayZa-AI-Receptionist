from __future__ import annotations

import asyncio
import uuid
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
import pytest
from sqlalchemy import text
from stayza.auth.notifier import CapturingAuthNotifier
from stayza.config import get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.infrastructure.redis import create_redis_client
from stayza.main import create_app

ALLOWED_ORIGIN = "http://localhost:3001"
PASSWORD = "A unique hotel owner passphrase 2026"
NEW_PASSWORD = "A newer unique hotel owner passphrase 2026"
EMAIL = "sessions@ocean-view.example.com"
GENERIC_LOGIN_ERROR = "AUTH_INVALID_CREDENTIALS"


async def reset_auth_rows() -> None:
    settings = get_settings()
    engine = create_database_engine(settings.migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(
                text(
                    "TRUNCATE TABLE audit_events, membership_roles, memberships, organizations, "
                    "sessions, password_reset_tokens, verification_tokens, users CASCADE"
                )
            )
        redis = create_redis_client(settings.redis_url)
        try:
            await redis.flushdb()
        finally:
            await redis.aclose()
    finally:
        await engine.dispose()


async def audit_events(action: str) -> list[dict[str, object]]:
    settings = get_settings()
    engine = create_database_engine(settings.migration_database_url)
    try:
        async with engine.connect() as connection:
            rows = (
                await connection.execute(
                    text(
                        "SELECT action, outcome, reason_code, after_state "
                        "FROM audit_events WHERE action = :action ORDER BY occurred_at"
                    ),
                    {"action": action},
                )
            ).mappings()
            return [dict(row) for row in rows]
    finally:
        await engine.dispose()


@pytest.fixture(autouse=True)
async def clean_auth_rows() -> AsyncIterator[None]:
    await reset_auth_rows()
    try:
        yield
    finally:
        await reset_auth_rows()


@asynccontextmanager
async def auth_client(
    notifier: CapturingAuthNotifier,
) -> AsyncIterator[httpx.AsyncClient]:
    application = create_app(auth_notifier=notifier)
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    try:
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            yield client
    finally:
        await application.state.redis_client.aclose()
        await application.state.database_engine.dispose()


async def issue_csrf(client: httpx.AsyncClient) -> str:
    response = await client.get(
        "/api/v1/security/csrf",
        headers={"Origin": ALLOWED_ORIGIN},
    )
    assert response.status_code == 200
    return str(response.json()["csrf_token"])


async def mutate(
    client: httpx.AsyncClient,
    path: str,
    csrf_token: str,
    *,
    json: dict[str, object] | None = None,
    method: str = "POST",
) -> httpx.Response:
    return await client.request(
        method,
        path,
        headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
        json=json,
    )


async def create_verified_owner(client: httpx.AsyncClient, notifier: CapturingAuthNotifier) -> str:
    csrf_token = await issue_csrf(client)
    registered = await mutate(
        client,
        "/api/v1/auth/register",
        csrf_token,
        json={
            "organization_name": "Ocean View Sessions",
            "email": EMAIL,
            "password": PASSWORD,
        },
    )
    assert registered.status_code == 202
    verified = await mutate(
        client,
        "/api/v1/auth/verify",
        csrf_token,
        json={"token": notifier.deliveries[-1].token},
    )
    assert verified.status_code == 200
    return csrf_token


async def login(
    client: httpx.AsyncClient,
    csrf_token: str,
    *,
    identifier: str = EMAIL,
    password: str = PASSWORD,
) -> httpx.Response:
    return await mutate(
        client,
        "/api/v1/auth/login",
        csrf_token,
        json={"identifier": identifier, "password": password, "audience": "app"},
    )


@pytest.mark.integration
@pytest.mark.asyncio
async def test_login_is_generic_sets_secure_session_contract_and_supports_central_logout() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        unknown = await login(client, csrf_token, identifier="unknown@example.com")
        wrong = await login(client, csrf_token, password="An incorrect password phrase")
        authenticated = await login(client, csrf_token)

        assert unknown.status_code == wrong.status_code == 401
        for denied in (unknown, wrong):
            assert denied.json()["error"]["code"] == GENERIC_LOGIN_ERROR
            assert denied.json()["error"]["message"] == ("Email/phone or password is incorrect.")
            assert denied.json()["error"]["field_errors"] == []
        assert authenticated.status_code == 200
        assert authenticated.json()["status"] == "authenticated"
        assert "token" not in authenticated.text.lower()
        session_cookies = authenticated.headers.get_list("set-cookie")
        assert any(
            cookie.startswith("stayza_access=") and "HttpOnly" in cookie
            for cookie in session_cookies
        )
        assert any(
            cookie.startswith("stayza_refresh=") and "HttpOnly" in cookie
            for cookie in session_cookies
        )

        old_access = client.cookies["stayza_access"]
        current = await client.get("/api/v1/auth/session")
        assert current.status_code == 200
        assert current.json()["audience"] == "app"
        assert current.json()["current"] is True

        csrf_token = client.cookies["stayza_csrf"]
        logged_out = await mutate(client, "/api/v1/auth/logout", csrf_token)
        client.cookies.set("stayza_access", old_access)
        after_logout = await client.get("/api/v1/auth/session")

    assert logged_out.status_code == 204
    assert after_logout.status_code == 401
    assert after_logout.json()["error"]["code"] == "AUTH_SESSION_REVOKED"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_refresh_rotation_rejects_old_access_and_replay_revokes_the_family() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        authenticated = await login(client, csrf_token)
        assert authenticated.status_code == 200
        old_cookies = dict(client.cookies)

        rotated = await mutate(
            client,
            "/api/v1/auth/refresh",
            client.cookies["stayza_csrf"],
        )
        assert rotated.status_code == 200
        new_access = client.cookies["stayza_access"]
        assert new_access != old_cookies["stayza_access"]

        replay_application = create_app(auth_notifier=notifier)
        replay_transport = httpx.ASGITransport(app=replay_application, raise_app_exceptions=False)
        async with httpx.AsyncClient(
            transport=replay_transport, base_url="http://test"
        ) as replay_client:
            replay_client.cookies.update(old_cookies)
            replay = await mutate(
                replay_client,
                "/api/v1/auth/refresh",
                old_cookies["stayza_csrf"],
            )
            assert replay.status_code == 401
            assert replay.json()["error"]["code"] == "AUTH_REFRESH_REUSE_DETECTED"
            reuse_events = await audit_events("auth.refresh.reuse_detected")
            await replay_application.state.redis_client.aclose()
            await replay_application.state.database_engine.dispose()

        family_revoked = await client.get("/api/v1/auth/session")

    assert family_revoked.status_code == 401
    assert family_revoked.json()["error"]["code"] == "AUTH_SESSION_REVOKED"
    assert reuse_events == [
        {
            "action": "auth.refresh.reuse_detected",
            "outcome": "failure",
            "reason_code": "refresh_reuse_detected",
            "after_state": {"severity": "high"},
        }
    ]


@pytest.mark.integration
@pytest.mark.asyncio
async def test_user_can_revoke_a_noncurrent_session_without_losing_the_current_session() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200
        first_session_id = (await client.get("/api/v1/auth/session")).json()["id"]
        assert (await login(client, client.cookies["stayza_csrf"])).status_code == 200

        revoked = await mutate(
            client,
            f"/api/v1/auth/sessions/{first_session_id}",
            client.cookies["stayza_csrf"],
            method="DELETE",
        )
        current = await client.get("/api/v1/auth/session")
        missing = await mutate(
            client,
            f"/api/v1/auth/sessions/{uuid.uuid4()}",
            client.cookies["stayza_csrf"],
            method="DELETE",
        )

    assert revoked.status_code == 204
    assert current.status_code == 200
    assert current.json()["id"] != first_session_id
    assert missing.status_code == 404
    assert missing.json()["error"]["code"] == "RESOURCE_NOT_FOUND"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_concurrent_refresh_allows_one_rotation_then_revokes_family_on_reuse() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200
        cookies = dict(client.cookies)

        application = create_app(auth_notifier=notifier)
        transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
        clients = [
            httpx.AsyncClient(transport=transport, base_url="http://test", cookies=cookies),
            httpx.AsyncClient(transport=transport, base_url="http://test", cookies=cookies),
        ]
        try:
            first, second = await asyncio.gather(
                mutate(clients[0], "/api/v1/auth/refresh", cookies["stayza_csrf"]),
                mutate(clients[1], "/api/v1/auth/refresh", cookies["stayza_csrf"]),
            )
            responses = (first, second)
            winner_index = next(
                index for index, response in enumerate(responses) if response.status_code == 200
            )
            winner_session = await clients[winner_index].get("/api/v1/auth/session")
            reuse_events = await audit_events("auth.refresh.reuse_detected")
        finally:
            for concurrent_client in clients:
                await concurrent_client.aclose()
            await application.state.redis_client.aclose()
            await application.state.database_engine.dispose()

    assert sorted((first.status_code, second.status_code)) == [200, 401]
    denied = first if first.status_code == 401 else second
    assert denied.json()["error"]["code"] == "AUTH_REFRESH_REUSE_DETECTED"
    assert winner_session.status_code == 401
    assert winner_session.json()["error"]["code"] == "AUTH_SESSION_REVOKED"
    assert reuse_events == [
        {
            "action": "auth.refresh.reuse_detected",
            "outcome": "failure",
            "reason_code": "refresh_reuse_detected",
            "after_state": {"severity": "high"},
        }
    ]


@pytest.mark.integration
@pytest.mark.asyncio
async def test_password_recovery_is_enumeration_safe_single_use_and_revokes_all_sessions() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200
        csrf_token = client.cookies["stayza_csrf"]

        known = await mutate(
            client,
            "/api/v1/auth/forgot-password",
            csrf_token,
            json={"identifier": EMAIL},
        )
        unknown = await mutate(
            client,
            "/api/v1/auth/forgot-password",
            csrf_token,
            json={"identifier": "nobody@example.com"},
        )
        assert known.status_code == unknown.status_code == 202
        assert known.json() == unknown.json()
        assert len(notifier.password_reset_deliveries) == 1

        reset_token = notifier.password_reset_deliveries[0].token
        reset = await mutate(
            client,
            "/api/v1/auth/reset-password",
            csrf_token,
            json={"token": reset_token, "password": NEW_PASSWORD},
        )
        csrf_token = client.cookies["stayza_csrf"]
        replay = await mutate(
            client,
            "/api/v1/auth/reset-password",
            csrf_token,
            json={"token": reset_token, "password": "Another replacement password phrase"},
        )
        revoked = await client.get("/api/v1/auth/session")
        old_password = await login(client, csrf_token)
        new_password = await login(client, csrf_token, password=NEW_PASSWORD)

    assert reset.status_code == 200
    assert reset.json() == {"status": "password_reset"}
    assert replay.status_code == 400
    assert replay.json()["error"]["code"] == "AUTH_RECOVERY_INVALID"
    assert revoked.status_code == 401
    assert old_password.status_code == 401
    assert new_password.status_code == 200


@pytest.mark.integration
@pytest.mark.asyncio
async def test_login_rate_limit_uses_redis_and_returns_retry_after() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        responses = []
        for _ in range(12):
            responses.append(
                await login(client, csrf_token, password="An incorrect password phrase")
            )
            if responses[-1].status_code == 429:
                break

    assert responses[-1].status_code == 429
    assert responses[-1].json()["error"]["code"] == "AUTH_RATE_LIMITED"
    assert int(responses[-1].headers["retry-after"]) >= 1
