# Environment setup and promotion boundaries

> **Authority:** ADR-0012 and the StayZa Master Product and Development Bible. No deployed staging or production environment is claimed by this document.

## Seven-stage progression

| Stage | Purpose and data | Secrets and providers | Entry and exit boundary |
|---|---|---|---|
| Local | Developer tests with synthetic, seeded, or licensed fixture data only; no guest or hotel-operational data | Local-only credentials and provider simulators; no production secrets | M00/M01 commands and focused tests pass in a non-synced checkout |
| CI | Ephemeral validation of an untrusted revision with synthetic data | Read-only repository token, no production secrets, no live providers | Required checks pass; outputs remain untrusted evidence candidates |
| Preview | Ephemeral review of a specific revision; synthetic demonstration data only | No production credentials or provider exports; no connection to customer systems | Revision, owner, expiry, teardown, and access boundary are recorded |
| Pre-revenue public | Static/low-cost discovery and consented business-contact lead intake; no guest or hotel-operational data | No hotel provider credentials; hard abuse and spend controls | M02 gates and a funded exception, if any, are recorded |
| Customer-funded staging | Production-like rehearsal only after eligible funding and activation decisions | Separate least-privilege staging credentials and separately approved provider slices | M11/M12 evidence, backup/restore, monitoring, caps, and rollback are current |
| Paid supervised pilot | One paid property with approved live-data, provider, support, legal, and human gates | Property-scoped credentials, independent voice pause, and hard cost/quota controls | M13–M17 gates and both M16 human decisions are accepted and current |
| Revenue scale | Bounded expansion only after the preceding commercial/operational gate | Per-environment credentials, measured capacity, and reviewed provider routes | M18–M21 caps and revalidation evidence govern each expansion |

Progression is dependency- and evidence-driven, never automatic. CI and Preview are credential-free for production systems. Customer-funded staging is not production, and neither staging nor a paid supervised pilot currently exists merely because its criteria are documented.

## Data and workspace rules

- A OneDrive-synced repository or worktree is source-only. Do not run bootstrap, tests, builds, screenshots, recordings, exports, or provider tools there if they create ignored `.env`, `.runtime`, `artifacts`, `test-results`, caches, databases, logs, or other runtime material.
- Use a dedicated non-synced clone/worktree and keep runtime volumes outside any synchronized folder. Existing commands that write repository-local runtime state make a synced checkout non-compliant for execution until those paths are relocated.
- There must be no production secrets or real guest data, real hotel-operational data, provider exports, recordings, screenshots, or ignored `.env` files in a OneDrive-synced repository or worktree.
- Future live secrets enter only an authorized runtime or protected CI environment from an approved non-synced secret system. Never copy them into source, shell history, fixtures, logs, screenshots, support tickets, or evidence.
- Public lead intake is business-contact-only, consented, minimized, access-controlled, rate-limited, retained/deleted by policy, and never used to collect guest stays, room inventory, payment details, recordings, or operational exports.

## Local baseline

The repository pins its toolchain and exposes root commands through the declared package scripts. A compliant non-synced checkout uses local PostgreSQL, Redis, object-storage simulation, seeded demo properties, provider simulators, and health checks. Production credentials are never required for normal development. Destructive reset is explicit, bounded to the local runtime, and never targets an arbitrary or synced path.

## Managed PostgreSQL connection boundary

Supabase is compatible as a managed PostgreSQL host; it does not replace the
FastAPI authentication service, StayZa's session cookies, RBAC, or PostgreSQL
RLS policies. Connecting the GitHub repository to a Supabase project does not
configure either application connection, create the `stayza_app` role, run
migrations, inject secrets, install a CA certificate, or prove backup/restore
readiness.

Non-local settings fail closed unless every connection boundary is explicit:

| Consumer | Role and endpoint | Required behavior |
|---|---|---|
| FastAPI, workers, and approved service runtime | `stayza_app` through a session pooler for the persistent backend | `NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS`; verified TLS; bounded SQLAlchemy pool; runtime grants only |
| Controlled Alembic job | A separate schema-owning migration role through the direct database endpoint | `MIGRATION_DATABASE_URL`; verified TLS; one-shot `NullPool`; never exposed to application processes |
| Approved serverless exception | `stayza_app` through a transaction pooler | Explicit `transaction_pooler` mode, `prepared_statement_cache_size=0`, asyncpg `statement_cache_size=0`, and SQLAlchemy `NullPool` |

