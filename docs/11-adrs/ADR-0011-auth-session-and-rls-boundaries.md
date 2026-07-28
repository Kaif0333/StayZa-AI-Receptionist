# ADR-0011: Authentication session and RLS boundaries

## Status

Accepted

## Context

Milestone 1 must establish authentication, organization/property tenancy,
permission-based authorization, support access, and auditable session controls
before operational hotel data exists. StayZa's browser applications run on
separate origins, while PostgreSQL must remain the final defense against an
application query missing tenant scope.

The existing ADR-0006 requires tenant-scoped access and PostgreSQL row-level
security. It does not decide browser token storage, refresh revocation,
cross-origin CSRF behavior, the database role boundary, or which global identity
tables are intentionally RLS-exempt. Those choices must be explicit before code
or migrations are written.

## Decision

### Browser session model

Use a hybrid server-revocable browser session:

- a 10-minute Ed25519-signed JWT access token in a host-only HttpOnly cookie;
- a high-entropy opaque rotating refresh token in a second host-only HttpOnly
  cookie, stored only as a keyed hash in PostgreSQL;
- a server-side session-state lookup on every authenticated request;
- fixed JWT algorithm plus issuer, audience, expiry, not-before, JWT ID, session
  ID, subject, and key-ID validation;
- separate `app` and `admin` audiences;
- no permission or role-name authorization claims in the JWT;
- central logout, password-reset revocation, session administration, absolute
  expiry, idle expiry, and refresh-reuse family revocation.

Production cookies use the `__Host-` prefix, `Secure`, `HttpOnly`, `Path=/`, no
`Domain`, and `SameSite=Lax`. Local HTTP development uses distinct relaxed names
while retaining HttpOnly, path, and SameSite controls. Tokens are never stored
in JavaScript-readable persistent browser storage.

### CSRF and cross-origin model

Use a signed double-submit CSRF value bound to the session or pre-auth nonce,
echoed in a custom request header. Validate configured Origin/Referer values on
cookie-authenticated state changes. Credentialed CORS uses explicit allowed
origins, methods, and headers; wildcards are prohibited.

### Password and MFA model

Use Argon2id with explicit, upgradeable parameters and an application pepper.
Use encrypted TOTP secrets and hashed single-use recovery codes. StayZa support
and administrator identities require MFA before a full session is issued.
Self-registration cannot create internal identities.

### Runtime authorization model

Resolve active memberships and explicit permission strings from PostgreSQL for
each request. Roles seed permission bundles but role-name comparisons never
authorize runtime actions. A support/admin identity has no tenant data access
without an exact, active, time-bounded support grant.

### Database role and RLS model

Use separate database URLs and roles:

- the migration role owns schema objects and is used only by migration commands;
- `stayza_app` is `NOSUPERUSER NOBYPASSRLS`, does not own tenant tables, and is
  used by API/worker runtime.

Use transaction-local settings for authenticated user, organization, property,
audience, and support grant. Tenant repositories still include explicit scope
predicates. Tenant tables use both `ENABLE ROW LEVEL SECURITY` and
`FORCE ROW LEVEL SECURITY`.

Forced RLS tables:

- `organizations`
- `properties`
- `memberships`
- `membership_roles`
- `membership_invitations`
- `support_access_grants`
- `support_grant_permissions`
- `audit_events`

Intentionally RLS-exempt tables:

- `users`: global login identifier lookup before tenant context exists;
- `sessions`: global session validation/revocation before tenant selection;
- `mfa_methods`: authentication-level challenge before tenant selection;
- `verification_tokens`: pre-auth verification challenge;
- `auth_verification_outbox`: encrypted pre-auth delivery intent consumed by a
  narrow dispatcher before a tenant session exists;
- `auth_verification_resend_commands`: opaque encrypted pre-auth commands
  resolved only by a narrow background processor;
- `password_reset_tokens`: pre-auth recovery challenge;
- `roles`, `permissions`, `role_permissions`: immutable global authorization
  catalogs shared by every tenant.

Exemption does not mean broad access. These tables receive least-privilege SQL
grants and are accessible only through dedicated repositories that accept
identity/session keys, never arbitrary list filters. Automated tests prove
cross-user denial and prohibit general enumeration.

The verification outbox stores no plaintext destination or raw token. Its
authenticated ciphertext is bound to the delivery, token, user, organization,
and identifier kind; the runtime role has no delete grant. Registration writes
the identity, hashed token, redacted audit event, and encrypted delivery intent
atomically. Dispatch is at-least-once and occurs only after commit. Resend
rate-limits, encrypts, and persists the same bounded command for every
syntactically accepted identifier before returning the generic response; it
does not query account state in the public request. A `SKIP LOCKED` worker
decrypts under a distinct HKDF/AAD domain and silently completes unknown,
active, or invalid commands. Pending identities receive a new independently
valid token plus encrypted delivery intent. Existing unexpired links remain
valid; the first successful verification atomically consumes every outstanding
token for that user. Command TTLs, retry/lease limits, terminal retention, and
bounded cleanup prevent unbounded queue growth; plaintext identifiers are
never stored or logged.

