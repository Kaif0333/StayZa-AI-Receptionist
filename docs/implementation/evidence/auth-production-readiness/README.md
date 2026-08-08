# Authentication production-readiness evidence

**Evidence date:** 8 August 2026

**Candidate branch:** `codex/auth-production-readiness`

**Candidate base:** PR `#19` merge
`4075144d5e6615dd829cf5e151d1757599b7d5fc`

This evidence covers a post-acceptance hardening follow-up to Milestone 1. It
does not reopen Milestone 1, accept Milestone 2, activate a provider, migrate a
remote database, create customer-funded staging, or authorize production use.

## Implemented candidate boundary

- Supabase as a managed PostgreSQL host only. FastAPI remains the authentication
  service; Supabase Auth, browser Data API access, `anon` keys, and
  `service_role` keys are outside this candidate.
- The normal persistent FastAPI runtime uses the Supabase session-pooler shape
  `stayza_app.<PROJECT_REF>@<REGION>.pooler.supabase.com:5432`. Alembic uses a
  separate migration owner and secret against the same project's direct
  `db.<PROJECT_REF>.supabase.co:5432` endpoint. Transaction-pooler port `6543`
  is allowed only when that mode is explicit and prepared-statement caching is
  disabled.
- Fail-closed database TLS configuration, forced RLS, the
  non-owner/non-bypass `stayza_app` runtime role, exact project-reference
  matching, separate runtime/migration endpoints, and runtime role assertion.
  Startup rejects role memberships, any PostgreSQL owner dependency, database
  `TEMPORARY`, grant options, unknown/cross-database ACLs, direct
  sequence/type/column grants, and direct, effective, or `PUBLIC` object access
  outside the exact public-schema manifest of 23 named relations and 12 named
  function signatures. Accessible non-system/provider schemas are not silently
  exempted.
- Non-local Redis requires authenticated `rediss://`, a remote explicit host
  and port, dedicated credentials, database `/0`, and no URL query/fragment
  override that could weaken TLS behavior.
- Resend candidate transport for the existing durable email-verification
  outbox. Local/test continue to use the labelled simulator. Delivered,
  superseded, permanently failed, and retry-exhausted rows tombstone the live
  encrypted recipient/raw-token payload and its key identifier. Historical
  encrypted copies can remain in MVCC, WAL, replicas, and backups until the
  managed retention and encryption-key lifecycle removes or makes them
  inaccessible; this control is not described as cryptographic erasure.
- Production email-only registration by default. Phone registration remains
  disabled until an approved, funded Indian SMS/DLT route exists.
- Public browser and API origins must use HTTPS custom domains below one
  configured owned domain and one Public Suffix List-aware registrable site,
  including private suffix rules.
- Bounded automatic session recovery for the approved hotel-web origin only,
  coordinated across same-origin tabs without JavaScript-readable access or
  refresh token storage. The coordinator persists only a non-secret random
  generation marker, never tokens, CSRF, identity, or tenant data. Refresh and
  logout require the exact configured origin
  for the requested `app` or `admin` audience before session rotation or
  revocation.
- Marketing and admin do not refresh automatically. Public admin activation and
  simultaneous hotel/admin browser sessions remain blocked while both
  audiences share the API host's cookie namespace.
- Exact production API/domain validation and fail-closed unavailable clients.

## Verified locally

The synchronized candidate passes the complete local workspace, live
PostgreSQL/Redis, Chromium, formatting, lint, strict-type, build,
migration/OpenAPI, security/dependency/SBOM, bounded authentication, and bounded
HTTP smoke gates. Exact commands, counts, expected skips, and limitations are
recorded in [TEST_REPORT.md](TEST_REPORT.md).

## External activation blockers

1. No remote Supabase project has been connected or migrated by this candidate.
   No managed database URL, project reference, password, CA, remote role
   bootstrap, backup, export, or restore evidence is being claimed. Repository
   integration does not supply those runtime secrets or create the remote role.
2. A controlled synthetic-only Supabase evaluation must bootstrap
   `stayza_app`, run migrations through the separate owner connection, prove
   forced-RLS behavior, enable/verify TLS, prove the exact runtime manifest and
   provider-schema compatibility after revoking `PUBLIC TEMPORARY`, and record
   backup/export/restore evidence. A free project does not satisfy the later
   production backup/PITR gate.
3. Resend remains a candidate, not an activated vendor; no remote message has
   been sent by this candidate. Activation needs an owned sending subdomain,
   SPF/DKIM, provider/privacy and data-region review, runtime secret injection,
   quotas/cost alerts, monitoring, and real inbox/expiry/resend tests.
4. Password-recovery and staff-invitation email stay fail-closed until their
   durable outbox/UI work is implemented. No synchronous in-transaction email
   shortcut is accepted.
5. Phone onboarding/SMS stays disabled and no SMS provider is activated.
   Indian sender/entity/template registration and a funded provider route are
   external prerequisites.
6. Public admin activation and simultaneous app/admin browser sessions remain
   blocked until audience-specific cookie/CSRF namespaces or isolated API
   origins are accepted and tested. The current safe candidate permits only
   the hotel origin to recover a session automatically.
7. No customer-funded staging or production environment is created or
   activated by this change. Exact domains, Redis, keys, secret manager,
   monitoring, legal approval, deployment rollback, and live end-to-end
   evidence remain promotion gates.

## Rollback

Provider flags default off, local/test retain simulators, production phone
registration defaults off, and automatic recovery can be disabled per client.
The database work adds configuration and a role bootstrap procedure; it does
not alter the current schema or any remote project. A forward revert of this
branch restores the prior client behavior without rewriting accepted identity
or session data.
