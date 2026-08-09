from __future__ import annotations

import re
from functools import lru_cache
from ipaddress import ip_address
from pathlib import Path, PurePosixPath
from typing import Literal, Self, cast
from urllib.parse import unquote, urlsplit

import tldextract
from email_validator import EmailNotValidError, validate_email
from pydantic import Field, SecretStr, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL, make_url
from sqlalchemy.exc import ArgumentError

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
LOCAL_MIGRATION_DATABASE_PASSWORD = "stayza-local-postgres-only"  # noqa: S105
LOCAL_RUNTIME_DATABASE_PASSWORD = "stayza-local-app-only"  # noqa: S105
LOCAL_REDIS_PASSWORD = "stayza-local-redis-only"  # noqa: S105 - public local fixture
LOCAL_REDIS_URL = f"redis://:{LOCAL_REDIS_PASSWORD}@localhost:6379/0"
DATABASE_AUTHORITY_OVERRIDE_KEYS = frozenset(
    {"database", "dbname", "host", "password", "port", "user", "username"}
)
DATABASE_TLS_QUERY_KEYS = frozenset({"direct_tls", "ssl", "sslmode", "sslrootcert"})
DatabaseProvider = Literal["local", "managed_postgresql", "supabase"]
DatabaseRuntimeConnectionMode = Literal["direct", "session_pooler", "transaction_pooler"]
SITE_DOMAIN_PATTERN = re.compile(
    r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
    r"(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)*"
)
PUBLIC_SUFFIX_EXTRACTOR = tldextract.TLDExtract(
    cache_dir=None,
    suffix_list_urls=(),
    include_psl_private_domains=True,
)


def _is_loopback_database_host(host: str | None) -> bool:
    if host is None:
        return False
    normalized = host.rstrip(".").lower()
    if normalized == "localhost" or normalized.endswith(".localhost"):
        return True
    try:
        address = ip_address(normalized)
        return address.is_loopback or address.is_unspecified
    except ValueError:
        return False


def _parse_nonlocal_database_url(*, label: str, value: str) -> URL:
    try:
        target = make_url(value)
    except (ArgumentError, TypeError, ValueError):
        raise ValueError(f"{label} database URL is invalid") from None

    if target.drivername != "postgresql+asyncpg":
        raise ValueError(f"{label} database URL must use postgresql+asyncpg")
    if (
        not target.username
        or not target.password
        or not target.host
        or target.port is None
        or not target.database
    ):
        raise ValueError(f"{label} database URL requires explicit connection fields")
    if _is_loopback_database_host(target.host):
        raise ValueError(f"{label} database URL requires a remote host")
    if target.password in {
        LOCAL_MIGRATION_DATABASE_PASSWORD,
        LOCAL_RUNTIME_DATABASE_PASSWORD,
    }:
        raise ValueError(f"{label} database URL requires dedicated credentials")

    query_keys = {key.lower() for key in target.query}
    if query_keys & DATABASE_AUTHORITY_OVERRIDE_KEYS:
        raise ValueError(f"{label} database URL cannot contain authority overrides")
    if query_keys & DATABASE_TLS_QUERY_KEYS:
        raise ValueError(
            f"{label} database URL cannot contain TLS options; use DATABASE_TLS_CA_PATH"
        )
    return target


def validate_nonlocal_redis_configuration(*, app_env: str, redis_url: str) -> None:
    """Require authenticated, certificate-verified Redis outside local/test."""
    if app_env not in {"staging", "production"}:
        return
    try:
        target = urlsplit(redis_url)
        host = target.hostname
        port = target.port
        password = target.password
    except ValueError:
        raise ValueError("Non-local Redis URL is invalid") from None

    if target.scheme != "rediss":
        raise ValueError("Non-local Redis requires TLS using rediss://")
    if host is None or port is None or _is_loopback_database_host(host):
        raise ValueError("Non-local Redis requires an explicit remote host and port")
    decoded_password = unquote(password) if password is not None else None
    if decoded_password is None or not decoded_password or decoded_password == LOCAL_REDIS_PASSWORD:
        raise ValueError("Non-local Redis requires dedicated authentication credentials")
    if target.path != "/0":
        raise ValueError("Non-local Redis must use the explicit non-authoritative database /0")
    if target.query or target.fragment:
        raise ValueError("Non-local Redis URL cannot override TLS or connection options")


