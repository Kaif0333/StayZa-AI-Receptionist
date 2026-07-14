from __future__ import annotations

import uuid

import pytest
from stayza.infrastructure.tenant_context import TenantContext


@pytest.mark.unit
def test_property_and_support_context_require_an_organization() -> None:
    user_id = uuid.uuid4()

    with pytest.raises(ValueError, match="property context requires an organization"):
        TenantContext(user_id=user_id, property_id=uuid.uuid4())

    with pytest.raises(ValueError, match="support grant requires an organization"):
        TenantContext(user_id=user_id, support_grant_id=uuid.uuid4())


@pytest.mark.unit
def test_admin_tenant_context_requires_an_explicit_support_grant() -> None:
    user_id = uuid.uuid4()
    organization_id = uuid.uuid4()

    with pytest.raises(ValueError, match="Admin tenant access requires"):
        TenantContext(user_id=user_id, organization_id=organization_id, audience="admin")

    context = TenantContext(
        user_id=user_id,
        organization_id=organization_id,
        audience="admin",
        support_grant_id=uuid.uuid4(),
    )
    assert context.organization_id == organization_id
