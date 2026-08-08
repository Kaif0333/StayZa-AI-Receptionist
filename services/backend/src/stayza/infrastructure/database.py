from __future__ import annotations

import ssl
from ipaddress import ip_address
from pathlib import Path
from time import perf_counter
from typing import Literal
from urllib.parse import urlsplit

from sqlalchemy import text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import ArgumentError
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from sqlalchemy.pool import NullPool

from stayza.health.models import CheckStatus

LOCAL_MIGRATION_TARGET_ERROR = (
    "Destructive migration checks require APP_ENV=local and a postgresql+asyncpg "
    "stayza_local database on a loopback host using the stayza_local role."
)
LOCAL_AUTH_TOOLING_TARGET_ERROR = (
    "Local authentication tooling requires APP_ENV=local, loopback stayza_local PostgreSQL "
    "targets on port 5432 with approved roles, and Redis database 0 on loopback port 6379."
)
RUNTIME_DATABASE_ROLE_ERROR = (
    "Runtime database startup requires the stayza_app LOGIN role with "
    "NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION "
    "NOBYPASSRLS, unchanged session identity, no inbound or outbound role "
    "memberships, no database-object ownership, and only the explicit "
    "non-grantable application privilege allowlist."
)
TRANSACTION_POOLER_CONFIGURATION_ERROR = (
    "Transaction pooler mode requires prepared_statement_cache_size=0."
)
DATABASE_TLS_CONFIGURATION_ERROR = (
    "Verified database TLS requires a readable, valid CA certificate."
)
RuntimeDatabaseConnectionMode = Literal["direct", "session_pooler", "transaction_pooler"]
RUNTIME_DATABASE_ROLE_ATTESTATION_SQL = """
WITH runtime_role AS (
    SELECT * FROM pg_roles WHERE rolname = current_user
), current_database_record AS (
    SELECT oid FROM pg_database WHERE datname = current_database()
), allowed_relation_privileges AS (
    SELECT manifest.object_name, expanded.privilege_type
    FROM (
        VALUES
            ('audit_events', ARRAY['SELECT']::text[]),
            ('auth_verification_outbox', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            (
                'auth_verification_resend_commands',
                ARRAY['SELECT', 'INSERT', 'UPDATE', 'DELETE']::text[]
            ),
            ('business_lead_admin_events', ARRAY['SELECT', 'INSERT']::text[]),
            (
                'business_lead_submissions',
                ARRAY['SELECT', 'INSERT', 'DELETE']::text[]
            ),
            ('business_leads', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            ('membership_invitations', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            ('membership_roles', ARRAY['SELECT', 'INSERT', 'DELETE']::text[]),
            ('memberships', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            ('mfa_methods', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            ('organizations', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            ('password_reset_tokens', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            ('permissions', ARRAY['SELECT']::text[]),
            ('platform_metadata', ARRAY['SELECT']::text[]),
            ('properties', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            (
                'public_marketing_metrics',
                ARRAY['SELECT', 'INSERT', 'UPDATE', 'DELETE']::text[]
            ),
            ('role_permissions', ARRAY['SELECT']::text[]),
            ('roles', ARRAY['SELECT']::text[]),
            ('sessions', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            ('support_access_grants', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            (
                'support_grant_permissions',
                ARRAY['SELECT', 'INSERT', 'DELETE']::text[]
            ),
            ('users', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[]),
            ('verification_tokens', ARRAY['SELECT', 'INSERT', 'UPDATE']::text[])
    ) AS manifest(object_name, privileges)
    CROSS JOIN LATERAL unnest(manifest.privileges) AS expanded(privilege_type)
), allowed_routine_privileges(object_name, object_signature, privilege_type) AS (
    VALUES
        ('active_membership_id', 'uuid', 'EXECUTE'),
        ('active_membership_organization_id', 'uuid', 'EXECUTE'),
        ('active_organization_memberships', 'uuid, integer', 'EXECUTE'),
        ('active_property_organization_id', 'uuid', 'EXECUTE'),
        (
            'append_audit_event',
            concat(
                'uuid, uuid, text, uuid, text, text, uuid, text, text, ',
                'jsonb, jsonb, text, text, text, text'
            ),
            'EXECUTE'
        ),
        ('is_business_lead_admin', 'uuid', 'EXECUTE'),
        ('is_internal_identity', 'uuid', 'EXECUTE'),
        ('is_support_access_identity', 'uuid', 'EXECUTE'),
        ('pending_membership_invitation_id', 'uuid, bytea', 'EXECUTE'),
        ('pending_membership_invitation_identity', 'uuid, bytea', 'EXECUTE'),
        ('support_grant_candidate_scope', 'uuid, uuid', 'EXECUTE'),
        ('tenant_support_grant_organization_id', 'uuid', 'EXECUTE')
), direct_privileges AS (
    SELECT 'database'::text AS object_kind, NULL::text AS schema_name,
           current_database() AS object_name, NULL::text AS object_signature,
           NULL::"char" AS relation_kind, privilege.privilege_type,
           privilege.is_grantable
    FROM runtime_role AS role
    JOIN pg_database AS object ON object.datname = current_database()
    CROSS JOIN LATERAL aclexplode(object.datacl) AS privilege
    WHERE privilege.grantee = role.oid

    UNION ALL

    SELECT 'schema', object.nspname, object.nspname, NULL::text,
           NULL::"char", privilege.privilege_type, privilege.is_grantable
    FROM runtime_role AS role
    CROSS JOIN pg_namespace AS object
    CROSS JOIN LATERAL aclexplode(object.nspacl) AS privilege
    WHERE privilege.grantee = role.oid

    UNION ALL

    SELECT 'relation', namespace.nspname, object.relname, NULL::text,
           object.relkind, privilege.privilege_type, privilege.is_grantable
    FROM runtime_role AS role
    CROSS JOIN pg_class AS object
    JOIN pg_namespace AS namespace ON namespace.oid = object.relnamespace
    CROSS JOIN LATERAL aclexplode(object.relacl) AS privilege
    WHERE privilege.grantee = role.oid

    UNION ALL

    SELECT 'column', namespace.nspname, object.relname, column_definition.attname,
           object.relkind, privilege.privilege_type, privilege.is_grantable
    FROM runtime_role AS role
    CROSS JOIN pg_attribute AS column_definition
    JOIN pg_class AS object ON object.oid = column_definition.attrelid
    JOIN pg_namespace AS namespace ON namespace.oid = object.relnamespace
    CROSS JOIN LATERAL aclexplode(column_definition.attacl) AS privilege
    WHERE privilege.grantee = role.oid
      AND column_definition.attnum > 0
      AND NOT column_definition.attisdropped

    UNION ALL

    SELECT 'routine', namespace.nspname, object.proname,
           oidvectortypes(object.proargtypes), object.prokind,
           privilege.privilege_type, privilege.is_grantable
    FROM runtime_role AS role
    CROSS JOIN pg_proc AS object
    JOIN pg_namespace AS namespace ON namespace.oid = object.pronamespace
    CROSS JOIN LATERAL aclexplode(object.proacl) AS privilege
    WHERE privilege.grantee = role.oid

    UNION ALL

    SELECT 'type', namespace.nspname, object.typname, NULL::text,
           NULL::"char", privilege.privilege_type, privilege.is_grantable
    FROM runtime_role AS role
    CROSS JOIN pg_type AS object
    JOIN pg_namespace AS namespace ON namespace.oid = object.typnamespace
    CROSS JOIN LATERAL aclexplode(object.typacl) AS privilege
    WHERE privilege.grantee = role.oid
)
SELECT role.rolname, session_user = current_user,
       role.rolcanlogin, role.rolsuper, role.rolcreatedb, role.rolcreaterole,
       role.rolinherit, role.rolreplication, role.rolbypassrls,
       NOT EXISTS (
           SELECT 1 FROM pg_auth_members AS membership
           WHERE membership.member = role.oid OR membership.roleid = role.oid
       ) AS has_no_role_memberships,
       NOT EXISTS (
           SELECT 1 FROM pg_shdepend AS ownership
           WHERE ownership.refclassid = 'pg_authid'::regclass
             AND ownership.refobjid = role.oid
             AND ownership.deptype = 'o'
       ) AS owns_no_database_objects,
       (
           NOT has_database_privilege(role.oid, current_database(), 'CREATE')
           AND NOT has_database_privilege(role.oid, current_database(), 'TEMPORARY')
           AND NOT EXISTS (
               SELECT 1 FROM pg_namespace AS namespace
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND has_schema_privilege(role.oid, namespace.oid, 'CREATE')
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_class AS object
               JOIN pg_namespace AS namespace ON namespace.oid = object.relnamespace
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND object.relkind IN ('r', 'p', 'f')
                 AND (
                     has_table_privilege(role.oid, object.oid, 'TRUNCATE')
                     OR has_table_privilege(role.oid, object.oid, 'REFERENCES')
                     OR has_table_privilege(role.oid, object.oid, 'TRIGGER')
                 )
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_attribute AS column_definition
               JOIN pg_class AS object ON object.oid = column_definition.attrelid
               JOIN pg_namespace AS namespace ON namespace.oid = object.relnamespace
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND column_definition.attnum > 0
                 AND NOT column_definition.attisdropped
                 AND has_column_privilege(
                     role.oid, object.oid, column_definition.attnum, 'REFERENCES'
                 )
           )
           AND NOT EXISTS (
               SELECT 1 FROM direct_privileges AS privilege
               WHERE privilege.is_grantable
                  OR (
                      privilege.object_kind <> 'database'
                      AND privilege.schema_name IS DISTINCT FROM 'public'
                  )
                  OR CASE privilege.object_kind
                       WHEN 'database' THEN NOT (
                           privilege.object_name = current_database()
                           AND privilege.privilege_type = 'CONNECT'
                       )
                       WHEN 'schema' THEN NOT (
                           privilege.object_name = 'public'
                           AND privilege.privilege_type = 'USAGE'
                       )
                       WHEN 'relation' THEN NOT EXISTS (
                           SELECT 1
                           FROM allowed_relation_privileges AS allowed
                           WHERE allowed.object_name = privilege.object_name
                             AND allowed.privilege_type = privilege.privilege_type
                             AND privilege.relation_kind = 'r'
                       )
                       WHEN 'routine' THEN NOT EXISTS (
                           SELECT 1
                           FROM allowed_routine_privileges AS allowed
                           WHERE allowed.object_name = privilege.object_name
                             AND allowed.object_signature = privilege.object_signature
                             AND allowed.privilege_type = privilege.privilege_type
                             AND privilege.relation_kind = 'f'
                       )
                       WHEN 'column' THEN TRUE
                       WHEN 'type' THEN TRUE
                       ELSE TRUE
                     END
           )
           AND EXISTS (
               SELECT 1 FROM direct_privileges AS privilege
               WHERE privilege.object_kind = 'database'
                 AND privilege.object_name = current_database()
                 AND privilege.privilege_type = 'CONNECT'
                 AND NOT privilege.is_grantable
           )
           AND EXISTS (
               SELECT 1 FROM direct_privileges AS privilege
               WHERE privilege.object_kind = 'schema'
                 AND privilege.object_name = 'public'
                 AND privilege.privilege_type = 'USAGE'
                 AND NOT privilege.is_grantable
           )
           AND NOT EXISTS (
               SELECT 1
               FROM allowed_relation_privileges AS allowed
               WHERE NOT EXISTS (
                   SELECT 1 FROM direct_privileges AS privilege
                   WHERE privilege.object_kind = 'relation'
                     AND privilege.schema_name = 'public'
                     AND privilege.object_name = allowed.object_name
                     AND privilege.privilege_type = allowed.privilege_type
                     AND privilege.relation_kind = 'r'
                     AND NOT privilege.is_grantable
               )
           )
           AND NOT EXISTS (
               SELECT 1
               FROM allowed_routine_privileges AS allowed
               WHERE NOT EXISTS (
                   SELECT 1 FROM direct_privileges AS privilege
                   WHERE privilege.object_kind = 'routine'
                     AND privilege.schema_name = 'public'
                     AND privilege.object_name = allowed.object_name
                     AND privilege.object_signature = allowed.object_signature
                     AND privilege.privilege_type = allowed.privilege_type
                     AND privilege.relation_kind = 'f'
                     AND NOT privilege.is_grantable
               )
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_class AS object
               JOIN pg_namespace AS namespace ON namespace.oid = object.relnamespace
               CROSS JOIN (
                   VALUES
                       ('SELECT'::text), ('INSERT'::text), ('UPDATE'::text),
                       ('DELETE'::text), ('TRUNCATE'::text), ('REFERENCES'::text),
                       ('TRIGGER'::text)
               ) AS candidate(privilege_type)
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND has_schema_privilege(role.oid, namespace.oid, 'USAGE')
                 AND object.relkind IN ('r', 'p', 'v', 'm', 'f')
                 AND has_table_privilege(
                     role.oid, object.oid, candidate.privilege_type
                 )
                 AND NOT EXISTS (
                     SELECT 1
                     FROM allowed_relation_privileges AS allowed
                     WHERE namespace.nspname = 'public'
                       AND allowed.object_name = object.relname
                       AND allowed.privilege_type = candidate.privilege_type
                 )
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_class AS object
               JOIN pg_namespace AS namespace ON namespace.oid = object.relnamespace
               CROSS JOIN (
                   VALUES ('SELECT'::text), ('UPDATE'::text), ('USAGE'::text)
               ) AS candidate(privilege_type)
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND has_schema_privilege(role.oid, namespace.oid, 'USAGE')
                 AND object.relkind = 'S'
                 AND has_sequence_privilege(
                     role.oid, object.oid, candidate.privilege_type
                 )
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_proc AS object
               JOIN pg_namespace AS namespace ON namespace.oid = object.pronamespace
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND has_schema_privilege(role.oid, namespace.oid, 'USAGE')
                 AND has_function_privilege(role.oid, object.oid, 'EXECUTE')
                 AND NOT EXISTS (
                     SELECT 1
                     FROM allowed_routine_privileges AS allowed
                     WHERE namespace.nspname = 'public'
                       AND allowed.object_name = object.proname
                       AND allowed.object_signature = oidvectortypes(object.proargtypes)
                       AND allowed.privilege_type = 'EXECUTE'
                       AND object.prokind = 'f'
                 )
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_class AS object
               JOIN pg_namespace AS namespace ON namespace.oid = object.relnamespace
               CROSS JOIN LATERAL aclexplode(object.relacl) AS privilege
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND has_schema_privilege(role.oid, namespace.oid, 'USAGE')
                 AND privilege.grantee = 0
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_proc AS object
               JOIN pg_namespace AS namespace ON namespace.oid = object.pronamespace
               CROSS JOIN LATERAL aclexplode(object.proacl) AS privilege
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND has_schema_privilege(role.oid, namespace.oid, 'USAGE')
                 AND privilege.grantee = 0
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_attribute AS column_definition
               JOIN pg_class AS object ON object.oid = column_definition.attrelid
               JOIN pg_namespace AS namespace ON namespace.oid = object.relnamespace
               CROSS JOIN LATERAL aclexplode(column_definition.attacl) AS privilege
               WHERE namespace.nspname <> 'information_schema'
                 AND namespace.nspname !~ '^pg_'
                 AND has_schema_privilege(role.oid, namespace.oid, 'USAGE')
                 AND column_definition.attnum > 0
                 AND NOT column_definition.attisdropped
                 AND privilege.grantee IN (0, role.oid)
           )
           AND NOT EXISTS (
               SELECT 1
               FROM pg_shdepend AS dependency
               CROSS JOIN current_database_record AS database_record
               WHERE dependency.refclassid = 'pg_authid'::regclass
                 AND dependency.refobjid = role.oid
                 AND dependency.deptype IN ('a', 'i')
                 AND NOT (
                     dependency.deptype = 'a'
                     AND (
                         (
                             dependency.dbid = database_record.oid
                             AND dependency.classid IN (
                                 'pg_namespace'::regclass,
                                 'pg_class'::regclass,
                                 'pg_proc'::regclass,
                                 'pg_type'::regclass
                             )
                         )
                         OR (
                             dependency.dbid = 0
                             AND dependency.classid = 'pg_database'::regclass
                             AND dependency.objid = database_record.oid
                         )
                     )
                 )
           )
       ) AS has_only_safe_privileges
FROM runtime_role AS role
"""


