from __future__ import annotations

import asyncio
import json
import subprocess
import sys
import uuid
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import datetime, timedelta
from pathlib import Path
from typing import cast

import httpx
import pyotp
import pytest
from sqlalchemy import text
from stayza.auth.mfa import MfaCipher, generate_recovery_codes, hash_recovery_code
from stayza.auth.notifier import CapturingAuthNotifier
from stayza.auth.passwords import PasswordManager
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.infrastructure.redis import create_redis_client
from stayza.main import create_app

ALLOWED_ORIGIN = "http://localhost:3001"
ADMIN_ORIGIN = "http://localhost:3002"
OWNER_EMAIL = "mfa-owner@ocean-view.example.com"
OWNER_PASSWORD = "A unique MFA owner passphrase 2026"
ADMIN_EMAIL = "synthetic-admin@internal.stayza.example.com"
ADMIN_PASSWORD = "A synthetic internal admin passphrase 2026"
ROOT = Path(__file__).resolve().parents[4]
LOCAL_AUTH_FIXTURE_SCRIPT = ROOT / "services/backend/scripts/create_local_auth_fixtures.py"
LOCAL_AUTH_FIXTURE_FILE = ROOT / ".runtime/auth/local-auth-fixtures.json"


async def reset_auth_rows() -> None:
    settings = get_settings()
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(
                text(
                    "TRUNCATE TABLE audit_events, membership_roles, memberships, organizations, "
                    "sessions, mfa_methods, password_reset_tokens, verification_tokens, users "
                    "CASCADE"
                )
            )
        redis = create_redis_client(settings.redis_url)
        try:
            await redis.flushdb()
        finally:
            await redis.aclose()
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
) -> httpx.Response:
    return await client.request(
        method,
        path,
        headers={"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token},
        json=json,
    )


async def create_verified_owner(
    client: httpx.AsyncClient,
    notifier: CapturingAuthNotifier,
) -> str:
    csrf_token = await issue_csrf(client)
    registered = await mutate(
        client,
        "/api/v1/auth/register",
        csrf_token,
        json={
            "organization_name": "Ocean View MFA",
            "email": OWNER_EMAIL,
            "password": OWNER_PASSWORD,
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
    logged_in = await mutate(
        client,
        "/api/v1/auth/login",
        csrf_token,
        json={"identifier": OWNER_EMAIL, "password": OWNER_PASSWORD, "audience": "app"},
    )
    assert logged_in.status_code == 200
    return client.cookies["stayza_csrf"]


async def create_internal_admin() -> tuple[str, list[str], uuid.UUID]:
    settings = get_settings()
    user_id = uuid.uuid4()
    organization_id = uuid.uuid4()
    membership_id = uuid.uuid4()
    secret = pyotp.random_base32()
    recovery_codes = generate_recovery_codes()
    cipher = MfaCipher.from_key_paths(
        key_paths=settings.mfa_key_paths,
        active_key_id=settings.mfa_active_key_id,
    )
    password_hash = PasswordManager(settings.password_pepper.get_secret_value()).hash(
        ADMIN_PASSWORD
    )
    recovery_hashes = [
        hash_recovery_code(
            code,
            user_id=user_id,
            pepper=settings.mfa_recovery_pepper.get_secret_value(),
        )
        for code in recovery_codes
    ]
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(
                text(
                    "INSERT INTO users "
                    "(id, email_canonical, password_hash, status, email_verified_at) "
                    "VALUES (:user_id, :email, :password_hash, 'active', now())"
                ),
                {"user_id": user_id, "email": ADMIN_EMAIL, "password_hash": password_hash},
            )
            await connection.execute(
                text(
                    "INSERT INTO organizations "
                    "(id, legal_name, display_name, slug, status, created_by_user_id) "
                    "VALUES (:organization_id, 'Synthetic StayZa Internal', "
                    "'Synthetic StayZa Internal', :slug, 'active', :user_id)"
                ),
                {
                    "organization_id": organization_id,
                    "slug": f"synthetic-stayza-internal-{organization_id.hex[:10]}",
                    "user_id": user_id,
                },
            )
            await connection.execute(
                text(
                    "INSERT INTO memberships "
                    "(id, organization_id, user_id, status, joined_at) "
                    "VALUES (:membership_id, :organization_id, :user_id, 'active', now())"
                ),
                {
                    "membership_id": membership_id,
                    "organization_id": organization_id,
                    "user_id": user_id,
                },
            )
            await connection.execute(
                text(
                    "INSERT INTO membership_roles "
                    "(id, organization_id, membership_id, role_id, assigned_by_user_id) "
                    "SELECT :assignment_id, :organization_id, :membership_id, id, :user_id "
                    "FROM roles WHERE code = 'STAYZA_ADMIN' AND is_internal IS TRUE"
                ),
                {
                    "assignment_id": uuid.uuid4(),
                    "organization_id": organization_id,
                    "membership_id": membership_id,
                    "user_id": user_id,
                },
            )
            await connection.execute(
                text(
                    "INSERT INTO mfa_methods "
                    "(id, user_id, encrypted_secret, recovery_code_hashes, confirmed_at) "
                    "VALUES (:method_id, :user_id, :encrypted_secret, "
                    "CAST(:recovery_hashes AS jsonb), now())"
                ),
                {
                    "method_id": uuid.uuid4(),
                    "user_id": user_id,
                    "encrypted_secret": cipher.encrypt(secret, user_id=user_id),
                    "recovery_hashes": json.dumps(recovery_hashes),
                },
            )
    finally:
        await engine.dispose()
    return secret, recovery_codes, user_id


async def mfa_row(user_id: uuid.UUID) -> dict[str, object]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            row = (
                (
                    await connection.execute(
                        text(
                            "SELECT encrypted_secret, recovery_code_hashes, confirmed_at, "
                            "last_used_step, disabled_at FROM mfa_methods WHERE user_id = :user_id"
                        ),
                        {"user_id": user_id},
                    )
                )
                .mappings()
                .one()
            )
            return dict(row)
    finally:
        await engine.dispose()


async def user_id_for_email(email: str) -> uuid.UUID:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            return uuid.UUID(
                str(
                    await connection.scalar(
                        text("SELECT id FROM users WHERE email_canonical = :email"),
                        {"email": email},
                    )
                )
            )
    finally:
        await engine.dispose()


async def active_session_count(user_id: uuid.UUID, audience: str) -> int:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            return int(
                await connection.scalar(
                    text(
                        "SELECT count(*) FROM sessions "
                        "WHERE user_id = :user_id AND audience = :audience AND status = 'active'"
                    ),
                    {"user_id": user_id, "audience": audience},
                )
                or 0
            )
    finally:
        await engine.dispose()


async def stored_mfa_challenges() -> list[tuple[str, int]]:
    redis = create_redis_client(get_settings().redis_url)
    try:
        keys = await redis.keys("stayza:auth:mfa-challenge:*")
        return [(str(key), int(await redis.ttl(key))) for key in keys]
    finally:
        await redis.aclose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_owner_enrollment_encrypts_secret_confirms_once_and_revokes_sessions(
    caplog: pytest.LogCaptureFixture,
) -> None:
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await create_verified_owner(client, notifier)
        started = await mutate(client, "/api/v1/auth/mfa/enrollment", csrf_token)
        assert started.status_code == 200
        secret = str(started.json()["manual_entry_key"])
        owner_id = await user_id_for_email(OWNER_EMAIL)
        pending = await mfa_row(owner_id)

        assert pending["confirmed_at"] is None
        assert pending["recovery_code_hashes"] == []
        assert secret.encode() not in cast(bytes, pending["encrypted_secret"])

        confirmation = await mutate(
            client,
            "/api/v1/auth/mfa/enrollment/confirm",
            csrf_token,
            json={"code": pyotp.TOTP(secret).now()},
        )
        assert confirmation.status_code == 200
        recovery_codes = confirmation.json()["recovery_codes"]
        assert len(recovery_codes) == len(set(recovery_codes)) == 10
        confirmed = await mfa_row(owner_id)
        stored_hashes = cast(list[str], confirmed["recovery_code_hashes"])
        assert confirmed["confirmed_at"] is not None
        assert confirmed["last_used_step"] is not None
        assert all(code not in stored_hashes for code in recovery_codes)

        revoked = await mutate(
            client,
            "/api/v1/auth/mfa/enrollment",
            client.cookies["stayza_csrf"],
            json={"code": recovery_codes[0]},
            method="DELETE",
        )
        session_after_revoke = await client.get("/api/v1/auth/session")
        disabled = await mfa_row(owner_id)

    assert revoked.status_code == 204
    assert session_after_revoke.status_code == 401
    assert disabled["disabled_at"] is not None
    assert disabled["recovery_code_hashes"] == []
    assert secret not in caplog.text
    assert all(code not in caplog.text for code in recovery_codes)


@pytest.mark.integration
@pytest.mark.asyncio
async def test_admin_requires_mfa_rejects_replay_and_separates_app_admin_audiences() -> None:
    secret, recovery_codes, user_id = await create_internal_admin()
    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        password_only = await mutate(
            client,
            "/api/v1/auth/login",
            csrf_token,
            json={
                "identifier": ADMIN_EMAIL,
                "password": ADMIN_PASSWORD,
                "audience": "admin",
            },
        )
        assert password_only.status_code == 401
        assert password_only.json()["error"]["code"] == "AUTH_MFA_REQUIRED"
        assert "stayza_access" not in password_only.cookies
        assert "stayza_refresh" not in password_only.cookies
        challenge_cookie = next(
            item
            for item in password_only.headers.get_list("set-cookie")
            if item.startswith("stayza_mfa_challenge=")
        )
        assert "HttpOnly" in challenge_cookie
        assert "Max-Age=300" in challenge_cookie
        assert "mc1." not in password_only.text
        raw_challenge = client.cookies["stayza_mfa_challenge"]
        stored_challenges = await stored_mfa_challenges()
        assert len(stored_challenges) == 1
        assert raw_challenge not in stored_challenges[0][0]
        assert 0 < stored_challenges[0][1] <= 300
        assert await active_session_count(user_id, "admin") == 0
        assert (
            await client.get(
                "/api/v1/auth/admin/session",
                headers={"Origin": ADMIN_ORIGIN},
            )
        ).status_code == 401

        current_code = pyotp.TOTP(secret).now()
        verified = await mutate(
            client,
            "/api/v1/auth/mfa/verify",
            csrf_token,
            json={"code": current_code},
        )
        admin_session = await client.get(
            "/api/v1/auth/admin/session",
            headers={"Origin": ADMIN_ORIGIN},
        )
        app_endpoint_with_admin_token = await client.get("/api/v1/auth/session")

        assert verified.status_code == 200
        assert await stored_mfa_challenges() == []
        assert admin_session.status_code == 200
        assert admin_session.json()["audience"] == "admin"
        assert admin_session.json()["mfa_level"] == "totp"
        assert datetime.fromisoformat(
            admin_session.json()["absolute_expires_at"]
        ) - datetime.fromisoformat(admin_session.json()["created_at"]) <= timedelta(hours=12)
        assert app_endpoint_with_admin_token.status_code == 401

        app_login = await mutate(
            client,
            "/api/v1/auth/login",
            client.cookies["stayza_csrf"],
            json={
                "identifier": ADMIN_EMAIL,
                "password": ADMIN_PASSWORD,
                "audience": "app",
            },
        )
        app_token_on_admin_endpoint = await client.get(
            "/api/v1/auth/admin/session",
            headers={"Origin": ADMIN_ORIGIN},
        )
        assert app_login.status_code == 200
        assert app_token_on_admin_endpoint.status_code == 401

        replay_challenge = await mutate(
            client,
            "/api/v1/auth/mfa/challenge",
            client.cookies["stayza_csrf"],
            json={"identifier": ADMIN_EMAIL, "password": ADMIN_PASSWORD, "audience": "admin"},
        )
        replay = await mutate(
            client,
            "/api/v1/auth/mfa/verify",
            client.cookies["stayza_csrf"],
            json={"code": current_code},
        )
        assert replay_challenge.status_code == 202
        assert replay.status_code == 401
        assert replay.json()["error"]["code"] == "AUTH_MFA_REQUIRED"

        expiring = await mutate(
            client,
            "/api/v1/auth/mfa/challenge",
            client.cookies["stayza_csrf"],
            json={"identifier": ADMIN_EMAIL, "password": ADMIN_PASSWORD, "audience": "admin"},
        )
        assert expiring.status_code == 202
        application_redis = create_redis_client(get_settings().redis_url)
        try:
            await application_redis.flushdb()
        finally:
            await application_redis.aclose()
        expired = await mutate(
            client,
            "/api/v1/auth/mfa/verify",
            client.cookies["stayza_csrf"],
            json={"code": recovery_codes[0]},
        )
        assert expired.status_code == 401

        recovery_challenge = await mutate(
            client,
            "/api/v1/auth/mfa/challenge",
            client.cookies["stayza_csrf"],
            json={"identifier": ADMIN_EMAIL, "password": ADMIN_PASSWORD, "audience": "admin"},
        )
        assert recovery_challenge.status_code == 202
        recovered = await mutate(
            client,
            "/api/v1/auth/mfa/verify",
            client.cookies["stayza_csrf"],
            json={"code": recovery_codes[0]},
        )
        assert recovered.status_code == 200
        assert (
            await client.get(
                "/api/v1/auth/admin/session",
                headers={"Origin": ADMIN_ORIGIN},
            )
        ).json()["mfa_level"] == "recovery"
        after_recovery = await mfa_row(user_id)
        assert len(cast(list[str], after_recovery["recovery_code_hashes"])) == 9

        reused_challenge = await mutate(
            client,
            "/api/v1/auth/mfa/challenge",
            client.cookies["stayza_csrf"],
            json={"identifier": ADMIN_EMAIL, "password": ADMIN_PASSWORD, "audience": "admin"},
        )
        assert reused_challenge.status_code == 202
        reused_recovery = await mutate(
            client,
            "/api/v1/auth/mfa/verify",
            client.cookies["stayza_csrf"],
            json={"code": recovery_codes[0]},
        )
        after_reuse = await mfa_row(user_id)

    assert reused_recovery.status_code == 401
    assert len(cast(list[str], after_reuse["recovery_code_hashes"])) == 9


@pytest.mark.integration
@pytest.mark.asyncio
async def test_local_internal_fixture_is_idempotent_secret_safe_and_login_ready() -> None:
    outputs: list[str] = []
    for _ in range(2):
        result = await asyncio.to_thread(
            subprocess.run,
            [sys.executable, str(LOCAL_AUTH_FIXTURE_SCRIPT)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0
        outputs.append(result.stdout + result.stderr)

    payload = json.loads(LOCAL_AUTH_FIXTURE_FILE.read_text(encoding="utf-8"))
    admin = payload["accounts"]["admin"]
    email = str(admin["email"])
    password = str(admin["password"])
    secret = str(admin["totp_manual_entry_key"])
    recovery_codes = cast(list[str], admin["recovery_codes"])
    combined_output = "".join(outputs)
    assert email not in combined_output
    assert password not in combined_output
    assert secret not in combined_output
    assert all(code not in combined_output for code in recovery_codes)

    notifier = CapturingAuthNotifier()
    async with auth_client(notifier) as client:
        csrf_token = await issue_csrf(client)
        challenge = await mutate(
            client,
            "/api/v1/auth/mfa/challenge",
            csrf_token,
            json={"identifier": email, "password": password, "audience": "admin"},
        )
        verified = await mutate(
            client,
            "/api/v1/auth/mfa/verify",
            csrf_token,
            json={"code": pyotp.TOTP(secret).now()},
        )
        session = await client.get(
            "/api/v1/auth/admin/session",
            headers={"Origin": ADMIN_ORIGIN},
        )

    assert challenge.status_code == 202
    assert verified.status_code == 200
    assert session.status_code == 200
    assert session.json()["audience"] == "admin"
