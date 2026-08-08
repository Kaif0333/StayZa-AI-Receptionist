# Authentication production-readiness follow-up

**Status:** Implementation candidate complete and locally verified; remote
provider/environment activation remains pending

**Prepared:** 4 August 2026

**Implementation branch:** `codex/auth-production-readiness`

**Candidate base:** PR `#19` merge
`4075144d5e6615dd829cf5e151d1757599b7d5fc`

## Approval and boundary

The project owner approved the previously presented next actions with the exact
instruction `do it` and asked whether Supabase may be connected as the database.
This plan records the implementation boundary so teammates do not confuse code
readiness with a live environment or provider approval.

This follow-up may make the accepted Milestone 1 authentication foundation ready
to connect to managed services. It does not reopen Milestone 1 acceptance, accept
Milestone 2, create customer-funded staging, authorize production deployment, or
permit real guest or hotel-operational data. ADR-0011 and ADR-0012 remain
authoritative.

## Decisions

### Managed PostgreSQL

- Supabase may host StayZa's managed PostgreSQL database only; it does not
  replace the FastAPI authentication service.
- Supabase Auth, browser Data API access, `anon` keys, and `service_role` keys are
  not part of this integration.
- The persistent FastAPI runtime uses the exact Supabase session-pooler shape
  `stayza_app.<PROJECT_REF>@<REGION>.pooler.supabase.com:5432`. Alembic uses a
  distinct migration owner and secret against the same project's direct
  `db.<PROJECT_REF>.supabase.co:5432` endpoint. Runtime and migration project
  references must match.
- Runtime traffic retains the non-owner `stayza_app` role with `NOSUPERUSER
  NOBYPASSRLS` and the existing forced-RLS policies. The managed-role bootstrap
  removes memberships and destructive grants and revokes database `TEMPORARY`
  from `PUBLIC` in the dedicated database. Runtime startup rejects every owner
  dependency, grant option, unknown or cross-database ACL, effective
  database/schema `CREATE` or database `TEMPORARY`, direct sequence/type/column
  grant, and effective/direct/`PUBLIC` object privilege outside the exact
  public-schema manifest of 23 named relations and 12 function signatures.
  Managed-provider schema and service-role compatibility remains a synthetic
  staging gate.
- TLS is mandatory outside local development. Transaction-pooler mode is allowed
  only as an explicit exception on port `6543`, with its prepared-statement
  limitation configured and tested explicitly.
- A free Supabase project is suitable for synthetic evaluation, but it does not
  satisfy StayZa's later managed-backup/PITR production gate.

### Authentication delivery

- Local and CI continue to use the labelled non-delivery simulator.
- The candidate adds a Resend transactional email adapter behind the existing
  `AuthNotifier` boundary. Provider credentials are injected only at runtime,
  links retain tokens in URL fragments, retries are idempotent, and logs remain
  free of destinations and bearer credentials.
- Email-provider support is not provider activation or eligibility acceptance.
  DNS ownership, data terms, retention, quotas, monitoring, cost caps, and a real
  end-to-end delivery test remain external gates.
- Terminal verification-delivery rows tombstone their live encrypted
  recipient/raw-token payload and key identifier after delivery, supersession,
  permanent failure, or retry exhaustion; redacted terminal metadata remains
  for bounded operational evidence. This is live-row redaction, not
  cryptographic erasure of MVCC, WAL, replicas, or backups; historical encrypted
  copies follow the provider retention and encryption-key lifecycle.
- Indian branded SMS cannot be represented as free or ready before DLT entity,
  sender, template, provider, and funding requirements are satisfied. A missing
  SMS route must fail closed; the product must never accept phone onboarding and
  silently discard its verification message.

### Browser sessions

- The authenticated hotel client may refresh once after an explicit
  `AUTH_SESSION_EXPIRED` response.
- Refresh is single-flight within a page and coordinated across same-origin tabs
  without placing access or refresh tokens in JavaScript-readable storage. The
  only persisted coordinator value is a non-secret random generation marker;
  it contains no credential, CSRF value, identity, tenant data, or authority.
- The refresh call cannot recursively refresh. Failure, revocation, and reuse
  detection remain deterministic and result in the existing sign-in recovery
  path.
- Production frontend builds require an explicit HTTPS API origin and cannot
  silently fall back to localhost.
- Non-local marketing, hotel, admin, and API origins must be HTTPS custom
  domains below the configured owned site domain and resolve to the same
  Public Suffix List-aware registrable site, including private suffix rules.
- Protected requests, refresh, and logout are bound to the exact configured
  hotel or admin origin and the requested `app` or `admin` audience. An origin
  or audience mismatch is denied before refresh rotation or logout revocation.
- Marketing and admin clients do not refresh automatically. Public admin
  activation and simultaneous app/admin browser sessions remain blocked until
  audience-specific cookie/CSRF namespaces or isolated API origins are accepted
  and tested.

### Environment preparation

- Record exact domain, CORS, cookie, database, Redis, key, and provider variable
  contracts for a future protected environment.
- Configuration validation may be tested locally with synthetic values. This
  repository change does not create or claim customer-funded staging.

## Implementation slices

1. Add managed-PostgreSQL URL, role, TLS, and pool-mode validation plus a safe
   role bootstrap procedure.
2. Add provider-backed authentication email delivery and configuration tests.
3. Add coordinated refresh and production-origin validation to authenticated
   browser clients.
4. Add contract, unit, integration, browser, configuration, repository, and
   security validation.
5. Record which external credentials, DNS records, legal/provider decisions,
   and live tests remain before activation.

## Acceptance evidence

- Focused tests for database configuration, provider error handling and
  redaction, refresh concurrency, retry bounds, and production URL validation.
- Existing authentication, tenancy, RLS, migration, frontend, browser, build,
  secret, dependency, and repository checks must remain green before this
  candidate can be presented as synchronized.
- No live provider message, remote database migration, production secret write,
  or production deployment is performed without its separate gate.

The completed candidate passes the full local workspace test, live integration,
Chromium, formatting, lint, strict-type, build, migration-lifecycle, OpenAPI,
security/dependency/SBOM, bounded authentication, and bounded HTTP smoke gates.
Exact commands and counts are recorded in
`docs/implementation/evidence/auth-production-readiness/TEST_REPORT.md`.

No remote Supabase connection or migration, Resend delivery, SMS activation,
customer-funded staging activation, or production activation has occurred.

## Rollback

Keep simulators as the default, disable provider configuration, and restore the
previous client behavior through a forward revert of this branch. Database
schema and accepted identity/session data are not rewritten by this follow-up.
