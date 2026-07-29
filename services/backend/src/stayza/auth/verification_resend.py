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
from typing import Literal

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from sqlalchemy import and_, delete, or_, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from stayza.auth.identifiers import IdentifierError, canonicalize_email, canonicalize_phone
from stayza.auth.models import AuthVerificationResendCommand
from stayza.auth.notifier import VerificationDelivery
from stayza.auth.repository import (
    AuthRepository,
    NewVerificationDelivery,
    NewVerificationToken,
)
from stayza.auth.tokens import create_verification_token, hash_token
from stayza.auth.verification_delivery import (
    VerificationDeliveryCipher,
    VerificationDeliveryProcessor,
)

_ENVELOPE_VERSION = b"vrc1"
_KEY_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
_KEY_DERIVATION_CONTEXT = b"stayza:auth:verification-resend-command:aes-gcm:v1"
_TOKEN_PURPOSE = "registration-verification"  # noqa: S105
_MAX_IDENTIFIER_CHARACTERS = 254
_MAX_IDENTIFIER_BYTES = 1024
logger = logging.getLogger("stayza.auth.verification_resend")


class VerificationResendCommandCipherError(ValueError):
    """Encrypted resend command data could not be authenticated."""


@dataclass(frozen=True, slots=True)
class EncryptedVerificationResendCommand:
    envelope: bytes
    key_id: str


class VerificationResendCommandCipher:
    """Encrypt opaque resend commands with a dedicated rotating-key domain."""

    def __init__(self, *, root_keys: dict[str, bytes], active_key_id: str) -> None:
        if active_key_id not in root_keys:
            raise ValueError("The active verification resend key ID must be configured")
        derived_keys: dict[str, bytes] = {}
        for key_id, root_key in root_keys.items():
            if _KEY_ID_PATTERN.fullmatch(key_id) is None:
                raise ValueError("Verification resend key IDs use an unsupported format")
            if len(root_key) != 32:
                raise ValueError("Verification resend root keys must contain exactly 32 bytes")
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
    ) -> VerificationResendCommandCipher:
        root_keys: dict[str, bytes] = {}
        for key_id, path in key_paths.items():
            try:
                encoded = path.read_text(encoding="ascii").strip()
                padding = "=" * (-len(encoded) % 4)
                root_keys[key_id] = base64.urlsafe_b64decode(encoded + padding)
            except (OSError, UnicodeError, ValueError) as error:
                raise ValueError(
                    f"Unable to load verification resend root key ID {key_id!r}"
                ) from error
        return cls(root_keys=root_keys, active_key_id=active_key_id)

    def encrypt(
        self,
        identifier: str,
        *,
        command_id: uuid.UUID,
    ) -> EncryptedVerificationResendCommand:
        normalized = identifier
        if (
            len(normalized) > _MAX_IDENTIFIER_CHARACTERS
            or len(normalized.encode("utf-8")) > _MAX_IDENTIFIER_BYTES
        ):
            raise ValueError("Verification resend identifier is invalid")
        key_id = self._active_key_id
        nonce = secrets.token_bytes(12)
        plaintext = json.dumps(
            {"identifier": normalized},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        ciphertext = AESGCM(self._keys[key_id]).encrypt(
            nonce,
            plaintext,
            self._associated_data(key_id=key_id, command_id=command_id),
        )
        encoded = base64.urlsafe_b64encode(nonce + ciphertext).rstrip(b"=")
        return EncryptedVerificationResendCommand(
            envelope=b".".join((_ENVELOPE_VERSION, key_id.encode("ascii"), encoded)),
            key_id=key_id,
        )

    def decrypt(self, envelope: bytes, *, command_id: uuid.UUID) -> str:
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
                self._associated_data(key_id=key_id, command_id=command_id),
            )
            payload = json.loads(plaintext)
            if not isinstance(payload, dict) or set(payload) != {"identifier"}:
                raise ValueError
            identifier = payload["identifier"]
            if (
                not isinstance(identifier, str)
                or len(identifier) > _MAX_IDENTIFIER_CHARACTERS
                or len(identifier.encode("utf-8")) > _MAX_IDENTIFIER_BYTES
            ):
                raise ValueError
            return identifier
        except (InvalidTag, KeyError, TypeError, UnicodeError, ValueError) as error:
            raise VerificationResendCommandCipherError(
                "Verification resend command could not be authenticated"
            ) from error

    @staticmethod
    def _associated_data(*, key_id: str, command_id: uuid.UUID) -> bytes:
        return b":".join(
            (
                b"stayza",
                b"auth",
                b"verification-resend-command",
                key_id.encode("ascii"),
                command_id.bytes,
            )
        )


@dataclass(frozen=True, slots=True)
class ClaimedVerificationResendCommand:
    command_id: uuid.UUID
    encrypted_payload: bytes | None
    attempt_count: int


