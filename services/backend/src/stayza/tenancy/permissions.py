from __future__ import annotations

import uuid
from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.tenancy.models import MembershipRole, Permission, RolePermission


class PermissionCode(StrEnum):
    ORGANIZATION_VIEW = "organization.view"
    ORGANIZATION_EDIT = "organization.edit"
    PROPERTY_VIEW = "property.view"
    PROPERTY_CREATE = "property.create"
    PROPERTY_EDIT = "property.edit"
    TEAM_VIEW = "team.view"
    TEAM_INVITE = "team.invite"
    TEAM_ASSIGN_ROLES = "team.assign_roles"
    TEAM_SUSPEND = "team.suspend"
    SESSION_VIEW_OWN = "session.view_own"
    SESSION_REVOKE_OWN = "session.revoke_own"
    SESSION_MANAGE_ORGANIZATION = "session.manage_organization"
    AUDIT_VIEW = "audit.view"
    SUPPORT_GRANT_ACCESS = "support.grant_access"
    SUPPORT_REVOKE_ACCESS = "support.revoke_access"
    PLATFORM_USER_ADMIN = "platform.user_admin"
    PLATFORM_SECURITY_AUDIT = "platform.security_audit"
    PLATFORM_SUPPORT_ACCESS = "platform.support_access"


class RoleCode(StrEnum):
    ORG_OWNER = "ORG_OWNER"
    PROPERTY_MANAGER = "PROPERTY_MANAGER"
    FRONT_DESK_AGENT = "FRONT_DESK_AGENT"
    STAYZA_SUPPORT = "STAYZA_SUPPORT"
    STAYZA_ADMIN = "STAYZA_ADMIN"


DEFAULT_ROLE_PERMISSIONS: dict[RoleCode, frozenset[PermissionCode]] = {
    RoleCode.ORG_OWNER: frozenset(
        {
            PermissionCode.ORGANIZATION_VIEW,
            PermissionCode.ORGANIZATION_EDIT,
            PermissionCode.PROPERTY_VIEW,
            PermissionCode.PROPERTY_CREATE,
            PermissionCode.PROPERTY_EDIT,
            PermissionCode.TEAM_VIEW,
            PermissionCode.TEAM_INVITE,
            PermissionCode.TEAM_ASSIGN_ROLES,
            PermissionCode.TEAM_SUSPEND,
            PermissionCode.SESSION_VIEW_OWN,
            PermissionCode.SESSION_REVOKE_OWN,
            PermissionCode.SESSION_MANAGE_ORGANIZATION,
            PermissionCode.AUDIT_VIEW,
            PermissionCode.SUPPORT_GRANT_ACCESS,
            PermissionCode.SUPPORT_REVOKE_ACCESS,
        }
    ),
    RoleCode.PROPERTY_MANAGER: frozenset(
        {
            PermissionCode.ORGANIZATION_VIEW,
            PermissionCode.PROPERTY_VIEW,
            PermissionCode.PROPERTY_EDIT,
            PermissionCode.TEAM_VIEW,
            PermissionCode.TEAM_INVITE,
            PermissionCode.TEAM_ASSIGN_ROLES,
            PermissionCode.SESSION_VIEW_OWN,
            PermissionCode.SESSION_REVOKE_OWN,
            PermissionCode.AUDIT_VIEW,
        }
    ),
    RoleCode.FRONT_DESK_AGENT: frozenset(
        {
            PermissionCode.PROPERTY_VIEW,
            PermissionCode.SESSION_VIEW_OWN,
            PermissionCode.SESSION_REVOKE_OWN,
        }
    ),
    RoleCode.STAYZA_SUPPORT: frozenset({PermissionCode.PLATFORM_SUPPORT_ACCESS}),
    RoleCode.STAYZA_ADMIN: frozenset(
        {
            PermissionCode.PLATFORM_USER_ADMIN,
            PermissionCode.PLATFORM_SECURITY_AUDIT,
            PermissionCode.PLATFORM_SUPPORT_ACCESS,
        }
    ),
}


@dataclass(frozen=True, slots=True)
class ScopedPermissionGrant:
    permission: PermissionCode
    property_id: uuid.UUID | None


@dataclass(frozen=True, slots=True)
class PermissionResolution:
    grants: tuple[ScopedPermissionGrant, ...]

    def codes_for(self, property_id: uuid.UUID | None) -> frozenset[PermissionCode]:
        return scoped_permission_codes(self.grants, property_id=property_id)

    def has(
        self,
        permission: PermissionCode,
        *,
        property_id: uuid.UUID | None,
    ) -> bool:
        return permission in self.codes_for(property_id)

    def has_at_any_scope(self, permission: PermissionCode) -> bool:
        return any(grant.permission == permission for grant in self.grants)

    def is_organization_wide(self, permission: PermissionCode) -> bool:
        return any(
            grant.permission == permission and grant.property_id is None for grant in self.grants
        )

    def property_ids_for(self, permission: PermissionCode) -> frozenset[uuid.UUID]:
        return frozenset(
            grant.property_id
            for grant in self.grants
            if grant.permission == permission and grant.property_id is not None
        )


class PermissionResolver:
    """Resolve database-backed grants; callers authorize only permission strings."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def resolve(
        self,
        *,
        organization_id: uuid.UUID,
        membership_id: uuid.UUID,
    ) -> PermissionResolution:
        rows = (
            await self._session.execute(
                select(Permission.code, MembershipRole.property_id)
                .select_from(MembershipRole)
                .join(RolePermission, RolePermission.role_id == MembershipRole.role_id)
                .join(Permission, Permission.id == RolePermission.permission_id)
                .where(
                    MembershipRole.organization_id == organization_id,
                    MembershipRole.membership_id == membership_id,
                )
                .order_by(Permission.code, MembershipRole.property_id)
            )
        ).all()
        return PermissionResolution(
            grants=tuple(
                ScopedPermissionGrant(PermissionCode(permission_code), property_id)
                for permission_code, property_id in rows
            )
        )


def tenant_permission_codes(
    permissions: Iterable[PermissionCode],
) -> frozenset[PermissionCode]:
    return frozenset(code for code in permissions if not code.value.startswith("platform."))


def scoped_permission_codes(
    grants: Iterable[ScopedPermissionGrant],
    *,
    property_id: uuid.UUID | None,
) -> frozenset[PermissionCode]:
    return frozenset(
        grant.permission
        for grant in grants
        if grant.property_id is None
        or (property_id is not None and grant.property_id == property_id)
    )


def assignment_is_allowed(
    *,
    actor_permissions: Iterable[PermissionCode],
    actor_managed_property_ids: frozenset[uuid.UUID],
    target_role: RoleCode,
    property_id: uuid.UUID | None,
) -> bool:
    permissions = frozenset(actor_permissions)
    if PermissionCode.TEAM_ASSIGN_ROLES not in permissions:
        return False
    if target_role in {RoleCode.ORG_OWNER, RoleCode.STAYZA_SUPPORT, RoleCode.STAYZA_ADMIN}:
        return False
    if property_id is None or property_id not in actor_managed_property_ids:
        return False
    if target_role == RoleCode.PROPERTY_MANAGER:
        return PermissionCode.ORGANIZATION_EDIT in permissions
    return target_role == RoleCode.FRONT_DESK_AGENT
