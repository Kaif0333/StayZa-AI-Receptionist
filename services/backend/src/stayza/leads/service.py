from __future__ import annotations

import json
import logging
import re
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import cast

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.auth.service import AuthenticatedPrincipal
from stayza.common.errors import (
    IDEMPOTENCY_CONFLICT,
    PERMISSION_DENIED,
    PROVIDER_UNAVAILABLE,
    RATE_LIMITED,
    REQUEST_REJECTED,
    RESOURCE_NOT_FOUND,
    APIError,
)
from stayza.config import Settings
from stayza.leads.crypto import LeadCipher, LeadCipherError, LeadLookupHasher
from stayza.leads.models import BusinessLead, BusinessLeadAdminEvent, BusinessLeadSubmissionRecord
from stayza.leads.rate_limit import (
    LeadRateLimitExceeded,
    LeadRateLimitUnavailable,
    RedisLeadRateLimiter,
)
from stayza.leads.repository import BusinessLeadRepository
from stayza.leads.schemas import (
    BusinessLeadAccepted,
    BusinessLeadExport,
    BusinessLeadRetentionPurgeResult,
    BusinessLeadSubmission,
    ConsentVersion,
    LeadPurpose,
    LeadType,
)

logger = logging.getLogger("stayza.business_leads")
_IDEMPOTENCY_KEY_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{7,127}$")


@dataclass(frozen=True, slots=True)
class LeadClientContext:
    ip_address: str


