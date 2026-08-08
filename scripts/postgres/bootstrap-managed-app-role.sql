\set ON_ERROR_STOP on

-- Run this once against the target database as its migration owner before
-- Alembic migration 0002. This script deliberately never accepts or changes a
-- password. Set or rotate the password separately with interactive psql
-- `\password stayza_app`, which avoids exposing cleartext in SQL text.
\getenv stayza_expected_database STAYZA_EXPECTED_DATABASE
\getenv stayza_expected_owner STAYZA_EXPECTED_MIGRATION_ROLE

SELECT (
  current_database() = :'stayza_expected_database'
  AND current_user = :'stayza_expected_owner'
) AS stayza_target_ok
\gset

\if :stayza_target_ok
\else
  \echo 'Refusing managed-role bootstrap: database or migration owner mismatch.'
  \quit 3
\endif

BEGIN;

SELECT
  'CREATE ROLE stayza_app NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS'
WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'stayza_app')
\gexec

ALTER ROLE stayza_app WITH
  NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS;

-- NOINHERIT does not remove SET ROLE capability. Remove every membership so
-- a drifted runtime identity cannot switch into an owner or privileged role.
SELECT format('REVOKE %I FROM stayza_app', granted_role.rolname)
FROM pg_auth_members AS membership
JOIN pg_roles AS granted_role ON granted_role.oid = membership.roleid
JOIN pg_roles AS member_role ON member_role.oid = membership.member
WHERE member_role.rolname = 'stayza_app'
\gexec

SELECT format('REVOKE stayza_app FROM %I', member_role.rolname)
FROM pg_auth_members AS membership
JOIN pg_roles AS granted_role ON granted_role.oid = membership.roleid
JOIN pg_roles AS member_role ON member_role.oid = membership.member
WHERE granted_role.rolname = 'stayza_app'
\gexec

-- Remove destructive direct privileges before the application migrations
-- grant their explicit CRUD/EXECUTE allowlist. Unknown schemas or grant
-- options are rejected later by the runtime startup attestation.
SELECT format('REVOKE CREATE ON DATABASE %I FROM stayza_app', current_database())
\gexec

-- PostgreSQL grants TEMPORARY to PUBLIC by default. The runtime role cannot
-- safely opt out of a PUBLIC grant, so the dedicated application database
-- removes it globally. Provider compatibility must be proved in staging.
SELECT format('REVOKE TEMPORARY ON DATABASE %I FROM PUBLIC', current_database())
\gexec

SELECT format('REVOKE CREATE ON SCHEMA %I FROM stayza_app', namespace.nspname)
FROM pg_namespace AS namespace
WHERE namespace.nspname <> 'information_schema'
  AND namespace.nspname !~ '^pg_'
\gexec

SELECT format(
  'REVOKE TRUNCATE, REFERENCES, TRIGGER ON ALL TABLES IN SCHEMA %I FROM stayza_app',
  namespace.nspname
)
FROM pg_namespace AS namespace
WHERE namespace.nspname <> 'information_schema'
  AND namespace.nspname !~ '^pg_'
\gexec

DO $$
DECLARE
  runtime_role_oid oid;
BEGIN
  SELECT oid INTO STRICT runtime_role_oid
  FROM pg_roles
  WHERE rolname = 'stayza_app';

  IF EXISTS (
    SELECT 1
    FROM pg_auth_members
    WHERE member = runtime_role_oid OR roleid = runtime_role_oid
  ) THEN
    RAISE EXCEPTION 'stayza_app must not hold or be granted through role memberships';
  END IF;

  IF EXISTS (
    SELECT 1
    FROM pg_shdepend AS ownership
    WHERE ownership.refclassid = 'pg_authid'::regclass
      AND ownership.refobjid = runtime_role_oid
      AND ownership.deptype = 'o'
  ) THEN
    RAISE EXCEPTION 'stayza_app must not own database objects';
  END IF;
END
$$;

SELECT format('GRANT CONNECT ON DATABASE %I TO stayza_app', current_database())
\gexec

COMMIT;

SELECT rolname, rolcanlogin, rolsuper, rolcreatedb, rolcreaterole, rolinherit,
       rolreplication, rolbypassrls
FROM pg_roles
WHERE rolname = 'stayza_app';
