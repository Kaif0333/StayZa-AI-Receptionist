# Milestone 1 Acceptance Report

**Evidence date:** 15 July 2026

**CI-validated implementation commit:** `284a404d59b78077bfc33d126c8d04577fed1834`

**Original Milestone 1 evidence head:** `52920e5344226e1d2c598ba6ee41d9a217e2416d`

**Owner-acceptance statement date:** 29 July 2026

**Reviewed Milestone 1 scope:** recovery head `422e9e20efc4b7ac662066622697dcb4de2e54f1`,
later incorporated in reviewed Milestone 2 tree
`28b4b3c1266db91aec2f5582ff1f8819b1ff6beb`; final manual-review attestation
bound to tested tree `7109425dc341c6e6ce3e3057ebe8809080961902`

**Overall state:** ACCEPTED — `HUM-M1-ACCESSIBILITY` and the Milestone 1
responsible-human decision are recorded.

Implementation and automated verification are complete for the approved
Milestone 1 scope. On 29 July 2026 the project owner stated exactly
`i accept milestone 1`. In direct response to the requested local
visual/manual review and keyboard, 200% zoom, and screen-reader checks, the
project owner then stated exactly `i accept it and i tested it also`. The
second statement is recorded as the responsible-human attestation for tested
tree `7109425dc341c6e6ce3e3057ebe8809080961902`; it closes
`HUM-M1-ACCESSIBILITY` without inventing route-by-route observations, browser
or assistive-technology versions, or an independent accessibility audit.

This acceptance satisfies the Milestone 1 dependency for Milestone 2. It does
not accept Milestone 2 or `CR-0002`, authorize a merge or deployment, approve
production use, or close any Milestone 2 commercial, legal, operational,
field-performance, brand, or accessibility gate.

## Exit-criterion matrix