class BusinessLeadService:
    def __init__(
        self,
        *,
        session: AsyncSession,
        settings: Settings,
        cipher: LeadCipher | None,
        lookup_hasher: LeadLookupHasher | None,
        rate_limiter: RedisLeadRateLimiter | None,
    ) -> None:
        self._session = session
        self._settings = settings
        self._cipher = cipher
        self._lookup_hasher = lookup_hasher
        self._rate_limiter = rate_limiter
        self._repository = BusinessLeadRepository(session)

    def ensure_ready(self) -> None:
        if (
            not self._settings.public_lead_intake_ready
            or self._settings.public_lead_retention_days is None
            or self._cipher is None
            or self._lookup_hasher is None
            or self._rate_limiter is None
        ):
            raise APIError(PROVIDER_UNAVAILABLE)

    async def submit(
        self,
        request: BusinessLeadSubmission,
        *,
        idempotency_key: str,
        client: LeadClientContext,
    ) -> BusinessLeadAccepted:
        self.ensure_ready()
        if _IDEMPOTENCY_KEY_PATTERN.fullmatch(idempotency_key) is None:
            raise APIError(REQUEST_REJECTED)
        lookup_hasher = self._lookup_hasher
        rate_limiter = self._rate_limiter
        cipher = self._cipher
        retention_days = self._settings.public_lead_retention_days
        if (
            lookup_hasher is None
            or rate_limiter is None
            or cipher is None
            or retention_days is None
        ):
            raise APIError(PROVIDER_UNAVAILABLE)

        try:
            await rate_limiter.enforce(
                ip_address=client.ip_address,
                contact=str(request.work_email),
            )
        except LeadRateLimitExceeded as error:
            raise APIError(
                RATE_LIMITED,
                headers={"Retry-After": str(error.retry_after)},
            ) from error
        except LeadRateLimitUnavailable as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error

        if request.website:
            logger.info("Business lead intake result=suppressed")
            return BusinessLeadAccepted()

        durable_payload = request.encrypted_payload()
        canonical_payload = json.dumps(
            durable_payload,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        )
        contact_lookup_hash = lookup_hasher.digest(
            "business-lead-contact",
            str(request.work_email),
        )
        deduplication_hash = lookup_hasher.digest(
            "business-lead-deduplication",
            json.dumps(
                {
                    "lead_type": request.lead_type,
                    "work_email": str(request.work_email),
                    "business_phone": request.business_phone,
                    "property_name": request.property_name.casefold(),
                },
                sort_keys=True,
                separators=(",", ":"),
            ),
        )
        idempotency_key_hash = lookup_hasher.digest(
            "business-lead-idempotency",
            idempotency_key,
        )
        request_fingerprint = lookup_hasher.digest(
            "business-lead-request",
            canonical_payload,
        )

        result_class = "created"
        try:
            async with self._session.begin():
                await self._repository.lock_hashes(
                    idempotency_key_hash,
                    deduplication_hash,
                )
                prior_submission = await self._repository.submission_by_idempotency(
                    idempotency_key_hash
                )
                if prior_submission is not None:
                    if prior_submission.request_fingerprint != request_fingerprint:
                        raise APIError(IDEMPOTENCY_CONFLICT)
                    result_class = "replayed"
                else:
                    lead = await self._repository.lead_by_deduplication(deduplication_hash)
                    if lead is None:
                        now = datetime.now(UTC)
                        lead_id = uuid.uuid4()
                        encrypted = cipher.encrypt(
                            durable_payload,
                            lead_id=lead_id,
                            lead_type=request.lead_type,
                        )
                        lead = BusinessLead(
                            id=lead_id,
                            lead_type=request.lead_type,
                            purpose=request.purpose,
                            consent_version=request.consent_version,
                            consented_at=now,
                            retained_until=now + timedelta(days=retention_days),
                            encrypted_payload=encrypted.envelope,
                            encryption_key_id=encrypted.key_id,
                            contact_lookup_hash=contact_lookup_hash,
                            deduplication_hash=deduplication_hash,
                            status="new",
                            deleted_at=None,
                            deleted_by_user_id=None,
                            deletion_reason=None,
                        )
                        await self._repository.add_lead(lead)
                    else:
                        result_class = "deduplicated"
                    await self._repository.add_submission(
                        BusinessLeadSubmissionRecord(
                            id=uuid.uuid4(),
                            lead_id=lead.id,
                            idempotency_key_hash=idempotency_key_hash,
                            request_fingerprint=request_fingerprint,
                        )
                    )
        except APIError:
            raise
        except (LeadCipherError, OSError, SQLAlchemyError) as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error

        logger.info("Business lead intake result=%s", result_class)
        return BusinessLeadAccepted()

    async def export(
        self,
        principal: AuthenticatedPrincipal,
        lead_id: uuid.UUID,
        *,
        reason: str,
    ) -> BusinessLeadExport:
        self.ensure_ready()
        cipher = self._cipher
        if cipher is None:
            raise APIError(PROVIDER_UNAVAILABLE)
        result: BusinessLeadExport | None = None
        error = RESOURCE_NOT_FOUND
        try:
            async with self._session.begin():
                if not await self._repository.is_business_lead_admin(principal.user.id):
                    error = PERMISSION_DENIED
                else:
                    lead = await self._repository.lead(lead_id, for_update=True)
                    now = datetime.now(UTC)
                    if (
                        lead is not None
                        and lead.status == "new"
                        and lead.encrypted_payload is not None
                        and lead.retained_until > now
                    ):
                        data = cipher.decrypt(
                            lead.encrypted_payload,
                            lead_id=lead.id,
                            lead_type=lead.lead_type,
                        )
                        await self._repository.add_admin_event(
                            BusinessLeadAdminEvent(
                                id=uuid.uuid4(),
                                lead_id=lead.id,
                                actor_user_id=principal.user.id,
                                action="exported",
                                reason=reason,
                            )
                        )
                        result = BusinessLeadExport(
                            lead_id=str(lead.id),
                            lead_type=cast(LeadType, lead.lead_type),
                            purpose=cast(LeadPurpose, lead.purpose),
                            consent_version=cast(ConsentVersion, lead.consent_version),
                            consented_at=lead.consented_at.isoformat(),
                            retained_until=lead.retained_until.isoformat(),
                            data=data,
                        )
        except (LeadCipherError, OSError, SQLAlchemyError) as exception:
            raise APIError(PROVIDER_UNAVAILABLE) from exception
        if result is None:
            raise APIError(error)
        logger.info("Business lead admin action=exported")
        return result

    async def delete(
        self,
        principal: AuthenticatedPrincipal,
        lead_id: uuid.UUID,
        *,
        reason: str,
    ) -> None:
        self.ensure_ready()
        error = RESOURCE_NOT_FOUND
        deleted = False
        try:
            async with self._session.begin():
                if not await self._repository.is_business_lead_admin(principal.user.id):
                    error = PERMISSION_DENIED
                else:
                    lead = await self._repository.lead(lead_id, for_update=True)
                    if lead is not None and lead.status == "new":
                        await self._erase_lead(
                            lead,
                            actor_user_id=principal.user.id,
                            reason=reason,
                            now=datetime.now(UTC),
                        )
                        await self._repository.add_admin_event(
                            BusinessLeadAdminEvent(
                                id=uuid.uuid4(),
                                lead_id=lead.id,
                                actor_user_id=principal.user.id,
                                action="deleted",
                                reason=reason,
                            )
                        )
                        deleted = True
                    elif lead is not None and lead.status == "deleted":
                        deleted = True
        except (OSError, SQLAlchemyError) as exception:
            raise APIError(PROVIDER_UNAVAILABLE) from exception
        if not deleted:
            raise APIError(error)
        logger.info("Business lead admin action=deleted")

    async def purge_expired(
        self,
        principal: AuthenticatedPrincipal,
        *,
        limit: int,
    ) -> BusinessLeadRetentionPurgeResult:
        self.ensure_ready()
        purged = 0
        error = PERMISSION_DENIED
        try:
            async with self._session.begin():
                if await self._repository.is_business_lead_admin(principal.user.id):
                    now = datetime.now(UTC)
                    leads = await self._repository.expired_leads(now=now, limit=limit)
                    for lead in leads:
                        reason = "Approved retention expiry purge"
                        await self._erase_lead(
                            lead,
                            actor_user_id=principal.user.id,
                            reason=reason,
                            now=now,
                        )
                        await self._repository.add_admin_event(
                            BusinessLeadAdminEvent(
                                id=uuid.uuid4(),
                                lead_id=lead.id,
                                actor_user_id=principal.user.id,
                                action="deleted",
                                reason=reason,
                            )
                        )
                    purged = len(leads)
                    error = RESOURCE_NOT_FOUND
        except (OSError, SQLAlchemyError) as exception:
            raise APIError(PROVIDER_UNAVAILABLE) from exception
        if error is PERMISSION_DENIED:
            raise APIError(error)
        logger.info("Business lead admin action=retention_purged count=%s", purged)
        return BusinessLeadRetentionPurgeResult(purged=purged)

    async def _erase_lead(
        self,
        lead: BusinessLead,
        *,
        actor_user_id: uuid.UUID,
        reason: str,
        now: datetime,
    ) -> None:
        await self._repository.delete_submissions(lead.id)
        lead.status = "deleted"
        lead.encrypted_payload = None
        lead.encryption_key_id = None
        lead.contact_lookup_hash = None
        lead.deduplication_hash = None
        lead.deleted_at = now
        lead.deleted_by_user_id = actor_user_id
        lead.deletion_reason = reason
        lead.updated_at = now
