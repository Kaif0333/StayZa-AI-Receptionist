from __future__ import annotations

import asyncio
import base64
import json
import logging
import re
import secrets
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Literal, cast

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from sqlalchemy import and_, or_, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from stayza.auth.models import AuthVerificationOutbox, VerificationToken
from stayza.auth.notifier import (
    AuthNotifier,
    IdentifierKind,
    NotificationDeliveryError,
    VerificationDelivery,
)

_ENVELOPE_VERSION = b"avd1"
_KEY_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
_KEY_DERIVATION_CONTEXT = b"stayza:auth:verification-delivery:aes-gcm:v1"
_REDACTED_PAYLOAD = b"redacted"
_REDACTED_KEY_ID = "redacted"
logger = logging.getLogger("stayza.auth.verification_delivery")


def redact_terminal_delivery(row: AuthVerificationOutbox) -> None:
    """Tombstone sensitive fields in the current live row at terminal state.

    This is application-visible redaction, not cryptographic erasure of MVCC,
    WAL, replica, or backup history; those copies follow the database provider's
    retention and encryption-key lifecycle.
    """
    row.encrypted_payload = _REDACTED_PAYLOAD
    row.encryption_key_id = _REDACTED_KEY_ID


class VerificationDeliveryCipherError(ValueError):
    """Encrypted verification delivery data could not be authenticated."""


@dataclass(frozen=True, slots=True)
class EncryptedVerificationDelivery:
    envelope: bytes
    key_id: str


