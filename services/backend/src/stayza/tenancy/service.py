from __future__ import annotations

import asyncio
import hashlib
import hmac
import json
import uuid
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from sqlalchemy.ext.asyncio import AsyncSession

from stayza.auth.notifier import (
    AuthNotifier,
    IdentifierKind,
    MembershipInvitationDelivery,
    NotificationDeliveryError,
    supports_delivery,
)
from stayza.auth.passwords import PasswordManager, PasswordPolicyError, validate_password
from stayza.auth.repository import AuthRepository
from stayza.auth.service import AuthenticatedPrincipal
from stayza.auth.tokens import (
    create_membership_invitation_token,
    hash_token,
    membership_invitation_token_organization,
)
from stayza.common.errors import (
    AUTHENTICATION_REQUIRED,
    IDEMPOTENCY_CONFLICT,
    PERMISSION_DENIED,
    PROVIDER_UNAVAILABLE,
    REQUEST_REJECTED,
    RESOURCE_NOT_FOUND,
    VALIDATION_ERROR,
    VERSION_CONFLICT,
    APIError,
    ErrorSpec,
    FieldError,
)
from stayza.config import Settings
from stayza.properties.models import Property
from stayza.properties.repository import PropertyRepository
from stayza.tenancy.models import Membership, MembershipInvitation, MembershipRole, Organization
from stayza.tenancy.permissions import (
    PermissionCode,
    PermissionResolution,
    PermissionResolver,
    RoleCode,
    assignment_is_allowed,
)
from stayza.tenancy.repository import AuditMetadata, TenancyRepository
from stayza.tenancy.schemas import (
    InvitationAccept,
    InvitationAccepted,
    InvitationCreate,
    InvitationIssued,
    MembershipList,
    MembershipRoleUpdate,
    MembershipRoleView,
    MembershipUpdate,
    MembershipView,
    OrganizationList,
    OrganizationUpdate,
    OrganizationView,
    RoleAssignmentInput,
)

INVITATION_TOKEN_PURPOSE = "membership-invitation"  # noqa: S105
INVITATION_IDEMPOTENCY_PURPOSE = "membership-invitation-idempotency"
INVITATION_REQUEST_PURPOSE = "membership-invitation-request"


@dataclass(frozen=True, slots=True)
class TenantAccess:
    organization: Organization
    membership: Membership
    permissions: PermissionResolution
    property: Property | None = None


@dataclass(frozen=True, slots=True)
class AccessDecision:
    access: TenantAccess | None
    error: ErrorSpec | None


