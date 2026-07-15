from __future__ import annotations

import uuid

from stayza.tenancy.permissions import (
    DEFAULT_ROLE_PERMISSIONS,
    PermissionCode,
    RoleCode,
    ScopedPermissionGrant,
    assignment_is_allowed,
    scoped_permission_codes,
    tenant_permission_codes,
)


def test_permission_catalog_keeps_tenant_and_platform_authority_separate() -> None:
    owner = DEFAULT_ROLE_PERMISSIONS[RoleCode.ORG_OWNER]
    manager = DEFAULT_ROLE_PERMISSIONS[RoleCode.PROPERTY_MANAGER]
    agent = DEFAULT_ROLE_PERMISSIONS[RoleCode.FRONT_DESK_AGENT]

    assert PermissionCode.ORGANIZATION_EDIT in owner
    assert PermissionCode.PROPERTY_CREATE in owner
    assert PermissionCode.TEAM_ASSIGN_ROLES in owner
    assert not any(code.value.startswith("platform.") for code in owner)

    assert PermissionCode.PROPERTY_EDIT in manager
    assert PermissionCode.TEAM_ASSIGN_ROLES in manager
    assert PermissionCode.PROPERTY_CREATE not in manager
    assert agent == {
        PermissionCode.PROPERTY_VIEW,
        PermissionCode.SESSION_VIEW_OWN,
        PermissionCode.SESSION_REVOKE_OWN,
    }

    assert tenant_permission_codes(DEFAULT_ROLE_PERMISSIONS[RoleCode.STAYZA_SUPPORT]) == frozenset()
    assert tenant_permission_codes(DEFAULT_ROLE_PERMISSIONS[RoleCode.STAYZA_ADMIN]) == frozenset()


def test_permission_resolution_honors_property_scope_without_role_name_checks() -> None:
    property_a = uuid.uuid4()
    property_b = uuid.uuid4()
    grants = (
        ScopedPermissionGrant(PermissionCode.ORGANIZATION_VIEW, None),
        ScopedPermissionGrant(PermissionCode.PROPERTY_VIEW, property_a),
        ScopedPermissionGrant(PermissionCode.PROPERTY_EDIT, property_a),
        ScopedPermissionGrant(PermissionCode.PROPERTY_VIEW, property_b),
    )

    assert scoped_permission_codes(grants, property_id=property_a) == {
        PermissionCode.ORGANIZATION_VIEW,
        PermissionCode.PROPERTY_VIEW,
        PermissionCode.PROPERTY_EDIT,
    }
    assert scoped_permission_codes(grants, property_id=property_b) == {
        PermissionCode.ORGANIZATION_VIEW,
        PermissionCode.PROPERTY_VIEW,
    }
    assert scoped_permission_codes(grants, property_id=None) == {PermissionCode.ORGANIZATION_VIEW}


def test_role_assignment_policy_prevents_privilege_escalation() -> None:
    property_a = uuid.uuid4()
    property_b = uuid.uuid4()
    owner_permissions = DEFAULT_ROLE_PERMISSIONS[RoleCode.ORG_OWNER]
    manager_permissions = DEFAULT_ROLE_PERMISSIONS[RoleCode.PROPERTY_MANAGER]

    assert assignment_is_allowed(
        actor_permissions=owner_permissions,
        actor_managed_property_ids=frozenset({property_a, property_b}),
        target_role=RoleCode.PROPERTY_MANAGER,
        property_id=property_a,
    )
    assert not assignment_is_allowed(
        actor_permissions=owner_permissions,
        actor_managed_property_ids=frozenset({property_a, property_b}),
        target_role=RoleCode.ORG_OWNER,
        property_id=None,
    )
    assert not assignment_is_allowed(
        actor_permissions=owner_permissions,
        actor_managed_property_ids=frozenset({property_a, property_b}),
        target_role=RoleCode.STAYZA_ADMIN,
        property_id=None,
    )

    assert assignment_is_allowed(
        actor_permissions=manager_permissions,
        actor_managed_property_ids=frozenset({property_a}),
        target_role=RoleCode.FRONT_DESK_AGENT,
        property_id=property_a,
    )
    assert not assignment_is_allowed(
        actor_permissions=manager_permissions,
        actor_managed_property_ids=frozenset({property_a}),
        target_role=RoleCode.FRONT_DESK_AGENT,
        property_id=property_b,
    )
    assert not assignment_is_allowed(
        actor_permissions=manager_permissions,
        actor_managed_property_ids=frozenset({property_a}),
        target_role=RoleCode.PROPERTY_MANAGER,
        property_id=property_a,
    )
