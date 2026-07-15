# Milestone Implementation Plans

Repository-specific plans translate approved milestone contracts into exact,
reviewable implementation steps after the current repository has been inspected.

## Current plan

- [Milestone 0 — Repository, Source of Truth, and Local Platform](MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md) — implemented, CI-validated, and accepted by the responsible human on 14 July 2026.
- [Milestone 1 - Authentication, Tenancy, and RBAC](MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md) - approved with ADR-0011 by the responsible human on 14 July 2026; implementation is active on the stacked Milestone 1 branch.

Milestone 1 planning and architecture approval are complete. Tasks 1 through 5
pass their dependency, database-role, forced-RLS, schema-diff,
rollback/reapply, versioned API, safe-error, CORS, CSRF, password, identifier,
registration, verification, EdDSA token, rotating-session, recovery, Redis
abuse-control, and full local repository gates. Tasks 1 through 4 have exact
published commits that are GitHub CI-green; Task 5 awaits publication and exact
GitHub CI verification.
Implementation must continue in the approved task order with red-green-refactor
and the milestone boundary. Merge to `main` remains deferred by the project
owner.

Future plans must be generated one milestone at a time using:

`docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`

Roadmap contracts do not replace exact file-level implementation plans. An
approved plan does not authorize work outside its milestone boundary.
