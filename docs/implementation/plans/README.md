# Milestone Implementation Plans

Repository-specific plans translate approved milestone contracts into exact,
reviewable implementation steps after the current repository has been inspected.

## Current plan

- [Milestone 0 — Repository, Source of Truth, and Local Platform](MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md) — implemented, CI-validated, and accepted by the responsible human on 14 July 2026.
- [Milestone 1 - Authentication, Tenancy, and RBAC](MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md) - drafted on the stacked Milestone 1 branch; responsible-human plan and ADR-0011 approval are required before implementation.

Milestone 1 planning is complete. No authentication, tenancy, RBAC, support, or
audit code may be written until the responsible human approves the plan and
ADR-0011. Merge to `main` remains deferred by the project owner.

Future plans must be generated one milestone at a time using:

`docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`

Roadmap contracts do not replace exact file-level implementation plans. An
approved plan does not authorize work outside its milestone boundary.
