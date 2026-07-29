# Milestone Implementation Plans

Repository-specific plans translate approved milestone contracts into exact,
reviewable implementation steps after the current repository has been inspected.

## Current plan

- [Repository recovery and Milestone 1 closure](2026-07-22-repository-recovery-and-milestone-01-closure.md) — active corrective plan. It restores a secure and truthful baseline, validates Milestone 1, and keeps Milestone 2 blocked until explicit acceptance.

- [Milestone 0 — Repository, Source of Truth, and Local Platform](MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md) — implemented, CI-validated, and accepted by the responsible human on 14 July 2026.
- [Milestone 1 - Authentication, Tenancy, and RBAC](MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md) - approved with ADR-0011 by the responsible human on 14 July 2026. Its implementation commits are already reachable from `main` through later history. The owner's 29 July 2026 acceptance statement is recorded under the recovery plan, while the manual accessibility evidence remains pending.

Milestone 1 Tasks 1 through 11 pass the approved dependency, database, API,
authentication, tenancy, RBAC, support-access, audit, OpenAPI/client, UI,
failure, security, migration, browser, and repository gates locally and in
exact-product-commit GitHub CI. Task 12 records the validated evidence and asks
the responsible human for review. Milestone 1 owner-acceptance statement is
recorded; `HUM-M1-ACCESSIBILITY` remains pending evidence because no
per-journey keyboard-order, visible-focus, 200% zoom/reflow, or screen-reader
observations were supplied. Milestone 1 remains awaiting human acceptance.
Milestone 2 remains blocked. Milestone 2 must not begin as accepted, merged, or
deployed work before the complete M1 decision is accepted.
The corrected recovery branch has not been merged to `main`. Its pull-request
path now governs delivery, and no further milestone merge occurs until recovery
evidence, accepted `HUM-M1-ACCESSIBILITY`, and GitHub server-side protections
are verified.
Merge to `main` remains deferred.

Future plans must be generated one milestone at a time using:

`docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`

Roadmap contracts do not replace exact file-level implementation plans. An
approved plan does not authorize work outside its milestone boundary. Planning
is dependency-driven: inspect the repository and accepted dependency evidence,
then maintain one active approved implementation plan for one milestone. A
blocked dependency, unresolved human decision, or stale prerequisite blocks the
dependent plan rather than being converted into an assumption.
