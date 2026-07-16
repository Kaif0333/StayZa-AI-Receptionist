# Milestone 1 Migration and Rollback Report

**Evidence date:** 15 July 2026

**Validated implementation commit:** `284a404d59b78077bfc33d126c8d04577fed1834`

**Result:** Local migration downgrade/reapply and fresh rebuild pass. No
production deployment or production rollback was performed or authorized.

## Safety boundary

The public `pnpm migration:check` command is intentionally local-only. Before
Docker starts, and again before Alembic performs the destructive downgrade, it
requires:

- `APP_ENV=local`;
- `postgresql+asyncpg`;
- loopback host `127.0.0.1`, `localhost`, or `::1`;
- port 5432;
- exact database `stayza_local`;
- exact owner/runtime roles `stayza_local` and `stayza_app` where applicable;
- no URL query parameters; and
- a separately validated password-protected loopback Redis database 0 for
  authentication tooling.

Unsafe targets fail before Docker, Alembic, seed, fixture, or Redis cleanup
operations. The failure message contains no connection URL or password.

## Verified lifecycle

`pnpm migration:check` ran two tests and passed. The integration lifecycle was:

1. Upgrade to Alembic head `0005_support_audit_boundary`.
2. Capture the full Milestone 1 schema/catalog/security-function state.
3. Downgrade to `0001_platform_metadata`.
4. Verify all 16 Milestone 1 tables are absent while the accepted Milestone 0
   `platform_metadata` table remains.
5. Verify the internal-identity and support/audit boundary functions and audit
   append-only trigger are absent at the downgraded boundary.
6. Upgrade to head.
7. Verify the restored state exactly equals the pre-downgrade state.
8. Upgrade to head again and verify idempotence.
9. Ensure head is restored in `finally`, including after a failed assertion.

Exact catalog counts before and after reapply:

| Catalog | Expected and observed count |
|---|---:|
| Permissions | 18 |
| Roles | 5 |
| Role-permission mappings | 31 |

The reapply also restored the narrowly granted internal-identity and support
scope functions, the audit append-only trigger, runtime-only execution grants,
and revoked `PUBLIC` execution state.

## Fresh local rebuild

`pnpm reset --confirm-local-reset` was executed after the full test/security
matrix. It:

- stopped and removed the local PostgreSQL, Redis, and MinIO containers;
- removed only the named `stayza-local` volumes and network;
- recreated healthy dependencies;
- applied migrations `0001` through `0005` in order;
- created the private local object-storage bucket;
- generated the deterministic synthetic demo/authentication scenario; and
- printed only the runtime fixture path, never credential values.

Two subsequent `pnpm auth:seed` executions passed without duplicate records or
catalog drift. Final `pnpm stop` removed Compose services/network while
preserving the newly created named volumes; relevant ports had no listeners.

## Disable and recovery paths

### Before deployment

- Stop local application/dependencies with `pnpm stop`.
- Revert the coherent Milestone 1 commits on the feature branch without
  rewriting shared history.
- Keep the stacked draft pull request unmerged.
- If local data must be destroyed intentionally, use
  `pnpm reset --confirm-local-reset`; the exact guard and flag are mandatory.

### Future staging or production release

No staging/production deployment is part of Milestone 1. Before any later
release, the deployment plan must include a tested database backup, restore
exercise, maintenance/compatibility decision, observability checks, and a
reviewed forward-fix or rollback window.

If a future deployed migration fails:

1. Stop or disable new application writes.
2. Preserve logs, request/trace references, and a database snapshot.
3. Prefer a reviewed forward fix when already-written data would be lost by
   schema downgrade.
4. Use Alembic downgrade only against the explicitly approved environment and
   only after the migration/data impact has been reviewed.
5. Restore from the verified backup if downgrade cannot preserve integrity.
6. Revalidate RLS, role grants, session revocation, catalog counts, API health,
   and tenant isolation before reopening traffic.

The local reset command is destructive development tooling and must never be
used as a staging or production rollback procedure.

## Data and compatibility impact

- Downgrade to `0001` removes Milestone 1 identity, tenancy, membership, role,
  session, MFA, challenge, support-grant, and audit tables. Any real data in
  those tables would be lost without backup/transform procedures.
- This risk is acceptable only in the empty synthetic local rehearsal. It is
  why a production downgrade is not pre-authorized.
- OpenAPI and typed-client compatibility must be evaluated together with any
  future route/schema rollback.
- Refresh/session cookies issued by a later release may require explicit
  revocation or cookie clearing during rollback.

## Limitations

- The rehearsal proves local schema mechanics and deterministic state, not a
  production backup/restore time objective.
- No production data volume, concurrent production traffic, blue/green
  deployment, or provider integration was exercised.
- Production deployment and rollback require a separate explicit approval gate.
