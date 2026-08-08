from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import Literal, Protocol

IdentifierKind = Literal["email", "phone"]
DeliveryPurpose = Literal["verification", "password_reset", "membership_invitation"]


@dataclass(frozen=True, slots=True, repr=False)
class VerificationDelivery:
    delivery_id: uuid.UUID
    identifier_kind: IdentifierKind
    destination: str
    token: str
    expires_at: datetime


@dataclass(frozen=True, slots=True, repr=False)
class PasswordResetDelivery:
    delivery_id: uuid.UUID
    identifier_kind: IdentifierKind
    destination: str
    token: str
    expires_at: datetime


@dataclass(frozen=True, slots=True, repr=False)
class MembershipInvitationDelivery:
    delivery_id: uuid.UUID
    identifier_kind: IdentifierKind
    destination: str
    organization_name: str
    token: str
    expires_at: datetime


class NotificationDeliveryError(RuntimeError):
    """Safe normalized delivery failure without provider or recipient details."""

    def __init__(
        self,
        *,
        retryable: bool = True,
        reason_code: Literal[
            "provider_unavailable",
            "provider_rejected",
            "unsupported_channel",
            "unsupported_flow",
        ] = "provider_unavailable",
    ) -> None:
        super().__init__("Authentication message delivery failed")
        self.retryable = retryable
        self.reason_code = reason_code


class AuthNotifier(Protocol):
    supported_identifier_kinds: frozenset[IdentifierKind]
    supported_delivery_purposes: frozenset[DeliveryPurpose]
    production_ready: bool

    async def send_verification(self, delivery: VerificationDelivery) -> None: ...

    async def send_password_reset(self, delivery: PasswordResetDelivery) -> None: ...

    async def send_membership_invitation(self, delivery: MembershipInvitationDelivery) -> None: ...


class CapturingAuthNotifier:
    """Deterministic test notifier; it never represents real message delivery."""

    production_ready = False
    supported_identifier_kinds = frozenset[IdentifierKind]({"email", "phone"})
    supported_delivery_purposes = frozenset[DeliveryPurpose](
        {"verification", "password_reset", "membership_invitation"}
    )

    def __init__(self, *, fail_delivery: bool = False) -> None:
        self.deliveries: list[VerificationDelivery] = []
        self.password_reset_deliveries: list[PasswordResetDelivery] = []
        self.invitation_deliveries: list[MembershipInvitationDelivery] = []
        self._fail_delivery = fail_delivery

    async def send_verification(self, delivery: VerificationDelivery) -> None:
        if self._fail_delivery:
            raise NotificationDeliveryError
        self.deliveries.append(delivery)

    async def send_password_reset(self, delivery: PasswordResetDelivery) -> None:
        if self._fail_delivery:
            raise NotificationDeliveryError
        self.password_reset_deliveries.append(delivery)

    async def send_membership_invitation(self, delivery: MembershipInvitationDelivery) -> None:
        if self._fail_delivery:
            raise NotificationDeliveryError
        self.invitation_deliveries.append(delivery)


class LocalSimulatorAuthNotifier(CapturingAuthNotifier):
    """In-memory local simulator. It sends no email, SMS, or WhatsApp message."""


def supports_delivery(
    notifier: AuthNotifier,
    *,
    purpose: DeliveryPurpose,
    identifier_kind: IdentifierKind,
) -> bool:
    """Return only explicitly declared delivery capabilities."""

    return (
        identifier_kind in notifier.supported_identifier_kinds
        and purpose in notifier.supported_delivery_purposes
    )


def registration_verification_ready(notifier: AuthNotifier) -> bool:
    """Check the narrow production gate used by registration verification."""

    declared_ready = getattr(notifier, "verification_delivery_ready", None)
    if declared_ready is None:
        declared_ready = notifier.production_ready
    return bool(declared_ready) and supports_delivery(
        notifier,
        purpose="verification",
        identifier_kind="email",
    )
