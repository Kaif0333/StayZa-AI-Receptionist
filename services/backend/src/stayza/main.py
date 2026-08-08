from __future__ import annotations

import asyncio
import secrets
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager, suppress
from typing import Any

from fastapi import FastAPI
from sqlalchemy.ext.asyncio import async_sessionmaker
from starlette.middleware.cors import CORSMiddleware
from starlette.types import ASGIApp

import stayza.models  # noqa: F401 - register the complete runtime mapper graph
from stayza.analytics.rate_limit import RedisPublicAnalyticsRateLimiter
from stayza.api.openapi_contract import build_openapi_schema
from stayza.api.router import router as api_router
from stayza.auth.csrf import CSRFMiddleware
from stayza.auth.email_notifier import auth_notifier_from_settings
from stayza.auth.jwt import jwt_service_from_settings
from stayza.auth.mfa import MfaCipher, RedisMfaChallengeStore, generate_mfa_key_file
from stayza.auth.notifier import AuthNotifier, registration_verification_ready
from stayza.auth.passwords import PasswordManager
from stayza.auth.rate_limit import RedisAuthRateLimiter
from stayza.auth.verification_delivery import (
    VerificationDeliveryCipher,
    VerificationDeliveryProcessor,
    run_verification_delivery_dispatcher,
)
from stayza.auth.verification_resend import (
    VerificationResendCommandCipher,
    VerificationResendCommandProcessor,
    run_verification_resend_command_processor,
)
from stayza.common.errors import SafeExceptionBoundaryMiddleware, install_exception_handlers
from stayza.common.request_context import RequestContextMiddleware
from stayza.common.security_headers import SecurityHeadersMiddleware
from stayza.config import Settings, get_settings
from stayza.health.router import router as health_router
from stayza.health.service import HealthService
from stayza.infrastructure.database import (
    DatabaseProbe,
    assert_runtime_database_role,
    create_database_engine,
)
from stayza.infrastructure.redis import RedisProbe, create_redis_client
from stayza.leads.body_limit import PublicLeadBodyLimitMiddleware
from stayza.leads.crypto import (
    LeadCipher,
    LeadLookupHasher,
    generate_lead_key_file,
)
from stayza.leads.rate_limit import RedisLeadRateLimiter


class StayZaFastAPI(FastAPI):
    stayza_settings: Settings

    def openapi(self) -> dict[str, Any]:
        if self.openapi_schema is None:
            self.openapi_schema = build_openapi_schema(self)
        return self.openapi_schema

    def build_middleware_stack(self) -> ASGIApp:
        stack = super().build_middleware_stack()
        stack = PublicLeadBodyLimitMiddleware(stack, self.stayza_settings)
        stack = CSRFMiddleware(stack, self.stayza_settings)
        stack = SafeExceptionBoundaryMiddleware(stack)
        stack = CORSMiddleware(
            stack,
            allow_origins=list(self.stayza_settings.cors_allowed_origins),
            allow_credentials=True,
            allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
            allow_headers=[
                "Accept",
                "Content-Type",
                "Idempotency-Key",
                "X-CSRF-Token",
                "X-Request-ID",
                "X-Trace-ID",
            ],
            expose_headers=["X-Request-ID", "X-Trace-ID"],
            max_age=600,
        )
        stack = SecurityHeadersMiddleware(stack, self.stayza_settings)
        return RequestContextMiddleware(stack)


