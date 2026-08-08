from __future__ import annotations

import asyncio
import uuid
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import UTC, datetime, timedelta

import httpx
import pytest
from fastapi import FastAPI
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.ext.asyncio import async_sessionmaker
from stayza.audit.repository import AuditEventInput, AuditRepository
from stayza.auth.notifier import CapturingAuthNotifier
from stayza.auth.passwords import PasswordManager
from stayza.common.errors import (
    PERMISSION_DENIED,
    SUPPORT_GRANT_EXPIRED,
    SUPPORT_GRANT_REQUIRED,
)
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.infrastructure.redis import create_redis_client
from stayza.infrastructure.tenant_context import TenantContext, apply_tenant_context
from stayza.main import create_app
from stayza.support.service import SupportAccessAuthorizer
from stayza.tenancy.permissions import PermissionCode
from stayza.tenancy.repository import AuditMetadata

ALLOWED_ORIGIN = "http://localhost:3001"
OWNER_PASSWORD = "A unique support grant owner passphrase 2026"


async def reset_rows() -> None:
    settings = get_settings()
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.begin() as connection:
            await connection.execute(
                text(
                    "TRUNCATE TABLE audit_events, support_grant_permissions, "
                    "support_access_grants, membership_roles, membership_invitations, "
                    "properties, memberships, organizations, sessions, mfa_methods, "
                    "password_reset_tokens, verification_tokens, users CASCADE"
                )
            )
    finally:
        await engine.dispose()
    redis = create_redis_client(settings.redis_url)
    try:
        await redis.flushdb()
    finally:
        await redis.aclose()


@pytest.fixture(autouse=True)
async def clean_rows() -> AsyncIterator[None]:
    await reset_rows()
    try:
        yield
    finally:
        await reset_rows()


@asynccontextmanager
async def support_clients(
    notifier: CapturingAuthNotifier,
) -> AsyncIterator[tuple[FastAPI, httpx.AsyncClient]]:
    application = create_app(auth_notifier=notifier)
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    client = httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
        headers={"Origin": ALLOWED_ORIGIN},
    )
    try:
        yield application, client
    finally:
        await client.aclose()
        await application.state.redis_client.aclose()
        await application.state.database_engine.dispose()


async def issue_csrf(client: httpx.AsyncClient) -> str:
    response = await client.get("/api/v1/security/csrf", headers={"Origin": ALLOWED_ORIGIN})
    assert response.status_code == 200
    return str(response.json()["csrf_token"])


