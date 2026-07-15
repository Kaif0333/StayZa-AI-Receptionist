from __future__ import annotations

import hashlib
import json
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime

from sqlalchemy.ext.asyncio import AsyncSession

from stayza.audit.repository import AuditEventInput, AuditRepository
from stayza.auth.service import AuthenticatedPrincipal
from stayza.auth.tokens import hash_token
from stayza.common.errors import (
    IDEMPOTENCY_CONFLICT,
    PERMISSION_DENIED,
    RESOURCE_NOT_FOUND,
    SUPPORT_GRANT_EXPIRED,
    SUPPORT_GRANT_REQUIRED,
    VALIDATION_ERROR,
    VERSION_CONFLICT,
    APIError,
    ErrorSpec,
)
from stayza.config import Settings
from stayza.properties.repository import PropertyRepository
from stayza.support.models import SupportAccessGrant
from stayza.support.policy import (
    GrantWindowState,
    default_permissions,
    evaluate_grant_window,
    validate_delegated_permissions,
)
from stayza.support.repository import SupportRepository
from stayza.support.schemas import SupportGrantCreate, SupportGrantList, SupportGrantView
from stayza.tenancy.permissions import PermissionCode
from stayza.tenancy.repository import AuditMetadata
from stayza.tenancy.schemas import normalized_text
from stayza.tenancy.service import TenantAuthorizer

IDEMPOTENCY_PURPOSE = "support-grant-idempotency"
REQUEST_PURPOSE = "support-grant-request"


@dataclass(frozen=True, slots=True)
class SupportGrantResult:
    grant: SupportGrantView
    created: bool


@dataclass(frozen=True, slots=True)
class SupportAccess:
    grant: SupportAccessGrant
    permissions: frozenset[PermissionCode]


@dataclass(frozen=True, slots=True)
class SupportAccessDecision:
    access: SupportAccess | None
    error: ErrorSpec | None


