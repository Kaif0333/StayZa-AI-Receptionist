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
from stayza.auth.models import Session, User
from stayza.auth.notifier import (
    AuthNotifier,
    IdentifierKind,
    NotificationDeliveryError,
    PasswordResetDelivery,
    VerificationDelivery,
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
    NewVerificationToken,
    RegistrationBootstrap,
)
from stayza.auth.schemas import (
    ForgotPasswordAccepted,
    PasswordResetCompleted,
    RegistrationAccepted,
    RegistrationRequest,
    SessionList,
    SessionView,
    VerificationCompleted,
)
from stayza.auth.sessions import create_refresh_token, hash_refresh_token, refresh_token_session_id
from stayza.auth.tokens import (
    create_password_reset_token,
    create_verification_token,
    hash_token,
    password_reset_token_user,
    verification_token_organization,
)
from stayza.common.errors import (
    AUTH_INVALID_CREDENTIALS,
    AUTH_RATE_LIMITED,
    AUTH_RECOVERY_INVALID,
    AUTH_REFRESH_REUSE_DETECTED,
    AUTH_SESSION_EXPIRED,
    AUTH_SESSION_REVOKED,
    AUTH_VERIFICATION_INVALID,
    PROVIDER_UNAVAILABLE,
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


class AuthService:
    def __init__(
        self,
        *,
        session: AsyncSession,
        settings: Settings,
        password_manager: PasswordManager,
        notifier: AuthNotifier,
        jwt_service: JwtService,
        rate_limiter: RedisAuthRateLimiter,
        dummy_password_hash: str,
    ) -> None:
        self._session = session
        self._settings = settings
        self._password_manager = password_manager
        self._notifier = notifier
        self._jwt = jwt_service
        self._rate_limiter = rate_limiter
        self._dummy_password_hash = dummy_password_hash
        self._repository = AuthRepository(session)

    async def register(
        self,
        request: RegistrationRequest,
        client: ClientContext,
    ) -> RegistrationAccepted:
        email = self._canonical_email(request.email)
        phone = self._canonical_phone(request.phone)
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
                    token_hash=hash_token(raw_token, VERIFICATION_TOKEN_PURPOSE, token_pepper),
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
    ) -> AuthenticatedSession:
        canonical = self._login_identifier(identifier)
        rate_identifier = canonical or unicodedata.normalize("NFKC", identifier).casefold().strip()
        rate_identifier = rate_identifier or "invalid-identifier"
        await self._enforce_rate_limit("login", rate_identifier, client.ip_address)

        user: User | None = None
        valid = False
        upgraded_hash: str | None = None
        async with self._session.begin():
            if canonical is not None:
                user = await self._repository.user_by_identifier(canonical)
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

            if user is not None:
                authenticated = await self._create_session(
                    user=user,
                    audience=audience,
                    client=client,
                    now=datetime.now(UTC),
                    audit_action="auth.login.succeeded",
                )
            else:
                authenticated = None

        if authenticated is None:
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
        return authenticated

    async def refresh(self, raw_refresh_token: str, client: ClientContext) -> AuthenticatedSession:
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
        async with self._session.begin():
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
                else:
                    await self._repository.revoke_session(
                        current,
                        now=now,
                        reason="rotated",
                    )
                    authenticated = await self._create_session(
                        user=user,
                        audience=cast(Audience, current.audience),
                        client=client,
                        now=now,
                        audit_action="auth.refresh.rotated",
                        family_id=current.family_id,
                        rotation_counter=current.rotation_counter + 1,
                        absolute_expires_at=current.absolute_expires_at,
                    )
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
            session = await self._repository.session_by_id(session_id, for_update=True)
            if (
                session is not None
                and session.status == "active"
                and hmac.compare_digest(bytes(session.refresh_token_hash), expected_hash)
            ):
                await self._repository.revoke_session(
                    session,
                    now=datetime.now(UTC),
                    reason="logout",
                )
                await self._append_session_audit(
                    user_id=session.user_id,
                    audience=cast(Audience, session.audience),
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
            session = await self._repository.session_by_id(session_id, for_update=True)
            if session is None or session.user_id != principal.user.id:
                raise APIError(RESOURCE_NOT_FOUND)
            if session.status == "active":
                await self._repository.revoke_session(
                    session,
                    now=datetime.now(UTC),
                    reason="user_revoked",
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
            revoked_current = session.id == principal.session.id
        return revoked_current

    async def forgot_password(
        self,
        identifier: str,
        client: ClientContext,
    ) -> ForgotPasswordAccepted:
        canonical = self._login_identifier(identifier)
        rate_identifier = canonical or unicodedata.normalize("NFKC", identifier).casefold().strip()
        rate_identifier = rate_identifier or "invalid-identifier"
        await self._enforce_rate_limit("forgot-password", rate_identifier, client.ip_address)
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
                    await self._repository.create_password_reset_token(
                        NewPasswordResetToken(
                            token_id=uuid.uuid4(),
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
        family_id: uuid.UUID | None = None,
        rotation_counter: int = 0,
        absolute_expires_at: datetime | None = None,
    ) -> AuthenticatedSession:
        session_id = uuid.uuid4()
        refresh_token = create_refresh_token(session_id)
        absolute_expiry = absolute_expires_at or (
            now + timedelta(seconds=self._settings.refresh_absolute_ttl_seconds)
        )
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
