# Milestone 1 Authentication, Tenancy, and RBAC Implementation Plan

**Status:** Approved for implementation

**Prepared:** 14 July 2026

**Implementation branch:** `codex/milestone-01-auth-tenancy-rbac`

**Stacked on:** accepted Milestone 0 commit `26e4eaf2b95d9d48dce7a53391526804e0cc7a32`

## Approval gate

This document is the file-level implementation contract required by the
Milestone 1 roadmap contract and `docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`.
Planning does not authorize coding. Implementation may begin only after the
responsible human approves this plan and proposed ADR-0011.

Approval of this plan authorizes only the scope, interfaces, dependencies,
security controls, tests, and evidence described here. It does not authorize a
merge to `main`; the project owner has deferred that merge until one or two
additional phases form a meaningful review increment.

## Goal

Build the identity and authorization foundation that lets a verified user sign
in safely, operate only inside an authorized StayZa organization/property, and
exercise only explicitly granted permissions. Prove session expiry and
revocation, cross-tenant denial, permission denial, time-bounded support access,
administrator MFA, and complete security auditability against real PostgreSQL
RLS and Redis-backed rate limiting.

## Source precedence

Implementation decisions must be resolved in this order:

1. Repository governance and the immutable Master Bible.
2. The Milestone 1 roadmap contract.
3. Accepted ADRs and proposed ADR-0011 once approved.
4. Focused security, API, tenancy, product, design, and engineering specs.
5. This approved implementation plan.
6. The closest applicable `AGENTS.md` instruction.

Conflicts stop implementation and are recorded rather than silently resolved.
No code may weaken a higher-precedence rule.

## Inspected basis

This plan is based on the actual contents of the repository, including:

- `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`
- `docs/00-governance/SOURCE_OF_TRUTH.md`
- `docs/00-governance/APPROVED_SUPPLEMENTS.md`
- `docs/08-roadmap/milestones/MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC.md`
- `docs/03-architecture/MULTI_TENANCY_AND_RBAC.md`
- `docs/03-architecture/API_SPEC.md`
- `docs/03-architecture/API_ERROR_CATALOG.md`
- `docs/03-architecture/API_VERSIONING_AND_COMPATIBILITY.md`
- `docs/03-architecture/DATA_DICTIONARY.md`
- `docs/06-security/SECURITY_ARCHITECTURE.md`
- `docs/06-security/THREAT_MODEL.md`
- `docs/06-security/SECURITY_TEST_PLAN.md`
- `docs/06-security/SECURE_SDLC.md`
- `docs/06-security/ACCESS_REVIEW_AND_KEY_ROTATION.md`
- `docs/06-security/DATA_CLASSIFICATION.md`
- `docs/06-security/PRIVACY_AND_RETENTION.md`
- `docs/07-engineering/API_CONTRACT_TESTING.md`
- `docs/07-engineering/DATA_MIGRATION_AND_BACKFILL.md`
- `docs/01-product/PERSONAS_AND_ROLES.md`
- `docs/01-product/USER_STORIES_AND_ACCEPTANCE_CRITERIA.md`
- `docs/01-product/USER_JOURNEYS.md`
- `docs/02-design/ACCESSIBILITY_AND_LOCALIZATION.md`
- `docs/02-design/FORM_VALIDATION_CATALOG.md`
- `docs/02-design/CONTENT_DESIGN_AND_COPY.md`
- ADR-0001 and ADR-0006
- `machine/roles-permissions.yaml`
- `machine/api-error-catalog.yaml`
- `machine/roadmap.json`
- `machine/requirements-traceability.json`
- the current backend, migrations, apps, shared packages, tests, CI, local
  runtime, and accepted Milestone 0 evidence.

## Architecture

StayZa remains a FastAPI modular monolith. Authentication, tenancy, properties,
audit, and shared security infrastructure are separate modules behind thin API
routers. Application services own use-case transactions. Repositories apply
explicit scope predicates even when PostgreSQL RLS supplies a second boundary.

Browser authentication uses:

- a short-lived Ed25519-signed JWT access token in a host-only, HttpOnly cookie;
- an opaque, high-entropy, single-use rotating refresh token in a second
  host-only, HttpOnly cookie;
- only a keyed hash of the refresh secret in the `sessions` table;
- a server-side session lookup on every authenticated request so logout,
  password reset, expiry, compromise, and administrative revocation take effect
  immediately;
- database-resolved memberships and permissions, never role names embedded as
  authorization truth in access tokens;
- a signed double-submit CSRF token, strict Origin/Referer validation, and an
  explicit credentialed CORS origin allowlist.

Access tokens identify a user, session, audience, issuer, issued/expiry times,
JWT ID, and key ID. They do not carry tenant permissions. JWT algorithms are
hard-coded; caller-provided algorithms are never trusted. The `app`, `admin`,
and later internal audiences are distinct. Browser tokens are never written to
`localStorage` or readable JavaScript storage.

PostgreSQL uses a migration/owner role only for migrations and a separate
`stayza_app` role with `NOSUPERUSER NOBYPASSRLS` for the running API. Tenant
tables use enabled and forced RLS. Per-transaction local GUC values carry the
authenticated user, organization, property, audience, and active support grant.
Each request gets its own SQLAlchemy `AsyncSession` and transaction.

