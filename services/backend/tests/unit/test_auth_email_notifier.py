from __future__ import annotations

import json
import ssl
import uuid
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import cast

import httpx
import pytest
import stayza.infrastructure.database as database_module
from pydantic import SecretStr, ValidationError
from stayza.auth.email_notifier import (
    EmailMessage,
    ProviderEmailAuthNotifier,
    ResendEmailTransport,
    auth_notifier_from_settings,
)
from stayza.auth.jwt import generate_ed25519_key_files
from stayza.auth.mfa import generate_mfa_key_file
from stayza.auth.notifier import (
    MembershipInvitationDelivery,
    NotificationDeliveryError,
    PasswordResetDelivery,
    VerificationDelivery,
    supports_delivery,
)
from stayza.auth.schemas import RegistrationRequest
from stayza.auth.service import AuthenticatedPrincipal, AuthService, ClientContext
from stayza.common.errors import APIError
from stayza.config import Settings
from stayza.main import create_app
from stayza.tenancy.permissions import RoleCode
from stayza.tenancy.repository import AuditMetadata
from stayza.tenancy.schemas import InvitationCreate, RoleAssignmentInput
from stayza.tenancy.service import TenancyService


class CapturingEmailTransport:
    def __init__(self) -> None:
        self.sent: list[tuple[EmailMessage, str]] = []

    async def send(self, message: EmailMessage, *, idempotency_key: str) -> None:
        self.sent.append((message, idempotency_key))


def production_settings(tmp_path: Path, **overrides: object) -> Settings:
    private_key = tmp_path / "jwt-private.pem"
    public_key = tmp_path / "jwt-public.pem"
    mfa_key = tmp_path / "mfa-aes.key"
    generate_ed25519_key_files(private_key, public_key)
    generate_mfa_key_file(mfa_key)
    values: dict[str, object] = {
        "app_env": "production",
        "cors_allowed_origins": (
            "https://stayza.example.com",
            "https://app.stayza.example.com",
            "https://admin.stayza.example.com",
        ),
        "csrf_signing_key": "production-csrf-signing-key-with-at-least-32-bytes",
        "password_pepper": SecretStr("production-password-pepper-with-at-least-32-bytes"),
        "verification_token_pepper": SecretStr(
            "production-verification-pepper-with-at-least-32-bytes"
        ),
        "session_token_pepper": SecretStr("production-session-pepper-with-at-least-32-bytes"),
        "rate_limit_pepper": SecretStr("production-rate-limit-pepper-with-at-least-32-bytes"),
        "mfa_recovery_pepper": SecretStr("production-mfa-recovery-pepper-with-at-least-32-bytes"),
        "mfa_challenge_pepper": SecretStr("production-mfa-challenge-pepper-with-at-least-32-bytes"),
        "mfa_active_key_id": "production-mfa-key",
        "mfa_key_paths": {"production-mfa-key": mfa_key},
        "jwt_active_key_id": "production-jwt-key",
        "jwt_private_key_path": private_key,
        "jwt_public_keys": {"production-jwt-key": public_key},
        "public_marketing_url": "https://stayza.example.com",
        "public_hotel_url": "https://app.stayza.example.com",
        "public_admin_url": "https://admin.stayza.example.com",
        "public_api_url": "https://api.stayza.example.com",
        "browser_cookie_site_domain": "stayza.example.com",
        "auth_email_enabled": True,
        "auth_email_operational_ready": True,
        "auth_email_provider": "resend",
        "auth_email_resend_api_key": SecretStr("re_test_key_with_at_least_20_chars"),
        "auth_email_from_address": "accounts@stayza.example",
        "auth_email_reply_to_address": "support@stayza.example",
        "database_provider": "managed_postgresql",
        "database_runtime_connection_mode": "session_pooler",
        "database_url": (
            "postgresql+asyncpg://stayza_app:runtime-secret@runtime.db.example:5432/stayza"
        ),
        "migration_database_url": (
            "postgresql+asyncpg://stayza_migrator:migration-secret@admin.db.example:5432/stayza"
        ),
        "database_tls_ca_path": Path("C:/run/secrets/provider-ca.pem"),
        "redis_url": (
            "rediss://default:production-test-redis-password@cache.stayza.example.com:6379/0"
        ),
    }
    values.update(overrides)
    return Settings.model_validate(values)


