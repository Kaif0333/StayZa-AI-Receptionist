# Contributing to StayZa

StayZa is proprietary and confidential. Read `AGENTS.md`, the source-of-truth hierarchy, the active milestone contract, and the approved implementation plan before changing code.

## Work method

- Use a focused branch or isolated worktree and remain inside the declared milestone paths.
- Treat every pull request, including a same-repository teammate branch, as untrusted input.
- Write a failing test first for booking, payments, tenancy, permissions, usage, voice tools, and other critical behavior.
- Keep business rules in domain/application services, providers behind adapters, and PostgreSQL authoritative for inventory.
- Identify Security, Privacy, Tenant isolation, Metering, Observability, Accessibility, Rollback, and Evidence applicability. A `not applicable` result needs a written rationale.
- Pin dependency lockfiles, runtime/model identifiers, container bases, and GitHub Actions. Do not add a dependency without provenance, license, maintenance, and security review.
- Do not add production secrets, real guest/hotel-operational data, provider exports, recordings, screenshots, ignored `.env` files, or runtime artifacts to the repository or a OneDrive-synced worktree.
- Do not weaken a safety rule, expand scope silently, invent evidence, or claim an external GitHub/deployment control is enabled without verification.

## Verification

Run the focused tests first, then applicable repository contracts, formatting, lint, type checks, unit/integration/end-to-end tests, accessibility checks, build, dependency/SBOM checks, and both current-tree and history secret scans. Required unavailable coverage blocks activation; it is not a passing result.

## Pull request evidence

Complete the repository pull-request template. Record the requirement, exact files, test output, security/privacy/tenant impact, migrations, rollback/disable path, evidence IDs, known limitations, and any time-bounded risk exception. Artifacts produced by untrusted PR jobs are evidence candidates only and cannot be promoted or used to seed a trusted cache without independent verification.

Protected-surface ownership is temporarily assigned in `.github/CODEOWNERS`; GitHub branch protection, rulesets, required reviews, protected environments, and private vulnerability reporting remain externally configured evidence.
