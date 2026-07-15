from __future__ import annotations

import uuid
from datetime import UTC, datetime, timedelta

from stayza.support.policy import (
    DEFAULT_ORGANIZATION_READ_PERMISSIONS,
    DEFAULT_PROPERTY_READ_PERMISSIONS,
    GrantWindowState,
    evaluate_grant_window,
    validate_delegated_permissions,
)
from stayza.tenancy.permissions import PermissionCode


def test_support_grant_window_is_future_active_expired_or_revoked() -> None:
    now = datetime(2026, 7, 15, 9, 0, tzinfo=UTC)

    assert (
        evaluate_grant_window(
            status="active",
            starts_at=now + timedelta(seconds=1),
            expires_at=now + timedelta(hours=1),
            now=now,
        )
        is GrantWindowState.FUTURE
    )
    assert (
        evaluate_grant_window(
            status="active",
            starts_at=now,
            expires_at=now + timedelta(hours=1),
            now=now,
        )
        is GrantWindowState.ACTIVE
    )
    assert (
        evaluate_grant_window(
            status="active",
            starts_at=now - timedelta(hours=2),
            expires_at=now,
            now=now,
        )
        is GrantWindowState.EXPIRED
    )
    assert (
        evaluate_grant_window(
            status="revoked",
            starts_at=now - timedelta(minutes=1),
            expires_at=now + timedelta(hours=1),
            now=now,
        )
        is GrantWindowState.REVOKED
    )


def test_default_support_permissions_are_read_only_and_scope_specific() -> None:
    assert DEFAULT_PROPERTY_READ_PERMISSIONS == frozenset(
        {PermissionCode.PROPERTY_VIEW, PermissionCode.AUDIT_VIEW}
    )
    assert DEFAULT_ORGANIZATION_READ_PERMISSIONS == frozenset(
        {
            PermissionCode.ORGANIZATION_VIEW,
            PermissionCode.PROPERTY_VIEW,
            PermissionCode.TEAM_VIEW,
            PermissionCode.AUDIT_VIEW,
        }
    )
    assert all(
        permission not in DEFAULT_ORGANIZATION_READ_PERMISSIONS
        for permission in (
            PermissionCode.ORGANIZATION_EDIT,
            PermissionCode.PROPERTY_EDIT,
            PermissionCode.SUPPORT_GRANT_ACCESS,
        )
    )


def test_only_explicit_confirmed_allowlisted_write_permissions_are_delegable() -> None:
    property_id = uuid.uuid4()
    actor_permissions = frozenset(PermissionCode)

    valid = validate_delegated_permissions(
        requested=frozenset({PermissionCode.PROPERTY_VIEW, PermissionCode.PROPERTY_EDIT}),
        actor_permissions=actor_permissions,
        property_id=property_id,
        confirm_write=True,
    )
    assert valid == frozenset({PermissionCode.PROPERTY_VIEW, PermissionCode.PROPERTY_EDIT})

    for requested, confirmed in (
        (frozenset({PermissionCode.PROPERTY_EDIT}), False),
        (frozenset({PermissionCode.SUPPORT_GRANT_ACCESS}), True),
        (frozenset({PermissionCode.PLATFORM_USER_ADMIN}), True),
    ):
        assert (
            validate_delegated_permissions(
                requested=requested,
                actor_permissions=actor_permissions,
                property_id=property_id,
                confirm_write=confirmed,
            )
            is None
        )