def _endpoint(target: URL) -> tuple[str, int]:
    host = cast(str, target.host)
    port = cast(int, target.port)
    return host.rstrip(".").lower(), port


def _is_absolute_runtime_path(path: Path) -> bool:
    return path.is_absolute() or PurePosixPath(str(path).replace("\\", "/")).is_absolute()


def _validate_supabase_runtime_routing(
    *, runtime: URL, runtime_connection_mode: str, project_reference: str | None
) -> None:
    runtime_host = cast(str, runtime.host)
    runtime_username = cast(str, runtime.username)
    if not runtime_host.rstrip(".").lower().endswith(".pooler.supabase.com"):
        raise ValueError("Supabase runtime URL must use an approved pooler host")
    expected_runtime_port = 6543 if runtime_connection_mode == "transaction_pooler" else 5432
    if runtime.port != expected_runtime_port:
        raise ValueError(
            f"Supabase {runtime_connection_mode} runtime URL must use port {expected_runtime_port}"
        )

    runtime_match = re.fullmatch(r"stayza_app\.([a-z0-9]+)", runtime_username)
    if runtime_match is None:
        raise ValueError("Supabase pooler username must be stayza_app.<project-reference>")
    if project_reference is None:
        raise ValueError(
            "Supabase connections require the configured project reference "
            "(DATABASE_PROJECT_REFERENCE)"
        )
    if runtime_match.group(1) != project_reference:
        raise ValueError(
            "Supabase runtime URL must use the configured project reference "
            "(DATABASE_PROJECT_REFERENCE)"
        )


def _validate_supabase_migration_routing(*, migration: URL, project_reference: str | None) -> None:
    migration_host = cast(str, migration.host)
    migration_match = re.fullmatch(
        r"db\.([a-z0-9]+)\.supabase\.co",
        migration_host.rstrip(".").lower(),
    )
    if migration_match is None:
        raise ValueError("Supabase migration URL must use the project's direct database host")
    if migration.port != 5432:
        raise ValueError("Supabase migration URL must use direct port 5432")
    if project_reference is None:
        raise ValueError(
            "Supabase connections require the configured project reference "
            "(DATABASE_PROJECT_REFERENCE)"
        )
    if migration_match.group(1) != project_reference:
        raise ValueError(
            "Supabase migration URL must use the configured project reference "
            "(DATABASE_PROJECT_REFERENCE)"
        )


def _validate_nonlocal_database_prerequisites(
    *, app_env: str, database_provider: str, database_tls_ca_path: Path | None
) -> bool:
    if app_env not in {"staging", "production"}:
        return False
    if database_provider not in {"managed_postgresql", "supabase"}:
        raise ValueError("Non-local environments require a managed PostgreSQL provider")
    if database_tls_ca_path is None or not _is_absolute_runtime_path(database_tls_ca_path):
        raise ValueError("Non-local database connections require an absolute CA root path")
    return True


def validate_runtime_database_configuration(
    *,
    app_env: str,
    database_provider: str,
    runtime_connection_mode: str,
    database_url: str,
    database_tls_ca_path: Path | None,
    database_project_reference: str | None = None,
) -> None:
    """Validate only the database values available to the API runtime."""
    if not _validate_nonlocal_database_prerequisites(
        app_env=app_env,
        database_provider=database_provider,
        database_tls_ca_path=database_tls_ca_path,
    ):
        return
    if runtime_connection_mode not in {"session_pooler", "transaction_pooler"}:
        raise ValueError("Non-local environments require a pooled runtime database connection")

    runtime = _parse_nonlocal_database_url(label="Runtime", value=database_url)
    runtime_username = cast(str, runtime.username)
    if database_provider == "supabase":
        _validate_supabase_runtime_routing(
            runtime=runtime,
            runtime_connection_mode=runtime_connection_mode,
            project_reference=database_project_reference,
        )
    elif runtime_username != "stayza_app":
        raise ValueError("Runtime database URL must authenticate as stayza_app")

    if runtime_username.split(".", maxsplit=1)[0] != "stayza_app":
        raise ValueError("Runtime database URL must authenticate as stayza_app")
    if runtime_connection_mode == "transaction_pooler":
        prepared_cache = runtime.query.get("prepared_statement_cache_size")
        if prepared_cache != "0":
            raise ValueError(
                "Transaction pooler mode requires the SQLAlchemy prepared-statement cache "
                "to be disabled"
            )


