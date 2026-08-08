from __future__ import annotations

import asyncio
import uuid
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
import pytest
from sqlalchemy import text
from stayza.auth.notifier import CapturingAuthNotifier
from stayza.auth.repository import AuthRepository
from stayza.config import get_migration_settings, get_settings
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
    engine = create_database_engine(get_migration_settings().migration_database_url)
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
    engine = create_database_engine(get_migration_settings().migration_database_url)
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
        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://test",
            headers={"Origin": ALLOWED_ORIGIN},
        ) as client:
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
    origin: str = ALLOWED_ORIGIN,
) -> httpx.Response:
    return await client.request(
        method,
        path,
        headers={"Origin": origin, "X-CSRF-Token": csrf_token},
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
        logged_out = await mutate(
            client,
            "/api/v1/auth/logout",
            csrf_token,
            json={"audience": "app"},
        )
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
            json={"audience": "app"},
        )
        assert rotated.status_code == 200
        new_access = client.cookies["stayza_access"]
        assert new_access != old_cookies["stayza_access"]

        replay_application = create_app(auth_notifier=notifier)
        replay_transport = httpx.ASGITransport(app=replay_application, raise_app_exceptions=False)
        async with httpx.AsyncClient(
            transport=replay_transport,
            base_url="http://test",
            headers={"Origin": ALLOWED_ORIGIN},
        ) as replay_client:
            replay_client.cookies.update(old_cookies)
            replay = await mutate(
                replay_client,
                "/api/v1/auth/refresh",
                old_cookies["stayza_csrf"],
                json={"audience": "app"},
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
async def test_active_refresh_audience_mismatch_is_audited_without_rotation() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200
        session_before = (await client.get("/api/v1/auth/session")).json()
        refresh_before = client.cookies["stayza_refresh"]

        denied = await mutate(
            client,
            "/api/v1/auth/refresh",
            client.cookies["stayza_csrf"],
            json={"audience": "admin"},
            origin="http://localhost:3002",
        )
        session_after = await client.get("/api/v1/auth/session")
        mismatch_events = await audit_events("auth.refresh.audience_mismatch")

        assert denied.status_code == 401
        assert denied.json()["error"]["code"] == "AUTH_SESSION_EXPIRED"
        assert client.cookies["stayza_refresh"] == refresh_before
        assert session_after.status_code == 200
        assert session_after.json()["id"] == session_before["id"]
        assert mismatch_events == [
            {
                "action": "auth.refresh.audience_mismatch",
                "outcome": "failure",
                "reason_code": "refresh_audience_mismatch",
                "after_state": {"severity": "medium"},
            }
        ]

        rotated = await mutate(
            client,
            "/api/v1/auth/refresh",
            client.cookies["stayza_csrf"],
            json={"audience": "app"},
        )
        assert rotated.status_code == 200
        assert client.cookies["stayza_refresh"] != refresh_before


@pytest.mark.integration
@pytest.mark.asyncio
async def test_logout_cannot_revoke_a_session_from_a_different_audience() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200
        app_access = client.cookies["stayza_access"]

        mismatched_logout = await mutate(
            client,
            "/api/v1/auth/logout",
            client.cookies["stayza_csrf"],
            json={"audience": "admin"},
            origin="http://localhost:3002",
        )

        assert mismatched_logout.status_code == 204
        client.cookies.set("stayza_access", app_access)
        still_active = await client.get("/api/v1/auth/session")

    assert still_active.status_code == 200
    assert still_active.json()["audience"] == "app"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_logout_with_a_rotated_token_revokes_the_active_session_family() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200
        stale_cookies = dict(client.cookies)
        assert (
            await mutate(
                client,
                "/api/v1/auth/refresh",
                client.cookies["stayza_csrf"],
                json={"audience": "app"},
            )
        ).status_code == 200

        application = create_app(auth_notifier=notifier)
        transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://test",
            cookies=stale_cookies,
            headers={"Origin": ALLOWED_ORIGIN},
        ) as stale_client:
            logged_out = await mutate(
                stale_client,
                "/api/v1/auth/logout",
                stale_cookies["stayza_csrf"],
                json={"audience": "app"},
            )

        active_child = await client.get("/api/v1/auth/session")
        await application.state.redis_client.aclose()
        await application.state.database_engine.dispose()

    assert logged_out.status_code == 204
    assert active_child.status_code == 401
    assert active_child.json()["error"]["code"] == "AUTH_SESSION_REVOKED"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_protected_session_routes_require_the_exact_audience_origin() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200

        marketing = await client.get(
            "/api/v1/auth/session",
            headers={"Origin": "http://localhost:3000"},
        )
        hotel_to_admin = await client.get(
            "/api/v1/auth/admin/session",
            headers={"Origin": ALLOWED_ORIGIN},
        )
        marketing_logout = await mutate(
            client,
            "/api/v1/auth/logout",
            client.cookies["stayza_csrf"],
            json={"audience": "app"},
            origin="http://localhost:3000",
        )
        session_after_denied_logout = await client.get("/api/v1/auth/session")

    for denied in (marketing, hotel_to_admin, marketing_logout):
        assert denied.status_code == 401
        assert denied.json()["error"]["code"] == "AUTHENTICATION_REQUIRED"
    assert session_after_denied_logout.status_code == 200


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
async def test_user_revocation_follows_a_rotated_session_to_its_active_family() -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200
        remote_session_id = (await client.get("/api/v1/auth/session")).json()["id"]
        remote_cookies = dict(client.cookies)
        assert (await login(client, client.cookies["stayza_csrf"])).status_code == 200

        application = create_app(auth_notifier=notifier)
        transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://test",
            cookies=remote_cookies,
            headers={"Origin": ALLOWED_ORIGIN},
        ) as remote_client:
            rotated = await mutate(
                remote_client,
                "/api/v1/auth/refresh",
                remote_cookies["stayza_csrf"],
                json={"audience": "app"},
            )
            revoked = await mutate(
                client,
                f"/api/v1/auth/sessions/{remote_session_id}",
                client.cookies["stayza_csrf"],
                method="DELETE",
            )
            remote_after = await remote_client.get("/api/v1/auth/session")

        current_after = await client.get("/api/v1/auth/session")
        await application.state.redis_client.aclose()
        await application.state.database_engine.dispose()

    assert rotated.status_code == 200
    assert revoked.status_code == 204
    assert remote_after.status_code == 401
    assert remote_after.json()["error"]["code"] == "AUTH_SESSION_REVOKED"
    assert current_after.status_code == 200