class VerificationDeliveryCipher:
    """Encrypt pre-auth delivery material with domain-separated rotating keys."""

    def __init__(self, *, root_keys: dict[str, bytes], active_key_id: str) -> None:
        if active_key_id not in root_keys:
            raise ValueError("The active verification delivery key ID must be configured")
        derived_keys: dict[str, bytes] = {}
        for key_id, root_key in root_keys.items():
            if _KEY_ID_PATTERN.fullmatch(key_id) is None:
                raise ValueError("Verification delivery key IDs use an unsupported format")
            if len(root_key) != 32:
                raise ValueError("Verification delivery root keys must contain exactly 32 bytes")
            derived_keys[key_id] = HKDF(
                algorithm=hashes.SHA256(),
                length=32,
                salt=None,
                info=_KEY_DERIVATION_CONTEXT,
            ).derive(root_key)
        self._keys = derived_keys
        self._active_key_id = active_key_id

    @classmethod
    def from_key_paths(
        cls,
        *,
        key_paths: dict[str, Path],
        active_key_id: str,
    ) -> VerificationDeliveryCipher:
        root_keys: dict[str, bytes] = {}
        for key_id, path in key_paths.items():
            try:
                encoded = path.read_text(encoding="ascii").strip()
                padding = "=" * (-len(encoded) % 4)
                root_keys[key_id] = base64.urlsafe_b64decode(encoded + padding)
            except (OSError, UnicodeError, ValueError) as error:
                raise ValueError(
                    f"Unable to load verification delivery root key ID {key_id!r}"
                ) from error
        return cls(root_keys=root_keys, active_key_id=active_key_id)

    def encrypt(
        self,
        delivery: VerificationDelivery,
        *,
        token_id: uuid.UUID,
        user_id: uuid.UUID,
        organization_id: uuid.UUID,
    ) -> EncryptedVerificationDelivery:
        if (
            delivery.identifier_kind not in {"email", "phone"}
            or not delivery.destination
            or not delivery.token.isascii()
            or len(delivery.token) < 64
            or len(delivery.token) > 128
            or delivery.expires_at.tzinfo is None
        ):
            raise ValueError("Verification delivery payload is invalid")
        key_id = self._active_key_id
        nonce = secrets.token_bytes(12)
        plaintext = json.dumps(
            {
                "delivery_id": str(delivery.delivery_id),
                "destination": delivery.destination,
                "expires_at": delivery.expires_at.astimezone(UTC).isoformat(),
                "identifier_kind": delivery.identifier_kind,
                "token": delivery.token,
            },
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        ciphertext = AESGCM(self._keys[key_id]).encrypt(
            nonce,
            plaintext,
            self._associated_data(
                key_id=key_id,
                delivery_id=delivery.delivery_id,
                token_id=token_id,
                user_id=user_id,
                organization_id=organization_id,
                identifier_kind=delivery.identifier_kind,
            ),
        )
        encoded = base64.urlsafe_b64encode(nonce + ciphertext).rstrip(b"=")
        return EncryptedVerificationDelivery(
            envelope=b".".join((_ENVELOPE_VERSION, key_id.encode("ascii"), encoded)),
            key_id=key_id,
        )

    def decrypt(
        self,
        envelope: bytes,
        *,
        delivery_id: uuid.UUID,
        token_id: uuid.UUID,
        user_id: uuid.UUID,
        organization_id: uuid.UUID,
        identifier_kind: IdentifierKind,
    ) -> VerificationDelivery:
        try:
            version, raw_key_id, encoded = envelope.split(b".", maxsplit=2)
            key_id = raw_key_id.decode("ascii")
            if version != _ENVELOPE_VERSION or _KEY_ID_PATTERN.fullmatch(key_id) is None:
                raise ValueError
            padding = b"=" * (-len(encoded) % 4)
            encrypted = base64.b64decode(
                encoded + padding,
                altchars=b"-_",
                validate=True,
            )
            if base64.urlsafe_b64encode(encrypted).rstrip(b"=") != encoded:
                raise ValueError
            if len(encrypted) < 29:
                raise ValueError
            plaintext = AESGCM(self._keys[key_id]).decrypt(
                encrypted[:12],
                encrypted[12:],
                self._associated_data(
                    key_id=key_id,
                    delivery_id=delivery_id,
                    token_id=token_id,
                    user_id=user_id,
                    organization_id=organization_id,
                    identifier_kind=identifier_kind,
                ),
            )
            payload = json.loads(plaintext)
            if not isinstance(payload, dict) or set(payload) != {
                "delivery_id",
                "destination",
                "expires_at",
                "identifier_kind",
                "token",
            }:
                raise ValueError
            decoded_delivery_id = uuid.UUID(cast(str, payload["delivery_id"]))
            destination = payload["destination"]
            token = payload["token"]
            decoded_kind = payload["identifier_kind"]
            expires_at = datetime.fromisoformat(cast(str, payload["expires_at"]))
            if (
                decoded_delivery_id != delivery_id
                or decoded_kind != identifier_kind
                or not isinstance(destination, str)
                or not destination
                or not isinstance(token, str)
                or not token.isascii()
                or len(token) < 64
                or len(token) > 128
                or expires_at.tzinfo is None
            ):
                raise ValueError
            return VerificationDelivery(
                delivery_id=delivery_id,
                identifier_kind=identifier_kind,
                destination=destination,
                token=token,
                expires_at=expires_at.astimezone(UTC),
            )
        except (
            InvalidTag,
            KeyError,
            TypeError,
            UnicodeError,
            ValueError,
        ) as error:
            raise VerificationDeliveryCipherError(
                "Verification delivery payload could not be authenticated"
            ) from error

    @staticmethod
    def _associated_data(
        *,
        key_id: str,
        delivery_id: uuid.UUID,
        token_id: uuid.UUID,
        user_id: uuid.UUID,
        organization_id: uuid.UUID,
        identifier_kind: IdentifierKind,
    ) -> bytes:
        return b":".join(
            (
                b"stayza",
                b"auth",
                b"verification-delivery",
                key_id.encode("ascii"),
                delivery_id.bytes,
                token_id.bytes,
                user_id.bytes,
                organization_id.bytes,
                identifier_kind.encode("ascii"),
            )
        )


@dataclass(frozen=True, slots=True)
class ClaimedVerificationDelivery:
    delivery_id: uuid.UUID
    token_id: uuid.UUID
    user_id: uuid.UUID
    organization_id: uuid.UUID
    identifier_kind: IdentifierKind
    encrypted_payload: bytes
    expires_at: datetime
    attempt_count: int


class VerificationDeliveryProcessor:
    """At-least-once dispatcher; provider calls always occur outside DB transactions."""

    def __init__(
        self,
        *,
        session_factory: async_sessionmaker[AsyncSession],
        cipher: VerificationDeliveryCipher,
        notifier: AuthNotifier,
        process_inline: bool,
        max_attempts: int = 8,
        lease_seconds: int = 60,
        base_retry_seconds: int = 5,
        max_retry_seconds: int = 300,
    ) -> None:
        if (
            max_attempts < 1
            or lease_seconds < 10
            or base_retry_seconds < 1
            or max_retry_seconds < base_retry_seconds
        ):
            raise ValueError("Verification delivery processing limits are invalid")
        self._session_factory = session_factory
        self._cipher = cipher
        self._notifier = notifier
        self.process_inline = process_inline
        self._max_attempts = max_attempts
        self._lease_seconds = lease_seconds
        self._base_retry_seconds = base_retry_seconds
        self._max_retry_seconds = max_retry_seconds

    async def process_event(self, delivery_id: uuid.UUID) -> bool:
        _consumed, claimed = await self._claim(delivery_id=delivery_id)
        if claimed is None:
            return False
        return await self._dispatch_claimed(claimed)

    async def process_pending(self, *, limit: int = 25) -> int:
        if limit < 1 or limit > 100:
            raise ValueError("Verification delivery batch limit must be between 1 and 100")
        delivered = 0
        for _ in range(limit):
            claimed, succeeded = await self.process_one_pending()
            if not claimed:
                break
            if succeeded:
                delivered += 1
        return delivered

    async def process_one_pending(self) -> tuple[bool, bool]:
        """Return whether a row was claimed and whether it was delivered."""
        consumed, claimed = await self._claim(delivery_id=None)
        if not consumed:
            return False, False
        if claimed is None:
            return True, False
        return True, await self._dispatch_claimed(claimed)

    async def _dispatch_claimed(self, claimed: ClaimedVerificationDelivery) -> bool:
        try:
            delivery = self._cipher.decrypt(
                claimed.encrypted_payload,
                delivery_id=claimed.delivery_id,
                token_id=claimed.token_id,
                user_id=claimed.user_id,
                organization_id=claimed.organization_id,
                identifier_kind=claimed.identifier_kind,
            )
            if delivery.expires_at != claimed.expires_at.astimezone(UTC):
                raise VerificationDeliveryCipherError(
                    "Verification delivery expiry does not match its token"
                )
            await self._notifier.send_verification(delivery)
        except VerificationDeliveryCipherError:
            await self._finish_failure(claimed, error_code="invalid_payload", permanent=True)
            logger.error(
                "Verification delivery payload rejected delivery_id=%s",
                claimed.delivery_id,
            )
            return False
        except NotificationDeliveryError as error:
            await self._finish_failure(
                claimed,
                error_code=("provider_unavailable" if error.retryable else "provider_error"),
                permanent=not error.retryable,
            )
            if error.retryable:
                logger.warning(
                    "Verification delivery deferred delivery_id=%s reason=provider_unavailable",
                    claimed.delivery_id,
                )
            else:
                logger.error(
                    "Verification delivery rejected delivery_id=%s reason=%s",
                    claimed.delivery_id,
                    error.reason_code,
                )
            return False
        except Exception:
            await self._finish_failure(claimed, error_code="provider_error", permanent=False)
            logger.error(
                "Verification delivery deferred delivery_id=%s reason=provider_error",
                claimed.delivery_id,
            )
            return False
        await self._finish_success(claimed)
        return True

    async def _claim(
        self,
        *,
        delivery_id: uuid.UUID | None,
    ) -> tuple[bool, ClaimedVerificationDelivery | None]:
        now = datetime.now(UTC)
        async with self._session_factory() as session:
            async with session.begin():
                while True:
                    claimable = or_(
                        and_(
                            AuthVerificationOutbox.status == "pending",
                            AuthVerificationOutbox.available_at <= now,
                        ),
                        and_(
                            AuthVerificationOutbox.status == "processing",
                            AuthVerificationOutbox.lease_expires_at.is_not(None),
                            AuthVerificationOutbox.lease_expires_at <= now,
                        ),
                    )
                    statement = (
                        select(AuthVerificationOutbox)
                        .where(claimable)
                        .order_by(
                            AuthVerificationOutbox.available_at,
                            AuthVerificationOutbox.created_at,
                            AuthVerificationOutbox.id,
                        )
                        .with_for_update(skip_locked=True)
                        .limit(1)
                    )
                    if delivery_id is not None:
                        statement = statement.where(AuthVerificationOutbox.id == delivery_id)
                    row = (await session.execute(statement)).scalar_one_or_none()
                    if row is None:
                        return False, None
                    token = await session.get(
                        VerificationToken,
                        row.verification_token_id,
                        with_for_update=True,
                    )
                    if (
                        token is None
                        or token.consumed_at is not None
                        or token.expires_at <= now
                        or token.user_id != row.user_id
                        or token.organization_id != row.organization_id
                        or token.identifier_kind != row.identifier_kind
                    ):
                        row.status = "superseded"
                        row.lease_expires_at = None
                        row.last_error_code = "token_inactive"
                        row.updated_at = now
                        redact_terminal_delivery(row)
                        return True, None
                    if row.attempt_count >= self._max_attempts:
                        row.status = "dead_letter"
                        row.lease_expires_at = None
                        row.last_error_code = "attempts_exhausted"
                        row.updated_at = now
                        redact_terminal_delivery(row)
                        return True, None
                    row.status = "processing"
                    row.attempt_count += 1
                    row.lease_expires_at = now + timedelta(seconds=self._lease_seconds)
                    row.last_error_code = None
                    row.updated_at = now
                    await session.flush()
                    return (
                        True,
                        ClaimedVerificationDelivery(
                            delivery_id=row.id,
                            token_id=row.verification_token_id,
                            user_id=row.user_id,
                            organization_id=row.organization_id,
                            identifier_kind=cast(IdentifierKind, row.identifier_kind),
                            encrypted_payload=bytes(row.encrypted_payload),
                            expires_at=token.expires_at,
                            attempt_count=row.attempt_count,
                        ),
                    )

    async def _finish_success(self, claimed: ClaimedVerificationDelivery) -> None:
        async with self._session_factory() as session:
            async with session.begin():
                row = await session.get(
                    AuthVerificationOutbox,
                    claimed.delivery_id,
                    with_for_update=True,
                )
                if (
                    row is None
                    or row.status != "processing"
                    or row.attempt_count != claimed.attempt_count
                ):
                    return
                row.status = "delivered"
                row.delivered_at = datetime.now(UTC)
                row.lease_expires_at = None
                row.last_error_code = None
                row.updated_at = row.delivered_at
                redact_terminal_delivery(row)

    async def _finish_failure(
        self,
        claimed: ClaimedVerificationDelivery,
        *,
        error_code: Literal["invalid_payload", "provider_error", "provider_unavailable"],
        permanent: bool,
    ) -> None:
        async with self._session_factory() as session:
            async with session.begin():
                row = await session.get(
                    AuthVerificationOutbox,
                    claimed.delivery_id,
                    with_for_update=True,
                )
                if (
                    row is None
                    or row.status != "processing"
                    or row.attempt_count != claimed.attempt_count
                ):
                    return
                exhausted = claimed.attempt_count >= self._max_attempts
                row.status = "dead_letter" if permanent or exhausted else "pending"
                row.lease_expires_at = None
                row.last_error_code = error_code
                row.updated_at = datetime.now(UTC)
                if row.status == "pending":
                    exponent = max(0, claimed.attempt_count - 1)
                    delay = min(
                        self._base_retry_seconds * (2**exponent),
                        self._max_retry_seconds,
                    )
                    row.available_at = row.updated_at + timedelta(seconds=delay)
                else:
                    redact_terminal_delivery(row)


async def run_verification_delivery_dispatcher(
    processor: VerificationDeliveryProcessor,
    *,
    poll_interval_seconds: float,
    batch_limit: int = 25,
) -> None:
    """Drain bounded single-item claims and stop claiming promptly on shutdown."""
    if poll_interval_seconds <= 0:
        raise ValueError("Verification delivery polling interval must be positive")
    if batch_limit < 1 or batch_limit > 100:
        raise ValueError("Verification delivery batch limit must be between 1 and 100")

    while True:
        for _ in range(batch_limit):
            active_delivery = asyncio.create_task(processor.process_one_pending())
            try:
                claimed, _delivered = await asyncio.shield(active_delivery)
            except asyncio.CancelledError:
                try:
                    await active_delivery
                except Exception:
                    logger.error("Verification delivery dispatcher iteration failed")
                raise
            except Exception:
                # Provider and storage exceptions may contain sensitive delivery context.
                # Keep the operational log fixed and let the next bounded poll retry.
                logger.error("Verification delivery dispatcher iteration failed")
                break
            if not claimed:
                break
        await asyncio.sleep(poll_interval_seconds)