def create_app(
    settings: Settings | None = None,
    *,
    auth_notifier: AuthNotifier | None = None,
) -> FastAPI:
    active = settings or get_settings()
    active_notifier = auth_notifier or auth_notifier_from_settings(active)
    if active.secure_cookies and not registration_verification_ready(active_notifier):
        raise ValueError(
            "Staging and production require an explicitly configured approved auth notifier"
        )
    database_engine = create_database_engine(
        active.database_url,
        connection_mode=active.database_runtime_connection_mode,
        tls_ca_path=active.database_tls_ca_path,
    )
    database_session_factory = async_sessionmaker(database_engine, expire_on_commit=False)
    redis_client = create_redis_client(active.redis_url)
    jwt_service = jwt_service_from_settings(active)
    password_manager = PasswordManager(active.password_pepper.get_secret_value())
    rate_limiter = RedisAuthRateLimiter(
        redis_client,
        pepper=active.rate_limit_pepper.get_secret_value(),
        request_limit=active.auth_rate_limit_requests,
        window_seconds=active.auth_rate_limit_window_seconds,
        failure_window_seconds=active.auth_failure_window_seconds,
        max_backoff_seconds=active.auth_max_backoff_seconds,
    )
    active_mfa_path = active.mfa_key_paths.get(active.mfa_active_key_id)
    if active_mfa_path is None:
        raise ValueError("The active MFA encryption key path is not configured")
    if active.app_env in {"local", "test"}:
        generate_mfa_key_file(active_mfa_path)
    mfa_cipher = MfaCipher.from_key_paths(
        key_paths=active.mfa_key_paths,
        active_key_id=active.mfa_active_key_id,
    )
    verification_delivery_cipher = VerificationDeliveryCipher.from_key_paths(
        key_paths=active.mfa_key_paths,
        active_key_id=active.mfa_active_key_id,
    )
    verification_delivery_processor = VerificationDeliveryProcessor(
        session_factory=database_session_factory,
        cipher=verification_delivery_cipher,
        notifier=active_notifier,
        process_inline=active.app_env in {"local", "test"},
    )
    verification_resend_command_cipher = VerificationResendCommandCipher.from_key_paths(
        key_paths=active.mfa_key_paths,
        active_key_id=active.mfa_active_key_id,
    )
    verification_resend_command_processor = VerificationResendCommandProcessor(
        session_factory=database_session_factory,
        command_cipher=verification_resend_command_cipher,
        delivery_cipher=verification_delivery_cipher,
        delivery_processor=verification_delivery_processor,
        verification_token_pepper=active.verification_token_pepper.get_secret_value(),
        verification_token_ttl_seconds=active.verification_token_ttl_seconds,
        max_attempts=active.verification_resend_command_max_attempts,
        lease_seconds=active.verification_resend_command_lease_seconds,
        retention_seconds=active.verification_resend_command_retention_seconds,
    )
    mfa_challenges = RedisMfaChallengeStore(
        redis_client,
        pepper=active.mfa_challenge_pepper.get_secret_value(),
        ttl_seconds=active.mfa_challenge_ttl_seconds,
        max_attempts=active.mfa_max_attempts,
    )
    business_lead_cipher: LeadCipher | None = None
    business_lead_lookup_hasher: LeadLookupHasher | None = None
    business_lead_rate_limiter: RedisLeadRateLimiter | None = None
    public_analytics_rate_limiter: RedisPublicAnalyticsRateLimiter | None = None
    if active.public_lead_intake_ready:
        if active.app_env in {"local", "test"}:
            for key_path in active.public_lead_key_paths.values():
                generate_lead_key_file(key_path)
            generate_lead_key_file(active.public_lead_lookup_key_path)
        business_lead_cipher = LeadCipher.from_key_paths(
            key_paths=active.public_lead_key_paths,
            active_key_id=active.public_lead_active_key_id,
        )
        business_lead_lookup_hasher = LeadLookupHasher.from_key_path(
            active.public_lead_lookup_key_path
        )
        monthly_cap = active.public_lead_monthly_submission_cap
        if monthly_cap is None:
            raise ValueError("Ready lead intake requires a monthly submission cap")
        business_lead_rate_limiter = RedisLeadRateLimiter(
            redis_client,
            pepper=active.rate_limit_pepper.get_secret_value(),
            ip_limit=active.public_lead_rate_limit_ip_requests,
            contact_limit=active.public_lead_rate_limit_contact_requests,
            window_seconds=active.public_lead_rate_limit_window_seconds,
            monthly_cap=monthly_cap,
        )
    if active.public_analytics_ready:
        analytics_monthly_cap = active.public_analytics_monthly_event_cap
        if analytics_monthly_cap is None:
            raise ValueError("Ready public analytics requires a monthly event cap")
        public_analytics_rate_limiter = RedisPublicAnalyticsRateLimiter(
            redis_client,
            pepper=active.rate_limit_pepper.get_secret_value(),
            request_limit=active.public_analytics_rate_limit_requests,
            window_seconds=active.public_analytics_rate_limit_window_seconds,
            monthly_cap=analytics_monthly_cap,
        )

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        if active.app_env in {"staging", "production"}:
            await assert_runtime_database_role(database_engine)
        dispatcher_task: asyncio.Task[None] | None = None
        if not verification_delivery_processor.process_inline:
            dispatcher_task = asyncio.create_task(
                run_verification_delivery_dispatcher(
                    verification_delivery_processor,
                    poll_interval_seconds=active.verification_delivery_poll_interval_seconds,
                ),
                name="stayza-verification-delivery-dispatcher",
            )
        resend_command_task = asyncio.create_task(
            run_verification_resend_command_processor(
                verification_resend_command_processor,
                poll_interval_seconds=active.verification_delivery_poll_interval_seconds,
            ),
            name="stayza-verification-resend-command-processor",
        )
        application.state.verification_delivery_dispatcher_task = dispatcher_task
        application.state.verification_resend_command_task = resend_command_task
        try:
            yield
        finally:
            try:
                resend_command_task.cancel()
                with suppress(asyncio.CancelledError):
                    await resend_command_task
                application.state.verification_resend_command_task = None
            finally:
                try:
                    if dispatcher_task is not None:
                        dispatcher_task.cancel()
                        with suppress(asyncio.CancelledError):
                            await dispatcher_task
                        application.state.verification_delivery_dispatcher_task = None
                finally:
                    try:
                        await redis_client.aclose()
                    finally:
                        await database_engine.dispose()

    app = StayZaFastAPI(
        title="StayZa API",
        version=active.app_version,
        lifespan=lifespan,
        debug=False,
        docs_url="/docs" if not active.secure_cookies else None,
        redoc_url=None,
        openapi_url="/openapi.json" if not active.secure_cookies else None,
    )
    app.stayza_settings = active
    install_exception_handlers(app)
    database_probe = DatabaseProbe(database_engine)
    redis_probe = RedisProbe(redis_client)
    app.state.settings = active
    app.state.database_engine = database_engine
    app.state.database_session_factory = database_session_factory
    app.state.password_manager = password_manager
    app.state.dummy_password_hash = password_manager.hash(secrets.token_urlsafe(32))
    app.state.jwt_service = jwt_service
    app.state.auth_rate_limiter = rate_limiter
    app.state.verification_delivery_cipher = verification_delivery_cipher
    app.state.verification_delivery_processor = verification_delivery_processor
    app.state.verification_delivery_dispatcher_task = None
    app.state.verification_resend_command_cipher = verification_resend_command_cipher
    app.state.verification_resend_command_processor = verification_resend_command_processor
    app.state.verification_resend_command_task = None
    app.state.mfa_cipher = mfa_cipher
    app.state.mfa_challenges = mfa_challenges
    app.state.auth_notifier = active_notifier
    app.state.database_probe = database_probe
    app.state.redis_probe = redis_probe
    app.state.redis_client = redis_client
    app.state.health = HealthService(database_probe, redis_probe)
    app.state.business_lead_cipher = business_lead_cipher
    app.state.business_lead_lookup_hasher = business_lead_lookup_hasher
    app.state.business_lead_rate_limiter = business_lead_rate_limiter
    app.state.public_analytics_rate_limiter = public_analytics_rate_limiter
    app.include_router(api_router)
    app.include_router(health_router)
    return app


app = create_app()
