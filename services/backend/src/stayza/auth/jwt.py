from __future__ import annotations

import hmac
import os
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Literal, cast

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

from stayza.config import Settings

JWT_ALGORITHM = "EdDSA"
JWT_TYPE = "JWT"
REQUIRED_CLAIMS = ("aud", "exp", "iat", "iss", "jti", "nbf", "sid", "sub")
Audience = Literal["app", "admin"]


class JwtValidationError(ValueError):
    """Raised when an access token fails the complete StayZa validation contract."""


@dataclass(frozen=True, slots=True)
class AccessTokenClaims:
    user_id: uuid.UUID
    session_id: uuid.UUID
    token_id: uuid.UUID
    audience: Audience
    issued_at: datetime
    expires_at: datetime


class JwtService:
    def __init__(
        self,
        *,
        private_key_pem: bytes,
        public_keys: dict[str, bytes],
        active_key_id: str,
        issuer: str,
        access_ttl: timedelta,
        leeway: timedelta,
    ) -> None:
        if active_key_id not in public_keys or not active_key_id or len(active_key_id) > 64:
            raise ValueError("The active JWT key ID must have a configured public key")
        if access_ttl <= timedelta(0) or leeway < timedelta(0):
            raise ValueError("JWT lifetimes must be positive")
        loaded_private_key = serialization.load_pem_private_key(private_key_pem, password=None)
        if not isinstance(loaded_private_key, Ed25519PrivateKey):
            raise ValueError("The JWT signing key must be an Ed25519 private key")
        loaded_public_keys: dict[str, Ed25519PublicKey] = {}
        for key_id, public_key in public_keys.items():
            loaded_public_key = serialization.load_pem_public_key(public_key)
            if not isinstance(loaded_public_key, Ed25519PublicKey):
                raise ValueError(f"JWT public key {key_id!r} must be an Ed25519 public key")
            loaded_public_keys[key_id] = loaded_public_key
        derived_active_public = loaded_private_key.public_key().public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )
        configured_active_public = loaded_public_keys[active_key_id].public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )
        if not hmac.compare_digest(derived_active_public, configured_active_public):
            raise ValueError("The active JWT public key must match the signing private key")
        self._private_key = private_key_pem
        self._public_keys = dict(public_keys)
        self._active_key_id = active_key_id
        self._issuer = issuer
        self._access_ttl = access_ttl
        self._leeway = leeway

    def issue_access_token(
        self,
        *,
        user_id: uuid.UUID,
        session_id: uuid.UUID,
        audience: Audience,
        now: datetime | None = None,
    ) -> str:
        issued_at = (now or datetime.now(UTC)).astimezone(UTC).replace(microsecond=0)
        expires_at = issued_at + self._access_ttl
        payload = {
            "aud": audience,
            "exp": int(expires_at.timestamp()),
            "iat": int(issued_at.timestamp()),
            "iss": self._issuer,
            "jti": str(uuid.uuid4()),
            "nbf": int(issued_at.timestamp()),
            "sid": str(session_id),
            "sub": str(user_id),
        }
        return jwt.encode(
            payload,
            self._private_key,
            algorithm=JWT_ALGORITHM,
            headers={"kid": self._active_key_id, "typ": JWT_TYPE},
        )

    def decode_access_token(
        self,
        token: str,
        *,
        audience: Audience,
        now: datetime | None = None,
    ) -> AccessTokenClaims:
        if not token or len(token) > 4096:
            raise JwtValidationError("Access token is malformed")
        try:
            header = jwt.get_unverified_header(token)
            if header.get("alg") != JWT_ALGORITHM or header.get("typ") != JWT_TYPE:
                raise JwtValidationError("Access token header is invalid")
            key_id = header.get("kid")
            if not isinstance(key_id, str) or key_id not in self._public_keys:
                raise JwtValidationError("Access token key is unknown")
            payload = jwt.decode(
                token,
                self._public_keys[key_id],
                algorithms=[JWT_ALGORITHM],
                audience=audience,
                issuer=self._issuer,
                options={
                    "require": list(REQUIRED_CLAIMS),
                    "verify_exp": False,
                    "verify_iat": False,
                    "verify_nbf": False,
                },
            )
            issued_at = _numeric_date(payload["iat"])
            not_before = _numeric_date(payload["nbf"])
            expires_at = _numeric_date(payload["exp"])
            current = (now or datetime.now(UTC)).astimezone(UTC)
            if issued_at > current + self._leeway or not_before > current + self._leeway:
                raise JwtValidationError("Access token is not active")
            if expires_at <= current - self._leeway:
                raise JwtValidationError("Access token has expired")
            if expires_at <= issued_at or expires_at - issued_at > self._access_ttl + self._leeway:
                raise JwtValidationError("Access token lifetime is invalid")
            token_audience = payload["aud"]
            if token_audience not in {"app", "admin"}:
                raise JwtValidationError("Access token audience is invalid")
            return AccessTokenClaims(
                user_id=uuid.UUID(str(payload["sub"])),
                session_id=uuid.UUID(str(payload["sid"])),
                token_id=uuid.UUID(str(payload["jti"])),
                audience=cast(Audience, token_audience),
                issued_at=issued_at,
                expires_at=expires_at,
            )
        except JwtValidationError:
            raise
        except (KeyError, TypeError, ValueError, jwt.PyJWTError) as error:
            raise JwtValidationError("Access token validation failed") from error


def _numeric_date(value: object) -> datetime:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise JwtValidationError("Access token time claim is invalid")
    return datetime.fromtimestamp(value, tz=UTC)


def generate_ed25519_key_files(private_path: Path, public_path: Path) -> None:
    """Create one local-only keypair without printing or overwriting key material."""
    if private_path.exists() and public_path.exists():
        return
    if private_path.exists() != public_path.exists():
        raise ValueError("Local JWT keypair is incomplete; remove both files and regenerate")
    private_path.parent.mkdir(parents=True, exist_ok=True)
    public_path.parent.mkdir(parents=True, exist_ok=True)
    private_key = Ed25519PrivateKey.generate()
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    public_pem = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    private_fd = os.open(private_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(private_fd, "wb") as private_file:
            private_file.write(private_pem)
        public_fd = os.open(public_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
        with os.fdopen(public_fd, "wb") as public_file:
            public_file.write(public_pem)
    except Exception:
        private_path.unlink(missing_ok=True)
        public_path.unlink(missing_ok=True)
        raise
    private_path.chmod(0o600)


def jwt_service_from_settings(settings: Settings) -> JwtService:
    private_path = settings.jwt_private_key_path
    active_public_path = settings.jwt_public_keys.get(settings.jwt_active_key_id)
    if active_public_path is None:
        raise ValueError("The active JWT public key is not configured")
    if settings.app_env in {"local", "test"}:
        generate_ed25519_key_files(private_path, active_public_path)
    if not private_path.is_file() or any(
        not path.is_file() for path in settings.jwt_public_keys.values()
    ):
        raise ValueError("Configured JWT key files are unavailable")
    return JwtService(
        private_key_pem=private_path.read_bytes(),
        public_keys={
            key_id: path.read_bytes() for key_id, path in settings.jwt_public_keys.items()
        },
        active_key_id=settings.jwt_active_key_id,
        issuer=settings.jwt_issuer,
        access_ttl=timedelta(seconds=settings.access_token_ttl_seconds),
        leeway=timedelta(seconds=settings.jwt_leeway_seconds),
    )