`DATABASE_PROVIDER` is `local`, `managed_postgresql`, or `supabase`.
`DATABASE_PROJECT_REFERENCE` is required for Supabase staging/production and
binds the independently validated runtime and migration targets to the same
project without sharing credentials between processes.
`DATABASE_RUNTIME_CONNECTION_MODE` is `direct`, `session_pooler`, or
`transaction_pooler`. Staging and production reject `local` and `direct`
runtime values, loopback targets, unverified TLS, missing CA roots, connection
authority overrides in query parameters, a shared role/endpoint, and a runtime
identity other than `stayza_app`. `DATABASE_MIGRATION_CONNECTION_MODE` is fixed
to `direct`.

Supabase session mode on port 5432 is the default compatibility route for a
long-lived FastAPI service when the direct IPv6 route is unavailable. The
direct `db.<project-ref>.supabase.co:5432` endpoint is reserved for controlled
migrations and database administration. Transaction mode on port 6543 is not a
performance upgrade for this architecture; use it only for an independently
approved serverless runtime. Download the project's PostgreSQL CA certificate
from the provider dashboard, mount it read-only, and set
`DATABASE_TLS_CA_PATH` to its absolute mounted path. StayZa builds an
`SSLContext` with certificate and hostname verification and supplies it to
asyncpg for both runtime and Alembic. Do not put `ssl`, `sslmode`,
`sslrootcert`, or `direct_tls` in the SQLAlchemy URLs; those ambiguous query
options are rejected.

The API/worker secret scope contains `DATABASE_URL` and excludes
`MIGRATION_DATABASE_URL`. The controlled Alembic secret scope contains
`MIGRATION_DATABASE_URL` and excludes `DATABASE_URL` plus all JWT, MFA,
authentication-pepper, notification, and application-encryption secrets. Run
any paired credential comparison only as an isolated, non-logging deployment
preflight; never use a combined environment to start the API or migration job.

The shared Supavisor pooler username must be
`stayza_app.<project-reference>`. StayZa checks that suffix against the project
reference in the direct migration host; a bare `stayza_app` pooler username is
rejected because the regional pooler hostname alone does not identify a
project.

### Provision `stayza_app` before migration 0002

Migration `0002_auth_tenancy_rbac` deliberately stops if the runtime role is
missing. Before the first Alembic upgrade, connect directly to the target
database as its migration owner and run
`scripts/postgres/bootstrap-managed-app-role.sql`. The script has no password
input at all. It requires `STAYZA_EXPECTED_DATABASE` and
`STAYZA_EXPECTED_MIGRATION_ROLE` to match PostgreSQL's actual
`current_database()` and `current_user`, creates `stayza_app` as `NOLOGIN` when
missing, removes every inbound and outbound role membership, reapplies the
non-bypass and non-replication attributes, revokes database/schema `CREATE` and
table `TRUNCATE`, `REFERENCES`, and `TRIGGER` across non-system schemas, refuses
every PostgreSQL owner dependency, revokes the default database `TEMPORARY`
grant from `PUBLIC`, and grants `CONNECT` on the current database.
It does not claim to erase every benign historical ACL; the post-migration
runtime attestation below fails closed on grant options, unknown ACL catalogs,
cross-database ACLs, and anything outside the explicit runtime allowlist. All
bootstrap mutations are one transaction, so a later assertion rolls the whole
bootstrap back. Revoking `TEMPORARY` from `PUBLIC` changes every non-owner role
in this dedicated application database because PostgreSQL has no per-role deny
that overrides `PUBLIC`; any provider service role that genuinely requires
client-created temporary relations needs an explicit reviewed grant. Prove that
provider compatibility in synthetic staging. The bootstrap does not revoke a
pre-existing role or `PUBLIC` grant on another database; audit all connect
privileges separately.

Use a protected `PGPASSFILE` or the approved secret manager for the migration
owner. Never pass the runtime password with `psql -v`, place it on a command
line, interpolate it into SQL, or copy it into shell history. PostgreSQL warns
that cleartext `ALTER ROLE ... PASSWORD` values can reach client or server logs;
use the interactive `psql` `\password` command from the controlled operator
session instead.

Before the mutating command, configure `PGHOST`, `PGPORT`, `PGDATABASE`,
`PGUSER`, and a protected `PGPASSFILE` for the direct migration endpoint. Run a
read-only preflight and record the returned database, migration owner, server
address, and port in the private environment evidence:

```text
psql -X -Atc "SELECT current_database(), current_user, inet_server_addr(), inet_server_port()"
psql -X --set ON_ERROR_STOP=on --file scripts/postgres/bootstrap-managed-app-role.sql
psql -X
\password stayza_app
ALTER ROLE stayza_app LOGIN;
\q
uv run alembic upgrade head
```

