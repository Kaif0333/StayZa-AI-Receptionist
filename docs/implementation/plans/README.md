# Milestone Implementation Plans

Repository-specific plans translate approved milestone contracts into exact,
reviewable implementation steps after the current repository has been inspected.

## Current plan

- [Milestone 0 — Repository, Source of Truth, and Local Platform](MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md) — implemented, CI-validated, and accepted by the responsible human on 14 July 2026.
- [Milestone 1 - Authentication, Tenancy, and RBAC](MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md) - approved with ADR-0011 by the responsible human on 14 July 2026; implementation is active on the stacked Milestone 1 branch.

Milestone 1 planning and architecture approval are complete. Tasks 1 through 9
pass their approved dependency, database, API, authentication, tenancy, RBAC,
support-access, audit, OpenAPI/client, and full repository gates locally and in
exact-head GitHub CI. Task 10's accessible authentication and protected hotel
and admin application foundations pass all local component, browser,
integration, build, repository, and security gates and are awaiting exact-head
publication/CI validation.
Implementation must continue in the approved task order with red-green-refactor
and the milestone boundary. Merge to `main` remains deferred by the project
owner.

Future plans must be generated one milestone at a time using:

`docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`

Roadmap contracts do not replace exact file-level implementation plans. An
approved plan does not authorize work outside its milestone boundary.