@pytest.mark.unit
@pytest.mark.asyncio
async def test_email_notifier_builds_fragment_only_verification_link() -> None:
    transport = CapturingEmailTransport()
    notifier = ProviderEmailAuthNotifier(
        transport=transport,
        public_marketing_url="https://stayza.example",
        from_address="accounts@stayza.example",
        from_name="StayZa",
        reply_to_address="support@stayza.example",
    )
    delivery_id = uuid.uuid4()
    token = f"v1.{uuid.uuid4().hex}.secret-token"

    await notifier.send_verification(
        VerificationDelivery(
            delivery_id=delivery_id,
            identifier_kind="email",
            destination="owner@example.com",
            token=token,
            expires_at=datetime.now(UTC) + timedelta(hours=1),
        )
    )

    message, idempotency_key = transport.sent[0]
    assert message.to_address == "owner@example.com"
    assert message.from_address == "accounts@stayza.example"
    assert message.reply_to_address == "support@stayza.example"
    assert f"https://stayza.example/verify#token={token}" in message.text
    assert "?token=" not in message.text
    assert token in message.html
    assert idempotency_key == f"stayza-auth-verification-v1-{delivery_id}"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_email_notifier_fails_closed_for_non_durable_reset_and_invitation_flows() -> None:
    transport = CapturingEmailTransport()
    notifier = ProviderEmailAuthNotifier(
        transport=transport,
        public_marketing_url="https://stayza.example",
        from_address="accounts@stayza.example",
        from_name="StayZa",
    )
    reset_id = uuid.uuid4()
    invitation_id = uuid.uuid4()
    now = datetime.now(UTC)

    reset_delivery = PasswordResetDelivery(
        delivery_id=reset_id,
        identifier_kind="email",
        destination="owner@example.com",
        token=f"p1.{uuid.uuid4().hex}.reset-secret",
        expires_at=now + timedelta(hours=1),
    )
    invitation_delivery = MembershipInvitationDelivery(
        delivery_id=invitation_id,
        identifier_kind="email",
        destination="manager@example.com",
        organization_name="Ocean View Resort",
        token=f"i1.{uuid.uuid4().hex}.invite-secret",
        expires_at=now + timedelta(hours=2),
    )

    with pytest.raises(NotificationDeliveryError) as reset_error:
        await notifier.send_password_reset(reset_delivery)
    with pytest.raises(NotificationDeliveryError) as invitation_error:
        await notifier.send_membership_invitation(invitation_delivery)

    assert reset_error.value.retryable is False
    assert reset_error.value.reason_code == "unsupported_flow"
    assert invitation_error.value.retryable is False
    assert invitation_error.value.reason_code == "unsupported_flow"
    assert transport.sent == []


@pytest.mark.unit
@pytest.mark.asyncio
async def test_email_notifier_rejects_phone_without_claiming_sms_support() -> None:
    transport = CapturingEmailTransport()
    notifier = ProviderEmailAuthNotifier(
        transport=transport,
        public_marketing_url="https://stayza.example",
        from_address="accounts@stayza.example",
        from_name="StayZa",
    )

    with pytest.raises(NotificationDeliveryError) as captured:
        await notifier.send_verification(
            VerificationDelivery(
                delivery_id=uuid.uuid4(),
                identifier_kind="phone",
                destination="+919876543210",
                token=f"v1.{uuid.uuid4().hex}.secret-token",
                expires_at=datetime.now(UTC) + timedelta(hours=1),
            )
        )

    assert captured.value.retryable is False
    assert captured.value.reason_code == "unsupported_channel"
    assert transport.sent == []


