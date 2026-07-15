from __future__ import annotations

import json
import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import cast

from sqlalchemy import or_, select, text, update
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.auth.models import MfaMethod, PasswordResetToken, Session, User, VerificationToken
from stayza.auth.notifier import IdentifierKind
from stayza.infrastructure.tenant_context import Audience, TenantContext, apply_tenant_context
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


@dataclass(frozen=True, slots=True)
class NewSession:
    session_id: uuid.UUID
    user_id: uuid.UUID
    family_id: uuid.UUID
    refresh_token_hash: bytes
    audience: str
    mfa_level: str
    rotation_counter: int
    now: datetime
    idle_expires_at: datetime
    absolute_expires_at: datetime
    ip_hash: str | None
    user_agent_hash: str | None


@dataclass(frozen=True, slots=True)
class NewPasswordResetToken:
    token_id: uuid.UUID
    user_id: uuid.UUID
    token_hash: bytes
    expires_at: datetime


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

    async def user_by_identifier(self, identifier: str) -> User | None:
        return (
            await self._session.execute(
                select(User).where(
                    or_(
                        User.email_canonical == identifier,
                        User.phone_canonical == identifier,
                    )
                )
            )
        ).scalar_one_or_none()

    async def user_by_id(self, user_id: uuid.UUID, *, for_update: bool = False) -> User | None:
        statement = select(User).where(User.id == user_id)
        if for_update:
            statement = statement.with_for_update()
        return (await self._session.execute(statement)).scalar_one_or_none()

    async def create_invited_user(
        self,
        *,
        user_id: uuid.UUID,
        email_canonical: str | None,
        phone_canonical: str | None,
        password_hash: str,
        now: datetime,
    ) -> User:
        user = User(
            id=user_id,
            email_canonical=email_canonical,
            phone_canonical=phone_canonical,
            password_hash=password_hash,
            status="active",
            email_verified_at=now if email_canonical is not None else None,
            phone_verified_at=now if phone_canonical is not None else None,
        )
        self._session.add(user)
        await self._session.flush()
        return user

    async def is_internal_identity(self, user_id: uuid.UUID) -> bool:
        return bool(
            await self._session.scalar(
                text("SELECT public.is_internal_identity(:user_id)"),
                {"user_id": user_id},
            )
        )

    async def mfa_method(
        self,
        user_id: uuid.UUID,
        *,
        for_update: bool = False,
    ) -> MfaMethod | None:
        statement = select(MfaMethod).where(
            MfaMethod.user_id == user_id,
            MfaMethod.method_type == "totp",
        )
        if for_update:
            statement = statement.with_for_update()
        return (await self._session.execute(statement)).scalar_one_or_none()

    async def replace_mfa_enrollment(
        self,
        *,
        user_id: uuid.UUID,
        encrypted_secret: bytes,
    ) -> MfaMethod:
        method = await self.mfa_method(user_id, for_update=True)
        if method is None:
            method = MfaMethod(
                id=uuid.uuid4(),
                user_id=user_id,
                method_type="totp",
                encrypted_secret=encrypted_secret,
                recovery_code_hashes=[],
            )
            self._session.add(method)
        else:
            method.encrypted_secret = encrypted_secret
            method.recovery_code_hashes = []
            method.confirmed_at = None
            method.last_used_step = None
            method.disabled_at = None
        await self._session.flush()
        return method

    async def add_session(self, pending: NewSession) -> Session:
        session = Session(
            id=pending.session_id,
            user_id=pending.user_id,
            family_id=pending.family_id,
            refresh_token_hash=pending.refresh_token_hash,
            audience=pending.audience,
            status="active",
            mfa_level=pending.mfa_level,
            rotation_counter=pending.rotation_counter,
            last_seen_at=pending.now,
            idle_expires_at=pending.idle_expires_at,
            absolute_expires_at=pending.absolute_expires_at,
            ip_hash=pending.ip_hash,
            user_agent_hash=pending.user_agent_hash,
        )
        self._session.add(session)
        await self._session.flush()
        return session

    async def session_by_id(
        self,
        session_id: uuid.UUID,
        *,
        for_update: bool = False,
    ) -> Session | None:
        statement = select(Session).where(Session.id == session_id)
        if for_update:
            statement = statement.with_for_update()
        return (await self._session.execute(statement)).scalar_one_or_none()

    async def list_user_sessions(self, user_id: uuid.UUID) -> tuple[Session, ...]:
        sessions = (
            await self._session.execute(
                select(Session)
                .where(Session.user_id == user_id, Session.status == "active")
                .order_by(Session.last_seen_at.desc(), Session.id)
            )
        ).scalars()
        return tuple(sessions)

    async def revoke_session(
        self,
        session: Session,
        *,
        now: datetime,
        reason: str,
        status: str = "revoked",
    ) -> None:
        session.status = status
        session.revoked_at = now
        session.revoked_reason = reason
        await self._session.flush()

    async def revoke_family(
        self,
        family_id: uuid.UUID,
        *,
        now: datetime,
        reason: str,
        status: str = "compromised",
    ) -> None:
        await self._session.execute(
            update(Session)
            .where(Session.family_id == family_id, Session.status == "active")
            .values(status=status, revoked_at=now, revoked_reason=reason)
        )

    async def revoke_user_sessions(
        self,
        user_id: uuid.UUID,
        *,
        now: datetime,
        reason: str,
    ) -> None:
        await self._session.execute(
            update(Session)
            .where(Session.user_id == user_id, Session.status == "active")
            .values(status="revoked", revoked_at=now, revoked_reason=reason)
        )

    async def create_password_reset_token(
        self,
        pending: NewPasswordResetToken,
        *,
        now: datetime,
    ) -> None:
        await self._session.execute(
            update(PasswordResetToken)
            .where(
                PasswordResetToken.user_id == pending.user_id,
                PasswordResetToken.consumed_at.is_(None),
            )
            .values(consumed_at=now)
        )
        self._session.add(
            PasswordResetToken(
                id=pending.token_id,
                user_id=pending.user_id,
                token_hash=pending.token_hash,
                expires_at=pending.expires_at,
            )
        )
        await self._session.flush()

    async def password_reset_token_for_update(
        self,
        *,
        token_hash: bytes,
        user_id: uuid.UUID,
    ) -> PasswordResetToken | None:
        return (
            await self._session.execute(
                select(PasswordResetToken)
                .where(
                    PasswordResetToken.token_hash == token_hash,
                    PasswordResetToken.user_id == user_id,
                )
                .with_for_update()
            )
        ).scalar_one_or_none()

    async def consume_recovery_tokens(self, user_id: uuid.UUID, *, now: datetime) -> None:
        await self._session.execute(
            update(PasswordResetToken)
            .where(
                PasswordResetToken.user_id == user_id,
                PasswordResetToken.consumed_at.is_(None),
            )
            .values(consumed_at=now)
        )

    async def append_global_auth_event(
        self,
        *,
        user_id: uuid.UUID,
        audience: Audience,
        action: str,
        outcome: str,
        reason_code: str | None,
        session_id: uuid.UUID | None,
        ip_hash: str | None,
        user_agent_hash: str | None,
        severity: str | None = None,
    ) -> None:
        await apply_tenant_context(
            self._session,
            TenantContext(user_id=user_id, audience=audience),
        )
        await self._session.execute(
            text(
                "SELECT public.append_audit_event("
                "NULL, NULL, 'user', :actor_id, :action, 'session', :resource_id, "
                ":outcome, :reason_code, NULL, CAST(:after_state AS jsonb), "
                ":ip_hash, :user_agent_hash, NULL, NULL)"
            ),
            {
                "actor_id": user_id,
                "action": action,
                "resource_id": session_id,
                "outcome": outcome,
                "reason_code": reason_code,
                "ip_hash": ip_hash,
                "user_agent_hash": user_agent_hash,
                "after_state": (
                    json.dumps({"severity": severity}, separators=(",", ":"))
                    if severity is not None
                    else None
                ),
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
