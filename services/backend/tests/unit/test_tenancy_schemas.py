from __future__ import annotations

import uuid

import pytest
from pydantic import ValidationError
from stayza.properties.schemas import PropertyCreate, PropertyUpdate
from stayza.tenancy.permissions import RoleCode
from stayza.tenancy.schemas import InvitationCreate, OrganizationUpdate, RoleAssignmentInput


def test_invitation_requires_one_canonical_identifier_and_assignable_roles() -> None:
    property_id = uuid.uuid4()
    invitation = InvitationCreate(
        email=" Manager@Example.COM ",
        roles=[RoleAssignmentInput(role_code=RoleCode.PROPERTY_MANAGER, property_id=property_id)],
    )
    assert invitation.email == "manager@example.com"
    assert invitation.phone is None

    with pytest.raises(ValidationError):
        InvitationCreate(
            email="manager@example.com",
            phone="+919876543210",
            roles=[
                RoleAssignmentInput(
                    role_code=RoleCode.PROPERTY_MANAGER,
                    property_id=property_id,
                )
            ],
        )
    with pytest.raises(ValidationError):
        InvitationCreate(
            roles=[
                RoleAssignmentInput(
                    role_code=RoleCode.PROPERTY_MANAGER,
                    property_id=property_id,
                )
            ]
        )
    with pytest.raises(ValidationError):
        RoleAssignmentInput(
            role_code=RoleCode.ORG_OWNER,
            property_id=None,  # type: ignore[arg-type]
        )
    with pytest.raises(ValidationError):
        RoleAssignmentInput(role_code=RoleCode.STAYZA_ADMIN, property_id=property_id)


def test_organization_and_property_mutations_require_versions_and_valid_locales() -> None:
    organization = OrganizationUpdate(
        version=3,
        display_name="Ocean View",
        timezone="Asia/Kolkata",
        currency="inr",
        default_locale="en-IN",
    )
    assert organization.currency == "INR"

    created = PropertyCreate(
        code=" goa-01 ",
        name=" Goa Beach Resort ",
        timezone="Asia/Kolkata",
        currency="inr",
    )
    assert created.code == "GOA-01"
    assert created.name == "Goa Beach Resort"
    assert created.currency == "INR"

    with pytest.raises(ValidationError):
        PropertyCreate(
            code="GOA",
            name="Goa",
            timezone="Not/A-Timezone",
            currency="INR",
        )
    with pytest.raises(ValidationError):
        PropertyUpdate(version=0, name="Updated")
    with pytest.raises(ValidationError):
        OrganizationUpdate(version=1)
