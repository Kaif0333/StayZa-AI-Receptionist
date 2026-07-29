from __future__ import annotations

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Header, Request, Response, status

from stayza.api.dependencies import DatabaseSessionDependency, SettingsDependency
from stayza.auth.csrf import browser_source_is_allowed
from stayza.auth.router import CurrentAdminPrincipalDependency
from stayza.common.errors import CSRF_INVALID, REQUEST_REJECTED, APIError
from stayza.leads.schemas import (
    BusinessLeadAccepted,
    BusinessLeadAdminReason,
    BusinessLeadExport,
    BusinessLeadRetentionPurgeRequest,
    BusinessLeadRetentionPurgeResult,
    BusinessLeadSubmission,
)
from stayza.leads.service import BusinessLeadService, LeadClientContext

router = APIRouter(tags=["business-leads"])


def lead_service(
    request: Request,
    session: DatabaseSessionDependency,
    settings: SettingsDependency,
) -> BusinessLeadService:
    return BusinessLeadService(
        session=session,
        settings=settings,
        cipher=getattr(request.app.state, "business_lead_cipher", None),
        lookup_hasher=getattr(request.app.state, "business_lead_lookup_hasher", None),
        rate_limiter=getattr(request.app.state, "business_lead_rate_limiter", None),
    )


LeadServiceDependency = Annotated[BusinessLeadService, Depends(lead_service)]


def require_public_lead_boundary(request: Request, settings: SettingsDependency) -> None:
    host_values = request.headers.getlist("host")
    if (
        len(host_values) != 1
        or host_values[0].strip().lower() not in settings.public_lead_allowed_hosts
    ):
        raise APIError(REQUEST_REJECTED)
    if not browser_source_is_allowed(request.headers, settings):
        raise APIError(CSRF_INVALID)


PublicLeadBoundaryDependency = Annotated[None, Depends(require_public_lead_boundary)]


@router.post(
    "/public/leads",
    response_model=BusinessLeadAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
async def submit_business_lead(
    body: BusinessLeadSubmission,
    request: Request,
    _boundary: PublicLeadBoundaryDependency,
    service: LeadServiceDependency,
    idempotency_key: Annotated[str, Header(alias="Idempotency-Key")],
) -> BusinessLeadAccepted:
    return await service.submit(
        body,
        idempotency_key=idempotency_key,
        client=LeadClientContext(
            ip_address=request.client.host if request.client is not None else "unknown-ip"
        ),
    )


@router.post(
    "/admin/business-leads/{lead_id}/export",
    response_model=BusinessLeadExport,
)
async def export_business_lead(
    lead_id: uuid.UUID,
    body: BusinessLeadAdminReason,
    principal: CurrentAdminPrincipalDependency,
    service: LeadServiceDependency,
) -> BusinessLeadExport:
    return await service.export(principal, lead_id, reason=body.reason)


@router.delete(
    "/admin/business-leads/{lead_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_business_lead(
    lead_id: uuid.UUID,
    body: BusinessLeadAdminReason,
    response: Response,
    principal: CurrentAdminPrincipalDependency,
    service: LeadServiceDependency,
) -> None:
    await service.delete(principal, lead_id, reason=body.reason)
    response.status_code = status.HTTP_204_NO_CONTENT


@router.post(
    "/admin/business-leads/retention/purge",
    response_model=BusinessLeadRetentionPurgeResult,
)
async def purge_expired_business_leads(
    body: BusinessLeadRetentionPurgeRequest,
    principal: CurrentAdminPrincipalDependency,
    service: LeadServiceDependency,
) -> BusinessLeadRetentionPurgeResult:
    return await service.purge_expired(principal, limit=body.limit)
