from __future__ import annotations

import asyncio
import hmac
import logging
import re
import unicodedata
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import Literal, cast

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from stayza.auth.identifiers import IdentifierError, canonicalize_email, canonicalize_phone
from stayza.auth.jwt import AccessTokenClaims, Audience, JwtService, JwtValidationError
from stayza.auth.mfa import (
    IssuedMfaChallenge,
    MfaChallengeUnavailable,
    MfaCipher,
    MfaSecretError,
    RedisMfaChallengeStore,
    consume_recovery_code,
    generate_recovery_codes,
    generate_totp_secret,
    hash_recovery_code,
    verify_totp_code,
)
from stayza.auth.models import MfaMethod, Session, User
from stayza.auth.notifier import (
    AuthNotifier,
    IdentifierKind,
    NotificationDeliveryError,
    PasswordResetDelivery,
    VerificationDelivery,
    supports_delivery,
)
from stayza.auth.passwords import PasswordManager, PasswordPolicyError, validate_password
from stayza.auth.rate_limit import (
    AuthRateLimitError,
    AuthRateLimitUnavailable,
    RateLimitDimensions,
    RedisAuthRateLimiter,
    fingerprint_dimension,
)
from stayza.auth.repository import (
    AuthRepository,
    NewPasswordResetToken,
    NewSession,
    NewVerificationDelivery,
    NewVerificationResendCommand,
    NewVerificationToken,
    RegistrationBootstrap,
)
from stayza.auth.schemas import (
    ForgotPasswordAccepted,
    MfaEnrollmentConfirmed,
    MfaEnrollmentStarted,
    PasswordResetCompleted,
    RegistrationAccepted,
    RegistrationRequest,
    SessionList,
    SessionView,
    VerificationCompleted,
    VerificationResendAccepted,
)
from stayza.auth.sessions import create_refresh_token, hash_refresh_token, refresh_token_session_id
from stayza.auth.tokens import (
    create_password_reset_token,
    create_verification_token,
    hash_token,
    password_reset_token_user,
    verification_token_organization,
)
from stayza.auth.verification_delivery import (
    VerificationDeliveryCipher,
    VerificationDeliveryProcessor,
)
from stayza.auth.verification_resend import VerificationResendCommandCipher
from stayza.common.errors import (
    AUTH_INVALID_CREDENTIALS,
    AUTH_MFA_REQUIRED,
    AUTH_RATE_LIMITED,
    AUTH_RECOVERY_INVALID,
    AUTH_REFRESH_REUSE_DETECTED,
    AUTH_SESSION_EXPIRED,
    AUTH_SESSION_REVOKED,
    AUTH_VERIFICATION_INVALID,
    PROVIDER_UNAVAILABLE,
    RESOURCE_CHANGED,
    RESOURCE_NOT_FOUND,
    VALIDATION_ERROR,
    APIError,
    ErrorSpec,
    FieldError,
)
from stayza.config import Settings

VERIFICATION_TOKEN_PURPOSE = "registration-verification"  # noqa: S105
PASSWORD_RESET_TOKEN_PURPOSE = "password-reset"  # noqa: S105
_IDENTIFIER_UNIQUE_CONSTRAINTS = frozenset({"uq_users_email_canonical", "uq_users_phone_canonical"})
logger = logging.getLogger("stayza.auth")


@dataclass(frozen=True, slots=True)
class ClientContext:
    ip_address: str
    user_agent: str | None = None


@dataclass(frozen=True, slots=True)
class AuthenticatedSession:
    session: Session
    access_token: str
    refresh_token: str


@dataclass(frozen=True, slots=True)
class AuthenticatedPrincipal:
    user: User
    session: Session
    claims: AccessTokenClaims


@dataclass(frozen=True, slots=True)
class PendingMfaAuthentication:
    challenge: IssuedMfaChallenge | None