## Pinned dependency additions

The implementation will add exact pins and regenerate `uv.lock`:

| Package | Pin | Purpose |
|---|---:|---|
| `pwdlib[argon2]` | 0.3.0 | Argon2id password hashing and parameter upgrades |
| `PyJWT[crypto]` | 2.13.0 | EdDSA JWT issue/verification with fixed algorithm and claims |
| `email-validator` | 2.3.0 | Canonical email syntax and normalization |
| `pyotp` | 2.10.0 | TOTP enrollment and verification |
| `cryptography` | 49.0.0 | Ed25519 key handling and authenticated encryption of MFA secrets |

The dependency snapshot was checked on 14 July 2026. Implementation must rerun
the repository's license register, vulnerability audit, lockfile, and SBOM gates
after adding these packages. No identity SaaS or external authorization service
is introduced.

Primary implementation references:

- [FastAPI OAuth2/JWT security guidance](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/)
- [PyJWT usage and algorithm warnings](https://pyjwt.readthedocs.io/en/stable/)
- [PostgreSQL row security and ALTER TABLE behavior](https://www.postgresql.org/docs/current/sql-altertable.html)
- [SQLAlchemy transaction guidance](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [NIST SP 800-63B authentication requirements](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [NIST SP 800-63B session requirements](https://pages.nist.gov/800-63-4/sp800-63b/session/)
- [Starlette middleware behavior](https://www.starlette.io/middleware/)

## In scope

- User registration with email or E.164 phone identifier.
- Identifier verification through a notifier abstraction and local simulator.
- Login, logout, refresh rotation, session listing/revocation, and expiry.
- Forgot-password and reset-password flows with generic non-enumerating replies.
- TOTP enrollment, challenge, verification, recovery-code hashing, and mandatory
  MFA for StayZa internal administrator/support accounts.
- Organization creation and owner bootstrap.
- Property create/read/update/list and explicit property context.
- Organization memberships, invitations, property-scoped role assignments, and
  explicit permission resolution.
- Roles: `ORG_OWNER`, `PROPERTY_MANAGER`, `FRONT_DESK_AGENT`,
  `STAYZA_SUPPORT`, and `STAYZA_ADMIN`.
- Audited, revocable, reason-specific, time-limited support grants that are
  read-only by default.
- Append-only security and business audit events with PII/secret redaction.
- Versioned `/api/v1` contracts, common error envelope, request/trace IDs,
  OpenAPI artifact, typed frontend API client, and three minimal auth surfaces.
- Real PostgreSQL RLS, Redis rate limits, migrations, local synthetic fixtures,
  tests, CI gates, rollback evidence, and milestone acceptance evidence.

## Explicitly out of scope

- Hotel onboarding workflows beyond organization/property foundation records.
- Room types, rooms, rates, inventory, bookings, guests, payments, billing,
  voice AI, telephony, WhatsApp, n8n, and external provider activation.
- Final marketing pages, final dashboards, operational hotel modules, or a
  complete support impersonation console.
- Real email/SMS delivery, production DNS, production credentials, production
  deployment, SSO, social login, passkeys, or OAuth federation.
- Native-language activation, final legal/privacy approval, or claiming an
  independent assistive-technology audit.
- A merge to `main`.

## Non-negotiable security contracts

### Passwords and identifiers

- Normalize passwords with Unicode NFC and accept spaces and Unicode.
- Require 15-128 code points for a password-only account; do not impose
  composition rules or silently truncate.
- Reject a repository-maintained common/compromised-password blocklist without
  sending password material to an online service.
- Hash with Argon2id at no less than 19 MiB memory, 2 iterations, and parallelism
  1; tune upward only after a recorded bounded performance test.
- Add an application pepper from secret storage as defense in depth. Never log
  passwords, password hashes, tokens, MFA secrets, or recovery codes.
- Normalize emails with `email-validator`; canonical phone values must match
  E.164 (`+` and 8-15 digits). Preserve a separate display value only when
  needed; uniqueness applies to canonical identifiers.
- Registration, verification resend, forgot-password, and login failures return
  messages that do not disclose account existence.

### Sessions, cookies, and CSRF

- Production cookies use `__Host-` names, `Secure`, `HttpOnly`, `Path=/`, no
  `Domain`, and `SameSite=Lax`; local development uses clearly named relaxed
  cookies only because HTTP localhost cannot set `Secure` cookies.
- Access lifetime: 10 minutes. Refresh idle lifetime: 24 hours. Absolute session
  lifetime: 7 days for hotel users, 12 hours for support/admin users.
- Rotate refresh tokens on every use. Reuse of an already-rotated token revokes
  the entire token family and emits a high-severity audit event.
- Logout revokes the current session. Password reset revokes every session and
  verification/recovery token for the user. Session administration is
  owner-only for other users and audited.
- CSRF protection is mandatory on all cookie-authenticated state changes. The
  CSRF value is bound to the session or anonymous pre-auth nonce, signed, sent in
  a readable cookie, and echoed through a custom header. Login, registration,
  recovery, and verification mutations are covered too.
- CORS uses explicit configured origins, methods, and headers when credentials
  are enabled. Wildcards are forbidden.

### Authentication abuse controls

- Redis rate limits apply per normalized identifier hash and per IP to login,
  register, resend, reset, refresh, and MFA endpoints.
- Progressive backoff is stored server-side; the public response remains
  generic. Successful authentication clears only the appropriate counter.
- Verification, password-reset, invitation, and MFA enrollment challenges are
  high-entropy, single-use, purpose-bound, hashed at rest, short-lived, and
  consumed atomically.
- Self-registration can create only an organization owner. It can never create
  `STAYZA_SUPPORT` or `STAYZA_ADMIN` identities.
- Internal accounts require TOTP MFA before an authenticated admin/support
  session is issued. Sensitive owner actions expose a reauthentication/MFA hook;
  the full owner-MFA rollout can be activated later without changing contracts.

### Tenancy and authorization

- Authorization checks explicit permission strings. Runtime business logic must
  never authorize by comparing a role name.
- An organization owner has only hotel-tenant permissions, never platform-admin
  permissions.
- A property manager or front-desk agent is constrained to assigned properties.
- Requests set tenant context only after resolving an active membership and
  permission. Client-supplied organization/property IDs are never trusted alone.
- Cross-tenant object access returns `404` to avoid existence disclosure and
  records a redacted denial event. A visible object with insufficient permission
  returns `403` and records permission denial.
- Tenant repositories include explicit organization/property predicates even
  under RLS. Bulk and relationship queries receive the same protection.
- Tenant tables use `ENABLE ROW LEVEL SECURITY` and `FORCE ROW LEVEL SECURITY`.
  The running application role must be proven unable to bypass RLS.
- RLS-exempt global identity/session tables and the reason for each exemption
  are recorded in ADR-0011. Access is limited to dedicated repositories and
  least-privilege grants.

### Support access

- Support tenant access is disabled by default.
- Only an authorized owner/manager can create a grant.
- A grant identifies organization, optional property, support user, exact
  permission subset, reason, start, expiry, creator, revoker, and status.
- Default grant permissions are read-only. Write permissions require explicit
  selection from a restricted allowlist and a confirmation/reason.
- Expired, revoked, future, or mismatched grants deny access immediately.
- Grant create/use/revoke/expiry-denial events are audited and visible to the
  hotel. Support cannot grant itself access or extend its own grant.

### Audit and observability

- Audit records are append-only and include actor type/ID, organization,
  property, action, resource type/ID, outcome, reason code, redacted before/after
  values, IP, user agent, request/trace ID, and UTC timestamp.
- Authentication logs use normalized reason codes and pseudonymous identifier
  fingerprints. They do not contain raw tokens, credentials, MFA secrets, or
  unnecessary PII.
- A narrowly granted database function may append denied-access events when RLS
  intentionally prevents ordinary table access. It must not expose protected
  row contents or become a general `SECURITY DEFINER` escape hatch.
- Security events are structured so Milestone 0 health/log tooling and later
  alerting can consume them.

## Data model contract

All primary keys are UUIDs. Mutable records have UTC `created_at`, `updated_at`,
and integer `version` fields for optimistic concurrency where applicable.
Canonical identifiers use database uniqueness constraints. Foreign keys and
delete behavior are explicit; security evidence is retained rather than
cascade-deleted.

| Table | Scope and purpose | RLS |
|---|---|---|
| `users` | Global identity, verified state, canonical email/phone, password hash, disabled state | Exempt; dedicated identity repository |
| `organizations` | Hotel legal/display identity, status, owner bootstrap metadata | Forced tenant RLS |
| `properties` | Tenant property identity, address/timezone/currency/contact/status | Forced tenant/property RLS |
| `memberships` | User-to-organization relationship and active/invited/suspended state | Forced tenant RLS |
| `roles` | Stable system role catalog | Exempt read-only catalog |
| `permissions` | Stable permission catalog | Exempt read-only catalog |
| `role_permissions` | Versioned role-to-permission defaults | Exempt read-only catalog |
| `membership_roles` | Organization- or property-scoped assignments | Forced tenant/property RLS |
| `sessions` | Refresh token family/hash, audience, expiry, MFA level, revocation metadata | Exempt; dedicated auth repository |
| `mfa_methods` | Encrypted TOTP secret metadata and hashed recovery codes | Exempt; dedicated auth repository |
| `verification_tokens` | Hashed single-use identifier verification challenges | Exempt; dedicated auth repository |
| `password_reset_tokens` | Hashed single-use password recovery challenges | Exempt; dedicated auth repository |
| `membership_invitations` | Hashed invitation challenge and tenant membership intent | Forced tenant RLS |
| `support_access_grants` | Time-bounded support-to-tenant authorization | Forced tenant/property RLS |
| `support_grant_permissions` | Exact permissions delegated by a support grant | Forced tenant/property RLS |
| `audit_events` | Append-only authentication, authorization, support, and tenant evidence | Forced tenant RLS with narrow append path |

The migration generates the stable role and permission catalogs. Application
startup never mutates them implicitly. Seed reruns are idempotent.

## Permission catalog

Initial explicit permissions:

- `organization.view`, `organization.edit`
- `property.view`, `property.create`, `property.edit`
- `team.view`, `team.invite`, `team.assign_roles`, `team.suspend`
- `session.view_own`, `session.revoke_own`, `session.manage_organization`
- `audit.view`
- `support.grant_access`, `support.revoke_access`
- `platform.user_admin`, `platform.security_audit`, `platform.support_access`

Default mappings:

- `ORG_OWNER`: all tenant permissions above, but no `platform.*` permission.
- `PROPERTY_MANAGER`: assigned-property view/edit, team view/invite/assignment
  within allowed policy, audit view, and support grant/revoke only when the
  organization policy permits it.
- `FRONT_DESK_AGENT`: assigned-property view plus own-session permissions.
- `STAYZA_SUPPORT`: internal identity only; no tenant permission without an
  active grant, and only the grant's exact permission subset while active.
- `STAYZA_ADMIN`: platform permissions only. Tenant data access still requires
  an explicit support grant; administrator status is not an RLS bypass.

The machine-readable permission file is the generated/validated catalog input,
and the database migration snapshot is reviewed with it. Removing or widening a
permission requires a compatibility and security review.

## API contract

All routes are under `/api/v1`, return the common error envelope, attach
`X-Request-ID` and `trace_id`, and document authentication, tenant context,
permissions, idempotency, and error cases in OpenAPI.

### Authentication

- `GET /auth/csrf`
- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/logout`
- `POST /auth/refresh`
- `POST /auth/verify`
- `POST /auth/verification/resend`
- `POST /auth/forgot-password`
- `POST /auth/reset-password`
- `GET /auth/session`
- `GET /auth/sessions`
- `DELETE /auth/sessions/{session_id}`
- `POST /auth/mfa/enroll`
- `POST /auth/mfa/confirm`
- `POST /auth/mfa/challenge`
- `POST /auth/mfa/recovery`

Registration atomically creates an unverified user, an organization, and an
`ORG_OWNER` membership in `pending_verification` state. The client supplies the
organization name but cannot supply a role. Verification activates the user,
organization, and membership. A failed transaction leaves no partial tenant.
Property creation occurs after verified login.

### Organizations and properties

- `GET /organizations`
- `GET /organizations/{organization_id}`
- `PATCH /organizations/{organization_id}`
- `GET /organizations/{organization_id}/properties`
- `POST /organizations/{organization_id}/properties`
- `GET /properties/{property_id}`
- `PATCH /properties/{property_id}`

### Team and memberships

- `GET /organizations/{organization_id}/memberships`
- `POST /organizations/{organization_id}/invitations`
- `POST /invitations/accept`
- `PATCH /memberships/{membership_id}`
- `PUT /memberships/{membership_id}/roles`
- `DELETE /memberships/{membership_id}` for suspension/revocation semantics,
  not evidence-destroying hard deletion.

### Support access and audit

- `GET /organizations/{organization_id}/support-grants`
- `POST /organizations/{organization_id}/support-grants`
- `DELETE /support-grants/{grant_id}`
- `GET /organizations/{organization_id}/audit-events`

Collection endpoints use bounded cursor pagination, stable ordering, and
tenant-safe filters. PATCH endpoints require a version precondition. Mutation
endpoints that can be retried accept an idempotency key and cannot create
duplicate invitations or grants.

## Error contract

`machine/api-error-catalog.yaml` and the human API catalog will be aligned for:

- `AUTH_INVALID_CREDENTIALS`
- `AUTH_VERIFICATION_REQUIRED`
- `AUTH_MFA_REQUIRED`
- `AUTH_MFA_INVALID`
- `AUTH_SESSION_EXPIRED`
- `AUTH_SESSION_REVOKED`
- `AUTH_REFRESH_REUSE_DETECTED`
- `AUTH_RATE_LIMITED`
- `CSRF_VALIDATION_FAILED`
- `TENANT_CONTEXT_REQUIRED`
- `RESOURCE_NOT_FOUND`
- `PERMISSION_DENIED`
- `SUPPORT_GRANT_REQUIRED`
- `SUPPORT_GRANT_EXPIRED`
- `VERSION_CONFLICT`
- `VALIDATION_ERROR`

Responses must not distinguish an unknown account from a wrong password, reveal
whether a cross-tenant resource exists, or include internal exception details.

## UI contract

These are functional, accessible Milestone 1 surfaces, not final websites:

- Marketing: `/login`, `/register`, `/forgot-password`, `/reset-password`, and
  `/verify`; simple non-marketing layouts per Appendix F.
- Hotel: authenticated account/session view, organization/property selector,
  permission-denied state, session-expired recovery, and minimal property/team
  foundation routes needed to exercise the API.
- Admin: separate login audience, MFA challenge, protected session/status shell,
  and no tenant-data view without a valid support grant.

Shared UI includes labelled form fields, validation summaries, password
visibility controls, accessible status messages, disabled/submitting states,
empty/error/degraded/permission states, keyboard-only operation, visible focus,
reduced motion, mobile layouts, 200% zoom, and WCAG 2.2 AA contrast. Copy comes
from `packages/i18n`; feature components use semantic tokens and do not add
theme hex values.

## File responsibility map

| Area | Create or modify | Responsibility |
|---|---|---|
| Decision | `docs/11-adrs/ADR-0011-auth-session-and-rls-boundaries.md` | Accepted session/JWT, CSRF, RLS, app-role, and exemption boundary |
| Dependencies/config | `pyproject.toml`, `uv.lock`, `.env.example`, `.gitignore`, `services/backend/src/stayza/config.py` | Exact auth dependencies and validated non-secret configuration |
| Database | `services/backend/alembic/env.py`, `services/backend/alembic/versions/0002_auth_tenancy_rbac.py`, `services/backend/src/stayza/infrastructure/database.py` | Owner/app URL split, schema, grants, forced RLS, transaction-local context |
| Common API | `services/backend/src/stayza/api/*`, `services/backend/src/stayza/common/*`, `services/backend/src/stayza/main.py` | Versioning, errors, request IDs, CORS, CSRF, auth/tenant dependencies |
| Authentication | `services/backend/src/stayza/auth/*` | Passwords, JWT, sessions, verification, recovery, MFA, notifier, rate limits |
| Tenancy | `services/backend/src/stayza/tenancy/*` | Organizations, memberships, invitations, permission resolution |
| Properties | `services/backend/src/stayza/properties/*` | Property records and property-context enforcement |
| Support | `services/backend/src/stayza/support/*` | Grant lifecycle and scoped support authorization |
| Audit | `services/backend/src/stayza/audit/*` | Redaction, append-only events, audit query service |
| Scripts | `services/backend/scripts/seed_local.py`, `services/backend/scripts/create_local_auth_fixtures.py`, `scripts/platform.mjs` | Idempotent synthetic roles/users/property and ignored local credentials |
| API client | `packages/api-client/*` | Generated/handwritten typed same-contract fetch client and CSRF handling |
| Shared UI/i18n | `packages/ui/src/auth/*`, `packages/ui/src/forms/*`, `packages/ui/src/states/*`, `packages/i18n/messages/en.json` | Accessible primitives and approved auth copy |
| Marketing app | `apps/marketing-web/src/app/(auth)/*` | Registration, login, verification, recovery |
| Hotel app | `apps/hotel-web/src/app/(protected)/*`, `apps/hotel-web/src/middleware.ts` | Protected foundation views and organization/property context |
| Admin app | `apps/admin-web/src/app/(auth)/*`, `apps/admin-web/src/app/(protected)/*`, `apps/admin-web/src/middleware.ts` | Admin-audience login, MFA, protected shell |
| Machine contracts | `machine/roles-permissions.yaml`, `machine/api-error-catalog.yaml`, `machine/requirements-traceability.json`, `machine/documentation-manifest.json` | Permission/error/traceability truth and integrity manifest |
| API/schema evidence | `docs/api/openapi.json`, `docs/implementation/evidence/milestone-01/auth-tenancy.dbml` | Reviewable API and data model artifacts |
| Tests | backend unit/integration tests, `tests/repository/*`, `tests/e2e/auth-tenancy.spec.ts`, `tests/security/*` | Red/green proof of every exit criterion and security boundary |
| CI/evidence | `.github/workflows/ci.yml`, `docs/implementation/evidence/milestone-01/*`, `docs/implementation/status.md` | Gates, reports, rollback, reviewer acceptance |

Exact module filenames may be split to keep files focused, but their public
interfaces and ownership may not move across these boundaries without updating
this plan before implementation.

---

## Task 1: Approve architecture and lock dependencies

**Files:**

- Modify: `docs/11-adrs/ADR-0011-auth-session-and-rls-boundaries.md`
- Modify: `pyproject.toml`
- Generate: `uv.lock`
- Modify: `docs/07-engineering/THIRD_PARTY_LICENSE_REGISTER.md`
- Create/modify: repository tests for exact dependency and ADR contracts

**Red:** add repository tests requiring accepted ADR status, dependency pins,
license entries, and lockfile consistency. Confirm the tests fail before the
pins are added.

**Green:** mark ADR-0011 accepted with reviewer/date, add exact dependencies,
regenerate the lock, and update the license register.

**Verify:** `uv lock --check`, dependency audit, license test, secret scan, SBOM
generation, and repository validation.

## Task 2: Define schema, roles, RLS, and migration rollback

**Files:**

- Create: `services/backend/alembic/versions/0002_auth_tenancy_rbac.py`
- Modify: `services/backend/alembic/env.py`
- Modify: `services/backend/src/stayza/infrastructure/database.py`
- Create: `services/backend/src/stayza/infrastructure/tenant_context.py`
- Create: auth/tenancy/property/support/audit SQLAlchemy model modules
- Modify: `compose.yaml`, `.env.example`, and configuration tests
- Create: `docs/implementation/evidence/milestone-01/auth-tenancy.dbml`

**Red:** integration tests connect as `stayza_app` and prove that no-policy,
missing-context, wrong-tenant, wrong-property, and attempted RLS-bypass queries
fail. Migration tests prove downgrade/reapply and catalog idempotency.

**Green:** create tables, constraints, indexes, stable catalogs, app-role grants,
forced policies, transaction-local GUC helpers, and a narrowly scoped append
audit function. Configure separate `MIGRATION_DATABASE_URL` and `DATABASE_URL`.

**Verify:** fresh upgrade, downgrade to `0001`, re-upgrade, schema diff, app-role
attribute query (`NOSUPERUSER`, `NOBYPASSRLS`), direct SQL RLS matrix, and no
residual production data in the Milestone 0 `dev_seed` schema.

**Rollback:** revoke app grants, downgrade `0002`, and restore the prior app URL.
Only synthetic/local data exists during this milestone; a production destructive
rollback is not authorized.

## Task 3: Establish common API, errors, request context, CORS, and CSRF

**Files:**

- Create: `services/backend/src/stayza/api/router.py`
- Create: `services/backend/src/stayza/api/dependencies.py`
- Create: `services/backend/src/stayza/common/errors.py`
- Create: `services/backend/src/stayza/common/request_context.py`
- Create: `services/backend/src/stayza/common/security_headers.py`
- Create: `services/backend/src/stayza/auth/csrf.py`
- Modify: `services/backend/src/stayza/main.py`
- Modify: config, error catalogs, and OpenAPI contract tests

**Red:** tests require the version prefix, stable error envelope, request/trace
IDs, security headers, exact CORS origins, pre-auth and authenticated CSRF
rejection, and absence of stack traces/secrets.

**Green:** implement middleware and exception mapping in the required order,
including validation-error normalization and generic 500 handling.

**Verify:** unit tests plus browser-like cross-origin preflight, allowed-origin,
disallowed-origin, missing-CSRF, invalid-CSRF, and replay cases.

## Task 4: Implement passwords, identifiers, registration, and verification

**Files:**

- Create: `services/backend/src/stayza/auth/models.py`
- Create: `services/backend/src/stayza/auth/schemas.py`
- Create: `services/backend/src/stayza/auth/passwords.py`
- Create: `services/backend/src/stayza/auth/identifiers.py`
- Create: `services/backend/src/stayza/auth/tokens.py`
- Create: `services/backend/src/stayza/auth/notifier.py`
- Create: `services/backend/src/stayza/auth/repository.py`
- Create: `services/backend/src/stayza/auth/service.py`
- Create: `services/backend/src/stayza/auth/router.py`
- Create: focused unit and integration tests

**Red:** cover Unicode/length/blocklist/password-upgrade behavior, email/phone
normalization, duplicate races, generic responses, token hashing/single use,
expiry, wrong-purpose tokens, atomic user/org/owner bootstrap, rollback on
failure, and forbidden internal-role registration.

**Green:** implement the notifier interface with capturing test notifier and
clearly labelled local simulator. Production configuration fails closed if no
approved notifier is configured; Milestone 1 never claims real delivery.

**Verify:** registration and verification API examples, concurrent duplicate
attempts, log redaction, no partial rows after forced failure, and seed rerun.

## Task 5: Implement login, rotating sessions, logout, and recovery

**Files:**

- Create: `services/backend/src/stayza/auth/jwt.py`
- Create: `services/backend/src/stayza/auth/sessions.py`
- Create: `services/backend/src/stayza/auth/cookies.py`
- Create: `services/backend/src/stayza/auth/rate_limit.py`
- Extend: auth repository/service/router/schemas
- Create: key-generation/bootstrap support in `scripts/platform.mjs`
- Modify: `.env.example`, `.gitignore`, and auth tests

**Red:** cover fixed EdDSA algorithm, issuer/audience/time/key validation,
malformed tokens, disabled users, session expiry, idle/absolute expiry, rotation,
concurrent refresh, reuse-family revocation, logout, session list/revoke,
password-reset global revocation, rate-limit dimensions, and enumeration safety.

**Green:** generate local-only key/pepper/encryption material into ignored files
with restrictive permissions. Production configuration accepts secret references
only; no key material is committed or printed.

**Verify:** use real Redis for rate-limit/refresh integration tests, inspect
cookie attributes, scan runtime logs and git diff for secrets, and prove central
revocation before and after access-token expiry.

## Task 6: Implement MFA and audience separation

**Files:**

- Create: `services/backend/src/stayza/auth/mfa.py`
- Extend: auth models/repository/service/router/schemas
- Create: internal-account local fixture script
- Create: focused MFA/audience unit and integration tests

**Red:** test encrypted-at-rest TOTP secrets, confirmation before activation,
time-window bounds, replay rejection, hashed one-time recovery codes, enrollment
revocation, challenge expiry, mandatory MFA for support/admin, and app/admin
audience confusion denial.

**Green:** issue a restricted pre-auth challenge until MFA succeeds. Never put
the TOTP secret or recovery codes into logs, audit before/after payloads, URLs,
or persistent browser storage.

**Verify:** admin login cannot obtain an admin session without MFA; an app token
cannot call admin endpoints; recovery-code use invalidates exactly one code.

## Task 7: Implement organizations, properties, memberships, and permissions

**Files:**

- Create: `services/backend/src/stayza/tenancy/{models,schemas,repository,permissions,service,router}.py`
- Create: `services/backend/src/stayza/properties/{models,schemas,repository,service,router}.py`
- Modify: API router and machine permission catalog
- Create: tenancy/property/permission tests

**Red:** encode owner success, property-scoped manager/agent behavior, suspended
membership denial, cross-tenant 404, visible-but-forbidden 403, stale version
conflict, invitation expiry/single use, role-escalation attempts, and direct
repository scope tests.

**Green:** use permission constants and a centralized resolver. Role names may
seed defaults but never decide runtime access. Organization/property context is
resolved from active server-side membership data and set for the transaction.

**Verify:** exhaustive role-permission matrix against machine YAML and database
catalog, randomized cross-tenant IDs, relationship/bulk-query isolation, and
audit events for every denial/mutation.

## Task 8: Implement support grants and tenant-visible audit

**Files:**

- Create: `services/backend/src/stayza/support/{models,schemas,repository,service,router}.py`
- Create: `services/backend/src/stayza/audit/{models,schemas,redaction,repository,service,router}.py`
- Create: support/audit unit and integration tests

**Red:** test no-grant, future, expired, revoked, wrong-user, wrong-tenant,
wrong-property, nondelegable permission, self-grant, self-extension, default
read-only, explicit write grant, immediate revoke, and audit redaction/append-only
behavior.

**Green:** derive support authorization from an active grant on every request;
do not copy its permissions into a long-lived token. Record create/use/deny/revoke
events and expose the tenant-safe audit list.

**Verify:** freeze/advance time around expiry, revoke during an active session,
attempt direct SQL update/delete of audit events, and inspect tenant-visible
records for secret/PII leakage.

## Task 9: Publish OpenAPI, typed client, and machine contracts

**Files:**

- Create: `docs/api/openapi.json`
- Create: `packages/api-client/package.json`
- Create: `packages/api-client/src/*`
- Create: `packages/api-client/tests/*`
- Modify: machine roles/errors/traceability manifests
- Modify: human API/error documentation only where the approved contract needs
  an additive Milestone 1 clarification

**Red:** contract tests compare routes, schemas, status/error codes, permissions,
and machine catalog values. Client tests cover credentials, CSRF refresh, request
IDs, typed errors, aborts, and no token storage.

**Green:** export a deterministic OpenAPI artifact and a small typed fetch client.
Do not create a second source of truth for permissions/errors.

**Verify:** regenerate twice with no diff, validate JSON/YAML, run API contract
tests, and prove all advertised error codes are reachable or explicitly reserved.

## Task 10: Build accessible auth and protected foundation UI

**Files:**

- Create: shared UI auth/form/state components and tests
- Modify: `packages/i18n/messages/en.json`
- Create: marketing auth route group and pages
- Create: hotel protected route group, context selector, account/session pages,
  and middleware
- Create: admin auth/protected route groups, MFA page, and middleware
- Create: component and E2E tests

**Red:** tests cover labels/instructions/errors, focus movement, keyboard use,
password controls, loading/double-submit prevention, generic recovery copy,
session-expired redirect/recovery, permission states, audience separation,
mobile layout, reduced motion, and axe violations.

**Green:** compose semantic-token components and the shared API client. Next.js
middleware may perform optimistic routing only; FastAPI remains the authorization
authority.

**Verify:** Playwright desktop/mobile Chromium journeys, keyboard-only path,
200% zoom screenshots, axe scan, theme matrix, session-expiry flow, and no raw
token/secret in storage or rendered markup.

## Task 11: Complete local fixtures, CI, security, and failure testing

**Files:**

- Modify: `services/backend/scripts/seed_local.py`
- Create: `services/backend/scripts/create_local_auth_fixtures.py`
- Modify: `scripts/platform.mjs`
- Modify: `.github/workflows/ci.yml`
- Create: `tests/e2e/auth-tenancy.spec.ts`
- Create/extend: repository, integration, security, and bounded load tests

**Red:** command-contract tests require deterministic `auth:seed`, migration,
contract, and security commands. CI tests require app-role RLS proof and
Milestone 1 artifacts.

**Green:** generate synthetic verified owner/manager/agent/admin/support accounts
and an active/expired grant scenario. Local credentials go only to an ignored,
permission-restricted runtime file; command output reports its path, not values.

**Verify:** clean bootstrap and full suite from a fresh database; rerun seed;
bounded login/refresh rate tests; secret scan; dependency audit; SBOM; build;
browser suite; migration rollback/reapply; and deterministic teardown.

## Task 12: Record evidence and obtain milestone acceptance

**Files:**

- Create: `docs/implementation/evidence/milestone-01/TEST_REPORT.md`
- Create: `docs/implementation/evidence/milestone-01/ACCEPTANCE_REPORT.md`
- Create: `docs/implementation/evidence/milestone-01/api-examples.md`
- Create: `docs/implementation/evidence/milestone-01/security-matrix.md`
- Create: `docs/implementation/evidence/milestone-01/rollback-report.md`
- Create: redacted runtime/screenshots subdirectories
- Modify: `docs/implementation/status.md`
- Modify: `docs/implementation/plans/README.md`
- Refresh: `machine/documentation-manifest.json`

Record exact commands, versions, commit SHA, pass/fail output, migrations,
OpenAPI hash, data-model artifact, API examples, screenshots, tenant/security
impact, known limitations, rollback proof, accessibility scope, and reviewer.

The mandatory acceptance matrix is:

| Exit criterion | Required proof |
|---|---|
| Cross-tenant denial | API plus direct app-role SQL denial, non-disclosing response, audit event |
| Permission denial | visible same-tenant object returns 403, no mutation, audit event |
| Session expiry/revocation | UI/API expiry, logout, reset, admin revoke, refresh-reuse family revoke |
| Support grant expiry | no/future/expired/revoked denial and active exact-scope success |
| Owner access | verified owner can manage only its organization/properties/team |
| Admin protection | MFA required and admin audience cannot bypass tenant support grant |
| Migration safety | fresh upgrade and tested downgrade/reapply |
| Accessibility | automated and manual keyboard/zoom/reduced-motion evidence, limits stated |
| CI/repository integrity | all required jobs green and documentation manifest current |

Milestone 1 is not accepted by code completion alone. A responsible human must
review the evidence and explicitly accept it. Milestone 2 must not begin before
that acceptance.

## Required verification commands

The implementation may refine command names only by updating command-contract
tests and this plan first. The final run must include:

```powershell
corepack pnpm install --frozen-lockfile
uv sync --frozen --all-groups
corepack pnpm validate:repository
corepack pnpm format:check
corepack pnpm lint
corepack pnpm typecheck
corepack pnpm test
corepack pnpm test:integration
corepack pnpm test:e2e
corepack pnpm build
corepack pnpm security
corepack pnpm migration:check
corepack pnpm openapi:check
corepack pnpm auth:acceptance
```

Focused red/green commands must run after each task. The full suite runs before
publication. CI evidence must refer to the exact reviewed commit, not an older
green commit.

## Implementation sequence and commit boundaries

1. `docs: approve auth and tenancy architecture` - approved ADR and dependency
   contract.
2. `feat(db): add auth tenancy and forced RLS schema` - migration, roles, RLS,
   models, rollback proof.
3. `feat(api): add security request foundation` - errors, request context, CORS,
   CSRF.
4. `feat(auth): add verified registration and recovery`.
5. `feat(auth): add rotating sessions and MFA`.
6. `feat(tenancy): add organizations properties and RBAC`.
7. `feat(security): add support grants and audit events`.
8. `feat(web): add accessible authentication surfaces`.
9. `test: prove milestone one security boundaries` - contracts, E2E, CI.
10. `docs: record milestone one evidence` - artifacts and acceptance request.

Each commit must be independently reviewable and keep already completed gates
green. Commits are pushed to the stacked Milestone 1 branch. No merge to `main`
is performed without a separate explicit owner instruction.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Database owner silently bypasses RLS | Separate runtime role, forced RLS, role-attribute test, direct SQL matrix |
| JWT revocation lag | Server-side session lookup on every authenticated request |
| Refresh replay/race | Single-use rotation, row lock/atomic update, family revocation test |
| Cookie CSRF | signed double-submit, Origin/Referer checks, explicit CORS, SameSite |
| Account enumeration | generic responses, constant-work password verification path, log fingerprinting |
| Privilege escalation | machine catalog, centralized permission resolver, invitation/assignment policy tests |
| Support overreach | no implicit tenant permission, exact expiring grants, read-only default, audit |
| Secret leakage | hashed/encrypted at rest, redaction tests, ignored local material, secret scan |
| Migration lock or rollback failure | additive schema, clean-database rehearsal, downgrade/reapply evidence |
| Frontend treated as security boundary | backend authorization for every action; middleware is UX only |
| Premature product expansion | explicit out-of-scope list and milestone acceptance gate |

## Definition of done

Milestone 1 is complete only when all of the following are true:

- every in-scope API and UI path is implemented from the approved contract;
- all tenant reads/writes are explicitly scoped and protected by forced RLS;
- authorization is permission-based and all five roles pass the matrix;
- registration, verification, recovery, MFA, session expiry, rotation,
  revocation, and abuse controls pass real dependency tests;
- support access is absent by default, time-bound, exact-scope, revocable, and
  audited;
- no credential/token/secret/PII leak is found in logs, responses, browser
  storage, git diff, or evidence;
- migrations upgrade, downgrade, and reapply on a clean local database;
- unit, integration, API contract, browser, accessibility, security, build,
  repository, and bounded load gates pass;
- OpenAPI, DBML, machine specifications, documentation manifest, test report,
  rollback report, screenshots/API examples, and known limitations match the
  exact validated commit;
- GitHub CI is green for the exact commit;
- the responsible human records Milestone 1 acceptance;
- `main` remains unmerged until the project owner separately authorizes it.

## Responsible-human planning approval

- Plan reviewer: Responsible human / project owner
- ADR-0011 reviewer: Responsible human / project owner
- Decision: Approved for implementation
- Date: 14 July 2026
- Notes: The project owner explicitly authorized implementation with “Yes you
  can start it.” The supplied StayZa brand board remains the visual north star;
  accessibility, responsive behavior, operational clarity, and consistent real
  states may improve the execution without replacing the approved identity,
  typography, palette, or three semantic themes. Merge to `main` remains
  deferred.
