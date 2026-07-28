from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal, Self
from urllib.parse import urlsplit

from pydantic import Field, SecretStr, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

LOCAL_CSRF_SIGNING_KEY = "stayza-local-csrf-signing-key-only-change-outside-local"
LOCAL_PASSWORD_PEPPER = (  # Deliberately public local-only fixture.
    "stayza-local-password-pepper-only-change-outside-local"  # noqa: S105
)
LOCAL_VERIFICATION_TOKEN_PEPPER = (  # Deliberately public local-only fixture.
    "stayza-local-verification-token-pepper-only-change-outside-local"  # noqa: S105
)
LOCAL_SESSION_TOKEN_PEPPER = (  # Deliberately public local-only fixture.
    "stayza-local-session-token-pepper-only-change-outside-local"  # noqa: S105
)
LOCAL_RATE_LIMIT_PEPPER = (  # Deliberately public local-only fixture.
    "stayza-local-rate-limit-pepper-only-change-outside-local"  # noqa: S105
)
LOCAL_MFA_RECOVERY_PEPPER = (  # Deliberately public local-only fixture.
    "stayza-local-mfa-recovery-pepper-only-change-outside-local"  # noqa: S105
)
LOCAL_MFA_CHALLENGE_PEPPER = (  # Deliberately public local-only fixture.
    "stayza-local-mfa-challenge-pepper-only-change-outside-local"  # noqa: S105
)
LOCAL_JWT_KEY_ID = "stayza-local-2026-07"
LOCAL_JWT_PRIVATE_KEY_PATH = Path(".runtime/auth/ed25519-private.pem")
LOCAL_JWT_PUBLIC_KEY_PATH = Path(".runtime/auth/ed25519-public.pem")
LOCAL_MFA_KEY_ID = "stayza-local-mfa-2026-07"
LOCAL_MFA_KEY_PATH = Path(".runtime/auth/mfa-aes.key")
LOCAL_LEAD_KEY_ID = "stayza-local-leads-2026-07"
LOCAL_LEAD_KEY_PATH = Path(".runtime/leads/aes-gcm.key")
LOCAL_LEAD_LOOKUP_KEY_PATH = Path(".runtime/leads/lookup-hmac.key")
LOCAL_CORS_ORIGINS = (
    "http://localhost:3000",
    "http://localhost:3001",
    "http://localhost:3002",
)
LOCAL_LEAD_ALLOWED_HOSTS = ("localhost:8000", "127.0.0.1:8000", "test")


