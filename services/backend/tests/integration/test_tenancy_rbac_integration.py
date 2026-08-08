from __future__ import annotations

import json
import uuid
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import UTC, datetime, timedelta

import httpx
import pytest
from sqlalchemy import text
from stayza.auth.notifier import CapturingAuthNotifier
from stayza.config import get_migration_settings, get_settings
from stayza.infrastructure.database import create_database_engine
from stayza.infrastructure.redis import create_redis_client
from stayza.main import create_app

ALLOWED_ORIGIN = "http://localhost:3001"
OWNER_PASSWORD = "A unique tenant owner passphrase 2026"
MANAGER_PASSWORD = "A unique property manager passphrase 2026"
AGENT_PASSWORD = "A unique front desk agent passphrase 2026"


async def reset_tenant_rows() -> None:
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
        redis = create_redis_client(settings.redis_url)
        try:
            await redis.flushdb()
        finally:
            await redis.aclose()
    finally:
        await engine.dispose()


@pytest.fixture(autouse=True)
async def clean_tenant_rows() -> AsyncIterator[None]:
    await reset_tenant_rows()
    try:
        yield
    finally:
        await reset_tenant_rows()


@asynccontextmanager
async def tenant_clients(
    notifier: CapturingAuthNotifier,
    count: int,
) -> AsyncIterator[list[httpx.AsyncClient]]:
    application = create_app(auth_notifier=notifier)
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=False)
    clients = [
        httpx.AsyncClient(
            transport=transport,
            base_url="http://test",
            headers={"Origin": ALLOWED_ORIGIN},
        )
        for _ in range(count)
    ]
    try:
        yield clients
    finally:
        for client in clients:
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
    json_body: dict[str, object] | None = None,
    method: str = "POST",
    idempotency_key: str | None = None,
) -> httpx.Response:
    headers = {"Origin": ALLOWED_ORIGIN, "X-CSRF-Token": csrf_token}
    if idempotency_key is not None:
        headers["Idempotency-Key"] = idempotency_key
    return await client.request(method, path, headers=headers, json=json_body)


async def create_owner(
    client: httpx.AsyncClient,
    notifier: CapturingAuthNotifier,
    *,
    email: str,
    organization_name: str,
) -> tuple[str, uuid.UUID]:
    csrf_token = await issue_csrf(client)
    registered = await mutate(
        client,
        "/api/v1/auth/register",
        csrf_token,
        json_body={
            "organization_name": organization_name,
            "email": email,
            "password": OWNER_PASSWORD,
        },
    )
    assert registered.status_code == 202
    verified = await mutate(
        client,
        "/api/v1/auth/verify",
        csrf_token,
        json_body={"token": notifier.deliveries[-1].token},
    )
    assert verified.status_code == 200
    logged_in = await mutate(
        client,
        "/api/v1/auth/login",
        csrf_token,
        json_body={"identifier": email, "password": OWNER_PASSWORD, "audience": "app"},
    )
    assert logged_in.status_code == 200
    active_csrf = client.cookies["stayza_csrf"]
    organizations = await client.get("/api/v1/organizations")
    assert organizations.status_code == 200
    organization_id = uuid.UUID(organizations.json()["items"][0]["id"])
    return active_csrf, organization_id


async def create_property(
    client: httpx.AsyncClient,
    csrf_token: str,
    organization_id: uuid.UUID,
    *,
    code: str,
    name: str,
) -> dict[str, object]:
    response = await mutate(
        client,
        f"/api/v1/organizations/{organization_id}/properties",
        csrf_token,
        json_body={"code": code, "name": name, "timezone": "Asia/Kolkata", "currency": "INR"},
    )
    assert response.status_code == 201, response.text
    return dict(response.json())


async def audit_rows() -> list[dict[str, object]]:
    engine = create_database_engine(get_migration_settings().migration_database_url)
    try:
        async with engine.connect() as connection:
            rows = (
                await connection.execute(
                    text(
                        "SELECT action, outcome, reason_code, before_state, after_state "
                        "FROM audit_events ORDER BY occurred_at, id"
                    )
                )
            ).mappings()
            return [dict(row) for row in rows]
    finally:
        await engine.dispose()


