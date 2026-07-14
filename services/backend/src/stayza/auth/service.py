from __future__ import annotations

import asyncio
import logging
import re
import unicodedata
import uuid
from datetime import UTC, datetime, timedelta

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.auth.identifiers import IdentifierError, canonicalize_email, canonicalize_phone
from stayza.auth.notifier import (
    AuthNotifier,
    IdentifierKind,
    NotificationDeliveryError,
    VerificationDelivery,
)
from stayza.auth.passwords import PasswordManager, PasswordPolicyError, validate_password
from stayza.auth.repository import (
    AuthRepository,
    NewVerificationToken,
    RegistrationBootstrap,
)
from stayza.auth.schemas import (
    RegistrationAccepted,
    RegistrationRequest,
    VerificationCompleted,
)
from stayza.auth.tokens import (
    create_verification_token,
    hash_token,
    verification_token_organization,
)
from stayza.common.errors import (
    AUTH_VERIFICATION_INVALID,
    PROVIDER_UNAVAILABLE,
    VALIDATION_ERROR,
    APIError,
    FieldError,
)
from stayza.config import Settings

VERIFICATION_TOKEN_PURPOSE = "registration-verification"  # noqa: S105
_IDENTIFIER_UNIQUE_CONSTRAINTS = frozenset({"uq_users_email_canonical", "uq_users_phone_canonical"})
logger = logging.getLogger("stayza.auth.registration")


class AuthService:
    def __init__(
        self,
        *,
        session: AsyncSession,
        settings: Settings,
        password_manager: PasswordManager,
        notifier: AuthNotifier,
    ) -> None:
        self._session = session
        self._settings = settings
        self._password_manager = password_manager
        self._notifier = notifier
        self._repository = AuthRepository(session)

    async def register(self, request: RegistrationRequest) -> RegistrationAccepted:
        email = self._canonical_email(request.email)
        phone = self._canonical_phone(request.phone)
        try:
            normalized_password = validate_password(
                request.password,
                context_values=(
                    "StayZa",
                    request.organization_name,
                    email or "",
                    email.partition("@")[0] if email else "",
                    phone or "",
                ),
            )
        except PasswordPolicyError as error:
            raise APIError(
                VALIDATION_ERROR,
                field_errors=[
                    FieldError(
                        code=error.code,
                        field="body.password",
                        message=error.public_message,
                    )
                ],
            ) from error

        password_hash = await asyncio.to_thread(
            self._password_manager.hash,
            normalized_password,
        )
        user_id = uuid.uuid4()
        organization_id = uuid.uuid4()
        membership_id = uuid.uuid4()
        expires_at = datetime.now(UTC) + timedelta(
            seconds=self._settings.verification_token_ttl_seconds
        )
        deliveries: list[VerificationDelivery] = []
        pending_tokens: list[NewVerificationToken] = []
        token_pepper = self._settings.verification_token_pepper.get_secret_value()
        identifier_destinations: tuple[tuple[IdentifierKind, str | None], ...] = (
            ("email", email),
            ("phone", phone),
        )
        for identifier_kind, destination in identifier_destinations:
            if destination is None:
                continue
            raw_token = create_verification_token(organization_id)
            pending_tokens.append(
                NewVerificationToken(
                    identifier_kind=identifier_kind,
                    token_hash=hash_token(
                        raw_token,
                        VERIFICATION_TOKEN_PURPOSE,
                        token_pepper,
                    ),
                    expires_at=expires_at,
                )
            )
            deliveries.append(
                VerificationDelivery(
                    identifier_kind=identifier_kind,
                    destination=destination,
                    token=raw_token,
                    expires_at=expires_at,
                )
            )

        bootstrap = RegistrationBootstrap(
            user_id=user_id,
            organization_id=organization_id,
            membership_id=membership_id,
            organization_name=request.organization_name,
            organization_slug=self._organization_slug(request.organization_name, organization_id),
            email_canonical=email,
            phone_canonical=phone,
            password_hash=password_hash,
            tokens=tuple(pending_tokens),
        )
        try:
            async with self._session.begin():
                await self._repository.create_owner_bootstrap(bootstrap)
                for delivery in deliveries:
                    await self._notifier.send_verification(delivery)
        except IntegrityError as error:
            constraint_name = self._integrity_constraint_name(error)
            if constraint_name in _IDENTIFIER_UNIQUE_CONSTRAINTS:
                return RegistrationAccepted()
            logger.error("Unexpected registration integrity failure constraint=%s", constraint_name)
            raise
        except NotificationDeliveryError as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error
        return RegistrationAccepted()

    async def verify(self, raw_token: str) -> VerificationCompleted:
        organization_id = verification_token_organization(raw_token)
        if organization_id is None:
            raise APIError(AUTH_VERIFICATION_INVALID)
        token_hash = hash_token(
            raw_token,
            VERIFICATION_TOKEN_PURPOSE,
            self._settings.verification_token_pepper.get_secret_value(),
        )
        async with self._session.begin():
            verified_kind = await self._repository.activate_verification(
                token_hash=token_hash,
                organization_id=organization_id,
                now=datetime.now(UTC),
            )
            if verified_kind is None:
                raise APIError(AUTH_VERIFICATION_INVALID)
        return VerificationCompleted()

    @staticmethod
    def _organization_slug(name: str, organization_id: uuid.UUID) -> str:
        ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
        base = re.sub(r"[^a-z0-9]+", "-", ascii_name.casefold()).strip("-") or "hotel"
        return f"{base[:48]}-{organization_id.hex[:10]}"

    @staticmethod
    def _integrity_constraint_name(error: IntegrityError) -> str:
        origin = error.orig
        if origin is None:
            return "unknown"
        constraint_name = getattr(origin, "constraint_name", None)
        if constraint_name is None and origin.__cause__ is not None:
            constraint_name = getattr(origin.__cause__, "constraint_name", None)
        return str(constraint_name or "unknown")

    @staticmethod
    def _canonical_email(value: str | None) -> str | None:
        if value is None:
            return None
        try:
            return canonicalize_email(value)
        except IdentifierError as error:
            raise APIError(
                VALIDATION_ERROR,
                field_errors=[
                    FieldError(
                        code="INVALID_EMAIL",
                        field="body.email",
                        message="Enter a valid email address.",
                    )
                ],
            ) from error

    @staticmethod
    def _canonical_phone(value: str | None) -> str | None:
        if value is None:
            return None
        try:
            return canonicalize_phone(value)
        except IdentifierError as error:
            raise APIError(
                VALIDATION_ERROR,
                field_errors=[
                    FieldError(
                        code="INVALID_PHONE",
                        field="body.phone",
                        message="Enter a valid phone number including country code.",
                    )
                ],
            ) from error