def normalize_origin(origin: str) -> str:
    parsed = urlsplit(origin)
    if (
        parsed.scheme not in {"http", "https"}
        or parsed.hostname is None
        or parsed.username is not None
        or parsed.password is not None
        or parsed.path
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("Origins must contain only an http(s) scheme, host, and optional port")
    return f"{parsed.scheme.lower()}://{parsed.netloc.lower()}"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "StayZa"
    app_env: Literal["local", "test", "staging", "production"] = "local"
    app_version: str = "0.0.0"
    cors_allowed_origins: tuple[str, ...] = LOCAL_CORS_ORIGINS
    csrf_signing_key: str = LOCAL_CSRF_SIGNING_KEY
    csrf_token_ttl_seconds: int = Field(default=3600, ge=300, le=86400)
    password_pepper: SecretStr = SecretStr(LOCAL_PASSWORD_PEPPER)
    verification_token_pepper: SecretStr = SecretStr(LOCAL_VERIFICATION_TOKEN_PEPPER)
    verification_token_ttl_seconds: int = Field(default=86400, ge=300, le=604800)
    verification_delivery_poll_interval_seconds: float = Field(
        default=5.0,
        ge=0.1,
        le=300.0,
    )
    verification_resend_command_ttl_seconds: int = Field(default=900, ge=60, le=86400)
    verification_resend_command_retention_seconds: int = Field(
        default=86400,
        ge=300,
        le=604800,
    )
    verification_resend_command_max_attempts: int = Field(default=8, ge=1, le=32)
    verification_resend_command_lease_seconds: int = Field(default=60, ge=10, le=600)
    session_token_pepper: SecretStr = SecretStr(LOCAL_SESSION_TOKEN_PEPPER)
    rate_limit_pepper: SecretStr = SecretStr(LOCAL_RATE_LIMIT_PEPPER)
    mfa_recovery_pepper: SecretStr = SecretStr(LOCAL_MFA_RECOVERY_PEPPER)
    mfa_challenge_pepper: SecretStr = SecretStr(LOCAL_MFA_CHALLENGE_PEPPER)
    mfa_active_key_id: str = LOCAL_MFA_KEY_ID
    mfa_key_paths: dict[str, Path] = Field(
        default_factory=lambda: {LOCAL_MFA_KEY_ID: LOCAL_MFA_KEY_PATH}
    )
    mfa_challenge_ttl_seconds: int = Field(default=300, ge=60, le=600)
    mfa_max_attempts: int = Field(default=5, ge=3, le=10)
    jwt_issuer: str = "https://api.stayza.ai"
    jwt_active_key_id: str = LOCAL_JWT_KEY_ID
    jwt_private_key_path: Path = LOCAL_JWT_PRIVATE_KEY_PATH
    jwt_public_keys: dict[str, Path] = Field(
        default_factory=lambda: {LOCAL_JWT_KEY_ID: LOCAL_JWT_PUBLIC_KEY_PATH}
    )
    jwt_leeway_seconds: int = Field(default=5, ge=0, le=30)
    access_token_ttl_seconds: int = Field(default=600, ge=300, le=900)
    refresh_idle_ttl_seconds: int = Field(default=86400, ge=900, le=604800)
    refresh_absolute_ttl_seconds: int = Field(default=604800, ge=3600, le=2592000)
    internal_refresh_absolute_ttl_seconds: int = Field(default=43200, ge=3600, le=86400)
    support_grant_max_ttl_seconds: int = Field(default=86400, ge=900, le=604800)
    password_reset_token_ttl_seconds: int = Field(default=3600, ge=300, le=86400)
    auth_rate_limit_requests: int = Field(default=10, ge=2, le=100)
    auth_rate_limit_window_seconds: int = Field(default=60, ge=10, le=3600)
    auth_failure_window_seconds: int = Field(default=900, ge=60, le=86400)
    auth_max_backoff_seconds: int = Field(default=32, ge=1, le=300)
    migration_database_url: str = (
        "postgresql+asyncpg://stayza_local:stayza-local-postgres-only@localhost:5432/stayza_local"
    )
    database_url: str = (
        "postgresql+asyncpg://stayza_app:stayza-local-app-only@localhost:5432/stayza_local"
    )
    redis_url: str = "redis://:stayza-local-redis-only@localhost:6379/0"
    provider_mode: Literal["simulated"] = "simulated"
    public_lead_intake_enabled: bool = False
    public_lead_operational_ready: bool = False
    public_lead_allowed_hosts: tuple[str, ...] = LOCAL_LEAD_ALLOWED_HOSTS
    public_lead_max_body_bytes: int = Field(default=8192, ge=1024, le=16384)
    public_lead_rate_limit_ip_requests: int = Field(default=5, ge=1, le=100)
    public_lead_rate_limit_contact_requests: int = Field(default=3, ge=1, le=50)
    public_lead_rate_limit_window_seconds: int = Field(default=3600, ge=60, le=86400)
    public_lead_monthly_submission_cap: int | None = Field(default=None, ge=1, le=100000)
    public_lead_retention_days: int | None = Field(default=None, ge=1, le=3650)
    public_lead_active_key_id: str = LOCAL_LEAD_KEY_ID
    public_lead_key_paths: dict[str, Path] = Field(
        default_factory=lambda: {LOCAL_LEAD_KEY_ID: LOCAL_LEAD_KEY_PATH}
    )
    public_lead_lookup_key_path: Path = LOCAL_LEAD_LOOKUP_KEY_PATH
    public_analytics_enabled: bool = False
    public_analytics_operational_ready: bool = False
    public_analytics_allowed_hosts: tuple[str, ...] = LOCAL_LEAD_ALLOWED_HOSTS
    public_analytics_max_body_bytes: int = Field(default=1024, ge=256, le=2048)
    public_analytics_rate_limit_requests: int = Field(default=60, ge=1, le=500)
    public_analytics_rate_limit_window_seconds: int = Field(
        default=3600,
        ge=60,
        le=86400,
    )
    public_analytics_monthly_event_cap: int | None = Field(
        default=None,
        ge=1,
        le=10000000,
    )
    public_analytics_retention_days: int | None = Field(default=None, ge=1, le=730)

    @field_validator("cors_allowed_origins")
    @classmethod
    def validate_cors_origins(cls, origins: tuple[str, ...]) -> tuple[str, ...]:
        if not origins:
            raise ValueError("At least one explicit CORS origin is required")
        normalized = tuple(normalize_origin(origin) for origin in origins)
        if "*" in origins or len(normalized) != len(set(normalized)):
            raise ValueError("CORS origins must be explicit and unique")
        return normalized

    @field_validator("csrf_signing_key")
    @classmethod
    def validate_csrf_signing_key(cls, signing_key: str) -> str:
        if len(signing_key.encode("utf-8")) < 32:
            raise ValueError("CSRF signing key must contain at least 32 bytes")
        return signing_key

    @field_validator(
        "password_pepper",
        "verification_token_pepper",
        "session_token_pepper",
        "rate_limit_pepper",
        "mfa_recovery_pepper",
        "mfa_challenge_pepper",
    )
    @classmethod
    def validate_pepper(cls, pepper: SecretStr) -> SecretStr:
        if len(pepper.get_secret_value().encode("utf-8")) < 32:
            raise ValueError("Authentication peppers must contain at least 32 bytes")
        return pepper

    @field_validator("public_lead_allowed_hosts", "public_analytics_allowed_hosts")
    @classmethod
    def validate_public_lead_hosts(cls, hosts: tuple[str, ...]) -> tuple[str, ...]:
        normalized = tuple(host.strip().lower() for host in hosts)
        if (
            not normalized
            or len(normalized) != len(set(normalized))
            or any(
                not host
                or host == "*"
                or "://" in host
                or "/" in host
                or "?" in host
                or "#" in host
                or "@" in host
                or any(ord(character) < 33 or ord(character) > 126 for character in host)
                for host in normalized
            )
        ):
            raise ValueError("Public lead hosts must be explicit, unique host values")
        return normalized

    @model_validator(mode="after")
    def validate_environment_security(self) -> Self:
        if self.public_lead_operational_ready and not self.public_lead_intake_enabled:
            raise ValueError("Operational lead readiness requires lead intake to be enabled")
        if self.public_analytics_operational_ready and not self.public_analytics_enabled:
            raise ValueError("Operational analytics readiness requires analytics to be enabled")
        if self.public_lead_intake_enabled and self.public_lead_operational_ready:
            if self.public_lead_retention_days is None:
                raise ValueError("Enabled lead intake requires an approved retention period")
            if self.public_lead_monthly_submission_cap is None:
                raise ValueError("Enabled lead intake requires a hard monthly submission cap")
            if self.public_lead_active_key_id not in self.public_lead_key_paths:
                raise ValueError("The active lead encryption key ID must be configured")
        if self.public_analytics_enabled and self.public_analytics_operational_ready:
            if self.public_analytics_monthly_event_cap is None:
                raise ValueError("Enabled analytics requires a hard monthly event cap")
            if self.public_analytics_retention_days is None:
                raise ValueError("Enabled analytics requires an approved retention period")
        if self.app_env in {"staging", "production"}:
            if self.csrf_signing_key == LOCAL_CSRF_SIGNING_KEY:
                raise ValueError("Non-local environments require a dedicated CSRF signing key")
            if self.password_pepper.get_secret_value() == LOCAL_PASSWORD_PEPPER:
                raise ValueError("Non-local environments require a dedicated password pepper")
            if self.verification_token_pepper.get_secret_value() == LOCAL_VERIFICATION_TOKEN_PEPPER:
                raise ValueError(
                    "Non-local environments require a dedicated verification token pepper"
                )
            if self.session_token_pepper.get_secret_value() == LOCAL_SESSION_TOKEN_PEPPER:
                raise ValueError("Non-local environments require a dedicated session token pepper")
            if self.rate_limit_pepper.get_secret_value() == LOCAL_RATE_LIMIT_PEPPER:
                raise ValueError("Non-local environments require a dedicated rate-limit pepper")
            if self.mfa_recovery_pepper.get_secret_value() == LOCAL_MFA_RECOVERY_PEPPER:
                raise ValueError("Non-local environments require a dedicated MFA recovery pepper")
            if self.mfa_challenge_pepper.get_secret_value() == LOCAL_MFA_CHALLENGE_PEPPER:
                raise ValueError("Non-local environments require a dedicated MFA challenge pepper")
            if self.mfa_active_key_id == LOCAL_MFA_KEY_ID:
                raise ValueError("Non-local environments require a dedicated MFA encryption key")
            if self.mfa_active_key_id not in self.mfa_key_paths:
                raise ValueError("The active MFA encryption key ID must be configured")
            if self.mfa_key_paths[self.mfa_active_key_id] == LOCAL_MFA_KEY_PATH:
                raise ValueError("Non-local environments cannot use the local MFA key file")
            if self.jwt_active_key_id == LOCAL_JWT_KEY_ID:
                raise ValueError("Non-local environments require a dedicated JWT signing key")
            if self.jwt_active_key_id not in self.jwt_public_keys:
                raise ValueError("The active JWT key ID must have a configured public key")
            if (
                self.jwt_private_key_path == LOCAL_JWT_PRIVATE_KEY_PATH
                or self.jwt_public_keys[self.jwt_active_key_id] == LOCAL_JWT_PUBLIC_KEY_PATH
            ):
                raise ValueError("Non-local environments cannot use local JWT key files")
            if any(not origin.startswith("https://") for origin in self.cors_allowed_origins):
                raise ValueError("Non-local CORS origins must use HTTPS")
            if self.public_lead_intake_enabled and self.public_lead_operational_ready:
                if self.public_lead_active_key_id == LOCAL_LEAD_KEY_ID:
                    raise ValueError(
                        "Non-local lead intake requires a dedicated lead encryption key"
                    )
                if (
                    self.public_lead_key_paths[self.public_lead_active_key_id]
                    == LOCAL_LEAD_KEY_PATH
                ):
                    raise ValueError("Non-local lead intake cannot use the local lead key file")
                if self.public_lead_lookup_key_path == LOCAL_LEAD_LOOKUP_KEY_PATH:
                    raise ValueError(
                        "Non-local lead intake cannot use the local lead lookup key file"
                    )
                if any(
                    host in LOCAL_LEAD_ALLOWED_HOSTS or host.startswith("localhost:")
                    for host in self.public_lead_allowed_hosts
                ):
                    raise ValueError("Non-local lead intake requires dedicated API hosts")
            if self.public_analytics_enabled and self.public_analytics_operational_ready:
                if any(
                    host in LOCAL_LEAD_ALLOWED_HOSTS or host.startswith("localhost:")
                    for host in self.public_analytics_allowed_hosts
                ):
                    raise ValueError("Non-local analytics requires dedicated API hosts")
        if self.refresh_idle_ttl_seconds > self.refresh_absolute_ttl_seconds:
            raise ValueError("Refresh idle expiry cannot exceed absolute expiry")
        if self.internal_refresh_absolute_ttl_seconds > self.refresh_absolute_ttl_seconds:
            raise ValueError("Internal session expiry cannot exceed the general absolute expiry")
        if self.mfa_active_key_id not in self.mfa_key_paths:
            raise ValueError("The active MFA encryption key ID must be configured")
        return self

    @property
    def public_lead_intake_ready(self) -> bool:
        return self.public_lead_intake_enabled and self.public_lead_operational_ready

    @property
    def public_analytics_ready(self) -> bool:
        return self.public_analytics_enabled and self.public_analytics_operational_ready

    @property
    def secure_cookies(self) -> bool:
        return self.app_env in {"staging", "production"}

    @property
    def csrf_cookie_name(self) -> str:
        return "__Host-stayza_csrf" if self.secure_cookies else "stayza_csrf"

    @property
    def csrf_binding_cookie_name(self) -> str:
        return "__Host-stayza_csrf_binding" if self.secure_cookies else "stayza_csrf_binding"

    @property
    def access_cookie_name(self) -> str:
        return "__Host-stayza_access" if self.secure_cookies else "stayza_access"

    @property
    def refresh_cookie_name(self) -> str:
        return "__Host-stayza_refresh" if self.secure_cookies else "stayza_refresh"

    @property
    def mfa_challenge_cookie_name(self) -> str:
        return "__Host-stayza_mfa_challenge" if self.secure_cookies else "stayza_mfa_challenge"


@lru_cache
def get_settings() -> Settings:
    return Settings()
