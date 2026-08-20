# Milestone Implementation Plans

Repository-specific plans translate approved milestone contracts into exact,
reviewable implementation steps after the current repository has been inspected.

## Current plan

- Current repository action: execute approved Task 0 preservation and isolation
  for the exact
  [Milestone 3 bounded synthetic configuration preparation plan](MILESTONE_03_BOUNDED_SYNTHETIC_CONFIGURATION_PREPARATION_IMPLEMENTATION_PLAN.md)
  together with its exact
  [v1 schema appendix](M03_PREPARATION_V1_SCHEMA_APPENDIX.md). The two-file
  planning bundle was prepared on 13 August 2026 under implemented `CR-0004`,
  approved by the responsible human on 20 August 2026 as exact bundle
  `af510cbba7336fc11a39b7884d66a4d347e791ebddaf6171f6a5efeeb13d0358`, and
  synchronized in the separate approval record. No preparation product code has
  begun. Full M03 remains dependent on accepted M02; M04 remains blocked.

- [Authentication production-readiness follow-up](2026-08-04-auth-production-readiness.md) —
  locally verified post-Milestone 1 candidate based on merged PR `#19` at
  `4075144`. It prepares managed PostgreSQL, provider-backed verification email,
  origin/audience-bound hotel session recovery, and future environment contracts
  without activating remote Supabase, Resend, SMS, staging, production, or live
  customer data. Full local validation is recorded under
  `docs/implementation/evidence/auth-production-readiness/`; external activation
  gates remain pending.

- [Repository recovery and Milestone 1 closure](2026-07-22-repository-recovery-and-milestone-01-closure.md) — completed corrective plan. Recovery PR `#17` is merged into `main` with its reviewed ancestry preserved, and the accepted Milestone 1 evidence remains authoritative.

- [Milestone 0 — Repository, Source of Truth, and Local Platform](MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md) — implemented, CI-validated, and accepted by the responsible human on 14 July 2026.
- [Milestone 1 - Authentication, Tenancy, and RBAC](MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md) - approved with ADR-0011 by the responsible human on 14 July 2026 and accepted on 29 July 2026. Its implementation commits are already reachable from `main` through later history.

Milestone 1 Tasks 1 through 11 pass the approved dependency, database, API,
authentication, tenancy, RBAC, support-access, audit, OpenAPI/client, UI,
failure, security, migration, browser, and repository gates locally and in
exact-product-commit GitHub CI. Task 12 records the validated evidence and asks
the responsible human for review. Milestone 1 and
`HUM-M1-ACCESSIBILITY` are accepted from the project owner's direct
test-and-accept attestation. Milestone 2 remains planned and unaccepted pending
its own commercial, human, legal, operational, field-performance, and release
gates. Recovery PR `#17`, public-marketing PR `#18`, and premium interaction PR
`#19` are merged; PR `#19` is the `4075144` base of the current authentication
candidate. Those repository integrations do not accept Milestone 2, authorize
full Milestone 3, or activate hotel-product production. Implemented `CR-0004`
provides only its time-bounded synthetic preparation exception.
`CR-0003` records only the previously approved public-marketing integration;
it does not accept this authentication follow-up or any production activation.

Future plans must be generated one milestone at a time using:

`docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`

Roadmap contracts do not replace exact file-level implementation plans. An
approved plan does not authorize work outside its milestone boundary. Planning
is dependency-driven: inspect the repository and accepted dependency evidence,
then maintain one active approved implementation plan for one milestone. A
blocked dependency, unresolved human decision, or stale prerequisite blocks the
dependent plan rather than being converted into an assumption.