class TenantAuthorizer:
    def __init__(self, session: AsyncSession) -> None:
        self._repository = TenancyRepository(session)
        self._properties = PropertyRepository(session)
        self._permissions = PermissionResolver(session)

    async def organization_access(
        self,
        *,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        required_permission: PermissionCode | None,
        allow_property_scoped_permission: bool,
        metadata: AuditMetadata,
        resource_type: str = "organization",
        resource_id: uuid.UUID | None = None,
    ) -> AccessDecision:
        await self._repository.apply_user_context(principal.user.id)
        membership_id = await self._repository.active_membership_id(organization_id)
        if membership_id is None:
            await self._deny(
                principal=principal,
                organization_id=None,
                property_id=None,
                resource_type=resource_type,
                resource_id=None,
                reason_code="resource_not_found",
                metadata=metadata,
            )
            return AccessDecision(None, RESOURCE_NOT_FOUND)

        await self._repository.apply_organization_context(
            user_id=principal.user.id,
            organization_id=organization_id,
        )
        organization = await self._repository.organization(organization_id)
        membership = await self._repository.membership(
            organization_id=organization_id,
            membership_id=membership_id,
        )
        if organization is None or membership is None or membership.status != "active":
            await self._deny(
                principal=principal,
                organization_id=organization_id,
                property_id=None,
                resource_type=resource_type,
                resource_id=resource_id or organization_id,
                reason_code="resource_not_found",
                metadata=metadata,
            )
            return AccessDecision(None, RESOURCE_NOT_FOUND)

        resolution = await self._permissions.resolve(
            organization_id=organization_id,
            membership_id=membership_id,
        )
        if required_permission is not None:
            permitted = (
                resolution.has_at_any_scope(required_permission)
                if allow_property_scoped_permission
                else resolution.has(required_permission, property_id=None)
            )
            if not permitted:
                await self._deny(
                    principal=principal,
                    organization_id=organization_id,
                    property_id=None,
                    resource_type=resource_type,
                    resource_id=resource_id or organization_id,
                    reason_code="permission_denied",
                    metadata=metadata,
                    permission=required_permission,
                )
                return AccessDecision(None, PERMISSION_DENIED)
        return AccessDecision(
            TenantAccess(
                organization=organization,
                membership=membership,
                permissions=resolution,
            ),
            None,
        )

    async def property_access(
        self,
        *,
        principal: AuthenticatedPrincipal,
        property_id: uuid.UUID,
        required_permission: PermissionCode,
        metadata: AuditMetadata,
    ) -> AccessDecision:
        await self._repository.apply_user_context(principal.user.id)
        organization_id = await self._repository.active_property_organization_id(property_id)
        if organization_id is None:
            await self._deny(
                principal=principal,
                organization_id=None,
                property_id=None,
                resource_type="property",
                resource_id=None,
                reason_code="resource_not_found",
                metadata=metadata,
            )
            return AccessDecision(None, RESOURCE_NOT_FOUND)

        membership_id = await self._repository.active_membership_id(organization_id)
        await self._repository.apply_organization_context(
            user_id=principal.user.id,
            organization_id=organization_id,
            property_id=property_id,
        )
        property_record = await self._properties.property(
            organization_id=organization_id,
            property_id=property_id,
        )
        organization = await self._repository.organization(organization_id)
        membership = (
            await self._repository.membership(
                organization_id=organization_id,
                membership_id=membership_id,
            )
            if membership_id is not None
            else None
        )
        if property_record is None or organization is None or membership is None:
            await self._deny(
                principal=principal,
                organization_id=organization_id,
                property_id=property_id,
                resource_type="property",
                resource_id=property_id,
                reason_code="resource_not_found",
                metadata=metadata,
            )
            return AccessDecision(None, RESOURCE_NOT_FOUND)

        resolution = await self._permissions.resolve(
            organization_id=organization_id,
            membership_id=membership.id,
        )
        if not resolution.has(PermissionCode.PROPERTY_VIEW, property_id=property_id):
            await self._deny(
                principal=principal,
                organization_id=organization_id,
                property_id=property_id,
                resource_type="property",
                resource_id=property_id,
                reason_code="resource_not_found",
                metadata=metadata,
            )
            return AccessDecision(None, RESOURCE_NOT_FOUND)
        if not resolution.has(required_permission, property_id=property_id):
            await self._deny(
                principal=principal,
                organization_id=organization_id,
                property_id=property_id,
                resource_type="property",
                resource_id=property_id,
                reason_code="permission_denied",
                metadata=metadata,
                permission=required_permission,
            )
            return AccessDecision(None, PERMISSION_DENIED)
        return AccessDecision(
            TenantAccess(
                organization=organization,
                membership=membership,
                permissions=resolution,
                property=property_record,
            ),
            None,
        )

    async def membership_access(
        self,
        *,
        principal: AuthenticatedPrincipal,
        membership_id: uuid.UUID,
        required_permission: PermissionCode | None,
        metadata: AuditMetadata,
        allow_property_scoped_permission: bool = False,
    ) -> AccessDecision:
        await self._repository.apply_user_context(principal.user.id)
        organization_id = await self._repository.active_target_membership_organization_id(
            membership_id
        )
        if organization_id is None:
            await self._deny(
                principal=principal,
                organization_id=None,
                property_id=None,
                resource_type="membership",
                resource_id=None,
                reason_code="resource_not_found",
                metadata=metadata,
            )
            return AccessDecision(None, RESOURCE_NOT_FOUND)
        decision = await self.organization_access(
            principal=principal,
            organization_id=organization_id,
            required_permission=None,
            allow_property_scoped_permission=True,
            metadata=metadata,
            resource_type="membership",
            resource_id=membership_id,
        )
        if decision.error is not None or decision.access is None:
            return decision

        target = await self._repository.membership(
            organization_id=organization_id,
            membership_id=membership_id,
        )
        target_roles = await self._repository.membership_roles(
            organization_id=organization_id,
            membership_id=membership_id,
        )
        resolution = decision.access.permissions
        team_view_properties = resolution.property_ids_for(PermissionCode.TEAM_VIEW)
        target_is_visible = target is not None and (
            target.user_id == principal.user.id
            or resolution.is_organization_wide(PermissionCode.TEAM_VIEW)
            or (
                bool(target_roles)
                and all(
                    property_id is None or property_id in team_view_properties
                    for _role_code, property_id in target_roles
                )
            )
        )
        if not target_is_visible:
            await self._deny(
                principal=principal,
                organization_id=organization_id,
                property_id=None,
                resource_type="membership",
                resource_id=membership_id,
                reason_code="resource_not_found",
                metadata=metadata,
            )
            return AccessDecision(None, RESOURCE_NOT_FOUND)

        if required_permission is not None:
            permitted = (
                resolution.has_at_any_scope(required_permission)
                if allow_property_scoped_permission
                else resolution.has(required_permission, property_id=None)
            )
            if not permitted:
                await self._deny(
                    principal=principal,
                    organization_id=organization_id,
                    property_id=None,
                    resource_type="membership",
                    resource_id=membership_id,
                    reason_code="permission_denied",
                    metadata=metadata,
                    permission=required_permission,
                )
                return AccessDecision(None, PERMISSION_DENIED)
        return decision

    async def _deny(
        self,
        *,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID | None,
        property_id: uuid.UUID | None,
        resource_type: str,
        resource_id: uuid.UUID | None,
        reason_code: str,
        metadata: AuditMetadata,
        permission: PermissionCode | None = None,
    ) -> None:
        await self._repository.append_audit_event(
            organization_id=organization_id,
            property_id=property_id,
            actor_id=principal.user.id,
            actor_type="user",
            action="tenant.access.denied",
            resource_type=resource_type,
            resource_id=resource_id,
            outcome="denied",
            reason_code=reason_code,
            metadata=metadata,
            after_state=(
                {"required_permission": permission.value} if permission is not None else None
            ),
        )