Do not continue unless the preflight matches the approved environment record.
The script independently checks the expected database and migration owner, but
DNS/host selection must still be verified before it starts.

The Supabase SQL editor does not execute psql meta-commands such as `\getenv`
or `\gexec`. It is therefore not the approved default for this bootstrap: a
password pasted into the editor may persist in browser or query history. Use a
direct `psql` session from the controlled migration job. Any dashboard-only
exception requires a separate operational review and immediate credential
rotation through the safe path.

On first provisioning, the bootstrap intentionally leaves the new role as
`NOLOGIN` until the interactive password step succeeds. Do not enable `LOGIN`
first. After password activation and after each privilege migration, verify
through the direct migration connection:

```sql
SELECT rolname, rolcanlogin, rolsuper, rolcreatedb, rolcreaterole,
       rolinherit, rolreplication, rolbypassrls
FROM pg_roles
WHERE rolname = 'stayza_app';

SELECT has_database_privilege('stayza_app', current_database(), 'CONNECT');

SELECT NOT has_database_privilege(
  'stayza_app', current_database(), 'TEMPORARY'
) AS has_no_temporary_privilege;

SELECT NOT EXISTS (
  SELECT 1 FROM pg_auth_members
  WHERE member = (SELECT oid FROM pg_roles WHERE rolname = 'stayza_app')
     OR roleid = (SELECT oid FROM pg_roles WHERE rolname = 'stayza_app')
) AS has_no_inbound_or_outbound_memberships;

SELECT dependency.dbid, dependency.classid::regclass, dependency.objid
FROM pg_shdepend AS dependency
WHERE dependency.refclassid = 'pg_authid'::regclass
  AND dependency.refobjid = (SELECT oid FROM pg_roles WHERE rolname = 'stayza_app')
  AND dependency.deptype = 'o';
```

The expected row is
`stayza_app, true, false, false, false, false, false, false`; `CONNECT`,
no-`TEMPORARY`, and no-membership checks are true; and the owner-dependency
query returns no rows. Also inspect
`has_database_privilege('stayza_app', datname, 'CONNECT')` for every row in
`pg_database`; remove unapproved grants before activation. The application
startup check separately connects through `DATABASE_URL`, requires
`session_user = current_user = 'stayza_app'`, rejects every owner dependency,
effective database/schema `CREATE`, database `TEMPORARY`, every grant option,
unknown/cross-database ACL entries, every direct sequence/type/column grant, and
every relation or function grant outside the exact public-schema manifest. The
current manifest requires the exact non-grantable privileges for 23 named
relations and 12 named function signatures. Effective ordinary or destructive
privileges and explicit `PUBLIC` ACLs on accessible non-system schemas are
rejected; only the named public-schema objects match. A migration that adds,
removes, renames, or changes a runtime object must update the manifest and its
live drift tests in the same reviewed change. The check also refuses inherited,
replication, membership-bearing in either direction, superuser, or `BYPASSRLS`
identities. Never infer the connected role from the pooler username alone:
Supabase routing represents it as `stayza_app.<project-ref>` while PostgreSQL
`current_user` must still be exactly `stayza_app`.

A managed provider may expose service or extension objects through a
non-system schema. StayZa does not silently accept those privileges. Synthetic
staging must prove that `stayza_app` sees no effective object access outside
the manifest after the `PUBLIC TEMPORARY` change; otherwise the provider setup
is incompatible until its ACLs are safely corrected or an explicit reviewed
manifest exception is implemented.

A Supabase Free-plan project, if that is the independently verified current
tier, is suitable only for compatibility evaluation with synthetic data. It
does not satisfy M11's managed backup, point-in-time recovery, measured restore,
funding, legal, monitoring, and promotion gates.
No customer-funded staging, pilot, or production readiness is created by this
configuration work.

### Runtime-password rotation

The bootstrap script never changes the `stayza_app` password. Rotate only in a
coordinated maintenance window: drain and stop API/workers, prepare the new
protected runtime secret, use interactive `psql` `\password stayza_app` over
the verified direct TLS connection, activate the matching runtime secret, and
start one instance for role/TLS/readiness checks before restoring traffic.
Terminate or recycle stale pooler/application connections and verify fresh
authentication. An uncoordinated rotation can create authentication failures
and provider pooler lockout; never rotate it during ordinary migration
execution.

## Promotion record

Every environment activation records the revision/artifact digest, data class, provider mode, activation owner, approver, funding decision, INR cap, expiry, quota alert, shutoff/fallback, evidence IDs, rollback/disable procedure, and teardown owner. Missing or stale fields fail closed.
