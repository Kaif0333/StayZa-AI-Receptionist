# Implementation Status

## Current milestone

Milestone 0 is implemented and accepted on
`codex/milestone-00-local-platform`. Local gates and GitHub CI pass. The
responsible human approved the Milestone 1 implementation plan and ADR-0011 on
14 July 2026. Milestone 1 implementation is active on the stacked branch
`codex/milestone-01-auth-tenancy-rbac`. Task 1's accepted architecture,
dependency, lockfile, license, audit, and SBOM gates pass locally. Merge to
`main` remains intentionally deferred until one or two additional phases
provide a meaningful review increment.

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
- Accepted ADR-0011 records the browser-session, CSRF, audience, database-role,
  forced-RLS, and intentional global-table exemption boundaries.
- Responsible-human approval of the Milestone 1 plan and ADR-0011 recorded on
  14 July 2026; the StayZa brand board was reconfirmed as the visual north star.
- Task 1 red-green repository contract added for accepted ADR status, exact
  authentication dependencies, lockfile resolution, and license registration.
- `pwdlib[argon2]` 0.3.0, PyJWT 2.13.0, email-validator 2.3.0, PyOTP 2.10.0,
  and cryptography 49.0.0 added with exact pins and a regenerated `uv.lock`.
- Authentication dependency license/data-handling implications added to the
  third-party register from authoritative package metadata.
- Task 1 formatting, lint, strict type checking, 40 non-integration Python
  tests, JavaScript tests, repository integrity, secret scanning, dependency
  audits, and JavaScript/Python SBOM generation pass locally.

## Next required action

Publish Task 1 and confirm CI for its exact commit. Then implement Task 2 using
red-green-refactor: the authentication/tenancy schema, separate migration and
runtime database roles, forced RLS policies, transaction-local context, and
migration downgrade/reapply proof. Do not merge to `main` until the project
owner explicitly ends the current merge deferral.

## Blockers

- Five approved brand derivative files referenced by the original v3.1 manifest were not present in the received workspace; Milestone 0 does not depend on them.
- No independent assistive-technology audit transcript accompanies the responsible-human Milestone 0 acceptance; later milestones must retain their own accessibility gates.
- Production accounts, credentials, native-language evaluation, legal approval, and pilot properties are external gates, not Milestone 0 blockers.