def _is_loopback_host(host: str | None) -> bool:
    if host is None:
        return False
    normalized = host.rstrip(".").lower()
    if normalized == "localhost":
        return True
    try:
        return ip_address(normalized).is_loopback
    except ValueError:
        return False


def _assert_local_database_target(
    *,
    app_env: str,
    database_url: str,
    expected_username: str,
    error_message: str,
) -> None:
    try:
        target = make_url(database_url)
    except (ArgumentError, TypeError, ValueError):
        raise RuntimeError(error_message) from None

    if not (
        app_env == "local"
        and target.drivername == "postgresql+asyncpg"
        and target.username == expected_username
        and target.database == "stayza_local"
        and target.port == 5432
        and not target.query
        and _is_loopback_host(target.host)
    ):
        raise RuntimeError(error_message)


def assert_local_migration_target(*, app_env: str, database_url: str) -> None:
    _assert_local_database_target(
        app_env=app_env,
        database_url=database_url,
        expected_username="stayza_local",
        error_message=LOCAL_MIGRATION_TARGET_ERROR,
    )


def assert_local_runtime_database_target(*, app_env: str, database_url: str) -> None:
    _assert_local_database_target(
        app_env=app_env,
        database_url=database_url,
        expected_username="stayza_app",
        error_message=LOCAL_AUTH_TOOLING_TARGET_ERROR,
    )