async def mutate(
    client: httpx.AsyncClient,
    path: str,
    csrf_token: str,
    *,
    method: str = "POST",
    body: dict[str, object] | None = None,
    idempotency_key: str | None = None,
) -> httpx.Response:
    headers = {"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token}
    if idempotency_key is not None:
        headers["Idempotency-Key"] = idempotency_key
    return await client.request(method, path, headers=headers, json=body)


async def create_owner(
    client: httpx.AsyncClient,
    notifier: CapturingAuthNotifier,
) -> tuple[str, uuid.UUID, uuid.UUID]:
    csrf = await issue_csrf(client)
    registered = await mutate(
        client,
        "/api/v1/auth/register",
        csrf,
        body={
            "organization_name": "Support Access Hotel",
            "email": "support-owner@stayza-test.example.com",
            "password": OWNER_PASSWORD,
        },
    )
    assert registered.status_code == 202
    verified = await mutate(
        client,
        "/api/v1/auth/verify",
        csrf,
        body={"token": notifier.deliveries[-1].token},
    )
    assert verified.status_code == 200
    logged_in = await mutate(
        client,
        "/api/v1/auth/login",
        csrf,
        body={
            "identifier": "support-owner@stayza-test.example.com",
            "password": OWNER_PASSWORD,
            "audience": "app",
        },
    )
    assert logged_in.status_code == 200
    organizations = await client.get("/api/v1/organizations")
    organization_id = uuid.UUID(organizations.json()["items"][0]["id"])
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            owner_user_id = uuid.UUID(
                str(
                    await connection.scalar(
                        text(
                            "SELECT user_id FROM memberships "
                            "WHERE organization_id = :organization_id"
                        ),
                        {"organization_id": organization_id},
                    )
                )
            )
    finally:
        await engine.dispose()
    return client.cookies["stayza_csrf"], organization_id, owner_user_id


async def create_property(
    client: httpx.AsyncClient,
    csrf: str,
    organization_id: uuid.UUID,
) -> uuid.UUID:
    response = await mutate(
        client,
        f"/api/v1/organizations/{organization_id}/properties",
        csrf,
        body={
            "code": f"SUP-{uuid.uuid4().hex[:8]}",
            "name": "Support Test Property",
            "timezone": "Asia/Kolkata",
            "currency": "INR",
        },
    )
    assert response.status_code == 201
    return uuid.UUID(response.json()["id"])


async def seed_support_identity() -> uuid.UUID:
    settings = get_settings()
    password_manager = PasswordManager(settings.password_pepper.get_secret_value())
    engine = create_database_engine(get_migration_settings().migration_database_url)
    user_id = uuid.uuid4()
    organization_id = uuid.uuid4()
    membership_id = uuid.uuid4()
    try:
        async with engine.begin() as connection:
            await connection.execute(
                text(
                    "INSERT INTO users "
                    "(id, email_canonical, password_hash, status, email_verified_at) "
                    "VALUES (:user_id, :email, :password_hash, 'active', now())"
                ),
                {
                    "user_id": user_id,
                    "email": f"support-{user_id.hex}@stayza-test.example.com",
                    "password_hash": password_manager.hash("A unique internal support passphrase"),
                },
            )
            await connection.execute(
                text(
                    "INSERT INTO organizations "
                    "(id, legal_name, display_name, slug, status, created_by_user_id) "
                    "VALUES (:organization_id, 'StayZa Internal', 'StayZa Internal', "
                    ":slug, 'active', :user_id)"
                ),
                {
                    "organization_id": organization_id,
                    "slug": f"stayza-{organization_id.hex}",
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
                    "FROM roles WHERE code = 'STAYZA_SUPPORT' AND is_internal IS TRUE"
                ),
                {
                    "assignment_id": uuid.uuid4(),
                    "organization_id": organization_id,
                    "membership_id": membership_id,
                    "user_id": user_id,
                },
            )
    finally:
        await engine.dispose()
    return user_id


def grant_body(
    support_user_id: uuid.UUID,
    property_id: uuid.UUID,
    *,
    permissions: list[str] | None = None,
    starts_at: datetime | None = None,
) -> dict[str, object]:
    now = datetime.now(UTC)
    body: dict[str, object] = {
        "support_user_id": str(support_user_id),
        "property_id": str(property_id),
        "reason": "Investigate a reported property configuration problem",
        "starts_at": (starts_at or now).isoformat(),
        "expires_at": (now + timedelta(hours=2)).isoformat(),
    }
    if permissions is not None:
        body["permissions"] = permissions
    return body


@pytest.mark.integration
@pytest.mark.asyncio
async def test_support_grant_is_idempotent_read_only_audited_and_immediately_revocable() -> None:
    notifier = CapturingAuthNotifier()
    async with support_clients(notifier) as (application, owner):
        csrf, organization_id, _owner_user_id = await create_owner(owner, notifier)
        property_id = await create_property(owner, csrf, organization_id)
        support_user_id = await seed_support_identity()
        body = grant_body(support_user_id, property_id)

        concurrent = await asyncio.gather(
            *(
                mutate(
                    owner,
                    f"/api/v1/organizations/{organization_id}/support-grants",
                    csrf,
                    body=body,
                    idempotency_key="support-grant-create-0001",
                )
                for _ in range(2)
            )
        )
        assert sorted(response.status_code for response in concurrent) == [200, 201]
        created = next(response for response in concurrent if response.status_code == 201)
        duplicate = next(response for response in concurrent if response.status_code == 200)
        assert created.status_code == 201, created.text
        grant_id = uuid.UUID(created.json()["id"])
        assert duplicate.json()["id"] == str(grant_id)
        assert set(created.json()["permissions"]) == {"property.view", "audit.view"}

        retried = await mutate(
            owner,
            f"/api/v1/organizations/{organization_id}/support-grants",
            csrf,
            body=body,
            idempotency_key="support-grant-create-0001",
        )
        assert retried.status_code == 200
        assert retried.json()["id"] == str(grant_id)

        changed = dict(body)
        changed["reason"] = "A different request body"
        conflict = await mutate(
            owner,
            f"/api/v1/organizations/{organization_id}/support-grants",
            csrf,
            body=changed,
            idempotency_key="support-grant-create-0001",
        )
        assert conflict.status_code == 409
        assert conflict.json()["error"]["code"] == "IDEMPOTENCY_CONFLICT"

        listed = await owner.get(f"/api/v1/organizations/{organization_id}/support-grants")
        assert listed.status_code == 200
        assert [item["id"] for item in listed.json()["items"]] == [str(grant_id)]

        revoked = await mutate(
            owner,
            f"/api/v1/support-grants/{grant_id}?version=1&reason=Issue%20resolved",
            csrf,
            method="DELETE",
        )
        assert revoked.status_code == 200
        assert revoked.json()["status"] == "revoked"

        session_factory = async_sessionmaker(
            application.state.database_engine, expire_on_commit=False
        )
        async with session_factory() as session:
            denied_after_revoke = await SupportAccessAuthorizer(session).authorize(
                support_user_id=support_user_id,
                grant_id=grant_id,
                organization_id=organization_id,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_VIEW,
                metadata=AuditMetadata(None, None, "revoke-request", "revoke-trace"),
            )
            assert denied_after_revoke.error is SUPPORT_GRANT_REQUIRED

        audit = await owner.get(f"/api/v1/organizations/{organization_id}/audit-events")
        assert audit.status_code == 200
        actions = [item["action"] for item in audit.json()["items"]]
        assert "support.grant.created" in actions
        assert "support.grant.revoked" in actions


@pytest.mark.integration
@pytest.mark.asyncio
async def test_support_authorization_rechecks_scope_window_user_and_exact_permissions() -> None:
    notifier = CapturingAuthNotifier()
    async with support_clients(notifier) as (application, owner):
        csrf, organization_id, _owner_user_id = await create_owner(owner, notifier)
        property_id = await create_property(owner, csrf, organization_id)
        other_property_id = await create_property(owner, csrf, organization_id)
        support_user_id = await seed_support_identity()
        other_support_user_id = await seed_support_identity()

        created = await mutate(
            owner,
            f"/api/v1/organizations/{organization_id}/support-grants",
            csrf,
            body=grant_body(support_user_id, property_id),
            idempotency_key="support-grant-authorize-0001",
        )
        assert created.status_code == 201
        grant_id = uuid.UUID(created.json()["id"])
        metadata = AuditMetadata(None, None, "support-test-request", "support-test-trace")
        session_factory = async_sessionmaker(
            application.state.database_engine, expire_on_commit=False
        )

        async with session_factory() as session:
            missing = await SupportAccessAuthorizer(session).authorize(
                support_user_id=support_user_id,
                grant_id=uuid.uuid4(),
                organization_id=organization_id,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_VIEW,
                metadata=metadata,
            )
            assert missing.error is SUPPORT_GRANT_REQUIRED

        async with session_factory() as session:
            authorizer = SupportAccessAuthorizer(session)
            decision = await authorizer.authorize(
                support_user_id=support_user_id,
                grant_id=grant_id,
                organization_id=organization_id,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_VIEW,
                metadata=metadata,
            )
            assert decision.error is None

        for candidate_user, candidate_org, candidate_property, expected in (
            (other_support_user_id, organization_id, property_id, SUPPORT_GRANT_REQUIRED),
            (support_user_id, uuid.uuid4(), property_id, SUPPORT_GRANT_REQUIRED),
            (support_user_id, organization_id, other_property_id, SUPPORT_GRANT_REQUIRED),
        ):
            async with session_factory() as session:
                decision = await SupportAccessAuthorizer(session).authorize(
                    support_user_id=candidate_user,
                    grant_id=grant_id,
                    organization_id=candidate_org,
                    property_id=candidate_property,
                    required_permission=PermissionCode.PROPERTY_VIEW,
                    metadata=metadata,
                )
                assert decision.error is expected

        async with session_factory() as session:
            denied_write = await SupportAccessAuthorizer(session).authorize(
                support_user_id=support_user_id,
                grant_id=grant_id,
                organization_id=organization_id,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_EDIT,
                metadata=metadata,
            )
            assert denied_write.error is PERMISSION_DENIED

        engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with engine.begin() as connection:
                await connection.execute(
                    text(
                        "UPDATE support_access_grants SET "
                        "starts_at = now() - interval '2 hours', "
                        "expires_at = now() - interval '1 hour' "
                        "WHERE id = :grant_id"
                    ),
                    {"grant_id": grant_id},
                )
        finally:
            await engine.dispose()
        async with session_factory() as session:
            expired = await SupportAccessAuthorizer(session).authorize(
                support_user_id=support_user_id,
                grant_id=grant_id,
                organization_id=organization_id,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_VIEW,
                metadata=metadata,
            )
            assert expired.error is SUPPORT_GRANT_EXPIRED

        future_body = grant_body(
            support_user_id,
            property_id,
            starts_at=datetime.now(UTC) + timedelta(hours=1),
        )
        future_body["expires_at"] = (datetime.now(UTC) + timedelta(hours=2)).isoformat()
        future_response = await mutate(
            owner,
            f"/api/v1/organizations/{organization_id}/support-grants",
            csrf,
            body=future_body,
            idempotency_key="support-grant-future-0001",
        )
        assert future_response.status_code == 201
        async with session_factory() as session:
            future = await SupportAccessAuthorizer(session).authorize(
                support_user_id=support_user_id,
                grant_id=uuid.UUID(future_response.json()["id"]),
                organization_id=organization_id,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_VIEW,
                metadata=metadata,
            )
            assert future.error is SUPPORT_GRANT_REQUIRED


@pytest.mark.integration
@pytest.mark.asyncio
async def test_non_delegable_self_and_unconfirmed_write_grants_are_denied() -> None:
    notifier = CapturingAuthNotifier()
    async with support_clients(notifier) as (application, owner):
        csrf, organization_id, owner_user_id = await create_owner(owner, notifier)
        property_id = await create_property(owner, csrf, organization_id)
        support_user_id = await seed_support_identity()

        for suffix, body in (
            (
                "nondelegable",
                grant_body(
                    support_user_id,
                    property_id,
                    permissions=["property.view", "support.grant_access"],
                ),
            ),
            (
                "unconfirmed-write",
                grant_body(
                    support_user_id,
                    property_id,
                    permissions=["property.view", "property.edit"],
                ),
            ),
            ("self", grant_body(owner_user_id, property_id)),
        ):
            response = await mutate(
                owner,
                f"/api/v1/organizations/{organization_id}/support-grants",
                csrf,
                body=body,
                idempotency_key=f"support-grant-{suffix}-0001",
            )
            assert response.status_code == 403
            assert response.json()["error"]["code"] == "PERMISSION_DENIED"

        explicit = grant_body(
            support_user_id,
            property_id,
            permissions=["property.view", "property.edit"],
        )
        explicit["confirm_write"] = True
        allowed = await mutate(
            owner,
            f"/api/v1/organizations/{organization_id}/support-grants",
            csrf,
            body=explicit,
            idempotency_key="support-grant-explicit-write-0001",
        )
        assert allowed.status_code == 201
        assert "property.edit" in allowed.json()["permissions"]
        session_factory = async_sessionmaker(
            application.state.database_engine, expire_on_commit=False
        )
        async with session_factory() as session:
            write_access = await SupportAccessAuthorizer(session).authorize(
                support_user_id=support_user_id,
                grant_id=uuid.UUID(allowed.json()["id"]),
                organization_id=organization_id,
                property_id=property_id,
                required_permission=PermissionCode.PROPERTY_EDIT,
                metadata=AuditMetadata(None, None, "write-request", "write-trace"),
            )
            assert write_access.error is None


@pytest.mark.integration
@pytest.mark.asyncio
async def test_audit_output_is_redacted_and_rows_are_database_immutable() -> None:
    notifier = CapturingAuthNotifier()
    async with support_clients(notifier) as (application, owner):
        _csrf, organization_id, owner_user_id = await create_owner(owner, notifier)
        metadata = AuditMetadata(None, None, "audit-redaction-request", "audit-redaction-trace")
        session_factory = async_sessionmaker(
            application.state.database_engine, expire_on_commit=False
        )
        async with session_factory() as session, session.begin():
            await apply_tenant_context(
                session,
                TenantContext(user_id=owner_user_id, organization_id=organization_id),
            )
            event_id = await AuditRepository(session).append(
                AuditEventInput(
                    organization_id=organization_id,
                    property_id=None,
                    actor_type="user",
                    actor_id=owner_user_id,
                    action="security.redaction.proof",
                    resource_type="organization",
                    resource_id=organization_id,
                    outcome="success",
                    reason_code=None,
                    before_state={
                        "email": "guest@example.com",
                        "password": "never retain this",
                    },
                    after_state={"safe": "retained", "token": "secret-token-value"},
                    metadata=metadata,
                )
            )

        response = await owner.get(f"/api/v1/organizations/{organization_id}/audit-events")
        assert response.status_code == 200
        payload = response.json()
        serialized = response.text
        assert "guest@example.com" not in serialized
        assert "never retain this" not in serialized
        assert "secret-token-value" not in serialized
        proof = next(item for item in payload["items"] if item["id"] == str(event_id))
        assert proof["before_state"] == {"email": "[REDACTED]", "password": "[REDACTED]"}
        assert proof["after_state"] == {"safe": "retained", "token": "[REDACTED]"}

    runtime_engine = create_database_engine(get_settings().database_url)
    try:
        for statement in (
            "UPDATE audit_events SET action = 'tampered' WHERE id = :event_id",
            "DELETE FROM audit_events WHERE id = :event_id",
        ):
            with pytest.raises(DBAPIError):
                async with runtime_engine.begin() as connection:
                    await apply_tenant_context(
                        connection,
                        TenantContext(user_id=owner_user_id, organization_id=organization_id),
                    )
                    await connection.execute(text(statement), {"event_id": event_id})
    finally:
        await runtime_engine.dispose()
