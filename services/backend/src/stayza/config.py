from __future__ import annotations

from functools import lru_cache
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
LOCAL_CORS_ORIGINS = (
    "http://localhost:3000",
    "http://localhost:3001",
    "http://localhost:3002",
)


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
    migration_database_url: str = (
        "postgresql+asyncpg://stayza_local:stayza-local-postgres-only@localhost:5432/stayza_local"
    )
    database_url: str = (
        "postgresql+asyncpg://stayza_app:stayza-local-app-only@localhost:5432/stayza_local"
    )
    redis_url: str = "redis://:stayza-local-redis-only@localhost:6379/0"
    provider_mode: Literal["simulated"] = "simulated"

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

    @field_validator("password_pepper", "verification_token_pepper")
    @classmethod
    def validate_pepper(cls, pepper: SecretStr) -> SecretStr:
        if len(pepper.get_secret_value().encode("utf-8")) < 32:
            raise ValueError("Authentication peppers must contain at least 32 bytes")
        return pepper

    @model_validator(mode="after")
    def validate_environment_security(self) -> Self:
        if self.app_env in {"staging", "production"}:
            if self.csrf_signing_key == LOCAL_CSRF_SIGNING_KEY:
                raise ValueError("Non-local environments require a dedicated CSRF signing key")
            if self.password_pepper.get_secret_value() == LOCAL_PASSWORD_PEPPER:
                raise ValueError("Non-local environments require a dedicated password pepper")
            if self.verification_token_pepper.get_secret_value() == LOCAL_VERIFICATION_TOKEN_PEPPER:
                raise ValueError(
                    "Non-local environments require a dedicated verification token pepper"
                )
            if any(not origin.startswith("https://") for origin in self.cors_allowed_origins):
                raise ValueError("Non-local CORS origins must use HTTPS")
        return self

    @property
    def secure_cookies(self) -> bool:
        return self.app_env in {"staging", "production"}

    @property
    def csrf_cookie_name(self) -> str:
        return "__Host-stayza_csrf" if self.secure_cookies else "stayza_csrf"

    @property
    def csrf_binding_cookie_name(self) -> str:
        return "__Host-stayza_csrf_binding" if self.secure_cookies else "stayza_csrf_binding"


@lru_cache
def get_settings() -> Settings:
    return Settings()
