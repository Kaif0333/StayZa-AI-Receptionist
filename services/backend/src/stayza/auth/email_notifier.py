from __future__ import annotations

import html
import unicodedata
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Protocol
from urllib.parse import quote

import httpx
from email_validator import EmailNotValidError, validate_email
from pydantic import SecretStr

from stayza.auth.notifier import (
    AuthNotifier,
    DeliveryPurpose,
    IdentifierKind,
    LocalSimulatorAuthNotifier,
    MembershipInvitationDelivery,
    NotificationDeliveryError,
    PasswordResetDelivery,
    VerificationDelivery,
)
from stayza.config import Settings, normalize_origin

_RESEND_EMAIL_ENDPOINT = "https://api.resend.com/emails"
_MAX_EMAIL_SUBJECT_LENGTH = 180


@dataclass(frozen=True, slots=True, repr=False)
class EmailMessage:
    from_address: str
    from_name: str
    to_address: str
    reply_to_address: str | None
    subject: str
    text: str
    html: str


class TransactionalEmailTransport(Protocol):
    async def send(self, message: EmailMessage, *, idempotency_key: str) -> None: ...


class ResendEmailTransport:
    """Minimal Resend HTTP adapter with bounded I/O and normalized failures."""

    def __init__(
        self,
        *,
        api_key: SecretStr,
        timeout_seconds: float,
        http_transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        raw_key = api_key.get_secret_value()
        if (
            not raw_key.startswith("re_")
            or len(raw_key) < 20
            or any(
                character.isspace() or unicodedata.category(character) == "Cc"
                for character in raw_key
            )
        ):
            raise ValueError("Resend API key configuration is invalid")
        if timeout_seconds < 1 or timeout_seconds > 30:
            raise ValueError("Authentication email timeout must be between 1 and 30 seconds")
        self._api_key = api_key
        self._timeout_seconds = timeout_seconds
        self._http_transport = http_transport

    async def send(self, message: EmailMessage, *, idempotency_key: str) -> None:
        if not idempotency_key or len(idempotency_key) > 256:
            raise ValueError("Email idempotency key must contain between 1 and 256 characters")
        payload: dict[str, object] = {
            "from": f"{message.from_name} <{message.from_address}>",
            "to": [message.to_address],
            "subject": message.subject,
            "text": message.text,
            "html": message.html,
        }
        if message.reply_to_address is not None:
            payload["reply_to"] = message.reply_to_address
        headers = {
            "Authorization": f"Bearer {self._api_key.get_secret_value()}",
            "Idempotency-Key": idempotency_key,
        }
        try:
            async with httpx.AsyncClient(
                follow_redirects=False,
                timeout=httpx.Timeout(self._timeout_seconds),
                transport=self._http_transport,
                trust_env=False,
            ) as client:
                response = await client.post(
                    _RESEND_EMAIL_ENDPOINT,
                    headers=headers,
                    json=payload,
                )
        except (httpx.TimeoutException, httpx.TransportError) as error:
            raise NotificationDeliveryError(
                retryable=True,
                reason_code="provider_unavailable",
            ) from error

        if response.is_success:
            try:
                response_payload = response.json()
            except ValueError as error:
                raise NotificationDeliveryError(
                    retryable=True,
                    reason_code="provider_unavailable",
                ) from error
            if not isinstance(response_payload, dict) or not isinstance(
                response_payload.get("id"), str
            ):
                raise NotificationDeliveryError(
                    retryable=True,
                    reason_code="provider_unavailable",
                )
            return

        retryable = response.status_code in {408, 409, 425, 429} or response.status_code >= 500
        raise NotificationDeliveryError(
            retryable=retryable,
            reason_code=("provider_unavailable" if retryable else "provider_rejected"),
        )


class ProviderEmailAuthNotifier:
    """Provider-neutral email composer with explicitly bounded production capability."""

    production_ready = False
    supported_identifier_kinds = frozenset[IdentifierKind]({"email"})
    supported_delivery_purposes = frozenset[DeliveryPurpose]({"verification"})

    def __init__(
        self,
        *,
        transport: TransactionalEmailTransport,
        public_marketing_url: str,
        from_address: str,
        from_name: str,
        reply_to_address: str | None = None,
        verification_delivery_ready: bool = False,
    ) -> None:
        self._transport = transport
        self._public_marketing_url = normalize_origin(public_marketing_url)
        self._from_address = _validated_address(from_address, field_name="from address")
        self._from_name = _safe_display_value(from_name, fallback="StayZa", maximum=80)
        self._reply_to_address = (
            _validated_address(reply_to_address, field_name="reply-to address")
            if reply_to_address is not None
            else None
        )
        self.verification_delivery_ready = verification_delivery_ready

    async def send_verification(self, delivery: VerificationDelivery) -> None:
        self._require_email(delivery.identifier_kind)
        action_url = self._action_url("/verify", delivery.token)
        message = self._message(
            to_address=delivery.destination,
            subject="Verify your StayZa account",
            heading="Verify your StayZa account",
            introduction=(
                "Use the secure link below to verify your contact and activate your hotel "
                "workspace."
            ),
            action_label="Verify account",
            action_url=action_url,
            expires_at=delivery.expires_at,
        )
        await self._transport.send(
            message,
            idempotency_key=_delivery_key("stayza-auth-verification-v1", delivery.delivery_id),
        )

    async def send_password_reset(self, delivery: PasswordResetDelivery) -> None:
        del delivery
        raise NotificationDeliveryError(
            retryable=False,
            reason_code="unsupported_flow",
        )

    async def send_membership_invitation(
        self,
        delivery: MembershipInvitationDelivery,
    ) -> None:
        del delivery
        raise NotificationDeliveryError(
            retryable=False,
            reason_code="unsupported_flow",
        )

    def _message(
        self,
        *,
        to_address: str,
        subject: str,
        heading: str,
        introduction: str,
        action_label: str,
        action_url: str,
        expires_at: datetime,
    ) -> EmailMessage:
        destination = _validated_address(to_address, field_name="recipient address")
        expiry = expires_at.astimezone(UTC).strftime("%d %b %Y at %H:%M UTC")
        text = (
            f"{heading}\n\n{introduction}\n\n{action_label}: {action_url}\n\n"
            f"This link expires on {expiry}. Never share this link or its token.\n\n"
            "StayZa will never ask for your password or payment details by email."
        )
        safe_heading = html.escape(heading)
        safe_introduction = html.escape(introduction)
        safe_action_label = html.escape(action_label)
        safe_action_url = html.escape(action_url, quote=True)
        safe_expiry = html.escape(expiry)
        html_body = (
            '<div style="font-family:Inter,Arial,sans-serif;color:#111827;line-height:1.6">'
            f"<h1>{safe_heading}</h1>"
            f"<p>{safe_introduction}</p>"
            f'<p><a href="{safe_action_url}" style="display:inline-block;padding:12px 18px;'
            'border-radius:10px;background:#4f46e5;color:#ffffff;text-decoration:none">'
            f"{safe_action_label}</a></p>"
            f"<p>This link expires on {safe_expiry}. Never share this link or its token.</p>"
            "<p>StayZa will never ask for your password or payment details by email.</p>"
            "</div>"
        )
        return EmailMessage(
            from_address=self._from_address,
            from_name=self._from_name,
            to_address=destination,
            reply_to_address=self._reply_to_address,
            subject=_bounded_subject(subject),
            text=text,
            html=html_body,
        )

    def _action_url(self, path: str, token: str) -> str:
        return f"{self._public_marketing_url}{path}#token={quote(token, safe='._-')}"

    @staticmethod
    def _require_email(identifier_kind: str) -> None:
        if identifier_kind != "email":
            raise NotificationDeliveryError(
                retryable=False,
                reason_code="unsupported_channel",
            )


def auth_notifier_from_settings(settings: Settings) -> AuthNotifier:
    if settings.app_env in {"local", "test"}:
        return LocalSimulatorAuthNotifier()
    if (
        not settings.auth_email_enabled
        or not settings.auth_email_operational_ready
        or settings.auth_email_provider != "resend"
        or settings.auth_email_resend_api_key is None
        or settings.auth_email_from_address is None
    ):
        raise ValueError(
            "Staging and production require an approved auth notifier with explicitly "
            "enabled and operational authentication email"
        )
    return ProviderEmailAuthNotifier(
        transport=ResendEmailTransport(
            api_key=settings.auth_email_resend_api_key,
            timeout_seconds=settings.auth_email_timeout_seconds,
        ),
        public_marketing_url=settings.public_marketing_url,
        from_address=settings.auth_email_from_address,
        from_name=settings.auth_email_from_name,
        reply_to_address=settings.auth_email_reply_to_address,
        verification_delivery_ready=settings.auth_email_operational_ready,
    )


def _delivery_key(prefix: str, delivery_id: uuid.UUID) -> str:
    return f"{prefix}-{delivery_id}"


def _validated_address(value: str, *, field_name: str) -> str:
    try:
        result = validate_email(value, check_deliverability=False)
    except EmailNotValidError as error:
        raise ValueError(f"Authentication email {field_name} is invalid") from error
    return result.normalized


def _safe_display_value(value: str, *, fallback: str, maximum: int) -> str:
    normalized = unicodedata.normalize("NFKC", value).strip()
    if not normalized or any(unicodedata.category(character) == "Cc" for character in normalized):
        return fallback
    return normalized[:maximum]


def _bounded_subject(subject: str) -> str:
    return _safe_display_value(
        subject,
        fallback="StayZa account notification",
        maximum=_MAX_EMAIL_SUBJECT_LENGTH,
    )
