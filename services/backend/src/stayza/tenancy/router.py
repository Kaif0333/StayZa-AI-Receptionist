from __future__ import annotations

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Header, Query, Request, status

from stayza.api.dependencies import (
    AuthNotifierDependency,
    DatabaseSessionDependency,
    PasswordManagerDependency,
    SettingsDependency,
)
from stayza.auth.router import CurrentPrincipalDependency, OptionalCurrentPrincipalDependency
from stayza.common.request_context import request_id_from_scope, trace_id_from_scope
from stayza.tenancy.repository import AuditMetadata
from stayza.tenancy.schemas import (
    InvitationAccept,
    InvitationAccepted,
    InvitationCreate,
    InvitationIssued,
    MembershipList,
    MembershipRoleUpdate,
    MembershipUpdate,
    MembershipView,
    OrganizationList,
    OrganizationUpdate,
    OrganizationView,
)
from stayza.tenancy.service import TenancyService, audit_metadata

router = APIRouter(tags=["tenancy"])


def tenancy_service(
    session: DatabaseSessionDependency,
    settings: SettingsDependency,
    notifier: AuthNotifierDependency,
    password_manager: PasswordManagerDependency,
) -> TenancyService:
    return TenancyService(
        session=session,
        settings=settings,
        notifier=notifier,
        password_manager=password_manager,
    )


TenancyServiceDependency = Annotated[TenancyService, Depends(tenancy_service)]


def request_audit_metadata(request: Request, settings: SettingsDependency) -> AuditMetadata:
    return audit_metadata(
        ip_address=request.client.host if request.client is not None else "unknown-ip",
        user_agent=request.headers.get("user-agent"),
        request_id=request_id_from_scope(request.scope),
        trace_id=trace_id_from_scope(request.scope),
        pepper=settings.rate_limit_pepper.get_secret_value(),
    )


@router.get("/organizations", response_model=OrganizationList)
async def organizations(
    principal: CurrentPrincipalDependency,
    service: TenancyServiceDependency,
    cursor: Annotated[uuid.UUID | None, Query()] = None,
    limit: Annotated[int, Query(ge=1, le=50)] = 50,
) -> OrganizationList:
    return await service.list_organizations(principal, cursor=cursor, limit=limit)


@router.get("/organizations/{organization_id}", response_model=OrganizationView)
async def organization(
    organization_id: uuid.UUID,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: TenancyServiceDependency,
) -> OrganizationView:
    return await service.get_organization(
        principal,
        organization_id,
        request_audit_metadata(request, settings),
    )


@router.patch("/organizations/{organization_id}", response_model=OrganizationView)
async def update_organization(
    organization_id: uuid.UUID,
    body: OrganizationUpdate,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: TenancyServiceDependency,
) -> OrganizationView:
    return await service.update_organization(
        principal,
        organization_id,
        body,
        request_audit_metadata(request, settings),
    )


@router.get(
    "/organizations/{organization_id}/memberships",
    response_model=MembershipList,
)
async def memberships(
    organization_id: uuid.UUID,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: TenancyServiceDependency,
    cursor: Annotated[uuid.UUID | None, Query()] = None,
    limit: Annotated[int, Query(ge=1, le=50)] = 50,
) -> MembershipList:
    return await service.list_memberships(
        principal,
        organization_id,
        cursor=cursor,
        limit=limit,
        metadata=request_audit_metadata(request, settings),
    )


@router.post(
    "/organizations/{organization_id}/invitations",
    response_model=InvitationIssued,
    status_code=status.HTTP_202_ACCEPTED,
)
async def create_invitation(
    organization_id: uuid.UUID,
    body: InvitationCreate,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: TenancyServiceDependency,
    idempotency_key: Annotated[str, Header(alias="Idempotency-Key")],
) -> InvitationIssued:
    return await service.create_invitation(
        principal,
        organization_id,
        body,
        idempotency_key=idempotency_key,
        metadata=request_audit_metadata(request, settings),
    )


@router.post("/invitations/accept", response_model=InvitationAccepted)
async def accept_invitation(
    body: InvitationAccept,
    request: Request,
    settings: SettingsDependency,
    principal: OptionalCurrentPrincipalDependency,
    service: TenancyServiceDependency,
) -> InvitationAccepted:
    return await service.accept_invitation(
        body,
        principal=principal,
        metadata=request_audit_metadata(request, settings),
    )


@router.patch("/memberships/{membership_id}", response_model=MembershipView)
async def update_membership(
    membership_id: uuid.UUID,
    body: MembershipUpdate,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: TenancyServiceDependency,
) -> MembershipView:
    return await service.update_membership(
        principal,
        membership_id,
        body,
        request_audit_metadata(request, settings),
    )


@router.put("/memberships/{membership_id}/roles", response_model=MembershipView)
async def replace_membership_roles(
    membership_id: uuid.UUID,
    body: MembershipRoleUpdate,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: TenancyServiceDependency,
) -> MembershipView:
    return await service.replace_membership_roles(
        principal,
        membership_id,
        body,
        request_audit_metadata(request, settings),
    )


@router.delete("/memberships/{membership_id}", response_model=MembershipView)
async def revoke_membership(
    membership_id: uuid.UUID,
    request: Request,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: TenancyServiceDependency,
    version: Annotated[int, Query(ge=1)],
) -> MembershipView:
    return await service.update_membership(
        principal,
        membership_id,
        MembershipUpdate(version=version, status="revoked"),
        request_audit_metadata(request, settings),
    )