def assert_local_redis_target(*, app_env: str, redis_url: str) -> None:
    try:
        target = urlsplit(redis_url)
        target_port = target.port
    except (TypeError, ValueError):
        raise RuntimeError(LOCAL_AUTH_TOOLING_TARGET_ERROR) from None

    if not (
        app_env == "local"
        and target.scheme == "redis"
        and target.username in {None, ""}
        and target.password not in {None, ""}
        and _is_loopback_host(target.hostname)
        and target_port == 6379
        and target.path == "/0"
        and not target.query
        and not target.fragment
    ):
        raise RuntimeError(LOCAL_AUTH_TOOLING_TARGET_ERROR)


def assert_local_auth_tooling_targets(
    *,
    app_env: str,
    migration_database_url: str,
    database_url: str,
    redis_url: str,
) -> None:
    _assert_local_database_target(
        app_env=app_env,
        database_url=migration_database_url,
        expected_username="stayza_local",
        error_message=LOCAL_AUTH_TOOLING_TARGET_ERROR,
    )
    assert_local_runtime_database_target(app_env=app_env, database_url=database_url)
    assert_local_redis_target(app_env=app_env, redis_url=redis_url)


class DatabaseProbe:
    name = "database"

    def __init__(self, engine: AsyncEngine) -> None:
        self._engine = engine

    async def check(self) -> CheckStatus:
        started = perf_counter()
        status: Literal["up", "down"]
        try:
            async with self._engine.connect() as connection:
                await connection.execute(text("SELECT 1"))
            status = "up"
        except Exception:
            status = "down"
        latency = max(0, round((perf_counter() - started) * 1000))
        return CheckStatus(name=self.name, status=status, latency_ms=latency)