Audit events are append-only. A narrowly defined database function may append a
redacted denial event when ordinary RLS correctly hides the target row. The
function cannot read or return protected tenant data and is not a general
security-definer query mechanism.

## Rationale

- HttpOnly cookies keep bearer credentials out of JavaScript storage while the
  server-side session record supplies immediate revocation.
- Short-lived signed access tokens provide bounded cryptographic identity and
  explicit audiences without making stale permissions authoritative.
- Rotating opaque refresh tokens make database revocation and reuse detection
  simple and testable.
- CSRF, Origin, CORS, and SameSite controls address different browser attack
  paths and are intentionally layered.
- A non-owner, non-bypass application role plus forced RLS prevents accidental
  ORM omissions from becoming cross-tenant disclosure.
- Explicit exemptions allow pre-auth identity work while documenting the
  compensating repository/grant/test boundary.
- Permission resolution avoids role-name coupling and lets property and support
  scopes remain precise.

## Consequences

- Every authenticated request performs a session lookup and permission/context
  resolution; indexes and bounded performance tests are required.
- Key rotation needs a key-ID-aware verification set and an operational runbook.
- Cookie-based APIs require CSRF and exact CORS configuration in all
  environments.
- Migrations and application runtime cannot share the same database role.
- Tests must run as the application role; owner-role-only tests are insufficient.
- Global identity/session repositories are security-critical review boundaries.
- Adding an RLS exemption, token audience, session storage mechanism, or tenant
  bypass requires a superseding ADR or explicit amendment approval.

## Alternatives

### Authorization permissions embedded in long-lived JWTs

Rejected because membership suspension, role changes, and support-grant expiry
would not take effect immediately and would make tokens a stale authorization
source.

### Tokens in localStorage

Rejected because JavaScript-readable persistent bearer tokens increase the
impact of an XSS flaw and conflict with the approved security architecture.

### Opaque access sessions only

Viable, but rejected for this milestone because explicit audience/key contracts
and future internal boundaries benefit from short-lived signed identity tokens.
The server-side lookup remains mandatory, so JWT possession never bypasses
revocation.

### Database owner used by the application

Rejected because owners normally bypass RLS and would invalidate defense in
depth even when policies appear correct.

### RLS on every global identity table

Rejected because login, recovery, MFA, and session validation occur before a
tenant is selected. Artificial tenant context would complicate global identities
and could create unsafe bootstrap policies. Least-privilege repositories and
cross-user tests are the compensating control.

### Administrator role as implicit tenant bypass

Rejected because it violates support-access governance, least privilege, hotel
trust, and auditability.

## Security/privacy impact

The decision reduces browser token exposure, provides immediate server-side
revocation, prevents audience confusion, and makes tenant isolation enforceable
below the ORM. It also creates security-critical identity/session repositories
that require least-privilege SQL grants, enumeration tests, strict redaction,
and focused review. Authentication identifiers remain confidential data;
passwords, session secrets, MFA material, and recovery challenges remain secret
data and must never enter general logs or audit payloads.

Support/admin status does not authorize hotel-data access. A hotel-visible,
time-bounded grant remains required, so operational support is accountable and
revocable.

## Migration/rollback

Milestone 1 introduces this boundary through additive migration `0002` after
tests demonstrate the running role cannot bypass forced RLS. On a local or empty
environment, rollback revokes application grants, downgrades the migration, and
restores the Milestone 0 database URL. No destructive production rollback or
identity-data loss is authorized by this ADR. Once real identities exist,
rollback requires a separately reviewed forward migration and preservation of
audit/session evidence.

Additive migration `0008_auth_verification_outbox` binds existing and future
verification challenges to their organization and adds the encrypted delivery
queue and opaque resend-command queue with least-privilege runtime grants. Its
downgrade is authorized only for the same local/empty lifecycle test;
environments containing real identities must preserve delivery and verification
evidence through a reviewed forward migration.

## Approval

- Reviewer: Responsible human / project owner
- Decision: Accepted for Milestone 1 implementation
- Date: 14 July 2026
- Notes: Approved together with the Milestone 1 implementation plan. Changes to
  the recorded session, CSRF, database-role, RLS, exemption, or support-access
  boundary require explicit review. The project owner's 28 July 2026 instruction
  to remove the registration delivery dead-end explicitly approved the encrypted
  pre-auth verification outbox exemption and enumeration-safe resend amendment.