@pytest.mark.integration
@pytest.mark.asyncio
async def test_owner_property_crud_uses_versions_and_records_mutations() -> None:
    notifier = CapturingAuthNotifier()
    async with tenant_clients(notifier, 1) as (owner,):
        csrf_token, organization_id = await create_owner(
            owner,
            notifier,
            email="owner-properties@ocean-view.example.com",
            organization_name="Ocean View Properties",
        )
        created = await create_property(
            owner,
            csrf_token,
            organization_id,
            code="GOA-01",
            name="Goa Beach Resort",
        )
        property_id = uuid.UUID(str(created["id"]))
        created_version = created["version"]
        assert isinstance(created_version, int)

        listed = await owner.get(f"/api/v1/organizations/{organization_id}/properties")
        assert listed.status_code == 200
        assert [item["id"] for item in listed.json()["items"]] == [str(property_id)]

        updated = await mutate(
            owner,
            f"/api/v1/properties/{property_id}",
            csrf_token,
            method="PATCH",
            json_body={"version": created_version, "name": "Goa Beach Resort and Spa"},
        )
        assert updated.status_code == 200
        assert updated.json()["version"] == created_version + 1

        stale = await mutate(
            owner,
            f"/api/v1/properties/{property_id}",
            csrf_token,
            method="PATCH",
            json_body={"version": created_version, "name": "Stale overwrite"},
        )
        assert stale.status_code == 409
        assert stale.json()["error"]["code"] == "VERSION_CONFLICT"

    events = await audit_rows()
    assert any(
        row["action"] == "property.created" and row["outcome"] == "success" for row in events
    )
    assert any(
        row["action"] == "property.updated" and row["outcome"] == "success" for row in events
    )
    assert any(
        row["reason_code"] == "version_conflict" and row["outcome"] == "denied" for row in events
    )