class SupportService:
    def __init__(self, session: AsyncSession, settings: Settings) -> None:
        self._session = session
        self._settings = settings
        self._repository = SupportRepository(session)
        self._properties = PropertyRepository(session)
        self._authorizer = TenantAuthorizer(session)
        self._audit = AuditRepository(session)

    async def list_grants(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        *,
        cursor: uuid.UUID | None,
        limit: int,
        metadata: AuditMetadata,
    ) -> SupportGrantList:
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=PermissionCode.SUPPORT_GRANT_ACCESS,
                allow_property_scoped_permission=True,
                metadata=metadata,
                resource_type="support_access_grant",
            )
            if decision.error is not None or decision.access is None:
                raise APIError(decision.error or RESOURCE_NOT_FOUND)
            resolution = decision.access.permissions
            allowed = (
                None
                if resolution.is_organization_wide(PermissionCode.SUPPORT_GRANT_ACCESS)
                else resolution.property_ids_for(PermissionCode.SUPPORT_GRANT_ACCESS)
            )
            rows = await self._repository.list_grants(
                organization_id=organization_id,
                after=cursor,
                limit=limit + 1,
                allowed_property_ids=allowed,
            )
            visible = rows[:limit]
            return SupportGrantList(
                items=[await self._view(row) for row in visible],
                next_cursor=visible[-1].id if len(rows) > limit and visible else None,
            )

    async def create_grant(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        request: SupportGrantCreate,
        *,
        idempotency_key: str,
        metadata: AuditMetadata,
    ) -> SupportGrantResult:
        _validate_idempotency_key(idempotency_key)
        now = datetime.now(UTC)
        if (
            request.expires_at <= now
            or (request.expires_at - request.starts_at).total_seconds()
            > self._settings.support_grant_max_ttl_seconds
        ):
            raise APIError(VALIDATION_ERROR)
        idempotency_hash = hash_token(
            idempotency_key,
            IDEMPOTENCY_PURPOSE,
            self._settings.rate_limit_pepper.get_secret_value(),
        )
        request_digest = hashlib.sha256(
            json.dumps(
                request.model_dump(mode="json"), sort_keys=True, separators=(",", ":")
            ).encode()
        ).hexdigest()
        fingerprint = hash_token(
            request_digest,
            REQUEST_PURPOSE,
            self._settings.rate_limit_pepper.get_secret_value(),
        )
        result: SupportGrantResult | None = None
        error: ErrorSpec | None = None
        property_exists = True
        audit_property_id: uuid.UUID | None = None
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=PermissionCode.SUPPORT_GRANT_ACCESS,
                allow_property_scoped_permission=True,
                metadata=metadata,
                resource_type="support_access_grant",
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                await self._repository.lock_idempotency_key(
                    organization_id=organization_id,
                    idempotency_key_hash=idempotency_hash,
                )
                existing = await self._repository.by_idempotency(
                    organization_id=organization_id,
                    idempotency_key_hash=idempotency_hash,
                )
                if existing is not None:
                    audit_property_id = existing.property_id
                    if existing.request_fingerprint != fingerprint:
                        error = IDEMPOTENCY_CONFLICT
                    else:
                        result = SupportGrantResult(await self._view(existing), created=False)
                else:
                    actor_permissions = decision.access.permissions.codes_for(request.property_id)
                    requested = (
                        default_permissions(request.property_id)
                        if request.permissions is None
                        else frozenset(request.permissions)
                    )
                    delegated = validate_delegated_permissions(
                        requested=requested,
                        actor_permissions=actor_permissions,
                        property_id=request.property_id,
                        confirm_write=request.confirm_write,
                    )
                    property_exists = request.property_id is None or (
                        await self._properties.property(
                            organization_id=organization_id,
                            property_id=request.property_id,
                        )
                        is not None
                    )
                    audit_property_id = request.property_id if property_exists else None
                    support_identity = await self._repository.is_support_identity(
                        request.support_user_id
                    )
                    if (
                        delegated is None
                        or not property_exists
                        or not support_identity
                        or request.support_user_id == principal.user.id
                    ):
                        error = PERMISSION_DENIED
                    else:
                        grant = SupportAccessGrant(
                            id=uuid.uuid4(),
                            organization_id=organization_id,
                            property_id=request.property_id,
                            support_user_id=request.support_user_id,
                            reason=request.reason,
                            status="active",
                            starts_at=request.starts_at,
                            expires_at=request.expires_at,
                            created_by_user_id=principal.user.id,
                            revoked_by_user_id=None,
                            revoked_at=None,
                            revoked_reason=None,
                            idempotency_key_hash=idempotency_hash,
                            request_fingerprint=fingerprint,
                        )
                        await self._repository.add_grant(grant, permissions=delegated)
                        await self._audit.append(
                            AuditEventInput(
                                organization_id=organization_id,
                                property_id=request.property_id,
                                actor_type="user",
                                actor_id=principal.user.id,
                                action="support.grant.created",
                                resource_type="support_access_grant",
                                resource_id=grant.id,
                                outcome="success",
                                reason_code=None,
                                before_state=None,
                                after_state={
                                    "permission_codes": sorted(code.value for code in delegated),
                                    "starts_at": request.starts_at.isoformat(),
                                    "expires_at": request.expires_at.isoformat(),
                                },
                                metadata=metadata,
                            )
                        )
                        result = SupportGrantResult(await self._view(grant), created=True)
                if error is not None:
                    await self._audit.append(
                        AuditEventInput(
                            organization_id=organization_id,
                            property_id=audit_property_id,
                            actor_type="user",
                            actor_id=principal.user.id,
                            action="support.grant.created",
                            resource_type="support_access_grant",
                            resource_id=None,
                            outcome="denied",
                            reason_code=_reason(error),
                            before_state=None,
                            after_state=None,
                            metadata=metadata,
                        )
                    )
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return result

    async def revoke_grant(
        self,
        principal: AuthenticatedPrincipal,
        grant_id: uuid.UUID,
        *,
        version: int,
        reason: str,
        metadata: AuditMetadata,
    ) -> SupportGrantView:
        normalized_reason = normalized_text(reason)
        result: SupportGrantView | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            await self._repository.apply_user_context(principal.user.id)
            organization_id = await self._repository.tenant_grant_organization_id(grant_id)
            if organization_id is None:
                error = RESOURCE_NOT_FOUND
            else:
                decision = await self._authorizer.organization_access(
                    principal=principal,
                    organization_id=organization_id,
                    required_permission=PermissionCode.SUPPORT_REVOKE_ACCESS,
                    allow_property_scoped_permission=True,
                    metadata=metadata,
                    resource_type="support_access_grant",
                    resource_id=grant_id,
                )
                if decision.error is not None or decision.access is None:
                    error = decision.error or RESOURCE_NOT_FOUND
                else:
                    grant = await self._repository.grant(
                        organization_id=organization_id,
                        grant_id=grant_id,
                        for_update=True,
                    )
                    if grant is None:
                        error = RESOURCE_NOT_FOUND
                    elif not decision.access.permissions.has(
                        PermissionCode.SUPPORT_REVOKE_ACCESS,
                        property_id=grant.property_id,
                    ):
                        error = PERMISSION_DENIED
                    elif grant.version != version:
                        error = VERSION_CONFLICT
                    else:
                        now = datetime.now(UTC)
                        grant.status = "revoked"
                        grant.revoked_by_user_id = principal.user.id
                        grant.revoked_at = now
                        grant.revoked_reason = normalized_reason
                        grant.updated_at = now
                        grant.version += 1
                        await self._session.flush()
                        await self._audit.append(
                            AuditEventInput(
                                organization_id=organization_id,
                                property_id=grant.property_id,
                                actor_type="user",
                                actor_id=principal.user.id,
                                action="support.grant.revoked",
                                resource_type="support_access_grant",
                                resource_id=grant.id,
                                outcome="success",
                                reason_code="owner_revoked",
                                before_state={"status": "active"},
                                after_state={"status": "revoked"},
                                metadata=metadata,
                            )
                        )
                        result = await self._view(grant)
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return result

    async def _view(self, grant: SupportAccessGrant) -> SupportGrantView:
        permissions = await self._repository.permission_codes(
            organization_id=grant.organization_id,
            grant_id=grant.id,
        )
        return SupportGrantView(
            id=grant.id,
            organization_id=grant.organization_id,
            property_id=grant.property_id,
            support_user_id=grant.support_user_id,
            reason=grant.reason,
            status=grant.status,
            starts_at=grant.starts_at,
            expires_at=grant.expires_at,
            permissions=sorted(permissions, key=str),
            created_by_user_id=grant.created_by_user_id,
            revoked_by_user_id=grant.revoked_by_user_id,
            revoked_at=grant.revoked_at,
            revoked_reason=grant.revoked_reason,
            created_at=grant.created_at,
            updated_at=grant.updated_at,
            version=grant.version,
        )