| Criterion | State | Evidence |
|---|---:|---|
| Cross-tenant denial | AUTOMATED PASS | API tests return the same non-disclosing HTTP 404 `RESOURCE_NOT_FOUND` for another tenant's real UUID and a random UUID. Direct `stayza_app` SQL tests prove missing/wrong tenant and property context cannot read forced-RLS rows and cannot disable row security. Denial audit insertion is covered. |
| Permission denial | AUTOMATED PASS | A visible same-tenant property returns HTTP 403 `PERMISSION_DENIED` for an agent edit and manager create attempt; no mutation occurs and a `permission_denied` audit event is asserted. |
| Session expiry/revocation | AUTOMATED PASS | Login/logout, session expiry, owner revocation, password-reset revocation, refresh rotation/replay, and concurrent family compromise pass. Final bounded runs each produced exactly one refresh success, five replay denials, then a revoked winner session. |
| Support grant expiry | AUTOMATED PASS | No grant, wrong user/tenant/property, future, expired, revoked, and missing-permission cases deny immediately. Only an active exact-scope grant succeeds; default permissions are read-only and grant use/revoke/denial is audited. |
| Owner access | AUTOMATED PASS | A verified owner creates, reads, and updates only its organization/properties/team foundation. Cross-tenant UUIDs remain hidden, role escalation is rejected, versions are enforced, and browser login sees one API-derived organization. |
| Admin protection | AUTOMATED PASS | Internal administrator login requires TOTP MFA and an `admin` audience. App/admin cookies are not interchangeable, and the real tenant-property API denies the admin session without a support grant. |
| Migration safety | AUTOMATED PASS | Fresh local reset applied `0001`-`0005`; downgrade to `0001` removed all 16 Milestone 1 tables/boundaries; reapply restored identical tables, grants, and catalog counts; rerun was idempotent. Unsafe migration targets fail before Alembic/Docker. |
| Accessibility | AUTOMATION PASS / RESPONSIBLE-HUMAN PASS | Fifteen Chromium journeys cover keyboard submission, linked errors, pending states, 320-pixel reflow, reduced motion, three themes, and serious/critical Axe checks. The project owner attested that the requested local visual/manual review and keyboard, 200% zoom, and screen-reader checks were tested and accepted on exact tree `7109425dc341c6e6ce3e3057ebe8809080961902`. |
| CI and repository integrity | IMPLEMENTATION PASS | Exact implementation commit passed all four GitHub CI jobs and GitGuardian in [run 29437375079](https://github.com/Kaif0333/StayZa-AI-Receptionist/actions/runs/29437375079). Documentation manifest and evidence-head CI must remain green before review/merge. |

## Security, privacy, and tenant impact

- Browser tokens remain host-only HttpOnly cookies; no bearer, refresh, reset,
  MFA challenge, password, TOTP secret, or recovery code is rendered or stored
  in JavaScript-readable browser storage.
- Passwords use Argon2id after keyed preprocessing. Access tokens use fixed
  Ed25519/EdDSA verification and carry identity/session claims, never roles or
  tenant permissions.
- Runtime authorization resolves active membership, property scope, explicit
  permissions, and optional support grants on every request. PostgreSQL forced
  RLS remains a second boundary under the non-bypass `stayza_app` role.
- Support and platform administrator roles have no implicit hotel access.
  Support requires an audited, time-limited, exact-scope grant; administrator
  status is not an RLS bypass.
- Audit events are append-only, recursively redacted, tenant-scoped, and tested
  against runtime update/delete attempts.
- Fixtures are explicitly synthetic and local-only. Random credentials are
  written only to ignored, permission-restricted runtime files. Credentialed
  browser tests disable screenshot, trace, and video artifacts.
- Independent diff review sealed 21/21 Task 11 paths with zero deferred
  coverage and zero canonical findings. Tracked secret and dependency scans
  were also clean.

## Migration and rollback decision

Local rollback/reapply is proven and documented in
[rollback-report.md](rollback-report.md). No production deployment exists, so a
production rollback was neither needed nor authorized. A future production
release must use a reviewed backup/restore and forward-fix plan; the local
destructive reset command must never be used as a production procedure.

## Evidence for project-owner review

- [TEST_REPORT.md](TEST_REPORT.md)
- [security-matrix.md](security-matrix.md)
- [rollback-report.md](rollback-report.md)
- [api-examples.md](api-examples.md)
- [Task 10 UI report](TASK_10_TEST_REPORT.md)
- [DBML data model](auth-tenancy.dbml)
- [GitHub Actions run 29437375079](https://github.com/Kaif0333/StayZa-AI-Receptionist/actions/runs/29437375079)

## Known limitations

- The responsible-human accessibility gate is closed by the project owner's
  direct testing and acceptance attestation. Detailed per-journey notes,
  browser/device versions, and assistive-technology versions were not supplied,
  so this report does not represent an independent accessibility audit.
- Chromium is the only automated browser in the current approved matrix.
- Real email/SMS delivery, production infrastructure, production secrets,
  legal approval, native-language activation, pilot hotel accounts, and
  production monitoring are later external gates.
- The three web applications are secure Milestone 1 foundations, not final
  marketing or hotel/admin product experiences.
- The bounded authentication test is not a production capacity/SLO claim.
- Milestone 1 has not been deployed and is not represented as production-ready
  for hotel use.

## Reviewer decision

- **Reviewer:** Responsible human / project owner; owner statement recorded
- **Decision:** Accepted
- **Owner-statement date:** 29 July 2026
- **Gate-acceptance date:** 29 July 2026
- **Manual accessibility review:** Responsible-human pass by direct attestation for the requested local visual/manual, keyboard, 200% zoom, and screen-reader checks on tested tree `7109425dc341c6e6ce3e3057ebe8809080961902`
- **Merge authorization:** Not granted; the project owner's one-to-two-phase deferral remains active
- **Milestone 2 authorization:** Milestone 1 dependency satisfied; no Milestone 2 acceptance, merge, or deployment authorization granted
- **Review notes:** Exact statements: `i accept milestone 1` and, in direct response to the requested manual checks, `i accept it and i tested it also`. Scope: recovery head `422e9e20efc4b7ac662066622697dcb4de2e54f1`, later incorporated in reviewed tree `28b4b3c1266db91aec2f5582ff1f8819b1ff6beb`, with the manual attestation bound to tested tree `7109425dc341c6e6ce3e3057ebe8809080961902`. No route-by-route observations or tooling metadata are inferred. This record excludes Milestone 2 acceptance, CR-0002, merge, deployment, provider activation, and production release.
