# Production Evidence Index

This file indexes real evidence generated during implementation. Planned M2â€“M22
evidence is listed in `machine/evidence-index.json` with status `planned` and
must not be listed here as production evidence until it actually exists.

## Evidence categories

- Build and dependency
- Unit/integration/e2e
- Security
- Tenant isolation
- Booking concurrency
- Payment verification
- Voice evaluation by language
- Accessibility
- Performance/load/chaos
- Database migration
- Backup/restore
- Provider integration
- Staging smoke
- Pilot
- Legal/commercial approvals
- Production release

## Entry format

- Evidence ID
- Milestone/requirement
- Commit/build
- Environment
- Date
- Command/test
- Result
- Artifact path
- Reviewer
- Expiry/revalidation date

Screenshots alone are never sufficient evidence for transactional correctness.

## Accepted evidence â€” Milestone 0

| Evidence ID | Milestone | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-M00-LOCAL-PLATFORM` | M0 | `codex/milestone-00-local-platform` | Jul 2026 | `docs/implementation/evidence/milestone-00/` |

Milestone 0 is implemented and accepted. Repository integrity, toolchain,
Docker platform, FastAPI health, migrations, simulators, brand import, three
Next.js shells, CI, and security gates all pass.

## Implemented evidence â€” Milestone 1 (pending acceptance)

| Evidence ID | Milestone | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-M01-AUTH-TENANCY` | M1 Tasks 1â€“12 | `codex/milestone-01-auth-tenancy-rbac` | Jul 2026 | `docs/implementation/evidence/milestone-01/` |

Milestone 1 implementation is complete. Manual accessibility review
(`HUM-M1-ACCESSIBILITY`) is the outstanding responsible-human gate; acceptance
is pending.

## Candidate evidence â€” Revenue-gated roadmap redesign

| Evidence ID | Status | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-ROADMAP-REDESIGN-CANDIDATE` | `pending_human` | `16d32e1` | 21 Jul 2026 | `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md` |

The roadmap redesign documentation candidate awaits final responsible-human
acceptance. CR-0001 and ADR-0012 are `Accepted`; neither is `Implemented` yet.
No production deployment or provider activation was authorized.