@pytest.mark.integration
@pytest.mark.asyncio
async def test_stale_revocation_serializes_against_a_concurrent_child_refresh(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        assert (await login(client, csrf_token)).status_code == 200
        stale_session_id = (await client.get("/api/v1/auth/session")).json()["id"]
        remote_cookies = dict(client.cookies)
        assert (await login(client, client.cookies["stayza_csrf"])).status_code == 200

        application = create_app(auth_notifier=notifier)
        transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://test",
            cookies=remote_cookies,
            headers={"Origin": ALLOWED_ORIGIN},
        ) as remote_client:
            first_refresh = await mutate(
                remote_client,
                "/api/v1/auth/refresh",
                remote_cookies["stayza_csrf"],
                json={"audience": "app"},
            )
            assert first_refresh.status_code == 200
            # Imported hostless cookies and response cookies can coexist in
            # httpx's test jar. Collapse to the newest value per name so this
            # concurrency test models one real browser cookie store.
            latest_remote_cookies: dict[str, str] = {}
            for cookie in remote_client.cookies.jar:
                if cookie.value is not None:
                    latest_remote_cookies[cookie.name] = cookie.value
            latest_remote_csrf = latest_remote_cookies.get("stayza_csrf")
            assert latest_remote_csrf is not None
            remote_client.cookies.clear()
            remote_client.cookies.update(latest_remote_cookies)

            original_lock = AuthRepository.lock_user_session_mutations
            refresh_holds_lock = asyncio.Event()
            release_refresh = asyncio.Event()

            async def hold_first_session_lock(
                repository: AuthRepository,
                user_id: uuid.UUID,
            ) -> None:
                await original_lock(repository, user_id)
                if not refresh_holds_lock.is_set():
                    refresh_holds_lock.set()
                    await release_refresh.wait()

            monkeypatch.setattr(
                AuthRepository,
                "lock_user_session_mutations",
                hold_first_session_lock,
            )
            child_refresh = asyncio.create_task(
                mutate(
                    remote_client,
                    "/api/v1/auth/refresh",
                    latest_remote_csrf,
                    json={"audience": "app"},
                )
            )
            await asyncio.wait_for(refresh_holds_lock.wait(), timeout=2)
            stale_revoke = asyncio.create_task(
                mutate(
                    client,
                    f"/api/v1/auth/sessions/{stale_session_id}",
                    client.cookies["stayza_csrf"],
                    method="DELETE",
                )
            )
            await asyncio.sleep(0.05)
            assert not stale_revoke.done()
            release_refresh.set()
            refreshed, revoked = await asyncio.gather(child_refresh, stale_revoke)
            remote_after = await remote_client.get("/api/v1/auth/session")

        current_after = await client.get("/api/v1/auth/session")
        await application.state.redis_client.aclose()
        await application.state.database_engine.dispose()

    assert refreshed.status_code == 200
    assert revoked.status_code == 204
    assert remote_after.status_code == 401
    assert remote_after.json()["error"]["code"] == "AUTH_SESSION_REVOKED"
    assert current_after.status_code == 200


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
            httpx.AsyncClient(
                transport=transport,
                base_url="http://test",
                cookies=cookies,
                headers={"Origin": ALLOWED_ORIGIN},
            ),
            httpx.AsyncClient(
                transport=transport,
                base_url="http://test",
                cookies=cookies,
                headers={"Origin": ALLOWED_ORIGIN},
            ),
        ]
        try:
            first, second = await asyncio.gather(
                mutate(
                    clients[0],
                    "/api/v1/auth/refresh",
                    cookies["stayza_csrf"],
                    json={"audience": "app"},
                ),
                mutate(
                    clients[1],
                    "/api/v1/auth/refresh",
                    cookies["stayza_csrf"],
                    json={"audience": "app"},
                ),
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