@pytest.mark.unit
@pytest.mark.asyncio
async def test_resend_transport_sends_minimal_json_with_idempotency() -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json={"id": "provider-message-id"})

    transport = ResendEmailTransport(
        api_key=SecretStr("re_test_key_with_at_least_20_chars"),
        timeout_seconds=5,
        http_transport=httpx.MockTransport(handler),
    )
    message = EmailMessage(
        from_address="accounts@stayza.example",
        from_name="StayZa",
        to_address="owner@example.com",
        reply_to_address=None,
        subject="Verify your StayZa account",
        text="Safe plain text",
        html="<p>Safe HTML</p>",
    )

    await transport.send(message, idempotency_key="stayza-test-delivery-v1")

    request = requests[0]
    assert request.url == "https://api.resend.com/emails"
    assert request.headers["authorization"] == "Bearer re_test_key_with_at_least_20_chars"
    assert request.headers["idempotency-key"] == "stayza-test-delivery-v1"
    assert json.loads(request.content) == {
        "from": "StayZa <accounts@stayza.example>",
        "to": ["owner@example.com"],
        "subject": "Verify your StayZa account",
        "text": "Safe plain text",
        "html": "<p>Safe HTML</p>",
    }


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("status_code", "retryable"),
    [(400, False), (401, False), (409, True), (429, True), (503, True)],
)
async def test_resend_transport_maps_errors_without_exposing_provider_body(
    status_code: int,
    retryable: bool,
) -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            status_code,
            json={"message": "secret provider diagnostic", "name": "provider_error"},
        )

    transport = ResendEmailTransport(
        api_key=SecretStr("re_test_key_with_at_least_20_chars"),
        timeout_seconds=5,
        http_transport=httpx.MockTransport(handler),
    )

    with pytest.raises(NotificationDeliveryError) as captured:
        await transport.send(
            EmailMessage(
                from_address="accounts@stayza.example",
                from_name="StayZa",
                to_address="owner@example.com",
                reply_to_address=None,
                subject="Verify",
                text="token-do-not-log",
                html="<p>token-do-not-log</p>",
            ),
            idempotency_key="stayza-test-delivery-v1",
        )

    assert captured.value.retryable is retryable
    assert "secret provider diagnostic" not in str(captured.value)
    assert "token-do-not-log" not in str(captured.value)


@pytest.mark.unit
@pytest.mark.parametrize(
    "overrides",
    [
        {"auth_email_operational_ready": False},
        {"auth_email_provider": "simulated"},
        {"auth_email_resend_api_key": SecretStr("short")},
        {"auth_email_resend_api_key": ""},
        {"auth_email_from_address": "not-an-email"},
        {"auth_email_from_address": ""},
        {"public_marketing_url": "http://stayza.example"},
        {"public_api_url": "https://api.unrelated.example"},
        {"public_api_url": "https://admin.stayza.example.com"},
        {"browser_cookie_site_domain": "localhost"},
        {"browser_cookie_site_domain": "203.0.113.10"},
        {"browser_cookie_site_domain": "vercel.app"},
        {"browser_cookie_site_domain": "co.uk"},
    ],
)
def test_production_email_configuration_fails_closed(
    tmp_path: Path,
    overrides: dict[str, object],
) -> None:
    with pytest.raises((ValidationError, ValueError)):
        production_settings(tmp_path, **overrides)


@pytest.mark.unit
def test_configured_production_app_constructs_resend_notifier(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        database_module,
        "create_verified_tls_context",
        lambda _path: ssl.create_default_context(),
    )
    settings = production_settings(tmp_path)
    application = create_app(settings)
    try:
        assert isinstance(application.state.auth_notifier, ProviderEmailAuthNotifier)
        assert application.state.auth_notifier.production_ready is False
        assert application.state.auth_notifier.verification_delivery_ready is True
    finally:
        application.state.database_engine.sync_engine.dispose()


@pytest.mark.unit
def test_auth_notifier_factory_preserves_local_simulator() -> None:
    notifier = auth_notifier_from_settings(Settings())

    assert notifier.production_ready is False


@pytest.mark.unit
def test_local_simulator_accepts_blank_optional_email_environment_values() -> None:
    settings = Settings.model_validate(
        {
            "auth_email_provider": "simulated",
            "auth_email_resend_api_key": "",
            "auth_email_from_address": "   ",
            "auth_email_reply_to_address": "",
        }
    )

    assert settings.auth_email_resend_api_key is None
    assert settings.auth_email_from_address is None
    assert settings.auth_email_reply_to_address is None


