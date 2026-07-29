from __future__ import annotations

import pytest
import stayza.models  # noqa: F401
from sqlalchemy import Table
from stayza.infrastructure.models import Base


@pytest.mark.unit
def test_runtime_tables_are_registered_once() -> None:
    expected_tables = {
        "audit_events",
        "auth_verification_outbox",
        "auth_verification_resend_commands",
        "business_lead_admin_events",
        "business_lead_submissions",
        "business_leads",
        "membership_invitations",
        "membership_roles",
        "memberships",
        "mfa_methods",
        "organizations",
        "password_reset_tokens",
        "permissions",
        "platform_metadata",
        "properties",
        "public_marketing_metrics",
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


@pytest.mark.unit
def test_public_business_lead_tables_are_isolated_from_tenant_data() -> None:
    for table_name in (
        "business_leads",
        "business_lead_submissions",
        "business_lead_admin_events",
    ):
        columns = Base.metadata.tables[table_name].columns
        assert "organization_id" not in columns
        assert "property_id" not in columns


@pytest.mark.unit
def test_public_marketing_metrics_are_aggregate_only_and_tenant_isolated() -> None:
    columns = Base.metadata.tables["public_marketing_metrics"].columns
    column_names = set(columns.keys())
    assert {"metric_day", "event_name", "route_path", "event_count"}.issubset(column_names)
    for forbidden in (
        "organization_id",
        "property_id",
        "visitor_id",
        "ip_address",
        "user_agent",
        "referrer",
        "query_string",
        "form_content",
    ):
        assert forbidden not in column_names


@pytest.mark.unit
def test_verification_outbox_contains_only_encrypted_delivery_material() -> None:
    columns = Base.metadata.tables["auth_verification_outbox"].columns
    column_names = set(columns.keys())
    assert {
        "verification_token_id",
        "user_id",
        "organization_id",
        "identifier_kind",
        "encrypted_payload",
        "encryption_key_id",
        "status",
    }.issubset(column_names)
    for forbidden in (
        "destination",
        "email",
        "phone",
        "token",
        "raw_token",
        "provider_response",
        "error_message",
    ):
        assert forbidden not in column_names


@pytest.mark.unit
def test_verification_resend_queue_contains_no_plaintext_identifier_columns() -> None:
    columns = Base.metadata.tables["auth_verification_resend_commands"].columns
    column_names = set(columns.keys())
    assert {
        "encrypted_payload",
        "encryption_key_id",
        "status",
        "attempt_count",
        "available_at",
        "expires_at",
    }.issubset(column_names)
    for forbidden in (
        "identifier",
        "destination",
        "email",
        "phone",
        "token",
        "error_message",
    ):
        assert forbidden not in column_names