def validate_migration_database_configuration(
    *,
    app_env: str,
    database_provider: str,
    migration_connection_mode: str,
    migration_database_url: str,
    database_tls_ca_path: Path | None,
    database_project_reference: str | None = None,
) -> None:
    """Validate only the database values available to the migration process."""
    if not _validate_nonlocal_database_prerequisites(
        app_env=app_env,
        database_provider=database_provider,
        database_tls_ca_path=database_tls_ca_path,
    ):
        return
    if migration_connection_mode != "direct":
        raise ValueError("Non-local migrations require a direct database connection")

    migration = _parse_nonlocal_database_url(label="Migration", value=migration_database_url)
    migration_username = cast(str, migration.username)
    if database_provider == "supabase":
        _validate_supabase_migration_routing(
            migration=migration,
            project_reference=database_project_reference,
        )
    if migration_username.split(".", maxsplit=1)[0] == "stayza_app":
        raise ValueError("Migration and runtime connections require separate database roles")


def validate_database_connection_configuration(
    *,
    app_env: str,
    database_provider: str,
    runtime_connection_mode: str,
    database_url: str,
    migration_database_url: str,
    database_tls_ca_path: Path | None,
    database_project_reference: str | None = None,
) -> None:
    """Controlled preflight that proves runtime and migration credentials are separate.

    API and migration processes intentionally never call this helper because neither process
    receives both credentials. Deployment automation may invoke it in an isolated preflight.
    """
    validate_runtime_database_configuration(
        app_env=app_env,
        database_provider=database_provider,
        runtime_connection_mode=runtime_connection_mode,
        database_url=database_url,
        database_tls_ca_path=database_tls_ca_path,
        database_project_reference=database_project_reference,
    )
    validate_migration_database_configuration(
        app_env=app_env,
        database_provider=database_provider,
        migration_connection_mode="direct",
        migration_database_url=migration_database_url,
        database_tls_ca_path=database_tls_ca_path,
        database_project_reference=database_project_reference,
    )
    if app_env not in {"staging", "production"}:
        return

    runtime = _parse_nonlocal_database_url(label="Runtime", value=database_url)
    migration = _parse_nonlocal_database_url(label="Migration", value=migration_database_url)
    runtime_username = cast(str, runtime.username)
    migration_username = cast(str, migration.username)

    runtime_role = runtime_username.split(".", maxsplit=1)[0]
    migration_role = migration_username.split(".", maxsplit=1)[0]
    if runtime_role != "stayza_app":
        raise ValueError("Runtime database URL must authenticate as stayza_app")
    if migration_role == runtime_role:
        raise ValueError("Migration and runtime connections require separate database roles")
    if runtime.password == migration.password:
        raise ValueError("Migration and runtime connections require separate database secrets")
    if _endpoint(runtime) == _endpoint(migration):
        raise ValueError("Migration and runtime connections require separate database endpoints")
    if runtime.database != migration.database:
        raise ValueError("Migration and runtime connections must target the same database")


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


def normalize_site_domain(domain: str) -> str:
    candidate = domain.strip().rstrip(".").lower()
    try:
        normalized = candidate.encode("idna").decode("ascii")
    except UnicodeError:
        raise ValueError("Browser cookie site domain is invalid") from None
    if not normalized or len(normalized) > 253 or SITE_DOMAIN_PATTERN.fullmatch(normalized) is None:
        raise ValueError("Browser cookie site domain is invalid")
    return normalized


def origin_belongs_to_site(origin: str, site_domain: str) -> bool:
    hostname = urlsplit(origin).hostname
    if hostname is None:
        return False
    normalized = hostname.rstrip(".").lower()
    return normalized == site_domain or normalized.endswith(f".{site_domain}")


