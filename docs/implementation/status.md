# Implementation Status

## Current milestone

Milestone 0 is implemented and accepted on
`codex/milestone-00-local-platform`. Local gates and GitHub CI pass. Milestone 1
planning is complete on the stacked branch
`codex/milestone-01-auth-tenancy-rbac`. The responsible human must approve the
Milestone 1 implementation plan and proposed ADR-0011 before code work begins.
Merge to `main` remains intentionally deferred until one or two additional
phases provide a meaningful review increment.

## Completed

- Documentation handoff pack generated.
- Accidental package-within-package nesting removed.
- Canonical documentation, agent instructions, machine-readable specifications, and brand sources normalized at the repository root.
- Repository integrity gaps recorded without fabricating missing artifacts.
- Repository-specific Milestone 0 implementation plan created from the inspected
  source of truth, milestone contract, architecture decisions, engineering rules,
  security controls, testing gates, and current repository state.
- Runtime, dependency, container, local-service, test, evidence, rollback, and
  task-level file contracts pinned in the plan.
- Pinned monorepo toolchain and frozen JavaScript/Python dependency graphs implemented.
- Local PostgreSQL, Redis, private MinIO object storage, migration, and guarded synthetic seed implemented.
- Typed health endpoints and deterministic provider simulators implemented and integration-tested.
- StayZa tokens, three themes, shared accessible UI shell, and marketing/hotel/admin application shells implemented.
- Cross-platform bootstrap and maintenance commands, CI, security scanning, dependency audits, and CycloneDX SBOM generation implemented.
- Local lint, formatting, type-check, unit, integration, browser, build, security, migration rollback/reapply, and bounded health-smoke gates passed.
- Milestone 0 test and acceptance evidence recorded under `docs/implementation/evidence/milestone-00/`.
- GitHub Actions run `29352336913` passed repository integrity, quality/build, security/SBOM, and integration/browser acceptance for commit `e00495e1b2c1d483894650a207a05781810174e0`.
- Responsible-human Milestone 0 acceptance recorded on 14 July 2026.
- GitHub Actions run `29354784819` passed every required job for the accepted
  Milestone 0 head commit `26e4eaf2b95d9d48dce7a53391526804e0cc7a32`.
- Exact file-level Milestone 1 authentication, tenancy, RBAC, support-access,
  audit, migration, UI, verification, evidence, and rollback plan drafted.
- Proposed ADR-0011 records the browser-session, CSRF, audience, database-role,
  forced-RLS, and intentional global-table exemption boundaries.

## Next required action

Obtain responsible-human approval of
`docs/implementation/plans/MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md`
and `docs/11-adrs/ADR-0011-auth-session-and-rls-boundaries.md`. After approval,
record reviewer/date in both documents and implement Task 1 using red-green-
refactor. Do not merge to `main` until the project owner explicitly ends the
current merge deferral.

## Blockers

- Five approved brand derivative files referenced by the original v3.1 manifest were not present in the received workspace; Milestone 0 does not depend on them.
- No independent assistive-technology audit transcript accompanies the responsible-human Milestone 0 acceptance; later milestones must retain their own accessibility gates.
- Production accounts, credentials, native-language evaluation, legal approval, and pilot properties are external gates, not Milestone 0 blockers.
