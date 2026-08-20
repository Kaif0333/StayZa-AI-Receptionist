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
| `EVID-M00-ACCEPTANCE` | M0 acceptance | `codex/milestone-00-local-platform` | 14 Jul 2026 | `docs/implementation/evidence/milestone-00/ACCEPTANCE_REPORT.md` |
| `EVID-M00-TESTS` | M0 tests | `codex/milestone-00-local-platform` | 14 Jul 2026 | `docs/implementation/evidence/milestone-00/TEST_REPORT.md` |

Milestone 0 is implemented and accepted. Repository integrity, toolchain,
Docker platform, FastAPI health, migrations, simulators, brand import, three
Next.js shells, CI, and security gates all pass.

## Accepted evidence — Milestone 1

| Evidence ID | Milestone | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-M01-ACCEPTANCE` | M1 responsible-human acceptance | `7109425dc341c6e6ce3e3057ebe8809080961902` | 29 Jul 2026 | `docs/implementation/evidence/milestone-01/ACCEPTANCE_REPORT.md` |
| `EVID-M01-TASK-10-TESTS` | M1 authentication UI/accessibility automation | `17f75e27bf1c11bbcef948f4dc9fe5b79498f950` | 15 Jul 2026 | `docs/implementation/evidence/milestone-01/TASK_10_TEST_REPORT.md` |
| `EVID-M01-TESTS` | M1 implementation and acceptance tests | `284a404d59b78077bfc33d126c8d04577fed1834` | 15 Jul 2026 | `docs/implementation/evidence/milestone-01/TEST_REPORT.md` |
| `EVID-M01-API-EXAMPLES` | M1 redacted API behavior examples | `284a404d59b78077bfc33d126c8d04577fed1834` | 15 Jul 2026 | `docs/implementation/evidence/milestone-01/api-examples.md` |
| `EVID-M01-DATA-MODEL` | M1 authentication/tenancy data model | `284a404d59b78077bfc33d126c8d04577fed1834` | 15 Jul 2026 | `docs/implementation/evidence/milestone-01/auth-tenancy.dbml` |
| `EVID-M01-ROLLBACK` | M1 migration rollback/reapply | `284a404d59b78077bfc33d126c8d04577fed1834` | 15 Jul 2026 | `docs/implementation/evidence/milestone-01/rollback-report.md` |
| `EVID-M01-SECURITY-MATRIX` | M1 security and tenant boundary | `284a404d59b78077bfc33d126c8d04577fed1834` | 15 Jul 2026 | `docs/implementation/evidence/milestone-01/security-matrix.md` |

Milestone 1 implementation is complete. The project owner's exact statement
`i accept milestone 1` was recorded on 29 July 2026 for recovery head
`422e9e20`, later incorporated in reviewed tree `28b4b3c1`. In direct response
to the requested local visual/manual review and keyboard, 200% zoom, and
screen-reader checks, the owner then stated `i accept it and i tested it also`
for tested tree `7109425dc341c6e6ce3e3057ebe8809080961902`.
`HUM-M1-ACCESSIBILITY` and Milestone 1 are accepted. Detailed route-level notes
and tooling versions were not supplied and are not inferred.

## Candidate evidence — Revenue-gated roadmap redesign

| Evidence ID | Status | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-ROADMAP-REDESIGN-CANDIDATE` | `pending_human` | `83e4e87` | 22 Jul 2026 | `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md` |

The roadmap redesign documentation candidate awaits final responsible-human
acceptance. CR-0001 and ADR-0012 are `Accepted`; neither is `Implemented` yet.
No production deployment or provider activation was authorized.

## Verified change-control evidence — CR-0004 synchronized propagation

| Evidence ID | Status | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-CR0004-SYNCHRONIZED-PROPAGATION` | `verified` | base `4afa383d`; accepted candidate `7341734e…`; uncommitted finalization | 13 Aug 2026 | `docs/implementation/evidence/cr-0004/SYNCHRONIZED_PROPAGATION_REPORT.md` |

This is non-production change-control evidence. Its separate responsible-human
acceptance activates only the bounded preparation lane through 11 November
2026 or an earlier trigger. It does not accept Milestone 2 or Milestone 3,
satisfy Milestone 3 acceptance evidence, begin Milestone 4, authorize real data,
or authorize product code outside implemented CR-0004.

## Corrective evidence — repository recovery

The recovery evidence under
`docs/implementation/evidence/repository-recovery/` records the branch,
security, dependency, worktree, and frontend findings. It is corrective
candidate evidence, not production evidence or Milestone 1 self-acceptance.

| Evidence ID | Status | Commit | Date | Artifact |
|---|---|---|---|---|
| `EVID-REPOSITORY-RECOVERY-CANDIDATE` | `candidate; externally blocked` | `a8501f0` | 22 Jul 2026 | `docs/implementation/evidence/repository-recovery/TEST_REPORT.md` |