@pytest.mark.integration
@pytest.mark.asyncio
async def test_property_scoped_manager_invitation_authority_and_suspension() -> None:
    notifier = CapturingAuthNotifier()
    async with tenant_clients(notifier, 4) as (owner, manager, agent, agent_b):
        owner_csrf, organization_id = await create_owner(
            owner,
            notifier,
            email="owner-team@ocean-view.example.com",
            organization_name="Ocean View Team",
        )
        property_a = await create_property(
            owner, owner_csrf, organization_id, code="A-01", name="Property A"
        )
        property_b = await create_property(
            owner, owner_csrf, organization_id, code="B-01", name="Property B"
        )
        property_a_id = uuid.UUID(str(property_a["id"]))
        property_b_id = uuid.UUID(str(property_b["id"]))

        invitation_body: dict[str, object] = {
            "email": "manager@ocean-view.example.com",
            "roles": [{"role_code": "PROPERTY_MANAGER", "property_id": str(property_a_id)}],
        }
        first_invite = await mutate(
            owner,
            f"/api/v1/organizations/{organization_id}/invitations",
            owner_csrf,
            json_body=invitation_body,
            idempotency_key="invite-manager-a-2026",
        )
        retried_invite = await mutate(
            owner,
            f"/api/v1/organizations/{organization_id}/invitations",
            owner_csrf,
            json_body=invitation_body,
            idempotency_key="invite-manager-a-2026",
        )
        assert first_invite.status_code == retried_invite.status_code == 202
        assert len(notifier.invitation_deliveries) == 1

        manager_csrf = await issue_csrf(manager)
        accepted = await mutate(
            manager,
            "/api/v1/invitations/accept",
            manager_csrf,
            json_body={
                "token": notifier.invitation_deliveries[-1].token,
                "password": MANAGER_PASSWORD,
            },
        )
        assert accepted.status_code == 200
        repeated = await mutate(
            manager,
            "/api/v1/invitations/accept",
            manager_csrf,
            json_body={
                "token": notifier.invitation_deliveries[-1].token,
                "password": MANAGER_PASSWORD,
            },
        )
        assert repeated.status_code == 400

        logged_in = await mutate(
            manager,
            "/api/v1/auth/login",
            manager_csrf,
            json_body={
                "identifier": "manager@ocean-view.example.com",
                "password": MANAGER_PASSWORD,
                "audience": "app",
            },
        )
        assert logged_in.status_code == 200
        manager_csrf = manager.cookies["stayza_csrf"]

        manager_audit = await manager.get(f"/api/v1/organizations/{organization_id}/audit-events")
        assert manager_audit.status_code == 200
        visible_audit_properties = {item["property_id"] for item in manager_audit.json()["items"]}
        assert str(property_a_id) in visible_audit_properties
        assert str(property_b_id) not in visible_audit_properties

        owner_agent_b_invite = await mutate(
            owner,
            f"/api/v1/organizations/{organization_id}/invitations",
            owner_csrf,
            idempotency_key="owner-invites-agent-b",
            json_body={
                "email": "agent-owner-b@ocean-view.example.com",
                "roles": [{"role_code": "FRONT_DESK_AGENT", "property_id": str(property_b_id)}],
            },
        )
        assert owner_agent_b_invite.status_code == 202
        agent_b_csrf = await issue_csrf(agent_b)
        assert (
            await mutate(
                agent_b,
                "/api/v1/invitations/accept",
                agent_b_csrf,
                json_body={
                    "token": notifier.invitation_deliveries[-1].token,
                    "password": AGENT_PASSWORD,
                },
            )
        ).status_code == 200
        memberships_before = await owner.get(f"/api/v1/organizations/{organization_id}/memberships")
        assert memberships_before.status_code == 200
        agent_b_membership = next(
            item
            for item in memberships_before.json()["items"]
            if any(
                role["role_code"] == "FRONT_DESK_AGENT"
                and role["property_id"] == str(property_b_id)
                for role in item["roles"]
            )
        )
        hidden_membership = await mutate(
            manager,
            f"/api/v1/memberships/{agent_b_membership['id']}",
            manager_csrf,
            method="PATCH",
            json_body={"version": agent_b_membership["version"], "status": "suspended"},
        )
        random_membership = await mutate(
            manager,
            f"/api/v1/memberships/{uuid.uuid4()}",
            manager_csrf,
            method="PATCH",
            json_body={"version": 1, "status": "suspended"},
        )
        assert hidden_membership.status_code == random_membership.status_code == 404
        assert (
            hidden_membership.json()["error"]["code"]
            == random_membership.json()["error"]["code"]
            == "RESOURCE_NOT_FOUND"
        )

        assert (await manager.get(f"/api/v1/properties/{property_a_id}")).status_code == 200
        hidden_property = await manager.get(f"/api/v1/properties/{property_b_id}")
        assert hidden_property.status_code == 404
        assert hidden_property.json()["error"]["code"] == "RESOURCE_NOT_FOUND"

        manager_updated = await mutate(
            manager,
            f"/api/v1/properties/{property_a_id}",
            manager_csrf,
            method="PATCH",
            json_body={"version": property_a["version"], "name": "Property A Managed"},
        )
        assert manager_updated.status_code == 200

        forbidden_create = await mutate(
            manager,
            f"/api/v1/organizations/{organization_id}/properties",
            manager_csrf,
            json_body={"code": "C-01", "name": "Forbidden property"},
        )
        assert forbidden_create.status_code == 403
        assert forbidden_create.json()["error"]["code"] == "PERMISSION_DENIED"

        agent_invite = await mutate(
            manager,
            f"/api/v1/organizations/{organization_id}/invitations",
            manager_csrf,
            idempotency_key="manager-invites-agent-a",
            json_body={
                "email": "agent@ocean-view.example.com",
                "roles": [{"role_code": "FRONT_DESK_AGENT", "property_id": str(property_a_id)}],
            },
        )
        assert agent_invite.status_code == 202
        denied_other_property = await mutate(
            manager,
            f"/api/v1/organizations/{organization_id}/invitations",
            manager_csrf,
            idempotency_key="manager-invites-agent-b",
            json_body={
                "email": "agent-b@ocean-view.example.com",
                "roles": [{"role_code": "FRONT_DESK_AGENT", "property_id": str(property_b_id)}],
            },
        )
        assert denied_other_property.status_code == 403
        denied_escalation = await mutate(
            manager,
            f"/api/v1/organizations/{organization_id}/invitations",
            manager_csrf,
            idempotency_key="manager-escalates-peer",
            json_body={
                "email": "peer@ocean-view.example.com",
                "roles": [{"role_code": "PROPERTY_MANAGER", "property_id": str(property_a_id)}],
            },
        )
        assert denied_escalation.status_code == 403

        agent_csrf = await issue_csrf(agent)
        agent_accepted = await mutate(
            agent,
            "/api/v1/invitations/accept",
            agent_csrf,
            json_body={
                "token": notifier.invitation_deliveries[-1].token,
                "password": AGENT_PASSWORD,
            },
        )
        assert agent_accepted.status_code == 200
        agent_login = await mutate(
            agent,
            "/api/v1/auth/login",
            agent_csrf,
            json_body={
                "identifier": "agent@ocean-view.example.com",
                "password": AGENT_PASSWORD,
                "audience": "app",
            },
        )
        assert agent_login.status_code == 200
        agent_csrf = agent.cookies["stayza_csrf"]
        agent_property = await agent.get(f"/api/v1/properties/{property_a_id}")
        assert agent_property.status_code == 200
        assert (await agent.get(f"/api/v1/properties/{property_b_id}")).status_code == 404
        agent_edit = await mutate(
            agent,
            f"/api/v1/properties/{property_a_id}",
            agent_csrf,
            method="PATCH",
            json_body={"version": agent_property.json()["version"], "name": "Agent overwrite"},
        )
        assert agent_edit.status_code == 403
        assert agent_edit.json()["error"]["code"] == "PERMISSION_DENIED"

        memberships = await owner.get(f"/api/v1/organizations/{organization_id}/memberships")
        assert memberships.status_code == 200
        manager_membership = next(
            item
            for item in memberships.json()["items"]
            if item["user_id"]
            != next(
                owner_item["user_id"]
                for owner_item in memberships.json()["items"]
                if any(role["role_code"] == "ORG_OWNER" for role in owner_item["roles"])
            )
            and any(role["role_code"] == "PROPERTY_MANAGER" for role in item["roles"])
        )
        suspended = await mutate(
            owner,
            f"/api/v1/memberships/{manager_membership['id']}",
            owner_csrf,
            method="PATCH",
            json_body={"version": manager_membership["version"], "status": "suspended"},
        )
        assert suspended.status_code == 200
        assert suspended.json()["status"] == "suspended"
        assert (await manager.get(f"/api/v1/properties/{property_a_id}")).status_code == 404

    events = await audit_rows()
    serialized = json.dumps(events, default=str)
    assert "invite-manager-a-2026" not in serialized
    assert not any(delivery.token in serialized for delivery in notifier.invitation_deliveries)
    assert any(row["reason_code"] == "permission_denied" for row in events)
    assert any(row["reason_code"] == "resource_not_found" for row in events)
    assert any(row["action"] == "membership.invitation.accepted" for row in events)
    assert any(row["action"] == "membership.status.updated" for row in events)


