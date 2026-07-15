from __future__ import annotations

import uuid
from datetime import datetime
from enum import StrEnum

from stayza.tenancy.permissions import PermissionCode


class GrantWindowState(StrEnum):
    FUTURE = "future"
    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"


DEFAULT_ORGANIZATION_READ_PERMISSIONS = frozenset(
    {
        PermissionCode.ORGANIZATION_VIEW,
        PermissionCode.PROPERTY_VIEW,
        PermissionCode.TEAM_VIEW,
        PermissionCode.AUDIT_VIEW,
    }
)
DEFAULT_PROPERTY_READ_PERMISSIONS = frozenset(
    {PermissionCode.PROPERTY_VIEW, PermissionCode.AUDIT_VIEW}
)
DELEGABLE_READ_PERMISSIONS = DEFAULT_ORGANIZATION_READ_PERMISSIONS
DELEGABLE_WRITE_PERMISSIONS = frozenset({PermissionCode.PROPERTY_EDIT})


def evaluate_grant_window(
    *,
    status: str,
    starts_at: datetime,
    expires_at: datetime,
    now: datetime,
) -> GrantWindowState:
    if status != "active":
        return GrantWindowState.REVOKED
    if now < starts_at:
        return GrantWindowState.FUTURE
    if now >= expires_at:
        return GrantWindowState.EXPIRED
    return GrantWindowState.ACTIVE


def default_permissions(property_id: uuid.UUID | None) -> frozenset[PermissionCode]:
    return (
        DEFAULT_ORGANIZATION_READ_PERMISSIONS
        if property_id is None
        else DEFAULT_PROPERTY_READ_PERMISSIONS
    )


def validate_delegated_permissions(
    *,
    requested: frozenset[PermissionCode],
    actor_permissions: frozenset[PermissionCode],
    property_id: uuid.UUID | None,
    confirm_write: bool,
) -> frozenset[PermissionCode] | None:
    if not requested or not requested.issubset(actor_permissions):
        return None
    allowlist = DELEGABLE_READ_PERMISSIONS | DELEGABLE_WRITE_PERMISSIONS
    if not requested.issubset(allowlist):
        return None
    writes = requested & DELEGABLE_WRITE_PERMISSIONS
    if writes and (not confirm_write or property_id is None):
        return None
    return requested