def registrable_site_domain(domain: str) -> str:
    extracted = PUBLIC_SUFFIX_EXTRACTOR(domain)
    if not extracted.domain or not extracted.suffix:
        raise ValueError("Browser cookie site domain must be below a registrable public suffix")
    return extracted.top_domain_under_public_suffix


def normalize_database_project_reference(reference: str | None) -> str | None:
    if reference is None:
        return None
    normalized = reference.strip().lower()
    if re.fullmatch(r"[a-z0-9]+", normalized) is None:
        raise ValueError(
            "Database project reference must contain only lowercase letters and digits"
        )
    return normalized


class MigrationSettings(BaseSettings):
    """Minimal settings contract for the isolated migration process.

    This class intentionally excludes the runtime database credential and all application
    signing, encryption, notification, and session secrets.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        hide_input_in_errors=True,
    )

    app_env: Literal["local", "test", "staging", "production"] = "local"
    migration_database_url: str = (
        "postgresql+asyncpg://stayza_local:"
        f"{LOCAL_MIGRATION_DATABASE_PASSWORD}@localhost:5432/stayza_local"
    )
    database_provider: DatabaseProvider = "local"
    database_migration_connection_mode: Literal["direct"] = "direct"
    database_tls_ca_path: Path | None = None
    database_project_reference: str | None = None

    @field_validator("database_project_reference")
    @classmethod
    def validate_database_project_reference(cls, reference: str | None) -> str | None:
        return normalize_database_project_reference(reference)

    @model_validator(mode="after")
    def validate_migration_security(self) -> Self:
        validate_migration_database_configuration(
            app_env=self.app_env,
            database_provider=self.database_provider,
            migration_connection_mode=self.database_migration_connection_mode,
            migration_database_url=self.migration_database_url,
            database_tls_ca_path=self.database_tls_ca_path,
            database_project_reference=self.database_project_reference,
        )
        return self


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        hide_input_in_errors=True,
    )

    app_name: str = "StayZa"
    app_env: Literal["local", "test", "staging", "production"] = "local"
    app_version: str = "0.0.0"
    public_marketing_url: str = "http://localhost:3000"
    public_hotel_url: str = "http://localhost:3001"
    public_admin_url: str = "http://localhost:3002"
    public_api_url: str = "http://localhost:8000"
    browser_cookie_site_domain: str = "localhost"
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
    auth_email_enabled: bool = False
    auth_email_operational_ready: bool = False
    auth_email_provider: Literal["simulated", "resend"] = "simulated"
    auth_email_resend_api_key: SecretStr | None = None
    auth_email_from_address: str | None = None
    auth_email_from_name: str = "StayZa"
    auth_email_reply_to_address: str | None = None
    auth_email_timeout_seconds: float = Field(default=8.0, ge=1.0, le=30.0)
    database_url: str = (
        "postgresql+asyncpg://stayza_app:"
        f"{LOCAL_RUNTIME_DATABASE_PASSWORD}@localhost:5432/stayza_local"
    )
    database_provider: DatabaseProvider = "local"
    database_runtime_connection_mode: DatabaseRuntimeConnectionMode = "direct"
    database_tls_ca_path: Path | None = None
    database_project_reference: str | None = None
    redis_url: str = LOCAL_REDIS_URL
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

    @field_validator(
        "public_marketing_url",
        "public_hotel_url",
        "public_admin_url",
        "public_api_url",
    )
    @classmethod
    def validate_public_application_url(cls, origin: str) -> str:
        return normalize_origin(origin)

    @field_validator("browser_cookie_site_domain")
    @classmethod
    def validate_browser_cookie_site_domain(cls, domain: str) -> str:
        return normalize_site_domain(domain)

    @field_validator("auth_email_resend_api_key", mode="before")
    @classmethod
    def validate_auth_email_api_key(
        cls,
        api_key: SecretStr | str | None,
    ) -> SecretStr | None:
        if api_key is None:
            return None
        value = api_key.get_secret_value() if isinstance(api_key, SecretStr) else api_key
        if not value.strip():
            return None
        if (
            not value.startswith("re_")
            or len(value) < 20
            or any(character.isspace() or ord(character) < 32 for character in value)
        ):
            raise ValueError("Resend API key configuration is invalid")
        return SecretStr(value)

    @field_validator(
        "auth_email_from_address",
        "auth_email_reply_to_address",
        mode="before",
    )
    @classmethod
    def validate_auth_email_address(cls, address: str | None) -> str | None:
        if address is None:
            return None
        if not address.strip():
            return None
        try:
            return validate_email(address, check_deliverability=False).normalized
        except EmailNotValidError as error:
            raise ValueError("Authentication email address is invalid") from error

    @field_validator("auth_email_from_name")
    @classmethod
    def validate_auth_email_from_name(cls, value: str) -> str:
        normalized = value.strip()
        if (
            not normalized
            or len(normalized) > 80
            or any(ord(character) < 32 or ord(character) == 127 for character in normalized)
        ):
            raise ValueError("Authentication email sender name is invalid")
        return normalized

    @field_validator("database_project_reference")
    @classmethod
    def validate_database_project_reference(cls, reference: str | None) -> str | None:
        return normalize_database_project_reference(reference)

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
        public_origins = (
            self.public_marketing_url,
            self.public_hotel_url,
            self.public_admin_url,
        )
        if len(set(public_origins)) != len(public_origins):
            raise ValueError("Marketing, hotel, and admin URLs must use distinct origins")
        if self.public_api_url in public_origins:
            raise ValueError("The public API URL must use a distinct origin")
        if self.auth_email_operational_ready and not self.auth_email_enabled:
            raise ValueError("Operational authentication email requires email to be enabled")
        if self.auth_email_enabled and not self.auth_email_operational_ready:
            raise ValueError(
                "Enabled authentication email requires an explicit operational-readiness decision"
            )
        if self.auth_email_provider == "resend":
            if self.auth_email_resend_api_key is None:
                raise ValueError("Resend authentication email requires an API key")
            if self.auth_email_from_address is None:
                raise ValueError("Resend authentication email requires a from address")
        elif self.auth_email_enabled or self.auth_email_operational_ready:
            raise ValueError("Operational authentication email cannot use the simulator")
        if self.app_env in {"local", "test"} and (
            self.auth_email_enabled or self.auth_email_operational_ready
        ):
            raise ValueError("Local and test environments must use the non-delivery simulator")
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
            browser_endpoints = (*public_origins, self.public_api_url)
            if any(not origin.startswith("https://") for origin in browser_endpoints):
                raise ValueError("Non-local public application and API URLs must use HTTPS")
            try:
                site_is_ip = bool(ip_address(self.browser_cookie_site_domain))
            except ValueError:
                site_is_ip = False
            if (
                self.browser_cookie_site_domain == "localhost"
                or "." not in self.browser_cookie_site_domain
                or site_is_ip
            ):
                raise ValueError(
                    "Non-local browser cookie site domain must be an explicit owned domain"
                )
            registrable_domain = registrable_site_domain(self.browser_cookie_site_domain)
            if any(
                not origin_belongs_to_site(origin, self.browser_cookie_site_domain)
                for origin in browser_endpoints
            ):
                raise ValueError(
                    "Browser applications and API must share the configured schemeful site"
                )
            if any(
                registrable_site_domain(cast(str, urlsplit(origin).hostname)) != registrable_domain
                for origin in browser_endpoints
            ):
                raise ValueError("Browser applications and API must share one registrable site")
            if any(origin not in self.cors_allowed_origins for origin in public_origins):
                raise ValueError("Non-local public application URLs must be explicit CORS origins")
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
            validate_runtime_database_configuration(
                app_env=self.app_env,
                database_provider=self.database_provider,
                runtime_connection_mode=self.database_runtime_connection_mode,
                database_url=self.database_url,
                database_tls_ca_path=self.database_tls_ca_path,
                database_project_reference=self.database_project_reference,
            )
            validate_nonlocal_redis_configuration(
                app_env=self.app_env,
                redis_url=self.redis_url,
            )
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


@lru_cache
def get_migration_settings() -> MigrationSettings:
    return MigrationSettings()