class VerificationResendCommandProcessor:
    """Resolve opaque resend commands away from the public request path."""

    def __init__(
        self,
        *,
        session_factory: async_sessionmaker[AsyncSession],
        command_cipher: VerificationResendCommandCipher,
        delivery_cipher: VerificationDeliveryCipher,
        delivery_processor: VerificationDeliveryProcessor,
        verification_token_pepper: str,
        verification_token_ttl_seconds: int,
        max_attempts: int = 8,
        lease_seconds: int = 60,
        base_retry_seconds: int = 5,
        max_retry_seconds: int = 300,
        retention_seconds: int = 86400,
    ) -> None:
        if (
            verification_token_ttl_seconds < 300
            or max_attempts < 1
            or lease_seconds < 10
            or base_retry_seconds < 1
            or max_retry_seconds < base_retry_seconds
            or retention_seconds < 300
        ):
            raise ValueError("Verification resend processing limits are invalid")
        self._session_factory = session_factory
        self._command_cipher = command_cipher
        self._delivery_cipher = delivery_cipher
        self._delivery_processor = delivery_processor
        self._verification_token_pepper = verification_token_pepper
        self._verification_token_ttl_seconds = verification_token_ttl_seconds
        self._max_attempts = max_attempts
        self._lease_seconds = lease_seconds
        self._base_retry_seconds = base_retry_seconds
        self._max_retry_seconds = max_retry_seconds
        self._retention_seconds = retention_seconds

    async def process_pending(self, *, limit: int = 25) -> int:
        if limit < 1 or limit > 100:
            raise ValueError("Verification resend batch limit must be between 1 and 100")
        completed = 0
        for _ in range(limit):
            claimed = await self._claim()
            if claimed is None:
                break
            if claimed.encrypted_payload is None:
                continue
            if await self._process_claimed(claimed):
                completed += 1
        return completed

    async def cleanup_finished(self, *, limit: int = 500) -> int:
        if limit < 1 or limit > 1000:
            raise ValueError("Verification resend cleanup limit must be between 1 and 1000")
        cutoff = datetime.now(UTC) - timedelta(seconds=self._retention_seconds)
        async with self._session_factory() as session:
            async with session.begin():
                ids = (
                    (
                        await session.execute(
                            select(AuthVerificationResendCommand.id)
                            .where(
                                AuthVerificationResendCommand.status != "processing",
                                or_(
                                    AuthVerificationResendCommand.finished_at <= cutoff,
                                    AuthVerificationResendCommand.expires_at <= cutoff,
                                ),
                            )
                            .order_by(
                                AuthVerificationResendCommand.expires_at,
                                AuthVerificationResendCommand.id,
                            )
                            .with_for_update(skip_locked=True)
                            .limit(limit)
                        )
                    )
                    .scalars()
                    .all()
                )
                if not ids:
                    return 0
                await session.execute(
                    delete(AuthVerificationResendCommand).where(
                        AuthVerificationResendCommand.id.in_(ids)
                    )
                )
                return len(ids)

    async def _claim(self) -> ClaimedVerificationResendCommand | None:
        now = datetime.now(UTC)
        async with self._session_factory() as session:
            async with session.begin():
                row = (
                    await session.execute(
                        select(AuthVerificationResendCommand)
                        .where(
                            or_(
                                and_(
                                    AuthVerificationResendCommand.status == "pending",
                                    AuthVerificationResendCommand.available_at <= now,
                                ),
                                and_(
                                    AuthVerificationResendCommand.status == "processing",
                                    AuthVerificationResendCommand.lease_expires_at <= now,
                                ),
                            )
                        )
                        .order_by(
                            AuthVerificationResendCommand.available_at,
                            AuthVerificationResendCommand.created_at,
                            AuthVerificationResendCommand.id,
                        )
                        .with_for_update(skip_locked=True)
                        .limit(1)
                    )
                ).scalar_one_or_none()
                if row is None:
                    return None
                if row.expires_at <= now:
                    self._finish_row(row, now=now, status="dead_letter", error_code="expired")
                    return ClaimedVerificationResendCommand(
                        command_id=row.id,
                        encrypted_payload=None,
                        attempt_count=row.attempt_count,
                    )
                if row.attempt_count >= self._max_attempts:
                    self._finish_row(
                        row,
                        now=now,
                        status="dead_letter",
                        error_code="attempts_exhausted",
                    )
                    return ClaimedVerificationResendCommand(
                        command_id=row.id,
                        encrypted_payload=None,
                        attempt_count=row.attempt_count,
                    )
                row.status = "processing"
                row.attempt_count += 1
                row.lease_expires_at = now + timedelta(seconds=self._lease_seconds)
                row.last_error_code = None
                row.updated_at = now
                await session.flush()
                return ClaimedVerificationResendCommand(
                    command_id=row.id,
                    encrypted_payload=bytes(row.encrypted_payload),
                    attempt_count=row.attempt_count,
                )

    async def _process_claimed(self, claimed: ClaimedVerificationResendCommand) -> bool:
        if claimed.encrypted_payload is None:
            return False
        try:
            identifier = self._command_cipher.decrypt(
                claimed.encrypted_payload,
                command_id=claimed.command_id,
            )
        except VerificationResendCommandCipherError:
            await self._finish_failure(claimed, error_code="invalid_payload", permanent=True)
            logger.error(
                "Verification resend command payload rejected command_id=%s",
                claimed.command_id,
            )
            return False

        try:
            canonical = self._canonical_identifier(identifier)
            now = datetime.now(UTC)
            delivery_id: uuid.UUID | None = None
            async with self._session_factory() as session:
                async with session.begin():
                    command = await session.get(
                        AuthVerificationResendCommand,
                        claimed.command_id,
                        with_for_update=True,
                    )
                    if command is None or command.status != "processing":
                        return False
                    if command.expires_at <= now:
                        self._finish_row(
                            command,
                            now=now,
                            status="dead_letter",
                            error_code="expired",
                        )
                        return False
                    if canonical is not None:
                        repository = AuthRepository(session)
                        identity = await repository.pending_verification_identity(canonical)
                        if identity is not None:
                            token, delivery = self._new_delivery(
                                user_id=identity.user_id,
                                organization_id=identity.organization_id,
                                identifier_kind=identity.identifier_kind,
                                destination=identity.destination,
                                now=now,
                            )
                            await repository.enqueue_verification_delivery(
                                identity=identity,
                                token=token,
                                delivery=delivery,
                            )
                            delivery_id = delivery.delivery_id
                    self._finish_row(command, now=now, status="completed", error_code=None)
        except Exception:
            await self._finish_failure(claimed, error_code="processing_error", permanent=False)
            logger.error(
                "Verification resend command deferred command_id=%s reason=processing_error",
                claimed.command_id,
            )
            return False
        if delivery_id is not None and self._delivery_processor.process_inline:
            try:
                await self._delivery_processor.process_event(delivery_id)
            except Exception:
                logger.error(
                    "Verification resend inline delivery dispatch failed command_id=%s",
                    claimed.command_id,
                )
        return True

    def _new_delivery(
        self,
        *,
        user_id: uuid.UUID,
        organization_id: uuid.UUID,
        identifier_kind: Literal["email", "phone"],
        destination: str,
        now: datetime,
    ) -> tuple[NewVerificationToken, NewVerificationDelivery]:
        token_id = uuid.uuid4()
        delivery_id = uuid.uuid4()
        expires_at = now + timedelta(seconds=self._verification_token_ttl_seconds)
        raw_token = create_verification_token(organization_id)
        encrypted = self._delivery_cipher.encrypt(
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
                    _TOKEN_PURPOSE,
                    self._verification_token_pepper,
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
                available_at=now,
            ),
        )

    async def _finish_failure(
        self,
        claimed: ClaimedVerificationResendCommand,
        *,
        error_code: Literal["invalid_payload", "processing_error"],
        permanent: bool,
    ) -> None:
        async with self._session_factory() as session:
            async with session.begin():
                row = await session.get(
                    AuthVerificationResendCommand,
                    claimed.command_id,
                    with_for_update=True,
                )
                if row is None or row.status != "processing":
                    return
                now = datetime.now(UTC)
                exhausted = claimed.attempt_count >= self._max_attempts
                if permanent or exhausted:
                    self._finish_row(
                        row,
                        now=now,
                        status="dead_letter",
                        error_code=(error_code if permanent else "attempts_exhausted"),
                    )
                    return
                row.status = "pending"
                row.lease_expires_at = None
                row.last_error_code = error_code
                row.updated_at = now
                exponent = max(0, claimed.attempt_count - 1)
                delay = min(
                    self._base_retry_seconds * (2**exponent),
                    self._max_retry_seconds,
                )
                row.available_at = now + timedelta(seconds=delay)

    @staticmethod
    def _finish_row(
        row: AuthVerificationResendCommand,
        *,
        now: datetime,
        status: Literal["completed", "dead_letter"],
        error_code: Literal[
            "attempts_exhausted",
            "expired",
            "invalid_payload",
            "processing_error",
        ]
        | None,
    ) -> None:
        row.status = status
        row.lease_expires_at = None
        row.finished_at = now
        row.last_error_code = error_code
        row.updated_at = now

    @staticmethod
    def _canonical_identifier(value: str) -> str | None:
        try:
            return canonicalize_email(value) if "@" in value else canonicalize_phone(value)
        except IdentifierError:
            return None


async def run_verification_resend_command_processor(
    processor: VerificationResendCommandProcessor,
    *,
    poll_interval_seconds: float,
    batch_limit: int = 25,
    cleanup_limit: int = 500,
) -> None:
    """Continuously drain and retain a bounded opaque resend-command queue."""
    if poll_interval_seconds <= 0:
        raise ValueError("Verification resend polling interval must be positive")
    while True:
        iteration = asyncio.create_task(processor.process_pending(limit=batch_limit))
        try:
            await asyncio.shield(iteration)
            await processor.cleanup_finished(limit=cleanup_limit)
        except asyncio.CancelledError:
            try:
                await iteration
            except Exception:
                logger.error("Verification resend processor iteration failed")
            raise
        except Exception:
            logger.error("Verification resend processor iteration failed")
        await asyncio.sleep(poll_interval_seconds)
