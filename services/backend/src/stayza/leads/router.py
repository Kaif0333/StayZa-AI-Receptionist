from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from stayza.infrastructure.database import get_db_session
from stayza.leads.schemas import LeadSubmissionCreate, LeadSubmissionResponse
from stayza.leads.service import LeadService

router = APIRouter(prefix="/leads", tags=["leads"])


@router.post(
    "/demo",
    response_model=LeadSubmissionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit a demo request lead",
)
async def submit_demo_request(
    payload: LeadSubmissionCreate,
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> LeadSubmissionResponse:
    payload.lead_source = "demo_request"
    service = LeadService(session)
    lead = await service.create_lead(payload)
    return LeadSubmissionResponse.model_validate(lead)


@router.post(
    "/founding-hotel",
    response_model=LeadSubmissionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit a Founding Hotel application",
)
async def submit_founding_hotel_app(
    payload: LeadSubmissionCreate,
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> LeadSubmissionResponse:
    payload.lead_source = "founding_hotel_app"
    service = LeadService(session)
    lead = await service.create_lead(payload)
    return LeadSubmissionResponse.model_validate(lead)
