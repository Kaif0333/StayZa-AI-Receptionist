# Repository recovery and Milestone 1 closure plan

**Date:** 22 July 2026
**Working branch:** `codex/repository-recovery-and-m1-closure`
**Base:** the remote `main` at recovery start (`c489e3d`)
**Type:** corrective delivery plan; no new product milestone is authorized

## Objective

Return StayZa to one secure, reproducible, and truthful execution state; close
Milestone 1 through its existing acceptance contract; then create and approve
the exact Milestone 2 implementation plan before rebuilding the public website.

## Verified starting state

- Milestone 0 is accepted.
- Milestone 1 implementation and automated evidence exist, but the responsible
  human has not recorded the required keyboard, visible-focus, 200% zoom, and
  screen-reader review or explicit Milestone 1 acceptance.
- Milestone 2 is therefore blocked. A lead-intake slice entered `main` before
  that gate and is being removed from the recovery candidate, while its remote
  feature branch remains preserved for later review.
- The revenue-gated roadmap design and atomic CR-0001/ADR-0012 decision are
  accepted. The synchronized roadmap candidate has not received the exact
  separate Task 14 acceptance required by its plan, so CR-0001 remains
  `Accepted`, not `Implemented`.
- GitHub contribution workflows combined branch-controlled code with
  repository secrets. The recovery candidate deletes them and keeps the local
  exporters, but stale remote refs remain frozen until GitHub-side workflow
  disablement and secret review are proven.
- The founder-provided frontend board is a design reference, not an official
  brand original or authority document.
- GitHub-hosted branch rules, repository secrets, security settings, and
  protected environments cannot be proven from tracked files and require
  dated server-side evidence.

## Recovery sequence

### 1. Contain security and history errors

- Remove secret-bearing contribution workflows.
- Freeze pushes to stale remote refs that still contain those workflows until
  GitHub-hosted containment is verified; do not force-rewrite unmerged history.
- Redact automation network failures so URLs, webhook tokens, response bodies,
  and provider error details cannot enter logs or Airtable health records.
- Restore the roadmap candidate lifecycle and remove the unsupported final
  acceptance record.
- Remove premature Milestone 2 runtime, migration, and tests from the recovery
  baseline without deleting the preserved Milestone 2 branch.
- Keep all product and provider secrets absent from the repository and CI.
- Resolve every current critical/high dependency advisory through a pinned,
  reviewed compatible version; regenerate both SBOMs and rerun builds/tests.

### 2. Normalize repository structure and evidence

- Move the frontend concept into `docs/02-design/references/` with its ingestion
  hash and non-authoritative boundary.
- Refresh the documentation manifest and hash inventories only after all
  intended files are stable.
- Preserve historical Milestone 0 and Milestone 1 plans/evidence; record current
  corrections in new recovery evidence instead of rewriting historical claims.
- Remove only worktrees and local branches whose commits are proven reachable
  from a preserved branch or `main`; never delete unmerged work.

#### Local migration transition for teammates

Commit `c489e3d` briefly published Alembic revision
`0006_business_leads` before the Milestone 2 gate. A teammate who applied it may
have a local database whose `alembic_version` is unknown to the corrected M1
tree. If `pnpm migration:check` reports that revision or a missing revision, do
not stamp, downgrade, or silently discard the database.

- If the database contains anything other than approved synthetic local
  fixtures, stop, preserve/export it, and ask the delivery/security owner for a
  reviewed transition.
- For the standard disposable synthetic local environment only, run the
  guarded `pnpm reset -- --confirm-local-reset` from the verified StayZa
  checkout. It deletes that checkout's local Compose volumes, reapplies the
  accepted chain through `0005_support_audit_boundary`, and reseeds fixtures.
- Never use this transition against a remote, shared, staging, pilot, or
  production database. This is recovery from an unauthorized local-only
  migration, not a production rollback procedure.

### 3. Revalidate Milestone 1

- Run frozen repository, format, lint, type, unit, integration, migration,
  build, browser, accessibility, secret, dependency, and SBOM gates with the
  pinned toolchain.
- Run all three web applications and the API locally from a non-synchronized
  runtime boundary; use synthetic fixtures only.
- Record keyboard order, visible focus, 200% zoom/reflow, and accessibility-tree
  or screen-reader observations for the required journeys.
- Present the exact evidence and request a direct project-owner decision:
  `I accept Milestone 1` or a rejection/correction request.

### 4. Verify GitHub safety before merge

- Publish only this exact recovery head to its same-name remote branch; do not
  directly push product changes to `main` or update an affected stale ref.
- Verify the resulting Actions run list before opening or merging the recovery
  pull request. Prefer disabling the retired workflows and reviewing/removing
  their Airtable and Chat secrets at GitHub before teammate access resumes.
- Verify the current required check names and record server-side evidence for
  protected `main`, no force push/deletion, required pull request review,
  up-to-date branch, no ordinary administrator bypass, and reviewed repository
  and environment secrets.
- Do not call `main` protected until those external settings are verified.
- Close or supersede stale draft pull requests only after their commits and
  evidence are accounted for.

### 5. Start Milestone 2 only after the gate

- Inspect the accepted Milestone 1 evidence and write one file-level Milestone
  2 implementation plan covering discovery, public routes, secure lead intake,
  consent, abuse controls, retention/deletion, backup/export, manual fallback,
  accessibility, low-bandwidth performance, analytics, SEO, and rollback.
- Use the frontend vision board for layout direction while following official
  semantic tokens, truthful copy, responsive/accessibility rules, and the
  milestone scope. Do not prematurely build the full hotel workspace (M06),
  guest operational flow (M07), or full admin platform (M14).
- Resolve the recorded Midnight primary/occupied-token conflict through the
  source-of-truth change process with measured contrast evidence before the
  Milestone 2 design-system freeze; do not silently preserve or overwrite the
  drift.
- Keep public content login-free. Login is only an entry for existing hotel
  customers.
- Label all demonstrations synthetic and remove claims such as “Always
  Perfect,” “No Missed Bookings,” unverified 24/7 coverage, numeric uptime,
  certification, accuracy, customer-count, or production-readiness statements.

## Branch model for the team

```text
main (protected, accepted baselines only)
  └─ codex/repository-recovery-and-m1-closure
       └─ future approved milestone branch

teammate work:
  feat/<milestone>-<bounded-scope>
  fix/<bounded-scope>
  docs/<bounded-scope>
```

Every branch is short-lived, updated before merge, reviewed by someone other
than its author, and deleted only after reachability is verified. No teammate
branch receives repository secrets in CI.

## Completion evidence

The recovery is complete only when:

1. The recovery diff contains no unauthorized Milestone 2 product behavior.
2. Governance documents, machine catalogs, manifests, and tests agree.
3. Security findings are fixed or explicitly recorded with owner and blocking
   state; unsupported external checks remain “not verified.”
4. Pinned full local validation and GitHub CI pass at the exact candidate SHA.
5. Manual Milestone 1 accessibility evidence and the project-owner decision are
   recorded.
6. GitHub `main` protection and secrets are verified outside the repository.
7. The recovery pull request is reviewed and explicitly authorized for merge.

This plan does not authorize production deployment, provider replacement,
public pricing changes, official-logo replacement, a production language,
retention/recording/identity-policy changes, or production-secret rotation.
