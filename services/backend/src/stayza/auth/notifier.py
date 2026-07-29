from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import Literal, Protocol

IdentifierKind = Literal["email", "phone"]


@dataclass(frozen=True, slots=True, repr=False)
class VerificationDelivery:
    delivery_id: uuid.UUID
    identifier_kind: IdentifierKind
    destination: str
    token: str
    expires_at: datetime


@dataclass(frozen=True, slots=True, repr=False)
class PasswordResetDelivery:
    identifier_kind: IdentifierKind
    destination: str
    token: str
    expires_at: datetime


@dataclass(frozen=True, slots=True, repr=False)
class MembershipInvitationDelivery:
    identifier_kind: IdentifierKind
    destination: str
    organization_name: str
    token: str
    expires_at: datetime


class NotificationDeliveryError(RuntimeError):
    def __init__(self) -> None:
        super().__init__("Verification delivery failed")


class AuthNotifier(Protocol):
    production_ready: bool

    async def send_verification(self, delivery: VerificationDelivery) -> None: ...

    async def send_password_reset(self, delivery: PasswordResetDelivery) -> None: ...

    async def send_membership_invitation(self, delivery: MembershipInvitationDelivery) -> None: ...


class CapturingAuthNotifier:
    """Deterministic test notifier; it never represents real message delivery."""

    production_ready = False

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
