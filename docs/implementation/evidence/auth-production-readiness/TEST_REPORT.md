# Authentication production-readiness test report

**Evidence date:** 8 August 2026

**Candidate branch:** `codex/auth-production-readiness`

**Candidate base:** PR `#19` merge
`4075144d5e6615dd829cf5e151d1757599b7d5fc`

**Scope:** local/CI-equivalent validation with synthetic data and provider
simulators. This report is not remote Supabase, Resend, SMS, staging, pilot, or
production evidence.

## Final local gate matrix

| Gate | Result | Evidence |
|---|---:|---|
| `pnpm doctor` | PASS | Docker available; Node `24.18.0`, Python `3.13.14`, pnpm `11.13.0`, uv `0.11.28` |
| `pnpm format:check` | PASS | Prettier and Ruff formatting clean |
| `pnpm lint` | PASS | All workspace ESLint tasks and repository-wide Ruff checks pass |
| `pnpm typecheck` | PASS | All TypeScript tasks plus strict mypy across 128 Python source/test files pass |
| `pnpm test` | PASS | 205 JavaScript tests and 441 selected non-integration Python/repository/security checks pass |
| `pnpm test:integration` | PASS | 62 live PostgreSQL/Redis integration tests pass |
| `pnpm test:e2e` | PASS | 56 Chromium journeys pass; two public-conversion checks are intentionally skipped while that live boundary remains disabled |
| `pnpm build` | PASS | 14/14 workspace build tasks pass; marketing generates 36 route/page entries |
| `pnpm migration:check` | PASS | Two upgrade/downgrade/upgrade lifecycle tests pass |
| `pnpm openapi:check` | PASS | OpenAPI/client artifacts current; SHA-256 `eff2af8d3751c7a50a439af6b7859b9ae7b2f35c1f06110cf5ed2c9c5d4530d9` |
| `pnpm security:scan` | PASS | Candidate secret scan clean; zero known JavaScript/Python dependency vulnerabilities; 578-component JavaScript and 102-component Python SBOMs generated |
| `pnpm auth:acceptance` | PASS | One of six concurrent refreshes succeeds, five reuse attempts fail closed, family is revoked, login throttling/MFA/audience/tenant denial pass |
| `pnpm load:test` | PASS | `/health/live`: 200/200, zero failures; `/health/ready`: 50/50, zero failures |
| `pnpm validate:repository` | PASS | Candidate files, source-of-truth hashes, generated artifacts, roadmap contracts, and refreshed documentation manifest agree |
| `git diff --check` | PASS | No whitespace errors |

## Security-specific regression evidence

- Runtime and migration processes load separate minimal settings contracts; no
  process receives the other database credential.
- Non-local database and Redis URLs reject loopback, unspecified, local-domain,
  encoded local-fixture credentials, ambiguous authority/TLS overrides, and
  project/database mismatches.
- PostgreSQL startup verifies the real connected identity and denies role
  membership, owner dependencies across catalog classes, database `TEMPORARY`,
  all grant options, unknown/cross-database ACLs, direct sequence/type/column
  grants, and any direct, effective, or `PUBLIC` object privilege outside the
  exact 23-relation/12-function public-schema manifest. Live tests inject an
  owned type, `TRUNCATE`, `WITH GRANT OPTION`, direct and `PUBLIC` writes to the
  authorization catalog, a valid `pgfoo` schema, an accessible private schema,
  and version-supported `PUBLIC MAINTAIN` drift and prove startup rejection.
- Session mutation uses a per-user PostgreSQL transaction advisory lock before
  row locks. Forced interleaving proves a stale session revocation cannot race a
  child refresh and leave a live descendant.
- Verification dispatch cancellation completes at most one already-claimed
  item; claim attempts fence stale worker completion. Terminal live rows
  tombstone recipient/token ciphertext without claiming erasure from MVCC,
  WAL, replicas, or backups.
- Hotel automatic refresh is in-tab single-flight and cross-tab coordinated;
  one caller abort does not cancel another waiter. Tokens and CSRF values remain
  out of browser storage; only a non-secret generation marker is persisted.

## Deliberately unresolved external gates

- No remote Supabase role bootstrap, migration, TLS/CA verification, RLS denial,
  exact-manifest/provider-schema compatibility, backup/export/restore, or
  connection-capacity evidence exists yet.
- Resend code remains inactive until owned-domain DNS, provider/privacy review,
  runtime secret injection, quota/monitoring, bounce, and real inbox tests pass.
- Password recovery and membership invitations remain fail-closed without a
  durable delivery workflow. Non-local phone/SMS onboarding remains disabled
  pending Indian DLT/provider/funding/end-to-end evidence.
- No customer-funded staging or production environment, custom-domain cookie
  topology, production secret manager, monitoring, incident/rollback drill, or
  responsible-human production acceptance is claimed.