@pytest.mark.integration
@pytest.mark.asyncio
async def test_cross_tenant_property_ids_are_indistinguishable_and_invites_expire() -> None:
    notifier = CapturingAuthNotifier()
    async with tenant_clients(notifier, 3) as (owner_a, owner_b, recipient):
        csrf_a, organization_a = await create_owner(
            owner_a,
            notifier,
            email="owner-a@tenant-boundary.example.com",
            organization_name="Tenant A",
        )
        csrf_b, _organization_b = await create_owner(
            owner_b,
            notifier,
            email="owner-b@tenant-boundary.example.com",
            organization_name="Tenant B",
        )
        property_a = await create_property(
            owner_a, csrf_a, organization_a, code="A-BOUNDARY", name="Tenant A Property"
        )
        property_a_id = uuid.UUID(str(property_a["id"]))

        cross_tenant = await owner_b.get(f"/api/v1/properties/{property_a_id}")
        random_missing = await owner_b.get(f"/api/v1/properties/{uuid.uuid4()}")
        assert cross_tenant.status_code == random_missing.status_code == 404
        assert cross_tenant.json()["error"]["code"] == random_missing.json()["error"]["code"]

        invitation = await mutate(
            owner_a,
            f"/api/v1/organizations/{organization_a}/invitations",
            csrf_a,
            idempotency_key="expired-agent-invite",
            json_body={
                "email": "expired-agent@tenant-boundary.example.com",
                "roles": [{"role_code": "FRONT_DESK_AGENT", "property_id": str(property_a_id)}],
            },
        )
        assert invitation.status_code == 202
        expired_token = notifier.invitation_deliveries[-1].token
        engine = create_database_engine(get_migration_settings().migration_database_url)
        try:
            async with engine.begin() as connection:
                await connection.execute(
                    text(
                        "UPDATE membership_invitations SET expires_at = :expired "
                        "WHERE organization_id = :organization_id"
                    ),
                    {
                        "expired": datetime.now(UTC) - timedelta(seconds=1),
                        "organization_id": organization_a,
                    },
                )
        finally:
            await engine.dispose()

        recipient_csrf = await issue_csrf(recipient)
        expired = await mutate(
            recipient,
            "/api/v1/invitations/accept",
            recipient_csrf,
            json_body={"token": expired_token, "password": AGENT_PASSWORD},
        )
        assert expired.status_code == 400
