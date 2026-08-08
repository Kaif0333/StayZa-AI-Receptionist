from __future__ import annotations

import secrets
import uuid
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Request, Response, status
from fastapi.responses import JSONResponse

from stayza.api.dependencies import (
    AuthNotifierDependency,
    AuthRateLimiterDependency,
    DatabaseSessionDependency,
    DummyPasswordHashDependency,
    JwtServiceDependency,
    MfaChallengesDependency,
    MfaCipherDependency,
    PasswordManagerDependency,
    SettingsDependency,
    VerificationDeliveryCipherDependency,
    VerificationDeliveryProcessorDependency,
    VerificationResendCommandCipherDependency,
)
from stayza.auth.cookies import (
    clear_mfa_challenge_cookie,
    clear_session_cookies,
    set_mfa_challenge_cookie,
    set_session_cookies,
)
from stayza.auth.csrf import browser_source_origin, create_csrf_token, set_csrf_cookies
from stayza.auth.schemas import (
    AuthenticationCompleted,
    ForgotPasswordAccepted,
    ForgotPasswordRequest,
    LoginRequest,
    LogoutRequest,
    MfaChallengeIssued,
    MfaChallengeRequest,
    MfaEnrollmentConfirmed,
    MfaEnrollmentRevocationRequest,
    MfaEnrollmentStarted,
    MfaVerificationRequest,
    PasswordResetCompleted,
    RefreshRequest,
    RegistrationAccepted,
    RegistrationRequest,
    ResetPasswordRequest,
    SessionList,
    SessionView,
    VerificationCompleted,
    VerificationRequest,
    VerificationResendAccepted,
    VerificationResendRequest,
)
from stayza.auth.service import (
    AuthenticatedPrincipal,
    AuthenticatedSession,
    AuthService,
    ClientContext,
    PendingMfaAuthentication,
)
from stayza.common.errors import (
    AUTH_MFA_REQUIRED,
    AUTHENTICATION_REQUIRED,
    APIError,
    error_response,
)
from stayza.common.request_context import request_id_from_scope

router = APIRouter(prefix="/auth", tags=["authentication"])


def auth_service(
    session: DatabaseSessionDependency,
    settings: SettingsDependency,
    password_manager: PasswordManagerDependency,
    notifier: AuthNotifierDependency,
    verification_delivery_cipher: VerificationDeliveryCipherDependency,
    verification_delivery_processor: VerificationDeliveryProcessorDependency,
    verification_resend_command_cipher: VerificationResendCommandCipherDependency,
    jwt_service: JwtServiceDependency,
    rate_limiter: AuthRateLimiterDependency,
    mfa_cipher: MfaCipherDependency,
    mfa_challenges: MfaChallengesDependency,
    dummy_password_hash: DummyPasswordHashDependency,
) -> AuthService:
    return AuthService(
        session=session,
        settings=settings,
        password_manager=password_manager,
        notifier=notifier,
        verification_delivery_cipher=verification_delivery_cipher,
        verification_delivery_processor=verification_delivery_processor,
        verification_resend_command_cipher=verification_resend_command_cipher,
        jwt_service=jwt_service,
        rate_limiter=rate_limiter,
        mfa_cipher=mfa_cipher,
        mfa_challenges=mfa_challenges,
        dummy_password_hash=dummy_password_hash,
    )


AuthServiceDependency = Annotated[AuthService, Depends(auth_service)]


def client_context(request: Request) -> ClientContext:
    return ClientContext(
        ip_address=request.client.host if request.client is not None else "unknown-ip",
        user_agent=request.headers.get("user-agent"),
    )


def require_audience_origin(
    request: Request,
    settings: SettingsDependency,
    *,
    audience: Literal["app", "admin"],
) -> None:
    expected_origin = (
        settings.public_admin_url if audience == "admin" else settings.public_hotel_url
    )
    source_origin = browser_source_origin(request.headers)
    if source_origin is None or not secrets.compare_digest(source_origin, expected_origin):
        # Do not reveal whether a protected cookie exists to another allowed
        # StayZa browser origin. Audience and origin must both match.
        raise APIError(AUTHENTICATION_REQUIRED)


