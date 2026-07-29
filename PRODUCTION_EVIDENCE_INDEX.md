# Production Evidence Index

This file indexes real evidence generated during implementation. Planned M2–M22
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

## Accepted evidence — Milestone 0

| Evidence ID | Milestone | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-M00-LOCAL-PLATFORM` | M0 | `codex/milestone-00-local-platform` | Jul 2026 | `docs/implementation/evidence/milestone-00/` |

Milestone 0 is implemented and accepted. Repository integrity, toolchain,
Docker platform, FastAPI health, migrations, simulators, brand import, three
Next.js shells, CI, and security gates all pass.

## Implemented evidence — Milestone 1 (owner statement recorded; evidence gate open)

| Evidence ID | Milestone | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-M01-AUTH-TENANCY` | M1 Tasks 1–12 | `codex/milestone-01-auth-tenancy-rbac` | Jul 2026 | `docs/implementation/evidence/milestone-01/` |

Milestone 1 implementation is complete. The project owner's exact statement
`i accept milestone 1` was recorded on 29 July 2026 for recovery head
`422e9e20`, later incorporated in reviewed tree `28b4b3c1`. No per-journey
keyboard-order, visible-focus, 200% zoom/reflow, or screen-reader observations
were supplied. `HUM-M1-ACCESSIBILITY` therefore remains `pending_evidence`;
Milestone 1 is not marked accepted.

## Candidate evidence — Revenue-gated roadmap redesign

| Evidence ID | Status | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-ROADMAP-REDESIGN-CANDIDATE` | `pending_human` | `83e4e87` | 22 Jul 2026 | `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md` |

The roadmap redesign documentation candidate awaits final responsible-human
acceptance. CR-0001 and ADR-0012 are `Accepted`; neither is `Implemented` yet.
No production deployment or provider activation was authorized.

## Corrective evidence — repository recovery

The recovery evidence under
`docs/implementation/evidence/repository-recovery/` records the branch,
security, dependency, worktree, and frontend findings. It is corrective
candidate evidence, not production evidence or Milestone 1 self-acceptance.

| Evidence ID | Status | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-REPOSITORY-RECOVERY-CANDIDATE` | `candidate; externally blocked` | `a8501f0` | 22 Jul 2026 | `docs/implementation/evidence/repository-recovery/TEST_REPORT.md` |