@pytest.mark.unit
def test_provider_declares_only_durable_email_verification_capability() -> None:
    notifier = ProviderEmailAuthNotifier(
        transport=CapturingEmailTransport(),
        public_marketing_url="https://stayza.example",
        from_address="accounts@stayza.example",
        from_name="StayZa",
        verification_delivery_ready=True,
    )

    assert supports_delivery(
        notifier,
        purpose="verification",
        identifier_kind="email",
    )
    assert not supports_delivery(
        notifier,
        purpose="verification",
        identifier_kind="phone",
    )
    assert not supports_delivery(
        notifier,
        purpose="password_reset",
        identifier_kind="email",
    )
    assert not supports_delivery(
        notifier,
        purpose="membership_invitation",
        identifier_kind="email",
    )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_registration_rejects_unsupported_phone_verification_before_writes() -> None:
    notifier = ProviderEmailAuthNotifier(
        transport=CapturingEmailTransport(),
        public_marketing_url="https://stayza.example",
        from_address="accounts@stayza.example",
        from_name="StayZa",
        verification_delivery_ready=True,
    )
    service = AuthService.__new__(AuthService)
    service._notifier = notifier
    request = RegistrationRequest(
        organization_name="Ocean View Resort",
        phone="+919876543210",
        password="a sufficiently long unique passphrase",
    )

    with pytest.raises(APIError) as captured:
        await service.register(request, ClientContext(ip_address="127.0.0.1"))

    assert captured.value.spec.code == "VALIDATION_ERROR"
    assert captured.value.field_errors[0].code == "UNSUPPORTED_VERIFICATION_CHANNEL"
    assert captured.value.field_errors[0].field == "body.phone"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_password_recovery_fails_closed_until_durable_delivery_exists() -> None:
    notifier = ProviderEmailAuthNotifier(
        transport=CapturingEmailTransport(),
        public_marketing_url="https://stayza.example",
        from_address="accounts@stayza.example",
        from_name="StayZa",
        verification_delivery_ready=True,
    )
    service = AuthService.__new__(AuthService)
    service._notifier = notifier

    with pytest.raises(APIError) as captured:
        await service.forgot_password(
            "owner@example.com",
            ClientContext(ip_address="127.0.0.1"),
        )

    assert captured.value.spec.code == "PROVIDER_TEMPORARILY_UNAVAILABLE"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_membership_invitation_fails_before_writes_until_browser_flow_exists() -> None:
    notifier = ProviderEmailAuthNotifier(
        transport=CapturingEmailTransport(),
        public_marketing_url="https://stayza.example",
        from_address="accounts@stayza.example",
        from_name="StayZa",
        verification_delivery_ready=True,
    )
    service = TenancyService.__new__(TenancyService)
    service._notifier = notifier
    request = InvitationCreate(
        email="manager@example.com",
        roles=[
            RoleAssignmentInput(
                role_code=RoleCode.FRONT_DESK_AGENT,
                property_id=uuid.uuid4(),
            )
        ],
    )

    with pytest.raises(APIError) as captured:
        await service.create_invitation(
            cast(AuthenticatedPrincipal, object()),
            uuid.uuid4(),
            request,
            idempotency_key="stable-test-key-1234",
            metadata=cast(AuditMetadata, object()),
        )

    assert captured.value.spec.code == "PROVIDER_TEMPORARILY_UNAVAILABLE"


@pytest.mark.unit
def test_email_message_repr_hides_recipient_and_token_bearing_content() -> None:
    message = EmailMessage(
        from_address="accounts@stayza.example",
        from_name="StayZa",
        to_address="owner@example.com",
        reply_to_address=None,
        subject="Verify",
        text="token-do-not-log",
        html="<p>token-do-not-log</p>",
    )

    representation = repr(message)
    assert "owner@example.com" not in representation
    assert "token-do-not-log" not in representation
