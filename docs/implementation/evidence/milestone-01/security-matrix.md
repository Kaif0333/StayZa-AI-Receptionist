# Milestone 1 Security and Tenant-Isolation Matrix

**Evidence date:** 15 July 2026

**Validated implementation commit:** `284a404d59b78077bfc33d126c8d04577fed1834`

**Result:** Automated security and tenant-isolation controls pass. Manual
accessibility review and responsible-human milestone acceptance remain pending.

## Boundary matrix

| Boundary | Primary controls | Verification | Result |
|---|---|---|---:|
| Password storage | Unicode NFC, 15-128 characters, contextual/common blocklist, keyed preprocessing, Argon2id `m=19456,t=2,p=1`, upgrade hook | Password unit tests; registration/recovery integration tests; tracked secret scan | PASS |
| Browser sessions | Fixed EdDSA claims/algorithm, short access lifetime, opaque keyed-hash refresh, durable lookup on every request, host-only HttpOnly cookies | Session unit/integration tests; live owner browser journey | PASS |
| Refresh replay | Single-use rotation, atomic row locking, family compromise revocation, high-severity redacted audit | Sequential and concurrent integration tests; two six-request bounded acceptance runs | PASS |
| CSRF and CORS | Signed double-submit token, cookie binding, allowed Origin/Referer, explicit credentialed origins, no wildcard | API foundation tests; 15 browser journeys | PASS |
| MFA and audiences | AES-256-GCM TOTP storage, replay step tracking, hashed one-time recovery, opaque HttpOnly pre-auth challenge, mandatory internal MFA, app/admin separation | MFA unit/integration tests; live admin browser and bounded acceptance journeys | PASS |
| Abuse controls | Redis Lua counters, keyed identifier/IP dimensions, bounded windows/backoff, generic public failures, fail-closed dependency behavior | Login/refresh integration tests; bounded throttle run | PASS |
| Tenant resolution | Active membership/property resolution, API-derived context, transaction-local GUCs, explicit repository predicates | Tenancy API/repository integration tests | PASS |
| Database isolation | Separate `stayza_app` role, `NOSUPERUSER`, `NOBYPASSRLS`, forced RLS, transaction-local context, pool reset | Direct app-role SQL tests for missing/wrong context and attempted `row_security=off` | PASS |
| Permission enforcement | Permission strings resolved from durable database catalog; role names are never runtime authority | Catalog unit/integration tests; owner/manager/agent matrix | PASS |
| Cross-tenant disclosure | Explicit scope predicates plus RLS; real foreign UUID and random UUID normalize to 404 | `test_cross_tenant_property_ids_are_indistinguishable_and_invites_expire`; RLS isolation tests | PASS |
| Visible denial | Same-tenant object without mutation permission returns 403, does not mutate, and audits denial | `test_property_scoped_manager_invitation_authority_and_suspension` in the tenancy/RBAC integration suite | PASS |
| Support access | Disabled by default; exact user/org/property/permission/window; read-only default; restricted confirmed writes; durable reread per request | Four support/audit integration tests plus support policy unit tests | PASS |
| Administrator tenant access | Platform permissions only; admin audience cannot call app API; explicit support grant required before tenant context | Tenant-context unit test; live E2E and bounded real API denial | PASS |
| Audit integrity | Narrow append function, tenant-scoped reads, recursive redaction, immutable trigger, no credential fields | Audit redaction unit tests; support/audit and direct SQL integration tests | PASS |
| Challenge/token secrecy | Random purpose-bound values; keyed hashes at rest; raw verification/reset/invite values only through notifier boundary; no browser storage | Unit/integration redaction tests; browser storage assertions; secret scan | PASS |
| Local fixture safety | `APP_ENV=local`, exact loopback DB/Redis guards, password-protected Redis, ignored restricted file, no values printed, Redis cleanup limited to `stayza:auth:*` | Fixture integration/unit/command tests; fresh reset and repeated seed | PASS |
| Migration safety | Exact `stayza_local` loopback target, runtime/owner role validation, downgrade to Milestone 0, identical reapply | 2/2 migration tests; CI migration step | PASS |
| Supply chain | Exact pins and frozen locks, audits, tracked secret scan, CycloneDX SBOM | Local `pnpm security`; GitHub security/SBOM job | PASS |

## Required acceptance proof

### Cross-tenant denial

- The tenant API compares another tenant's existing property UUID with a random
  UUID and returns identical HTTP 404 `RESOURCE_NOT_FOUND` results.
- The application database role cannot read organization/property rows with
  missing or wrong tenant/property context.
- `SET LOCAL row_security = off` fails for the non-bypass runtime role.
- Denied access can be appended only through the narrow redacted audit
  function; the function does not expose protected row contents.

### Permission denial

- A property-scoped manager sees only assigned property/audit data.
- Manager creation outside allowed permission and front-desk property edit
  return HTTP 403 `PERMISSION_DENIED`.
- Tests assert no unauthorized state change and a `permission_denied` audit
  reason.

### Session expiry and revocation

- Expired, revoked, disabled, logout, password-reset, old-access, and wrong
  audience paths return the catalog-safe 401 response.
- User session administration revokes a selected noncurrent session without
  revoking the current session.
- Sequential and concurrent refresh reuse revokes the complete family and
  creates only redacted high-severity evidence.

### Support grant state

- No-grant, future, expired, revoked, wrong-user, wrong-tenant, wrong-property,
  and missing-permission states deny on the next request.
- Active access is limited to the grant's exact permission and optional
  property scope.
- Default permissions are read-only; a write requires an allowlisted
  permission, explicit selection, confirmation, and reason.
- Support cannot self-grant or extend its own authority.

## Independent final diff scan

The final implementation candidate received an exhaustive independent diff
review after local verification:

| Measure | Result |
|---|---:|
| Unique changed paths reviewed | 21/21 |
| Security surfaces | 5 |
| Deferred paths | 0 |
| Canonical reportable findings | 0 |
| Sealed artifacts | 8/8 hashes verified |
| Finalizer passes | 2/2 |
| Snapshot stability | Unchanged after sealing |

Snapshot:
`codex-security-snapshot/v1:sha256:325fee332c6980b570d0516260c1f3c3e6c9846db1fb3c64aacb2190c349facb`.

One tooling candidate was safely validated and rejected as a canonical
vulnerability because exploitation required privileged control of the process
environment plus valid destination credentials and introduced no escalation.
The team voluntarily hardened it anyway. Red-first mutation tests produced 26
expected failures; the final guards reject unsafe database and Redis targets
before Docker/writes and repeat validation at the closest migration, seed,
fixture, and Redis cleanup sinks. Errors hide URLs, passwords, and bound SQL
parameters. The rejected candidate remains in the scan ledger for auditability.

## Privacy and data classification

- Test users, hotels, properties, grants, and identifiers are synthetic and
  labeled local-only.
- Credential values live only in ignored restricted runtime files; they are not
  included in this evidence package, console output, CI artifacts, or Git.
- Credentialed Playwright tests set screenshot, trace, and video to `off`.
- Audit serialization recursively redacts password, token, secret, email, phone,
  cookie, authorization, and related sensitive key/value shapes.
- No real guest, hotel, staff, Aadhaar, recording, payment, or production
  provider data is processed by Milestone 1.

## Residual limitations

- Production IAM, secret stores, network policy, backup/restore, monitoring,
  incident response, and deployment are later production-readiness gates.
- Local and CI security results do not establish a production penetration-test
  or compliance certification.
- Real email/SMS delivery is not enabled.
- The current browser matrix is Chromium-only.
- Manual assistive-technology and responsible-human acceptance remain pending.