async def current_app_principal(
    request: Request,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticatedPrincipal:
    require_audience_origin(request, settings, audience="app")
    access_token = request.cookies.get(settings.access_cookie_name)
    if access_token is None:
        raise APIError(AUTHENTICATION_REQUIRED)
    return await service.authenticate_access(access_token, audience="app")


async def current_admin_principal(
    request: Request,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticatedPrincipal:
    require_audience_origin(request, settings, audience="admin")
    access_token = request.cookies.get(settings.access_cookie_name)
    if access_token is None:
        raise APIError(AUTHENTICATION_REQUIRED)
    return await service.authenticate_access(access_token, audience="admin")


CurrentPrincipalDependency = Annotated[AuthenticatedPrincipal, Depends(current_app_principal)]
CurrentAdminPrincipalDependency = Annotated[
    AuthenticatedPrincipal, Depends(current_admin_principal)
]


async def optional_current_app_principal(
    request: Request,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticatedPrincipal | None:
    access_token = request.cookies.get(settings.access_cookie_name)
    if access_token is None:
        return None
    require_audience_origin(request, settings, audience="app")
    return await service.authenticate_access(access_token, audience="app")


OptionalCurrentPrincipalDependency = Annotated[
    AuthenticatedPrincipal | None,
    Depends(optional_current_app_principal),
]


def set_authenticated_cookies(
    response: Response,
    settings: SettingsDependency,
    authenticated: AuthenticatedSession,
) -> None:
    binding = str(authenticated.session.id)
    csrf_token = create_csrf_token(binding, settings.csrf_signing_key)
    set_session_cookies(
        response,
        settings,
        access_token=authenticated.access_token,
        refresh_token=authenticated.refresh_token,
        csrf_token=csrf_token,
        csrf_binding=binding,
    )
    clear_mfa_challenge_cookie(response, settings)


def set_anonymous_cookies(response: Response, settings: SettingsDependency) -> None:
    clear_session_cookies(response, settings)
    binding = secrets.token_urlsafe(32)
    csrf_token = create_csrf_token(binding, settings.csrf_signing_key)
    set_csrf_cookies(response, settings, binding, csrf_token)


@router.post(
    "/register",
    response_model=RegistrationAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
async def register(
    body: RegistrationRequest,
    request: Request,
    service: AuthServiceDependency,
) -> RegistrationAccepted:
    return await service.register(body, client_context(request))


@router.post(
    "/verification/resend",
    response_model=VerificationResendAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
async def resend_verification(
    body: VerificationResendRequest,
    request: Request,
    service: AuthServiceDependency,
) -> VerificationResendAccepted:
    return await service.resend_verification(body.identifier, client_context(request))


@router.post("/verify", response_model=VerificationCompleted)
async def verify(
    body: VerificationRequest,
    request: Request,
    service: AuthServiceDependency,
) -> VerificationCompleted:
    return await service.verify(body.token, client_context(request))


@router.post("/login", response_model=AuthenticationCompleted)
async def login(
    body: LoginRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticationCompleted | JSONResponse:
    authenticated = await service.login(
        identifier=body.identifier,
        password=body.password,
        audience=body.audience,
        client=client_context(request),
    )
    if isinstance(authenticated, PendingMfaAuthentication):
        denied = error_response(AUTH_MFA_REQUIRED, request_id_from_scope(request.scope))
        if authenticated.challenge is not None:
            set_mfa_challenge_cookie(denied, settings, authenticated.challenge.token)
        return denied
    set_authenticated_cookies(response, settings, authenticated)
    return AuthenticationCompleted()


@router.post(
    "/mfa/challenge",
    response_model=MfaChallengeIssued,
    status_code=status.HTTP_202_ACCEPTED,
)
async def mfa_challenge(
    body: MfaChallengeRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> MfaChallengeIssued:
    pending = await service.login(
        identifier=body.identifier,
        password=body.password,
        audience=body.audience,
        client=client_context(request),
    )
    if not isinstance(pending, PendingMfaAuthentication) or pending.challenge is None:
        raise APIError(AUTH_MFA_REQUIRED)
    set_mfa_challenge_cookie(response, settings, pending.challenge.token)
    return MfaChallengeIssued(expires_in=pending.challenge.expires_in)


@router.post("/mfa/verify", response_model=AuthenticationCompleted)
async def mfa_verify(
    body: MfaVerificationRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticationCompleted:
    authenticated = await service.verify_mfa_challenge(
        request.cookies.get(settings.mfa_challenge_cookie_name, ""),
        body.code,
        client_context(request),
    )
    set_authenticated_cookies(response, settings, authenticated)
    return AuthenticationCompleted()


@router.post("/mfa/enrollment", response_model=MfaEnrollmentStarted)
async def begin_mfa_enrollment(
    request: Request,
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> MfaEnrollmentStarted:
    return await service.begin_mfa_enrollment(principal, client_context(request))


@router.post("/mfa/enrollment/confirm", response_model=MfaEnrollmentConfirmed)
async def confirm_mfa_enrollment(
    body: MfaVerificationRequest,
    request: Request,
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> MfaEnrollmentConfirmed:
    return await service.confirm_mfa_enrollment(principal, body.code, client_context(request))


@router.delete("/mfa/enrollment", status_code=status.HTTP_204_NO_CONTENT)
async def revoke_mfa_enrollment(
    body: MfaEnrollmentRevocationRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> None:
    await service.revoke_mfa_enrollment(principal, body.code, client_context(request))
    set_anonymous_cookies(response, settings)
    clear_mfa_challenge_cookie(response, settings)


@router.post("/refresh", response_model=AuthenticationCompleted)
async def refresh(
    body: RefreshRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> AuthenticationCompleted:
    require_audience_origin(request, settings, audience=body.audience)
    authenticated = await service.refresh(
        request.cookies.get(settings.refresh_cookie_name, ""),
        expected_audience=body.audience,
        client=client_context(request),
    )
    set_authenticated_cookies(response, settings, authenticated)
    return AuthenticationCompleted()


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    body: LogoutRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> None:
    require_audience_origin(request, settings, audience=body.audience)
    await service.logout(
        request.cookies.get(settings.refresh_cookie_name),
        expected_audience=body.audience,
        client=client_context(request),
    )
    set_anonymous_cookies(response, settings)


@router.get("/session", response_model=SessionView)
async def current_session(
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> SessionView:
    return await service.session_view(principal)


@router.get("/admin/session", response_model=SessionView)
async def current_admin_session(
    principal: CurrentAdminPrincipalDependency,
    service: AuthServiceDependency,
) -> SessionView:
    return await service.session_view(principal)


@router.get("/sessions", response_model=SessionList)
async def sessions(
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> SessionList:
    return await service.list_sessions(principal)


@router.delete("/sessions/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
async def revoke_session(
    session_id: uuid.UUID,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    principal: CurrentPrincipalDependency,
    service: AuthServiceDependency,
) -> None:
    revoked_current = await service.revoke_own_session(
        principal,
        session_id,
        client_context(request),
    )
    if revoked_current:
        set_anonymous_cookies(response, settings)


@router.post(
    "/forgot-password",
    response_model=ForgotPasswordAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
async def forgot_password(
    body: ForgotPasswordRequest,
    request: Request,
    service: AuthServiceDependency,
) -> ForgotPasswordAccepted:
    return await service.forgot_password(body.identifier, client_context(request))


@router.post("/reset-password", response_model=PasswordResetCompleted)
async def reset_password(
    body: ResetPasswordRequest,
    request: Request,
    response: Response,
    settings: SettingsDependency,
    service: AuthServiceDependency,
) -> PasswordResetCompleted:
    completed = await service.reset_password(
        body.token,
        body.password,
        client_context(request),
    )
    set_anonymous_cookies(response, settings)
    return completed
