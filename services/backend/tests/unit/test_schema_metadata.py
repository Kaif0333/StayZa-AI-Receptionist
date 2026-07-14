from __future__ import annotations

import pytest
import stayza.models  # noqa: F401
from sqlalchemy import Table
from stayza.infrastructure.models import Base


@pytest.mark.unit
def test_milestone_one_tables_are_registered_once() -> None:
    expected_tables = {
        "audit_events",
        "membership_invitations",
        "membership_roles",
        "memberships",
        "mfa_methods",
        "organizations",
        "password_reset_tokens",
        "permissions",
        "platform_metadata",
        "properties",
        "role_permissions",
        "roles",
        "sessions",
        "support_access_grants",
        "support_grant_permissions",
        "users",
        "verification_tokens",
    }

    self_tables = {
        table.name
        for table in Base.metadata.sorted_tables
        if isinstance(table, Table) and table.schema is None
    }
    assert self_tables == expected_tables


@pytest.mark.unit
def test_tenant_tables_carry_organization_scope() -> None:
    for table_name in (
        "properties",
        "memberships",
        "membership_roles",
        "membership_invitations",
        "support_access_grants",
        "support_grant_permissions",
        "audit_events",
    ):
        assert "organization_id" in Base.metadata.tables[table_name].columns