class TenancyService:
    def __init__(
        self,
        *,
        session: AsyncSession,
        settings: Settings,
        notifier: AuthNotifier,
        password_manager: PasswordManager,
    ) -> None:
        self._session = session
        self._settings = settings
        self._notifier = notifier
        self._password_manager = password_manager
        self._repository = TenancyRepository(session)
        self._properties = PropertyRepository(session)
        self._permissions = PermissionResolver(session)
        self._authorizer = TenantAuthorizer(session)
        self._auth_repository = AuthRepository(session)

    async def list_organizations(
        self,
        principal: AuthenticatedPrincipal,
        *,
        cursor: uuid.UUID | None,
        limit: int,
    ) -> OrganizationList:
        items: list[OrganizationView] = []
        next_cursor: uuid.UUID | None = None
        async with self._session.begin():
            await self._repository.apply_user_context(principal.user.id)
            references = await self._repository.list_active_membership_references(
                after=cursor,
                limit=limit + 1,
            )
            visible_references = references[:limit]
            if len(references) > limit:
                next_cursor = visible_references[-1].organization_id
            for reference in visible_references:
                await self._repository.apply_organization_context(
                    user_id=principal.user.id,
                    organization_id=reference.organization_id,
                )
                organization = await self._repository.organization(reference.organization_id)
                resolution = await self._permissions.resolve(
                    organization_id=reference.organization_id,
                    membership_id=reference.membership_id,
                )
                if organization is not None and resolution.has_at_any_scope(
                    PermissionCode.ORGANIZATION_VIEW
                ):
                    items.append(OrganizationView.model_validate(organization))
        return OrganizationList(items=items, next_cursor=next_cursor)

    async def get_organization(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        metadata: AuditMetadata,
    ) -> OrganizationView:
        access: TenantAccess | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=PermissionCode.ORGANIZATION_VIEW,
                allow_property_scoped_permission=True,
                metadata=metadata,
            )
            access, error = decision.access, decision.error
        if error is not None or access is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return OrganizationView.model_validate(access.organization)

    async def update_organization(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        request: OrganizationUpdate,
        metadata: AuditMetadata,
    ) -> OrganizationView:
        updated: Organization | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=PermissionCode.ORGANIZATION_EDIT,
                allow_property_scoped_permission=False,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                changes = request.model_dump(exclude={"version"}, exclude_none=True)
                before = {key: getattr(decision.access.organization, key) for key in changes}
                updated = await self._repository.update_organization(
                    decision.access.organization,
                    expected_version=request.version,
                    changes=changes,
                    now=datetime.now(UTC),
                )
                if updated is None:
                    await self._repository.append_audit_event(
                        organization_id=organization_id,
                        property_id=None,
                        actor_id=principal.user.id,
                        actor_type="user",
                        action="organization.updated",
                        resource_type="organization",
                        resource_id=organization_id,
                        outcome="denied",
                        reason_code="version_conflict",
                        metadata=metadata,
                    )
                    error = VERSION_CONFLICT
                else:
                    await self._repository.append_audit_event(
                        organization_id=organization_id,
                        property_id=None,
                        actor_id=principal.user.id,
                        actor_type="user",
                        action="organization.updated",
                        resource_type="organization",
                        resource_id=organization_id,
                        outcome="success",
                        reason_code=None,
                        metadata=metadata,
                        before_state=before,
                        after_state={key: getattr(updated, key) for key in changes},
                    )
        if error is not None or updated is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return OrganizationView.model_validate(updated)

    async def list_memberships(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        *,
        cursor: uuid.UUID | None,
        limit: int,
        metadata: AuditMetadata,
    ) -> MembershipList:
        result: MembershipList | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=PermissionCode.TEAM_VIEW,
                allow_property_scoped_permission=True,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                resolution = decision.access.permissions
                allowed = (
                    None
                    if resolution.is_organization_wide(PermissionCode.TEAM_VIEW)
                    else resolution.property_ids_for(PermissionCode.TEAM_VIEW)
                )
                memberships = await self._repository.memberships(
                    organization_id=organization_id,
                    after=cursor,
                    limit=limit + 1,
                    allowed_property_ids=allowed,
                )
                visible = memberships[:limit]
                items = [
                    await self._membership_view(
                        organization_id=organization_id,
                        membership=membership,
                        allowed_property_ids=allowed,
                    )
                    for membership in visible
                ]
                result = MembershipList(
                    items=items,
                    next_cursor=(visible[-1].id if len(memberships) > limit else None),
                )
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return result

    async def create_invitation(
        self,
        principal: AuthenticatedPrincipal,
        organization_id: uuid.UUID,
        request: InvitationCreate,
        *,
        idempotency_key: str,
        metadata: AuditMetadata,
    ) -> InvitationIssued:
        self._validate_idempotency_key(idempotency_key)
        invitation_kind: IdentifierKind = "email" if request.email is not None else "phone"
        if not supports_delivery(
            self._notifier,
            purpose="membership_invitation",
            identifier_kind=invitation_kind,
        ):
            raise APIError(PROVIDER_UNAVAILABLE)
        pepper = self._settings.verification_token_pepper.get_secret_value()
        idempotency_hash = hash_token(
            idempotency_key,
            INVITATION_IDEMPOTENCY_PURPOSE,
            pepper,
        )
        fingerprint = hash_token(
            json.dumps(request.model_dump(mode="json"), sort_keys=True, separators=(",", ":")),
            INVITATION_REQUEST_PURPOSE,
            pepper,
        )
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.organization_access(
                principal=principal,
                organization_id=organization_id,
                required_permission=None,
                allow_property_scoped_permission=True,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                existing = await self._repository.invitation_by_idempotency(
                    organization_id=organization_id,
                    idempotency_key_hash=idempotency_hash,
                )
                if existing is not None:
                    if existing.request_fingerprint != fingerprint:
                        await self._repository.append_audit_event(
                            organization_id=organization_id,
                            property_id=None,
                            actor_id=principal.user.id,
                            actor_type="user",
                            action="membership.invitation.created",
                            resource_type="membership_invitation",
                            resource_id=existing.id,
                            outcome="denied",
                            reason_code="idempotency_conflict",
                            metadata=metadata,
                        )
                        error = IDEMPOTENCY_CONFLICT
                else:
                    error = await self._validate_assignments(
                        principal=principal,
                        access=decision.access,
                        assignments=request.roles,
                        metadata=metadata,
                        resource_type="membership_invitation",
                    )
                    if error is None:
                        now = datetime.now(UTC)
                        await self._repository.expire_invitations(
                            organization_id=organization_id,
                            email=request.email,
                            phone=request.phone,
                            now=now,
                        )
                        pending = await self._repository.pending_invitation_for_identifier(
                            organization_id=organization_id,
                            email=request.email,
                            phone=request.phone,
                        )
                        if pending is not None:
                            await self._repository.append_audit_event(
                                organization_id=organization_id,
                                property_id=None,
                                actor_id=principal.user.id,
                                actor_type="user",
                                action="membership.invitation.created",
                                resource_type="membership_invitation",
                                resource_id=pending.id,
                                outcome="denied",
                                reason_code="invitation_already_pending",
                                metadata=metadata,
                            )
                            error = IDEMPOTENCY_CONFLICT
                        else:
                            invitation_id = uuid.uuid4()
                            raw_token = create_membership_invitation_token(organization_id)
                            expires_at = now + timedelta(
                                seconds=self._settings.verification_token_ttl_seconds
                            )
                            invitation = MembershipInvitation(
                                id=invitation_id,
                                organization_id=organization_id,
                                email_canonical=request.email,
                                phone_canonical=request.phone,
                                token_hash=hash_token(
                                    raw_token,
                                    INVITATION_TOKEN_PURPOSE,
                                    pepper,
                                ),
                                idempotency_key_hash=idempotency_hash,
                                request_fingerprint=fingerprint,
                                requested_roles=[
                                    {
                                        "role_code": assignment.role_code.value,
                                        "property_id": str(assignment.property_id),
                                    }
                                    for assignment in request.roles
                                ],
                                status="pending",
                                expires_at=expires_at,
                                created_by_user_id=principal.user.id,
                            )
                            self._session.add(invitation)
                            await self._session.flush()
                            destination = request.email or request.phone
                            if destination is None:
                                raise APIError(REQUEST_REJECTED)
                            delivery = MembershipInvitationDelivery(
                                delivery_id=invitation_id,
                                identifier_kind=("email" if request.email is not None else "phone"),
                                destination=destination,
                                organization_name=decision.access.organization.display_name,
                                token=raw_token,
                                expires_at=expires_at,
                            )
                            try:
                                await self._notifier.send_membership_invitation(delivery)
                            except NotificationDeliveryError as notification_error:
                                raise APIError(PROVIDER_UNAVAILABLE) from notification_error
                            await self._repository.append_audit_event(
                                organization_id=organization_id,
                                property_id=None,
                                actor_id=principal.user.id,
                                actor_type="user",
                                action="membership.invitation.created",
                                resource_type="membership_invitation",
                                resource_id=invitation_id,
                                outcome="success",
                                reason_code=None,
                                metadata=metadata,
                                after_state={
                                    "assignment_count": len(request.roles),
                                    "expires_at": expires_at.isoformat(),
                                },
                            )
        if error is not None:
            raise APIError(error)
        return InvitationIssued()

    async def accept_invitation(
        self,
        request: InvitationAccept,
        *,
        principal: AuthenticatedPrincipal | None,
        metadata: AuditMetadata,
    ) -> InvitationAccepted:
        organization_id = membership_invitation_token_organization(request.token)
        if organization_id is None:
            async with self._session.begin():
                await self._append_invitation_denial(principal=principal, metadata=metadata)
            raise APIError(REQUEST_REJECTED)
        token_hash = hash_token(
            request.token,
            INVITATION_TOKEN_PURPOSE,
            self._settings.verification_token_pepper.get_secret_value(),
        )
        error: ErrorSpec | None = None
        async with self._session.begin():
            identity = await self._repository.pending_invitation_identity(
                organization_id=organization_id,
                token_hash=token_hash,
            )
            if identity is None:
                await self._append_invitation_denial(principal=principal, metadata=metadata)
                error = REQUEST_REJECTED
            else:
                identifier = identity.email_canonical or identity.phone_canonical
                if identifier is None:
                    raise APIError(REQUEST_REJECTED)
                user = await self._auth_repository.user_by_identifier(identifier)
                now = datetime.now(UTC)
                if user is None:
                    if request.password is None:
                        error = VALIDATION_ERROR
                    else:
                        password_hash = await self._invited_password_hash(
                            request.password,
                            identifier=identifier,
                        )
                        user = await self._auth_repository.create_invited_user(
                            user_id=uuid.uuid4(),
                            email_canonical=identity.email_canonical,
                            phone_canonical=identity.phone_canonical,
                            password_hash=password_hash,
                            now=now,
                        )
                elif principal is None or principal.user.id != user.id or user.status != "active":
                    error = AUTHENTICATION_REQUIRED

                if error is None and user is not None:
                    await self._repository.apply_organization_context(
                        user_id=user.id,
                        organization_id=organization_id,
                    )
                    invitation = await self._repository.invitation(
                        organization_id=organization_id,
                        invitation_id=identity.invitation_id,
                        token_hash=token_hash,
                        for_update=True,
                    )
                    if (
                        invitation is None
                        or invitation.status != "pending"
                        or invitation.expires_at <= now
                    ):
                        error = REQUEST_REJECTED
                    elif (
                        await self._repository.membership_for_user(
                            organization_id=organization_id,
                            user_id=user.id,
                        )
                        is not None
                    ):
                        error = REQUEST_REJECTED
                    else:
                        assignments = self._stored_assignments(invitation)
                        role_ids = await self._repository.role_ids(
                            {role_code for role_code, _property_id in assignments}
                        )
                        if len(role_ids) != len({role for role, _property in assignments}):
                            error = REQUEST_REJECTED
                        else:
                            for _role_code, property_id in assignments:
                                property_record = await self._properties.property(
                                    organization_id=organization_id,
                                    property_id=property_id,
                                )
                                if property_record is None:
                                    error = REQUEST_REJECTED
                                    break
                        if error is None:
                            membership = Membership(
                                id=uuid.uuid4(),
                                organization_id=organization_id,
                                user_id=user.id,
                                status="active",
                                invited_by_user_id=invitation.created_by_user_id,
                                joined_at=now,
                            )
                            self._session.add(membership)
                            await self._session.flush()
                            for role_code, property_id in assignments:
                                self._session.add(
                                    MembershipRole(
                                        id=uuid.uuid4(),
                                        organization_id=organization_id,
                                        membership_id=membership.id,
                                        role_id=role_ids[role_code],
                                        property_id=property_id,
                                        assigned_by_user_id=invitation.created_by_user_id,
                                        assigned_at=now,
                                    )
                                )
                            invitation.status = "accepted"
                            invitation.accepted_at = now
                            invitation.updated_at = now
                            invitation.version += 1
                            await self._session.flush()
                            await self._repository.append_audit_event(
                                organization_id=organization_id,
                                property_id=None,
                                actor_id=user.id,
                                actor_type="user",
                                action="membership.invitation.accepted",
                                resource_type="membership",
                                resource_id=membership.id,
                                outcome="success",
                                reason_code=None,
                                metadata=metadata,
                                after_state={"assignment_count": len(assignments)},
                            )
        if error is not None:
            if error is VALIDATION_ERROR:
                raise APIError(
                    VALIDATION_ERROR,
                    field_errors=[
                        FieldError(
                            code="password_required",
                            field="body.password",
                            message="Create a password to accept this invitation.",
                        )
                    ],
                )
            raise APIError(error)
        return InvitationAccepted()

    async def update_membership(
        self,
        principal: AuthenticatedPrincipal,
        membership_id: uuid.UUID,
        request: MembershipUpdate,
        metadata: AuditMetadata,
    ) -> MembershipView:
        result: MembershipView | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.membership_access(
                principal=principal,
                membership_id=membership_id,
                required_permission=PermissionCode.TEAM_SUSPEND,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                organization_id = decision.access.organization.id
                membership = await self._repository.membership(
                    organization_id=organization_id,
                    membership_id=membership_id,
                    for_update=True,
                )
                if membership is None:
                    error = RESOURCE_NOT_FOUND
                elif membership.version != request.version:
                    error = VERSION_CONFLICT
                elif membership.user_id == principal.user.id:
                    error = PERMISSION_DENIED
                else:
                    roles = await self._repository.membership_roles(
                        organization_id=organization_id,
                        membership_id=membership_id,
                    )
                    if any(role_code == RoleCode.ORG_OWNER for role_code, _ in roles):
                        error = PERMISSION_DENIED
                    else:
                        before_status = membership.status
                        now = datetime.now(UTC)
                        membership.status = request.status
                        membership.suspended_at = now if request.status == "suspended" else None
                        membership.revoked_at = now if request.status == "revoked" else None
                        membership.version += 1
                        membership.updated_at = now
                        await self._session.flush()
                        await self._repository.append_audit_event(
                            organization_id=organization_id,
                            property_id=None,
                            actor_id=principal.user.id,
                            actor_type="user",
                            action="membership.status.updated",
                            resource_type="membership",
                            resource_id=membership.id,
                            outcome="success",
                            reason_code=None,
                            metadata=metadata,
                            before_state={"status": before_status},
                            after_state={"status": membership.status},
                        )
                        result = await self._membership_view(
                            organization_id=organization_id,
                            membership=membership,
                            allowed_property_ids=None,
                        )
                if error is not None:
                    await self._repository.append_audit_event(
                        organization_id=organization_id,
                        property_id=None,
                        actor_id=principal.user.id,
                        actor_type="user",
                        action="membership.status.updated",
                        resource_type="membership",
                        resource_id=membership_id,
                        outcome="denied",
                        reason_code=(
                            "version_conflict" if error is VERSION_CONFLICT else "permission_denied"
                        ),
                        metadata=metadata,
                    )
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return result

    async def replace_membership_roles(
        self,
        principal: AuthenticatedPrincipal,
        membership_id: uuid.UUID,
        request: MembershipRoleUpdate,
        metadata: AuditMetadata,
    ) -> MembershipView:
        result: MembershipView | None = None
        error: ErrorSpec | None = None
        async with self._session.begin():
            decision = await self._authorizer.membership_access(
                principal=principal,
                membership_id=membership_id,
                required_permission=PermissionCode.TEAM_ASSIGN_ROLES,
                allow_property_scoped_permission=True,
                metadata=metadata,
            )
            if decision.error is not None or decision.access is None:
                error = decision.error or RESOURCE_NOT_FOUND
            else:
                organization_id = decision.access.organization.id
                membership = await self._repository.membership(
                    organization_id=organization_id,
                    membership_id=membership_id,
                    for_update=True,
                )
                if membership is None:
                    error = RESOURCE_NOT_FOUND
                elif membership.version != request.version:
                    error = VERSION_CONFLICT
                else:
                    existing_roles = await self._repository.membership_roles(
                        organization_id=organization_id,
                        membership_id=membership_id,
                    )
                    if any(role_code == RoleCode.ORG_OWNER for role_code, _ in existing_roles):
                        error = PERMISSION_DENIED
                    elif any(
                        role_code == RoleCode.PROPERTY_MANAGER
                        for role_code, _property_id in existing_roles
                    ) and not decision.access.permissions.has(
                        PermissionCode.ORGANIZATION_EDIT,
                        property_id=None,
                    ):
                        error = PERMISSION_DENIED
                    else:
                        error = await self._validate_assignments(
                            principal=principal,
                            access=decision.access,
                            assignments=request.roles,
                            metadata=metadata,
                            resource_type="membership",
                            resource_id=membership_id,
                        )
                        if error is None:
                            role_ids = await self._repository.role_ids(
                                {assignment.role_code for assignment in request.roles}
                            )
                            now = datetime.now(UTC)
                            await self._repository.replace_membership_roles(
                                membership=membership,
                                assignments=[
                                    (role_ids[item.role_code], item.property_id)
                                    for item in request.roles
                                ],
                                actor_user_id=principal.user.id,
                                now=now,
                            )
                            await self._session.flush()
                            await self._repository.append_audit_event(
                                organization_id=organization_id,
                                property_id=None,
                                actor_id=principal.user.id,
                                actor_type="user",
                                action="membership.roles.updated",
                                resource_type="membership",
                                resource_id=membership_id,
                                outcome="success",
                                reason_code=None,
                                metadata=metadata,
                                after_state={"assignment_count": len(request.roles)},
                            )
                            result = await self._membership_view(
                                organization_id=organization_id,
                                membership=membership,
                                allowed_property_ids=None,
                            )
        if error is not None or result is None:
            raise APIError(error or RESOURCE_NOT_FOUND)
        return result

    async def _validate_assignments(
        self,
        *,
        principal: AuthenticatedPrincipal,
        access: TenantAccess,
        assignments: Sequence[RoleAssignmentInput],
        metadata: AuditMetadata,
        resource_type: str,
        resource_id: uuid.UUID | None = None,
    ) -> ErrorSpec | None:
        for assignment in assignments:
            property_record = await self._properties.property(
                organization_id=access.organization.id,
                property_id=assignment.property_id,
            )
            if property_record is None:
                await self._repository.append_audit_event(
                    organization_id=access.organization.id,
                    property_id=None,
                    actor_id=principal.user.id,
                    actor_type="user",
                    action="tenant.access.denied",
                    resource_type="property",
                    resource_id=assignment.property_id,
                    outcome="denied",
                    reason_code="resource_not_found",
                    metadata=metadata,
                )
                return RESOURCE_NOT_FOUND
            permissions = access.permissions.codes_for(assignment.property_id)
            managed = (
                frozenset({assignment.property_id})
                if PermissionCode.PROPERTY_EDIT in permissions
                else frozenset()
            )
            if not assignment_is_allowed(
                actor_permissions=permissions,
                actor_managed_property_ids=managed,
                target_role=assignment.role_code,
                property_id=assignment.property_id,
            ):
                await self._repository.append_audit_event(
                    organization_id=access.organization.id,
                    property_id=assignment.property_id,
                    actor_id=principal.user.id,
                    actor_type="user",
                    action="tenant.access.denied",
                    resource_type=resource_type,
                    resource_id=resource_id,
                    outcome="denied",
                    reason_code="permission_denied",
                    metadata=metadata,
                    after_state={"required_permission": PermissionCode.TEAM_ASSIGN_ROLES.value},
                )
                return PERMISSION_DENIED
        return None

    async def _membership_view(
        self,
        *,
        organization_id: uuid.UUID,
        membership: Membership,
        allowed_property_ids: frozenset[uuid.UUID] | None,
    ) -> MembershipView:
        roles = await self._repository.membership_roles(
            organization_id=organization_id,
            membership_id=membership.id,
            allowed_property_ids=allowed_property_ids,
        )
        return MembershipView(
            id=membership.id,
            organization_id=organization_id,
            user_id=membership.user_id,
            status=membership.status,
            roles=[
                MembershipRoleView(role_code=role_code, property_id=property_id)
                for role_code, property_id in roles
            ],
            version=membership.version,
            joined_at=membership.joined_at,
            created_at=membership.created_at,
            updated_at=membership.updated_at,
        )

    async def _invited_password_hash(self, password: str, *, identifier: str) -> str:
        try:
            normalized = validate_password(
                password,
                context_values=("StayZa", identifier, identifier.partition("@")[0]),
            )
        except PasswordPolicyError as password_error:
            raise APIError(
                VALIDATION_ERROR,
                field_errors=[
                    FieldError(
                        code=password_error.code,
                        field="body.password",
                        message=password_error.public_message,
                    )
                ],
            ) from password_error
        return await asyncio.to_thread(self._password_manager.hash, normalized)

    async def _append_invitation_denial(
        self,
        *,
        principal: AuthenticatedPrincipal | None,
        metadata: AuditMetadata,
    ) -> None:
        if principal is not None:
            await self._repository.apply_user_context(principal.user.id)
        await self._repository.append_audit_event(
            organization_id=None,
            property_id=None,
            actor_id=principal.user.id if principal is not None else None,
            actor_type="user" if principal is not None else "anonymous",
            action="membership.invitation.accepted",
            resource_type="membership_invitation",
            resource_id=None,
            outcome="denied",
            reason_code="invalid_or_expired_invitation",
            metadata=metadata,
        )

    @staticmethod
    def _stored_assignments(
        invitation: MembershipInvitation,
    ) -> list[tuple[RoleCode, uuid.UUID]]:
        assignments: list[tuple[RoleCode, uuid.UUID]] = []
        for item in invitation.requested_roles:
            try:
                role = RoleCode(str(item["role_code"]))
                property_id = uuid.UUID(str(item["property_id"]))
            except (KeyError, TypeError, ValueError) as error:
                raise APIError(REQUEST_REJECTED) from error
            if role not in {RoleCode.PROPERTY_MANAGER, RoleCode.FRONT_DESK_AGENT}:
                raise APIError(REQUEST_REJECTED)
            assignments.append((role, property_id))
        if not assignments or len(set(assignments)) != len(assignments):
            raise APIError(REQUEST_REJECTED)
        return assignments

    @staticmethod
    def _validate_idempotency_key(value: str) -> None:
        if (
            not 16 <= len(value) <= 128
            or not value.isascii()
            or any(ord(character) < 33 or ord(character) > 126 for character in value)
        ):
            raise APIError(REQUEST_REJECTED)


def audit_metadata(
    *,
    ip_address: str,
    user_agent: str | None,
    request_id: str,
    trace_id: str,
    pepper: str,
) -> AuditMetadata:
    key = pepper.encode("utf-8")

    def fingerprint(value: str | None) -> str | None:
        if not value:
            return None
        return hmac.new(key, value.encode("utf-8"), hashlib.sha256).hexdigest()

    return AuditMetadata(
        ip_hash=fingerprint(ip_address),
        user_agent_hash=fingerprint(user_agent),
        request_id=request_id,
        trace_id=trace_id,
    )
