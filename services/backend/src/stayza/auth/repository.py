from __future__ import annotations

import json
import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import cast

from sqlalchemy import select, text, update
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.auth.models import User, VerificationToken
from stayza.auth.notifier import IdentifierKind
from stayza.infrastructure.tenant_context import TenantContext, apply_tenant_context
from stayza.tenancy.models import Membership, MembershipRole, Organization, Role


@dataclass(frozen=True, slots=True)
class NewVerificationToken:
    identifier_kind: IdentifierKind
    token_hash: bytes
    expires_at: datetime


@dataclass(frozen=True, slots=True)
class RegistrationBootstrap:
    user_id: uuid.UUID
    organization_id: uuid.UUID
    membership_id: uuid.UUID
    organization_name: str
    organization_slug: str
    email_canonical: str | None
    phone_canonical: str | None
    password_hash: str
    tokens: tuple[NewVerificationToken, ...]


class AuthRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create_owner_bootstrap(self, bootstrap: RegistrationBootstrap) -> None:
        user = User(
            id=bootstrap.user_id,
            email_canonical=bootstrap.email_canonical,
            phone_canonical=bootstrap.phone_canonical,
            password_hash=bootstrap.password_hash,
            status="pending_verification",
        )
        self._session.add(user)
        await self._session.flush()

        await apply_tenant_context(
            self._session,
            TenantContext(
                user_id=bootstrap.user_id,
                organization_id=bootstrap.organization_id,
                audience="app",
            ),
        )
        organization = Organization(
            id=bootstrap.organization_id,
            legal_name=bootstrap.organization_name,
            display_name=bootstrap.organization_name,
            slug=bootstrap.organization_slug,
            status="pending_verification",
            created_by_user_id=bootstrap.user_id,
        )
        membership = Membership(
            id=bootstrap.membership_id,
            organization_id=bootstrap.organization_id,
            user_id=bootstrap.user_id,
            status="pending_verification",
        )
        self._session.add(organization)
        await self._session.flush()
        self._session.add(membership)
        await self._session.flush()

        owner_role = (
            await self._session.execute(select(Role).where(Role.code == "ORG_OWNER"))
        ).scalar_one()
        if owner_role.is_internal:
            raise RuntimeError("Organization owner role is incorrectly marked internal")
        self._session.add(
            MembershipRole(
                id=uuid.uuid4(),
                organization_id=bootstrap.organization_id,
                membership_id=bootstrap.membership_id,
                role_id=owner_role.id,
                property_id=None,
                assigned_by_user_id=bootstrap.user_id,
            )
        )
        self._session.add_all(
            VerificationToken(
                id=uuid.uuid4(),
                user_id=bootstrap.user_id,
                identifier_kind=pending.identifier_kind,
                token_hash=pending.token_hash,
                expires_at=pending.expires_at,
            )
            for pending in bootstrap.tokens
        )
        await self._session.flush()
        await self._append_audit_event(
            organization_id=bootstrap.organization_id,
            actor_id=bootstrap.user_id,
            action="auth.registration.created",
            resource_type="user",
            resource_id=bootstrap.user_id,
            after_state={
                "status": "pending_verification",
                "identifier_kinds": [token.identifier_kind for token in bootstrap.tokens],
            },
        )

    async def activate_verification(
        self,
        *,
        token_hash: bytes,
        organization_id: uuid.UUID,
        now: datetime,
    ) -> IdentifierKind | None:
        token = (
            await self._session.execute(
                select(VerificationToken)
                .where(VerificationToken.token_hash == token_hash)
                .with_for_update()
            )
        ).scalar_one_or_none()
        if token is None or token.consumed_at is not None or token.expires_at <= now:
            return None

        user = await self._session.get(User, token.user_id, with_for_update=True)
        if user is None or user.status != "pending_verification":
            return None
        await apply_tenant_context(
            self._session,
            TenantContext(
                user_id=user.id,
                organization_id=organization_id,
                audience="app",
            ),
        )
        organization = (
            await self._session.execute(
                select(Organization)
                .where(
                    Organization.id == organization_id,
                    Organization.created_by_user_id == user.id,
                    Organization.status == "pending_verification",
                )
                .with_for_update()
            )
        ).scalar_one_or_none()
        membership = (
            await self._session.execute(
                select(Membership)
                .where(
                    Membership.organization_id == organization_id,
                    Membership.user_id == user.id,
                    Membership.status == "pending_verification",
                )
                .with_for_update()
            )
        ).scalar_one_or_none()
        if organization is None or membership is None:
            return None

        user.status = "active"
        if token.identifier_kind == "email":
            user.email_verified_at = now
        else:
            user.phone_verified_at = now
        organization.status = "active"
        membership.status = "active"
        membership.joined_at = now
        await self._session.execute(
            update(VerificationToken)
            .where(
                VerificationToken.user_id == user.id,
                VerificationToken.consumed_at.is_(None),
            )
            .values(consumed_at=now)
        )
        await self._append_audit_event(
            organization_id=organization_id,
            actor_id=user.id,
            action="auth.identifier.verified",
            resource_type="user",
            resource_id=user.id,
            after_state={
                "status": "active",
                "verified_identifier_kind": token.identifier_kind,
            },
        )
        return cast(IdentifierKind, token.identifier_kind)

    async def _append_audit_event(
        self,
        *,
        organization_id: uuid.UUID,
        actor_id: uuid.UUID,
        action: str,
        resource_type: str,
        resource_id: uuid.UUID,
        after_state: dict[str, object],
    ) -> None:
        await self._session.execute(
            text(
                "SELECT public.append_audit_event("
                ":organization_id, NULL, 'user', :actor_id, :action, :resource_type, "
                ":resource_id, 'success', NULL, NULL, CAST(:after_state AS jsonb), "
                "NULL, NULL, NULL, NULL)"
            ),
            {
                "organization_id": organization_id,
                "actor_id": actor_id,
                "action": action,
                "resource_type": resource_type,
                "resource_id": resource_id,
                "after_state": json.dumps(after_state, separators=(",", ":")),
            },
        )
