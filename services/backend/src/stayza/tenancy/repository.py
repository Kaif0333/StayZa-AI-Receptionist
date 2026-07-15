from __future__ import annotations

import json
import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import cast

from sqlalchemy import delete, or_, select, text, update
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.audit.redaction import redact_audit_state
from stayza.infrastructure.tenant_context import TenantContext, apply_tenant_context
from stayza.tenancy.models import (
    Membership,
    MembershipInvitation,
    MembershipRole,
    Organization,
    Role,
)
from stayza.tenancy.permissions import RoleCode


@dataclass(frozen=True, slots=True)
class AuditMetadata:
    ip_hash: str | None
    user_agent_hash: str | None
    request_id: str
    trace_id: str


@dataclass(frozen=True, slots=True)
class ActiveMembershipReference:
    organization_id: uuid.UUID
    membership_id: uuid.UUID


@dataclass(frozen=True, slots=True)
class PendingInvitationIdentity:
    invitation_id: uuid.UUID
    email_canonical: str | None
    phone_canonical: str | None


class TenancyRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def apply_user_context(self, user_id: uuid.UUID) -> None:
        await apply_tenant_context(
            self._session,
            TenantContext(user_id=user_id, audience="app"),
        )

    async def apply_organization_context(
        self,
        *,
        user_id: uuid.UUID,
        organization_id: uuid.UUID,
        property_id: uuid.UUID | None = None,
    ) -> None:
        await apply_tenant_context(
            self._session,
            TenantContext(
                user_id=user_id,
                organization_id=organization_id,
                property_id=property_id,
                audience="app",
            ),
        )

    async def active_membership_id(self, organization_id: uuid.UUID) -> uuid.UUID | None:
        return cast(
            uuid.UUID | None,
            (
                await self._session.execute(
                    text("SELECT public.active_membership_id(:organization_id)"),
                    {"organization_id": organization_id},
                )
            ).scalar_one(),
        )

    async def active_property_organization_id(self, property_id: uuid.UUID) -> uuid.UUID | None:
        return cast(
            uuid.UUID | None,
            (
                await self._session.execute(
                    text("SELECT public.active_property_organization_id(:property_id)"),
                    {"property_id": property_id},
                )
            ).scalar_one(),
        )

    async def active_target_membership_organization_id(
        self, membership_id: uuid.UUID
    ) -> uuid.UUID | None:
        return cast(
            uuid.UUID | None,
            (
                await self._session.execute(
                    text("SELECT public.active_membership_organization_id(:membership_id)"),
                    {"membership_id": membership_id},
                )
            ).scalar_one(),
        )

    async def list_active_membership_references(
        self,
        *,
        after: uuid.UUID | None,
        limit: int,
    ) -> list[ActiveMembershipReference]:
        rows = (
            await self._session.execute(
                text(
                    "SELECT organization_id, membership_id "
                    "FROM public.active_organization_memberships(:after, :limit)"
                ),
                {"after": after, "limit": limit},
            )
        ).all()
        return [
            ActiveMembershipReference(organization_id=row[0], membership_id=row[1]) for row in rows
        ]

    async def pending_invitation_identity(
        self,
        *,
        organization_id: uuid.UUID,
        token_hash: bytes,
    ) -> PendingInvitationIdentity | None:
        row = (
            await self._session.execute(
                text(
                    "SELECT invitation_id, email_canonical, phone_canonical "
                    "FROM public.pending_membership_invitation_identity("
                    ":organization_id, :token_hash)"
                ),
                {"organization_id": organization_id, "token_hash": token_hash},
            )
        ).one_or_none()
        if row is None:
            return None
        return PendingInvitationIdentity(
            invitation_id=row[0],
            email_canonical=row[1],
            phone_canonical=row[2],
        )

    async def organization(self, organization_id: uuid.UUID) -> Organization | None:
        return (
            await self._session.execute(
                select(Organization).where(
                    Organization.id == organization_id,
                    Organization.status == "active",
                )
            )
        ).scalar_one_or_none()

    async def update_organization(
        self,
        organization: Organization,
        *,
        expected_version: int,
        changes: dict[str, object],
        now: datetime,
    ) -> Organization | None:
        updated = (
            await self._session.execute(
                update(Organization)
                .where(
                    Organization.id == organization.id,
                    Organization.version == expected_version,
                )
                .values(**changes, version=Organization.version + 1, updated_at=now)
                .returning(Organization)
            )
        ).scalar_one_or_none()
        return updated

    async def membership(
        self,
        *,
        organization_id: uuid.UUID,
        membership_id: uuid.UUID,
        for_update: bool = False,
    ) -> Membership | None:
        statement = select(Membership).where(
            Membership.organization_id == organization_id,
            Membership.id == membership_id,
        )
        if for_update:
            statement = statement.with_for_update()
        return (await self._session.execute(statement)).scalar_one_or_none()

    async def membership_for_user(
        self,
        *,
        organization_id: uuid.UUID,
        user_id: uuid.UUID,
    ) -> Membership | None:
        return (
            await self._session.execute(
                select(Membership).where(
                    Membership.organization_id == organization_id,
                    Membership.user_id == user_id,
                )
            )
        ).scalar_one_or_none()

    async def membership_roles(
        self,
        *,
        organization_id: uuid.UUID,
        membership_id: uuid.UUID,
        allowed_property_ids: frozenset[uuid.UUID] | None = None,
    ) -> list[tuple[RoleCode, uuid.UUID | None]]:
        statement = (
            select(Role.code, MembershipRole.property_id)
            .select_from(MembershipRole)
            .join(Role, Role.id == MembershipRole.role_id)
            .where(
                MembershipRole.organization_id == organization_id,
                MembershipRole.membership_id == membership_id,
            )
        )
        if allowed_property_ids is not None:
            statement = statement.where(
                or_(
                    MembershipRole.property_id.is_(None),
                    MembershipRole.property_id.in_(allowed_property_ids),
                )
            )
        rows = (await self._session.execute(statement.order_by(Role.code))).all()
        return [(RoleCode(role_code), property_id) for role_code, property_id in rows]

    async def memberships(
        self,
        *,
        organization_id: uuid.UUID,
        after: uuid.UUID | None,
        limit: int,
        allowed_property_ids: frozenset[uuid.UUID] | None,
    ) -> list[Membership]:
        statement = select(Membership).where(Membership.organization_id == organization_id)
        if after is not None:
            statement = statement.where(Membership.id > after)
        if allowed_property_ids is not None:
            visible_roles = (
                select(MembershipRole.id)
                .where(
                    MembershipRole.organization_id == organization_id,
                    MembershipRole.membership_id == Membership.id,
                    or_(
                        MembershipRole.property_id.is_(None),
                        MembershipRole.property_id.in_(allowed_property_ids),
                    ),
                )
                .exists()
            )
            statement = statement.where(visible_roles)
        return list(
            (await self._session.execute(statement.order_by(Membership.id).limit(limit))).scalars()
        )

    async def role_ids(self, role_codes: set[RoleCode]) -> dict[RoleCode, uuid.UUID]:
        rows = (
            await self._session.execute(
                select(Role.code, Role.id).where(
                    Role.code.in_({role.value for role in role_codes}),
                    Role.is_internal.is_(False),
                )
            )
        ).all()
        return {RoleCode(code): role_id for code, role_id in rows}

    async def replace_membership_roles(
        self,
        *,
        membership: Membership,
        assignments: list[tuple[uuid.UUID, uuid.UUID]],
        actor_user_id: uuid.UUID,
        now: datetime,
    ) -> None:
        await self._session.execute(
            delete(MembershipRole).where(
                MembershipRole.organization_id == membership.organization_id,
                MembershipRole.membership_id == membership.id,
            )
        )
        for role_id, property_id in assignments:
            self._session.add(
                MembershipRole(
                    organization_id=membership.organization_id,
                    membership_id=membership.id,
                    role_id=role_id,
                    property_id=property_id,
                    assigned_by_user_id=actor_user_id,
                    assigned_at=now,
                )
            )
        membership.version += 1
        membership.updated_at = now

    async def invitation_by_idempotency(
        self,
        *,
        organization_id: uuid.UUID,
        idempotency_key_hash: bytes,
    ) -> MembershipInvitation | None:
        return (
            await self._session.execute(
                select(MembershipInvitation).where(
                    MembershipInvitation.organization_id == organization_id,
                    MembershipInvitation.idempotency_key_hash == idempotency_key_hash,
                )
            )
        ).scalar_one_or_none()

    async def expire_invitations(
        self,
        *,
        organization_id: uuid.UUID,
        email: str | None,
        phone: str | None,
        now: datetime,
    ) -> None:
        identifier = (
            MembershipInvitation.email_canonical == email
            if email is not None
            else MembershipInvitation.phone_canonical == phone
        )
        await self._session.execute(
            update(MembershipInvitation)
            .where(
                MembershipInvitation.organization_id == organization_id,
                MembershipInvitation.status == "pending",
                MembershipInvitation.expires_at <= now,
                identifier,
            )
            .values(status="expired", version=MembershipInvitation.version + 1, updated_at=now)
        )

    async def pending_invitation_for_identifier(
        self,
        *,
        organization_id: uuid.UUID,
        email: str | None,
        phone: str | None,
    ) -> MembershipInvitation | None:
        identifier = (
            MembershipInvitation.email_canonical == email
            if email is not None
            else MembershipInvitation.phone_canonical == phone
        )
        return (
            await self._session.execute(
                select(MembershipInvitation).where(
                    MembershipInvitation.organization_id == organization_id,
                    MembershipInvitation.status == "pending",
                    identifier,
                )
            )
        ).scalar_one_or_none()

    async def invitation(
        self,
        *,
        organization_id: uuid.UUID,
        invitation_id: uuid.UUID,
        token_hash: bytes,
        for_update: bool = False,
    ) -> MembershipInvitation | None:
        statement = select(MembershipInvitation).where(
            MembershipInvitation.organization_id == organization_id,
            MembershipInvitation.id == invitation_id,
            MembershipInvitation.token_hash == token_hash,
        )
        if for_update:
            statement = statement.with_for_update()
        return (await self._session.execute(statement)).scalar_one_or_none()

    async def append_audit_event(
        self,
        *,
        organization_id: uuid.UUID | None,
        property_id: uuid.UUID | None,
        actor_id: uuid.UUID | None,
        actor_type: str,
        action: str,
        resource_type: str,
        resource_id: uuid.UUID | None,
        outcome: str,
        reason_code: str | None,
        metadata: AuditMetadata,
        before_state: dict[str, object] | None = None,
        after_state: dict[str, object] | None = None,
    ) -> None:
        await self._session.execute(
            text(
                "SELECT public.append_audit_event("
                ":organization_id, :property_id, :actor_type, :actor_id, :action, "
                ":resource_type, :resource_id, :outcome, :reason_code, "
                "CAST(:before_state AS jsonb), CAST(:after_state AS jsonb), "
                ":ip_hash, :user_agent_hash, :request_id, :trace_id)"
            ),
            {
                "organization_id": organization_id,
                "property_id": property_id,
                "actor_type": actor_type,
                "actor_id": actor_id,
                "action": action,
                "resource_type": resource_type,
                "resource_id": resource_id,
                "outcome": outcome,
                "reason_code": reason_code,
                "before_state": (
                    json.dumps(
                        redact_audit_state(before_state),
                        separators=(",", ":"),
                        sort_keys=True,
                    )
                    if before_state is not None
                    else None
                ),
                "after_state": (
                    json.dumps(
                        redact_audit_state(after_state),
                        separators=(",", ":"),
                        sort_keys=True,
                    )
                    if after_state is not None
                    else None
                ),
                "ip_hash": metadata.ip_hash,
                "user_agent_hash": metadata.user_agent_hash,
                "request_id": metadata.request_id,
                "trace_id": metadata.trace_id,
            },
        )