class SupportAccessAuthorizer:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repository = SupportRepository(session)
        self._audit = AuditRepository(session)

    async def authorize(
        self,
        *,
        support_user_id: uuid.UUID,
        grant_id: uuid.UUID,
        organization_id: uuid.UUID,
        property_id: uuid.UUID | None,
        required_permission: PermissionCode,
        metadata: AuditMetadata,
    ) -> SupportAccessDecision:
        result = SupportAccessDecision(None, SUPPORT_GRANT_REQUIRED)
        async with self._session.begin():
            await self._repository.apply_user_context(support_user_id, audience="admin")
            candidate = await self._repository.candidate(
                grant_id=grant_id,
                support_user_id=support_user_id,
            )
            if candidate is None:
                await self._denial(
                    support_user_id=support_user_id,
                    organization_id=None,
                    property_id=None,
                    grant_id=None,
                    reason_code="support_grant_required",
                    metadata=metadata,
                )
                return result

            await self._repository.apply_tenant_context(
                user_id=support_user_id,
                organization_id=candidate.organization_id,
                property_id=candidate.property_id,
                audience="admin",
                grant_id=grant_id,
            )
            window = evaluate_grant_window(
                status=candidate.status,
                starts_at=candidate.starts_at,
                expires_at=candidate.expires_at,
                now=datetime.now(UTC),
            )
            scope_matches = candidate.organization_id == organization_id and (
                candidate.property_id is None or candidate.property_id == property_id
            )
            if not scope_matches or window in {GrantWindowState.FUTURE, GrantWindowState.REVOKED}:
                await self._denial(
                    support_user_id=support_user_id,
                    organization_id=candidate.organization_id,
                    property_id=candidate.property_id,
                    grant_id=grant_id,
                    reason_code=(
                        "support_grant_scope_mismatch"
                        if not scope_matches
                        else f"support_grant_{window.value}"
                    ),
                    metadata=metadata,
                )
                return result
            if window is GrantWindowState.EXPIRED:
                await self._denial(
                    support_user_id=support_user_id,
                    organization_id=candidate.organization_id,
                    property_id=candidate.property_id,
                    grant_id=grant_id,
                    reason_code="support_grant_expired",
                    metadata=metadata,
                )
                return SupportAccessDecision(None, SUPPORT_GRANT_EXPIRED)

            grant = await self._repository.grant(
                organization_id=candidate.organization_id,
                grant_id=grant_id,
                support_user_id=support_user_id,
            )
            permissions = await self._repository.permission_codes(
                organization_id=candidate.organization_id,
                grant_id=grant_id,
            )
            if grant is None or required_permission not in permissions:
                await self._denial(
                    support_user_id=support_user_id,
                    organization_id=candidate.organization_id,
                    property_id=candidate.property_id,
                    grant_id=grant_id,
                    reason_code="permission_denied",
                    metadata=metadata,
                )
                return SupportAccessDecision(None, PERMISSION_DENIED)
            await self._audit.append(
                AuditEventInput(
                    organization_id=candidate.organization_id,
                    property_id=candidate.property_id,
                    actor_type="support",
                    actor_id=support_user_id,
                    action="support.grant.used",
                    resource_type="support_access_grant",
                    resource_id=grant_id,
                    outcome="success",
                    reason_code=None,
                    before_state=None,
                    after_state={"permission_code": required_permission.value},
                    metadata=metadata,
                )
            )
            return SupportAccessDecision(SupportAccess(grant, permissions), None)

    async def _denial(
        self,
        *,
        support_user_id: uuid.UUID,
        organization_id: uuid.UUID | None,
        property_id: uuid.UUID | None,
        grant_id: uuid.UUID | None,
        reason_code: str,
        metadata: AuditMetadata,
    ) -> None:
        await self._audit.append(
            AuditEventInput(
                organization_id=organization_id,
                property_id=property_id,
                actor_type="support",
                actor_id=support_user_id,
                action="support.grant.used",
                resource_type="support_access_grant",
                resource_id=grant_id,
                outcome="denied",
                reason_code=reason_code,
                before_state=None,
                after_state=None,
                metadata=metadata,
            )
        )


def _validate_idempotency_key(value: str) -> None:
    if not 8 <= len(value) <= 128 or any(ord(character) < 33 for character in value):
        raise APIError(VALIDATION_ERROR)


def _reason(error: ErrorSpec) -> str:
    return error.code.lower()