async def assert_runtime_database_role(engine: AsyncEngine) -> None:
    """Verify the connected runtime identity instead of trusting a URL username."""
    try:
        async with engine.connect() as connection:
            role = (
                await connection.execute(text(RUNTIME_DATABASE_ROLE_ATTESTATION_SQL))
            ).one_or_none()
    except Exception:
        raise RuntimeError(RUNTIME_DATABASE_ROLE_ERROR) from None

    if role is None or tuple(role) != (
        "stayza_app",
        True,
        True,
        False,
        False,
        False,
        False,
        False,
        False,
        True,
        True,
        True,
    ):
        raise RuntimeError(RUNTIME_DATABASE_ROLE_ERROR)


def create_verified_tls_context(ca_path: Path) -> ssl.SSLContext:
    try:
        context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH, cafile=str(ca_path))
    except (OSError, ssl.SSLError):
        raise RuntimeError(DATABASE_TLS_CONFIGURATION_ERROR) from None
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED
    return context


def database_connect_args(
    *,
    connection_mode: RuntimeDatabaseConnectionMode,
    tls_ca_path: Path | None,
) -> dict[str, object]:
    connect_args: dict[str, object] = {}
    if tls_ca_path is not None:
        connect_args["ssl"] = create_verified_tls_context(tls_ca_path)
    if connection_mode == "transaction_pooler":
        connect_args["statement_cache_size"] = 0
    return connect_args


def create_database_engine(
    url: str,
    *,
    connection_mode: RuntimeDatabaseConnectionMode = "direct",
    tls_ca_path: Path | None = None,
) -> AsyncEngine:
    if connection_mode == "transaction_pooler":
        try:
            target = make_url(url)
        except (ArgumentError, TypeError, ValueError):
            raise ValueError(TRANSACTION_POOLER_CONFIGURATION_ERROR) from None
        if target.query.get("prepared_statement_cache_size") != "0":
            raise ValueError(TRANSACTION_POOLER_CONFIGURATION_ERROR)
        return create_async_engine(
            url,
            pool_pre_ping=True,
            hide_parameters=True,
            poolclass=NullPool,
            connect_args=database_connect_args(
                connection_mode=connection_mode,
                tls_ca_path=tls_ca_path,
            ),
        )
    if connection_mode not in {"direct", "session_pooler"}:
        raise ValueError("Unsupported runtime database connection mode")
    return create_async_engine(
        url,
        pool_pre_ping=True,
        hide_parameters=True,
        connect_args=database_connect_args(
            connection_mode=connection_mode,
            tls_ca_path=tls_ca_path,
        ),
    )