class AuthService:
    def __init__(
        self,
        *,
        session: AsyncSession,
        settings: Settings,
        password_manager: PasswordManager,
        notifier: AuthNotifier,
        verification_delivery_cipher: VerificationDeliveryCipher,
        verification_delivery_processor: VerificationDeliveryProcessor,
        verification_resend_command_cipher: VerificationResendCommandCipher,
        jwt_service: JwtService,
        rate_limiter: RedisAuthRateLimiter,
        mfa_cipher: MfaCipher,
        mfa_challenges: RedisMfaChallengeStore,
        dummy_password_hash: str,
    ) -> None:
        self._session = session
        self._settings = settings
        self._password_manager = password_manager
        self._notifier = notifier
        self._verification_delivery_cipher = verification_delivery_cipher
        self._verification_delivery_processor = verification_delivery_processor
        self._verification_resend_command_cipher = verification_resend_command_cipher
        self._jwt = jwt_service
        self._rate_limiter = rate_limiter
        self._mfa_cipher = mfa_cipher
        self._mfa_challenges = mfa_challenges
        self._dummy_password_hash = dummy_password_hash
        self._repository = AuthRepository(session)

    async def register(
        self,
        request: RegistrationRequest,
        client: ClientContext,
    ) -> RegistrationAccepted:
        email = self._canonical_email(request.email)
        phone = self._canonical_phone(request.phone)
        requested_identifier_kind: IdentifierKind | None = None
        if email is not None:
            requested_identifier_kind = "email"
        elif phone is not None:
            requested_identifier_kind = "phone"
        if requested_identifier_kind is not None and not supports_delivery(
            self._notifier,
            purpose="verification",
            identifier_kind=requested_identifier_kind,
        ):
            field = "body.phone" if requested_identifier_kind == "phone" else "body.email"
            message = (
                "Phone account verification is not available. Use an email address."
                if requested_identifier_kind == "phone"
                else "Email account verification is not available."
            )
            raise APIError(
                VALIDATION_ERROR,
                field_errors=[
                    FieldError(
                        code="UNSUPPORTED_VERIFICATION_CHANNEL",
                        field=field,
                        message=message,
                    )
                ],
            )
        await self._enforce_rate_limit(
            "register",
            email or phone or "missing-identifier",
            client.ip_address,
        )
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
            raise self._password_api_error(error) from error

        password_hash = await asyncio.to_thread(self._password_manager.hash, normalized_password)
        user_id = uuid.uuid4()
        organization_id = uuid.uuid4()
        membership_id = uuid.uuid4()
        now = datetime.now(UTC)
        expires_at = now + timedelta(seconds=self._settings.verification_token_ttl_seconds)
        pending_tokens: list[NewVerificationToken] = []
        pending_deliveries: list[NewVerificationDelivery] = []
        identifier_destinations: tuple[tuple[IdentifierKind, str | None], ...] = (
            ("email", email),
            ("phone", phone),
        )
        for identifier_kind, destination in identifier_destinations:
            if destination is None:
                continue
            pending_token, pending_delivery = self._new_verification_delivery(
                user_id=user_id,
                organization_id=organization_id,
                identifier_kind=identifier_kind,
                destination=destination,
                expires_at=expires_at,
                available_at=now,
            )
            pending_tokens.append(pending_token)
            pending_deliveries.append(pending_delivery)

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
            deliveries=tuple(pending_deliveries),
        )
        try:
            async with self._session.begin():
                await self._repository.create_owner_bootstrap(bootstrap)
        except IntegrityError as error:
            constraint_name = self._integrity_constraint_name(error)
            if constraint_name in _IDENTIFIER_UNIQUE_CONSTRAINTS:
                return RegistrationAccepted()
            logger.error("Unexpected registration integrity failure constraint=%s", constraint_name)
            raise
        await self._process_verification_deliveries(
            tuple(delivery.delivery_id for delivery in pending_deliveries)
        )
        return RegistrationAccepted()

    async def resend_verification(
        self,
        identifier: str,
        client: ClientContext,
    ) -> VerificationResendAccepted:
        canonical = self._login_identifier(identifier)
        rate_identifier = canonical or unicodedata.normalize("NFKC", identifier).casefold().strip()
        rate_identifier = rate_identifier or "invalid-identifier"
        await self._enforce_rate_limit(
            "verification-resend",
            rate_identifier,
            client.ip_address,
        )
        now = datetime.now(UTC)
        command_id = uuid.uuid4()
        encrypted = self._verification_resend_command_cipher.encrypt(
            identifier,
            command_id=command_id,
        )
        async with self._session.begin():
            await self._repository.enqueue_verification_resend_command(
                NewVerificationResendCommand(
                    command_id=command_id,
                    encrypted_payload=encrypted.envelope,
                    encryption_key_id=encrypted.key_id,
                    available_at=now,
                    expires_at=now
                    + timedelta(seconds=self._settings.verification_resend_command_ttl_seconds),
                )
            )
        return VerificationResendAccepted()

    async def verify(
        self,
        raw_token: str,
        client: ClientContext,
    ) -> VerificationCompleted:
        await self._enforce_rate_limit("verify", raw_token, client.ip_address)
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

    async def login(
        self,
        *,
        identifier: str,
        password: str,
        audience: Audience,
        client: ClientContext,
    ) -> AuthenticatedSession | PendingMfaAuthentication:
        canonical = self._login_identifier(identifier)
        rate_identifier = canonical or unicodedata.normalize("NFKC", identifier).casefold().strip()
        rate_identifier = rate_identifier or "invalid-identifier"
        await self._enforce_rate_limit("login", rate_identifier, client.ip_address)

        user: User | None = None
        valid = False
        upgraded_hash: str | None = None
        mfa_user_id: uuid.UUID | None = None
        mfa_is_enrolled = False
        authenticated: AuthenticatedSession | None = None
        async with self._session.begin():
            if canonical is not None:
                user = await self._repository.user_by_identifier(canonical)
                if user is not None:
                    await self._repository.lock_user_session_mutations(user.id)
                    user = await self._repository.user_by_id(user.id, for_update=True)
            candidate_hash = user.password_hash if user is not None else self._dummy_password_hash
            valid, upgraded_hash = await asyncio.to_thread(
                self._password_manager.verify_and_update,
                password,
                candidate_hash,
            )
            if user is None or user.status != "active" or not valid:
                user = None
            elif upgraded_hash is not None:
                user.password_hash = upgraded_hash

            if user is not None and audience == "admin":
                if not await self._repository.is_internal_identity(user.id):
                    user = None
                else:
                    method = await self._repository.mfa_method(user.id)
                    mfa_user_id = user.id
                    mfa_is_enrolled = (
                        method is not None
                        and method.confirmed_at is not None
                        and method.disabled_at is None
                    )
            elif user is not None:
                authenticated = await self._create_session(
                    user=user,
                    audience=audience,
                    client=client,
                    now=datetime.now(UTC),
                    audit_action="auth.login.succeeded",
                    mfa_level="none",
                )

        if authenticated is None and mfa_user_id is None:
            await self._record_auth_failure("login", rate_identifier)
            logger.info(
                "Authentication denied reason=invalid_credentials identifier_fingerprint=%s",
                fingerprint_dimension(
                    "login-log",
                    rate_identifier,
                    self._settings.rate_limit_pepper.get_secret_value(),
                ),
            )
            raise APIError(AUTH_INVALID_CREDENTIALS)
        await self._clear_auth_failures("login", rate_identifier)
        if authenticated is not None:
            return authenticated
        if mfa_user_id is None or not mfa_is_enrolled:
            return PendingMfaAuthentication(challenge=None)
        try:
            challenge = await self._mfa_challenges.issue(
                user_id=mfa_user_id,
                audience="admin",
                ip_address=client.ip_address,
                user_agent=client.user_agent,
            )
        except MfaChallengeUnavailable as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error
        async with self._session.begin():
            await self._append_session_audit(
                user_id=mfa_user_id,
                audience="admin",
                action="auth.mfa.challenge_issued",
                outcome="success",
                reason_code=None,
                session_id=None,
                client=client,
            )
        return PendingMfaAuthentication(challenge=challenge)

    async def begin_mfa_enrollment(
        self,
        principal: AuthenticatedPrincipal,
        client: ClientContext,
    ) -> MfaEnrollmentStarted:
        rate_identifier = str(principal.user.id)
        await self._enforce_rate_limit("mfa-enroll", rate_identifier, client.ip_address)
        secret = generate_totp_secret()
        encrypted_secret = self._mfa_cipher.encrypt(secret, user_id=principal.user.id)
        async with self._session.begin():
            current = await self._repository.mfa_method(principal.user.id, for_update=True)
            if (
                current is not None
                and current.confirmed_at is not None
                and current.disabled_at is None
            ):
                raise APIError(RESOURCE_CHANGED)
            await self._repository.replace_mfa_enrollment(
                user_id=principal.user.id,
                encrypted_secret=encrypted_secret,
            )
            await self._append_session_audit(
                user_id=principal.user.id,
                audience="app",
                action="auth.mfa.enrollment_started",
                outcome="success",
                reason_code=None,
                session_id=principal.session.id,
                client=client,
            )
        return MfaEnrollmentStarted(manual_entry_key=secret)

    async def confirm_mfa_enrollment(
        self,
        principal: AuthenticatedPrincipal,
        code: str,
        client: ClientContext,
    ) -> MfaEnrollmentConfirmed:
        rate_identifier = str(principal.user.id)
        await self._enforce_rate_limit("mfa-enrollment-confirm", rate_identifier, client.ip_address)
        now = datetime.now(UTC)
        recovery_codes: list[str] | None = None
        async with self._session.begin():
            method = await self._repository.mfa_method(principal.user.id, for_update=True)
            if method is not None and method.confirmed_at is None and method.disabled_at is None:
                secret = self._decrypt_mfa_secret(method)
                matched_step = verify_totp_code(
                    secret,
                    code,
                    now=now,
                    last_used_step=method.last_used_step,
                )
                if matched_step is not None:
                    recovery_codes = generate_recovery_codes()
                    method.recovery_code_hashes = [
                        hash_recovery_code(
                            recovery_code,
                            user_id=principal.user.id,
                            pepper=self._settings.mfa_recovery_pepper.get_secret_value(),
                        )
                        for recovery_code in recovery_codes
                    ]
                    method.last_used_step = matched_step
                    method.confirmed_at = now
                    await self._append_session_audit(
                        user_id=principal.user.id,
                        audience="app",
                        action="auth.mfa.enrollment_confirmed",
                        outcome="success",
                        reason_code=None,
                        session_id=principal.session.id,
                        client=client,
                    )
        if recovery_codes is None:
            await self._record_auth_failure("mfa-enrollment-confirm", rate_identifier)
            raise APIError(AUTH_MFA_REQUIRED)
        await self._clear_auth_failures("mfa-enrollment-confirm", rate_identifier)
        return MfaEnrollmentConfirmed(recovery_codes=recovery_codes)

    async def revoke_mfa_enrollment(
        self,
        principal: AuthenticatedPrincipal,
        code: str | None,
        client: ClientContext,
    ) -> None:
        rate_identifier = str(principal.user.id)
        await self._enforce_rate_limit("mfa-revoke", rate_identifier, client.ip_address)
        now = datetime.now(UTC)
        revoked = False
        async with self._session.begin():
            await self._repository.lock_user_session_mutations(principal.user.id)
            method = await self._repository.mfa_method(principal.user.id, for_update=True)
            if method is not None and method.disabled_at is None:
                can_revoke = method.confirmed_at is None
                if method.confirmed_at is not None and code is not None:
                    can_revoke = self._consume_mfa_factor(method, code, now=now) is not None
                if can_revoke:
                    method.disabled_at = now
                    method.recovery_code_hashes = []
                    await self._repository.revoke_user_sessions(
                        principal.user.id,
                        now=now,
                        reason="mfa_enrollment_revoked",
                    )
                    await self._append_session_audit(
                        user_id=principal.user.id,
                        audience="app",
                        action="auth.mfa.enrollment_revoked",
                        outcome="success",
                        reason_code="user_revoked",
                        session_id=principal.session.id,
                        client=client,
                    )
                    revoked = True
        if not revoked:
            await self._record_auth_failure("mfa-revoke", rate_identifier)
            raise APIError(AUTH_MFA_REQUIRED)
        await self._clear_auth_failures("mfa-revoke", rate_identifier)

    async def verify_mfa_challenge(
        self,
        raw_challenge: str,
        code: str,
        client: ClientContext,
    ) -> AuthenticatedSession:
        rate_identifier = raw_challenge or "missing-mfa-challenge"
        await self._enforce_rate_limit("mfa-verify", rate_identifier, client.ip_address)
        try:
            challenge = await self._mfa_challenges.resolve(
                raw_challenge,
                ip_address=client.ip_address,
                user_agent=client.user_agent,
            )
        except MfaChallengeUnavailable as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error
        if challenge is None:
            raise APIError(AUTH_MFA_REQUIRED)

        authenticated: AuthenticatedSession | None = None
        now = datetime.now(UTC)
        try:
            async with self._session.begin():
                await self._repository.lock_user_session_mutations(challenge.user_id)
                user = await self._repository.user_by_id(challenge.user_id, for_update=True)
                method = await self._repository.mfa_method(challenge.user_id, for_update=True)
                internal = await self._repository.is_internal_identity(challenge.user_id)
                if (
                    user is not None
                    and user.status == "active"
                    and internal
                    and method is not None
                    and method.confirmed_at is not None
                    and method.disabled_at is None
                ):
                    mfa_level = self._consume_mfa_factor(method, code, now=now)
                    if mfa_level is not None:
                        consumed = await self._mfa_challenges.consume(raw_challenge, challenge)
                        if not consumed:
                            raise APIError(AUTH_MFA_REQUIRED)
                        authenticated = await self._create_session(
                            user=user,
                            audience="admin",
                            client=client,
                            now=now,
                            audit_action="auth.mfa.verified",
                            mfa_level=mfa_level,
                        )
        except MfaChallengeUnavailable as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error
        if authenticated is None:
            try:
                await self._mfa_challenges.record_failure(raw_challenge)
            except MfaChallengeUnavailable as error:
                raise APIError(PROVIDER_UNAVAILABLE) from error
            await self._record_auth_failure("mfa-verify", rate_identifier)
            raise APIError(AUTH_MFA_REQUIRED)
        await self._clear_auth_failures("mfa-verify", rate_identifier)
        return authenticated

    async def refresh(
        self,
        raw_refresh_token: str,
        *,
        expected_audience: Audience,
        client: ClientContext,
    ) -> AuthenticatedSession:
        rate_identifier = raw_refresh_token or "missing-refresh-token"
        await self._enforce_rate_limit("refresh", rate_identifier, client.ip_address)
        session_id = refresh_token_session_id(raw_refresh_token)
        expected_hash = (
            hash_refresh_token(
                raw_refresh_token,
                self._settings.session_token_pepper.get_secret_value(),
            )
            if session_id is not None
            else b""
        )
        now = datetime.now(UTC)
        error: ErrorSpec | None = None
        authenticated: AuthenticatedSession | None = None
        audience_mismatch = False
        async with self._session.begin():
            session_user_id = (
                await self._repository.session_user_id(session_id)
                if session_id is not None
                else None
            )
            if session_user_id is not None:
                await self._repository.lock_user_session_mutations(session_user_id)
            current = (
                await self._repository.session_by_id(session_id, for_update=True)
                if session_id is not None
                else None
            )
            token_matches = current is not None and hmac.compare_digest(
                bytes(current.refresh_token_hash), expected_hash
            )
            if current is None or not token_matches:
                error = AUTH_SESSION_EXPIRED
            elif current.status != "active":
                if current.revoked_reason == "rotated":
                    # A valid rotated token is a replay regardless of the
                    # caller-supplied audience. Treating a wrong audience as a
                    # harmless mismatch would let an attacker bypass family
                    # compromise detection simply by changing the JSON body.
                    await self._repository.revoke_family(
                        current.family_id,
                        now=now,
                        reason="refresh_reuse_detected",
                    )
                    await self._append_session_audit(
                        user_id=current.user_id,
                        audience=cast(Audience, current.audience),
                        action="auth.refresh.reuse_detected",
                        outcome="failure",
                        reason_code="refresh_reuse_detected",
                        session_id=current.id,
                        client=client,
                        severity="high",
                    )
                    logger.warning(
                        "Refresh reuse detected family_fingerprint=%s",
                        self._client_fingerprint("session-family-log", str(current.family_id)),
                    )
                    error = AUTH_REFRESH_REUSE_DETECTED
                else:
                    error = AUTH_SESSION_REVOKED
            elif current.audience != expected_audience:
                audience_mismatch = True
                await self._append_session_audit(
                    user_id=current.user_id,
                    audience=cast(Audience, current.audience),
                    action="auth.refresh.audience_mismatch",
                    outcome="failure",
                    reason_code="refresh_audience_mismatch",
                    session_id=current.id,
                    client=client,
                    severity="medium",
                )
                logger.warning(
                    "Refresh audience mismatch session_fingerprint=%s "
                    "session_audience=%s requested_audience=%s",
                    self._client_fingerprint("session-log", str(current.id)),
                    current.audience,
                    expected_audience,
                )
                error = AUTH_SESSION_EXPIRED
            elif current.idle_expires_at <= now or current.absolute_expires_at <= now:
                await self._repository.revoke_session(
                    current,
                    now=now,
                    reason="expired",
                    status="expired",
                )
                error = AUTH_SESSION_EXPIRED
            else:
                user = await self._repository.user_by_id(current.user_id, for_update=True)
                if user is None or user.status != "active":
                    await self._repository.revoke_family(
                        current.family_id,
                        now=now,
                        reason="user_inactive",
                        status="revoked",
                    )
                    error = AUTH_SESSION_REVOKED
                elif current.audience == "admin" and not await self._admin_identity_is_active(
                    user.id,
                    mfa_level=current.mfa_level,
                ):
                    await self._repository.revoke_family(
                        current.family_id,
                        now=now,
                        reason="admin_identity_inactive",
                        status="revoked",
                    )
                    error = AUTH_SESSION_REVOKED
                else:
                    await self._repository.revoke_session(
                        current,
                        now=now,
                        reason="rotated",
                    )
                    authenticated = await self._create_session(
                        user=user,
                        audience=current.audience,
                        client=client,
                        now=now,
                        audit_action="auth.refresh.rotated",
                        family_id=current.family_id,
                        rotation_counter=current.rotation_counter + 1,
                        absolute_expires_at=current.absolute_expires_at,
                        mfa_level=cast(Literal["none", "totp", "recovery"], current.mfa_level),
                    )
        if audience_mismatch:
            # The request-window limiter already counts every refresh attempt;
            # mismatch failures additionally enter bounded exponential backoff.
            await self._record_auth_failure("refresh", rate_identifier)
        if error is not None:
            raise APIError(error)
        if authenticated is None:
            raise APIError(AUTH_SESSION_EXPIRED)
        return authenticated

    async def authenticate_access(
        self,
        raw_access_token: str,
        *,
        audience: Audience,
    ) -> AuthenticatedPrincipal:
        try:
            claims = self._jwt.decode_access_token(raw_access_token, audience=audience)
        except JwtValidationError as validation_error:
            raise APIError(AUTH_SESSION_EXPIRED) from validation_error
        now = datetime.now(UTC)
        principal: AuthenticatedPrincipal | None = None
        auth_error: ErrorSpec | None = None
        async with self._session.begin():
            session = await self._repository.session_by_id(claims.session_id, for_update=True)
            if (
                session is None
                or session.user_id != claims.user_id
                or session.audience != audience
                or session.status != "active"
            ):
                auth_error = AUTH_SESSION_REVOKED
            elif session.idle_expires_at <= now or session.absolute_expires_at <= now:
                await self._repository.revoke_session(
                    session,
                    now=now,
                    reason="expired",
                    status="expired",
                )
                auth_error = AUTH_SESSION_EXPIRED
            else:
                user = await self._repository.user_by_id(claims.user_id)
                if user is None or user.status != "active":
                    await self._repository.revoke_session(
                        session,
                        now=now,
                        reason="user_inactive",
                    )
                    auth_error = AUTH_SESSION_REVOKED
                elif audience == "admin" and not await self._admin_identity_is_active(
                    user.id,
                    mfa_level=session.mfa_level,
                ):
                    await self._repository.revoke_session(
                        session,
                        now=now,
                        reason="admin_identity_inactive",
                    )
                    auth_error = AUTH_SESSION_REVOKED
                else:
                    principal = AuthenticatedPrincipal(user=user, session=session, claims=claims)
        if auth_error is not None:
            raise APIError(auth_error)
        if principal is None:
            raise APIError(AUTH_SESSION_REVOKED)
        return principal

    async def logout(
        self,
        raw_refresh_token: str | None,
        *,
        expected_audience: Audience,
        client: ClientContext,
    ) -> None:
        if raw_refresh_token is None:
            return
        session_id = refresh_token_session_id(raw_refresh_token)
        if session_id is None:
            return
        expected_hash = hash_refresh_token(
            raw_refresh_token,
            self._settings.session_token_pepper.get_secret_value(),
        )
        async with self._session.begin():
            session_user_id = await self._repository.session_user_id(session_id)
            if session_user_id is not None:
                await self._repository.lock_user_session_mutations(session_user_id)
            session = await self._repository.session_by_id(session_id, for_update=True)
            if (
                session is not None
                and (session.status == "active" or session.revoked_reason == "rotated")
                and session.audience == expected_audience
                and hmac.compare_digest(bytes(session.refresh_token_hash), expected_hash)
            ):
                await self._repository.revoke_family(
                    session.family_id,
                    now=datetime.now(UTC),
                    reason="logout",
                    status="revoked",
                )
                await self._append_session_audit(
                    user_id=session.user_id,
                    audience=expected_audience,
                    action="auth.logout.succeeded",
                    outcome="success",
                    reason_code=None,
                    session_id=session.id,
                    client=client,
                )

    async def session_view(self, principal: AuthenticatedPrincipal) -> SessionView:
        return self._session_view(principal.session, current_id=principal.session.id)

    async def list_sessions(self, principal: AuthenticatedPrincipal) -> SessionList:
        async with self._session.begin():
            sessions = await self._repository.list_user_sessions(principal.user.id)
        return SessionList(
            sessions=[
                self._session_view(item, current_id=principal.session.id) for item in sessions
            ]
        )

    async def revoke_own_session(
        self,
        principal: AuthenticatedPrincipal,
        session_id: uuid.UUID,
        client: ClientContext,
    ) -> bool:
        revoked_current = False
        async with self._session.begin():
            session_user_id = await self._repository.session_user_id(session_id)
            if session_user_id is not None:
                await self._repository.lock_user_session_mutations(session_user_id)
            session = await self._repository.session_by_id(session_id, for_update=True)
            if session is None or session.user_id != principal.user.id:
                raise APIError(RESOURCE_NOT_FOUND)
            if session.status == "active" or session.revoked_reason == "rotated":
                await self._repository.revoke_family(
                    session.family_id,
                    now=datetime.now(UTC),
                    reason="user_revoked",
                    status="revoked",
                )
                await self._append_session_audit(
                    user_id=session.user_id,
                    audience=cast(Audience, session.audience),
                    action="auth.session.revoked",
                    outcome="success",
                    reason_code="user_revoked",
                    session_id=session.id,
                    client=client,
                )
                revoked_current = session.family_id == principal.session.family_id
        return revoked_current

    async def forgot_password(
        self,
        identifier: str,
        client: ClientContext,
    ) -> ForgotPasswordAccepted:
        if "password_reset" not in self._notifier.supported_delivery_purposes:
            raise APIError(PROVIDER_UNAVAILABLE)
        canonical = self._login_identifier(identifier)
        rate_identifier = canonical or unicodedata.normalize("NFKC", identifier).casefold().strip()
        rate_identifier = rate_identifier or "invalid-identifier"
        await self._enforce_rate_limit("forgot-password", rate_identifier, client.ip_address)
        if canonical is not None:
            requested_kind: IdentifierKind = "email" if "@" in canonical else "phone"
            if not supports_delivery(
                self._notifier,
                purpose="password_reset",
                identifier_kind=requested_kind,
            ):
                raise APIError(PROVIDER_UNAVAILABLE)
        user: User | None = None
        raw_token: str | None = None
        try:
            async with self._session.begin():
                if canonical is not None:
                    user = await self._repository.user_by_identifier(canonical)
                if user is not None and user.status == "active":
                    now = datetime.now(UTC)
                    expires_at = now + timedelta(
                        seconds=self._settings.password_reset_token_ttl_seconds
                    )
                    raw_token = create_password_reset_token(user.id)
                    delivery_id = uuid.uuid4()
                    await self._repository.create_password_reset_token(
                        NewPasswordResetToken(
                            token_id=delivery_id,
                            user_id=user.id,
                            token_hash=hash_token(
                                raw_token,
                                PASSWORD_RESET_TOKEN_PURPOSE,
                                self._settings.verification_token_pepper.get_secret_value(),
                            ),
                            expires_at=expires_at,
                        ),
                        now=now,
                    )
                    identifier_kind, destination = self._preferred_destination(user)
                    await self._notifier.send_password_reset(
                        PasswordResetDelivery(
                            delivery_id=delivery_id,
                            identifier_kind=identifier_kind,
                            destination=destination,
                            token=raw_token,
                            expires_at=expires_at,
                        )
                    )
        except NotificationDeliveryError:
            logger.error("Password-reset delivery failed")
        return ForgotPasswordAccepted()

    async def reset_password(
        self,
        raw_token: str,
        password: str,
        client: ClientContext,
    ) -> PasswordResetCompleted:
        await self._enforce_rate_limit("reset-password", raw_token, client.ip_address)
        user_id = password_reset_token_user(raw_token)
        try:
            normalized_password = validate_password(password, context_values=("StayZa",))
        except PasswordPolicyError as error:
            raise self._password_api_error(error) from error
        new_hash = await asyncio.to_thread(self._password_manager.hash, normalized_password)
        token_hash = hash_token(
            raw_token,
            PASSWORD_RESET_TOKEN_PURPOSE,
            self._settings.verification_token_pepper.get_secret_value(),
        )
        now = datetime.now(UTC)
        reset = False
        async with self._session.begin():
            if user_id is not None:
                await self._repository.lock_user_session_mutations(user_id)
            token = (
                await self._repository.password_reset_token_for_update(
                    token_hash=token_hash,
                    user_id=user_id,
                )
                if user_id is not None
                else None
            )
            user = (
                await self._repository.user_by_id(user_id, for_update=True)
                if token is not None and user_id is not None
                else None
            )
            if (
                token is not None
                and token.consumed_at is None
                and token.expires_at > now
                and user is not None
                and user.status == "active"
            ):
                try:
                    validate_password(
                        normalized_password,
                        context_values=(
                            "StayZa",
                            user.email_canonical or "",
                            user.email_canonical.partition("@")[0] if user.email_canonical else "",
                            user.phone_canonical or "",
                        ),
                    )
                except PasswordPolicyError as error:
                    raise self._password_api_error(error) from error
                user.password_hash = new_hash
                user.password_changed_at = now
                await self._repository.consume_recovery_tokens(user.id, now=now)
                await self._repository.revoke_user_sessions(
                    user.id,
                    now=now,
                    reason="password_reset",
                )
                await self._append_session_audit(
                    user_id=user.id,
                    audience="app",
                    action="auth.password_reset.completed",
                    outcome="success",
                    reason_code="password_reset",
                    session_id=None,
                    client=client,
                )
                reset = True
        if not reset:
            raise APIError(AUTH_RECOVERY_INVALID)
        return PasswordResetCompleted()

    async def _create_session(
        self,
        *,
        user: User,
        audience: Audience,
        client: ClientContext,
        now: datetime,
        audit_action: str,
        mfa_level: Literal["none", "totp", "recovery"],
        family_id: uuid.UUID | None = None,
        rotation_counter: int = 0,
        absolute_expires_at: datetime | None = None,
    ) -> AuthenticatedSession:
        session_id = uuid.uuid4()
        refresh_token = create_refresh_token(session_id)
        absolute_ttl = (
            self._settings.internal_refresh_absolute_ttl_seconds
            if audience == "admin"
            else self._settings.refresh_absolute_ttl_seconds
        )
        absolute_expiry = absolute_expires_at or (now + timedelta(seconds=absolute_ttl))
        idle_expiry = min(
            now + timedelta(seconds=self._settings.refresh_idle_ttl_seconds),
            absolute_expiry,
        )
        session = await self._repository.add_session(
            NewSession(
                session_id=session_id,
                user_id=user.id,
                family_id=family_id or uuid.uuid4(),
                refresh_token_hash=hash_refresh_token(
                    refresh_token,
                    self._settings.session_token_pepper.get_secret_value(),
                ),
                audience=audience,
                mfa_level=mfa_level,
                rotation_counter=rotation_counter,
                now=now,
                idle_expires_at=idle_expiry,
                absolute_expires_at=absolute_expiry,
                ip_hash=self._client_fingerprint("session-ip", client.ip_address),
                user_agent_hash=(
                    self._client_fingerprint("session-user-agent", client.user_agent)
                    if client.user_agent
                    else None
                ),
            )
        )
        await self._append_session_audit(
            user_id=user.id,
            audience=audience,
            action=audit_action,
            outcome="success",
            reason_code=None,
            session_id=session.id,
            client=client,
        )
        return AuthenticatedSession(
            session=session,
            access_token=self._jwt.issue_access_token(
                user_id=user.id,
                session_id=session.id,
                audience=audience,
                now=now,
            ),
            refresh_token=refresh_token,
        )

    async def _admin_identity_is_active(self, user_id: uuid.UUID, *, mfa_level: str) -> bool:
        if mfa_level not in {"totp", "recovery"}:
            return False
        if not await self._repository.is_internal_identity(user_id):
            return False
        method = await self._repository.mfa_method(user_id)
        return bool(
            method is not None and method.confirmed_at is not None and method.disabled_at is None
        )

    def _consume_mfa_factor(
        self,
        method: MfaMethod,
        code: str,
        *,
        now: datetime,
    ) -> Literal["totp", "recovery"] | None:
        secret = self._decrypt_mfa_secret(method)
        matched_step = verify_totp_code(
            secret,
            code,
            now=now,
            last_used_step=method.last_used_step,
        )
        if matched_step is not None:
            method.last_used_step = matched_step
            return "totp"
        remaining = consume_recovery_code(
            code,
            list(method.recovery_code_hashes),
            user_id=method.user_id,
            pepper=self._settings.mfa_recovery_pepper.get_secret_value(),
        )
        if remaining is None:
            return None
        method.recovery_code_hashes = remaining
        return "recovery"

    def _decrypt_mfa_secret(self, method: MfaMethod) -> str:
        try:
            return self._mfa_cipher.decrypt(bytes(method.encrypted_secret), user_id=method.user_id)
        except MfaSecretError as error:
            logger.error(
                "MFA material authentication failed user_fingerprint=%s",
                self._client_fingerprint("mfa-material-user", str(method.user_id)),
            )
            raise APIError(AUTH_MFA_REQUIRED) from error

    async def _enforce_rate_limit(self, operation: str, identifier: str, ip_address: str) -> None:
        try:
            await self._rate_limiter.enforce(
                operation,
                RateLimitDimensions(identifier=identifier, ip_address=ip_address or "unknown-ip"),
            )
        except AuthRateLimitError as error:
            raise APIError(
                AUTH_RATE_LIMITED,
                headers={"Retry-After": str(error.retry_after)},
            ) from error
        except AuthRateLimitUnavailable as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error

    async def _record_auth_failure(self, operation: str, identifier: str) -> None:
        try:
            await self._rate_limiter.record_failure(operation, identifier)
        except AuthRateLimitUnavailable as error:
            raise APIError(PROVIDER_UNAVAILABLE) from error

    async def _clear_auth_failures(self, operation: str, identifier: str) -> None:
        try:
            await self._rate_limiter.clear_failures(operation, identifier)
        except AuthRateLimitUnavailable:
            # Authentication has already succeeded and the durable session is committed.
            # A Redis cleanup outage must not turn that success into an orphaned-session 503.
            logger.warning("Unable to clear authentication backoff state operation=%s", operation)

    def _new_verification_delivery(
        self,
        *,
        user_id: uuid.UUID,
        organization_id: uuid.UUID,
        identifier_kind: IdentifierKind,
        destination: str,
        expires_at: datetime,
        available_at: datetime,
    ) -> tuple[NewVerificationToken, NewVerificationDelivery]:
        token_id = uuid.uuid4()
        delivery_id = uuid.uuid4()
        raw_token = create_verification_token(organization_id)
        encrypted = self._verification_delivery_cipher.encrypt(
            VerificationDelivery(
                delivery_id=delivery_id,
                identifier_kind=identifier_kind,
                destination=destination,
                token=raw_token,
                expires_at=expires_at,
            ),
            token_id=token_id,
            user_id=user_id,
            organization_id=organization_id,
        )
        return (
            NewVerificationToken(
                token_id=token_id,
                organization_id=organization_id,
                identifier_kind=identifier_kind,
                token_hash=hash_token(
                    raw_token,
                    VERIFICATION_TOKEN_PURPOSE,
                    self._settings.verification_token_pepper.get_secret_value(),
                ),
                expires_at=expires_at,
            ),
            NewVerificationDelivery(
                delivery_id=delivery_id,
                verification_token_id=token_id,
                user_id=user_id,
                organization_id=organization_id,
                identifier_kind=identifier_kind,
                encrypted_payload=encrypted.envelope,
                encryption_key_id=encrypted.key_id,
                available_at=available_at,
            ),
        )

    async def _process_verification_deliveries(
        self,
        delivery_ids: tuple[uuid.UUID, ...],
    ) -> None:
        if not self._verification_delivery_processor.process_inline:
            return
        for delivery_id in delivery_ids:
            try:
                await self._verification_delivery_processor.process_event(delivery_id)
            except Exception:
                # Identity and delivery intent are already committed. Returning a
                # contradictory failure would encourage duplicate registration.
                logger.error(
                    "Inline verification delivery processing deferred delivery_id=%s",
                    delivery_id,
                )

    async def _append_session_audit(
        self,
        *,
        user_id: uuid.UUID,
        audience: Audience,
        action: str,
        outcome: str,
        reason_code: str | None,
        session_id: uuid.UUID | None,
        client: ClientContext,
        severity: str | None = None,
    ) -> None:
        await self._repository.append_global_auth_event(
            user_id=user_id,
            audience=audience,
            action=action,
            outcome=outcome,
            reason_code=reason_code,
            session_id=session_id,
            ip_hash=self._client_fingerprint("audit-ip", client.ip_address),
            user_agent_hash=(
                self._client_fingerprint("audit-user-agent", client.user_agent)
                if client.user_agent
                else None
            ),
            severity=severity,
        )

    def _client_fingerprint(self, purpose: str, value: str) -> str:
        return fingerprint_dimension(
            purpose,
            value,
            self._settings.rate_limit_pepper.get_secret_value(),
        )

    @staticmethod
    def _session_view(session: Session, *, current_id: uuid.UUID) -> SessionView:
        return SessionView(
            id=session.id,
            audience=cast(Audience, session.audience),
            mfa_level=cast(Literal["none", "totp", "recovery"], session.mfa_level),
            current=session.id == current_id,
            created_at=session.created_at,
            last_seen_at=session.last_seen_at,
            idle_expires_at=session.idle_expires_at,
            absolute_expires_at=session.absolute_expires_at,
        )

    @staticmethod
    def _preferred_destination(user: User) -> tuple[IdentifierKind, str]:
        if user.email_canonical is not None:
            return "email", user.email_canonical
        if user.phone_canonical is not None:
            return "phone", user.phone_canonical
        raise RuntimeError("User has no recoverable identifier")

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
    def _login_identifier(value: str) -> str | None:
        try:
            return canonicalize_email(value) if "@" in value else canonicalize_phone(value)
        except IdentifierError:
            return None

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

    @staticmethod
    def _password_api_error(error: PasswordPolicyError) -> APIError:
        return APIError(
            VALIDATION_ERROR,
            field_errors=[
                FieldError(
                    code=error.code,
                    field="body.password",
                    message=error.public_message,
                )
            ],
        )
