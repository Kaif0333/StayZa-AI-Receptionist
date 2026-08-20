# Milestone Planning Prompt

Plan one approved milestone at a time. Do not implement until the responsible
human approves the exact plan, and do not treat plan approval as acceptance of
the milestone or authorization outside its boundary.

Narrow sequencing exception: only after `CR-0004` reaches `Implemented`, a
separate bounded Milestone 3 preparation plan may be created while Milestone 2
fieldwork remains the active milestone. That plan must remain synthetic-only,
local/CI/preview, zero-recurring-spend, provider-free, reversible, and outside
Milestone 2 or Milestone 3 acceptance. It must not authorize Milestone 4,
imports, rates, availability, booking or payment state, real hotel/guest/
candidate data, provider traffic, or public-claim promotion. Full Milestone 3
planning and acceptance remain dependent on accepted Milestone 2 and field
reconciliation.

## Required reading and precedence

Read `docs/00-governance/SOURCE_OF_TRUTH.md`, then apply its complete precedence:

1. Safety, legal, privacy, tenant isolation, booking integrity, and payment integrity.
2. The Master Product and Development Bible.
3. Approved ADRs.
4. Approved specification supplements listed in `APPROVED_SUPPLEMENTS.md`.
5. Approved change requests.
6. The active repository-specific milestone plan.
7. Other focused specifications.
8. Implemented tests and code.
9. Mockups and exploratory notes.

Then read the active milestone contract, every dependency milestone, the current
implementation/status records, and any closer `AGENTS.md` instructions. Read the
focused specifications required by the milestone's interfaces, quality gates,
evidence IDs, security/privacy boundary, and rollback. Inspect the repository,
worktree, generated artifacts, tests, manifests, toolchains, and current changes
before naming files or commands.

The higher source wins. Record conflicts explicitly and stop for an authority
decision; never average conflicting documents or use older chat/draft guidance
to override the Bible.

## Planning output

Produce an implementation-ready, dependency-driven plan containing:

- milestone objective, in-scope and non-goal boundaries, prerequisite decisions,
  dependency contracts, and explicit blocked/deferred work;
- exact files to create or modify and interfaces consumed/produced, including
  schemas, migrations, generated outputs, adapters, events, permissions, and
  documentation updates;
- business logic placement outside routes, React components, n8n, and provider
  adapters, with deterministic authority and PostgreSQL constraints identified;
- failing tests first for booking, payments, tenancy, permissions, usage, voice
  tools, and every other critical state or trust boundary in scope;
- test layers, exact commands, expected failing reason before implementation,
  expected passing result after implementation, relevant full-suite checks,
  lint, types, security, accessibility, migration, and rollback verification;
- the exact environment, provider, data class, and spend boundary for every
  external or cost-bearing action, including simulator use when credentials are
  unavailable and hard caps/timeouts for any approved real slice;
- each stable Gate ID and Evidence ID with comparator, threshold, minimum sample,
  evidence state, owner, approver, expiry/revalidation trigger, blocked behavior,
  and source contract;
- security, tenant isolation, RBAC, audit, idempotency, privacy, encryption,
  retention, accessibility, observability, provider-failure, cost, support,
  migration, deployment, incident, and rollback impacts;
- small reviewable tasks and coherent commits, with evidence and status updates
  made only after fresh verification.

## Evidence semantics

Use `verified`, `pending-human` (machine value `pending_human`), `planned`,
`stale`, or `rejected` as evidence states. `not-run` and `blocked` are report
execution states only and must not be indexed as evidence. A command, screenshot,
dashboard, report, vendor claim, or generated file is not a pass unless it meets
the fixed evidence contract and required review.

## Hard stops

The plan must state a hard stop when:

- the milestone, dependency, decision, funding, legal, provider, language,
  retention, recording, inventory-authority, or human-acceptance prerequisite is
  missing, unresolved, expired, rejected, stale, or outside approved scope;
- a required threshold/sample is absent or would be selected after seeing data;
- production secrets, external credentials, live data, paid resources, public
  claims, deployment, provider replacement, critical state-machine change,
  public pricing, language activation, or identity-policy change would require
  approval not supplied by the task;
- test-first evidence cannot be produced or a blocking verification fails; or
- the requested work would rewrite accepted history, invent evidence, broaden
  the milestone, or grant LLM/n8n/provider output deterministic authority.

At a hard stop, report the exact blocker, affected gate/decision, safe completed
work, rollback or containment state, and the authority/evidence needed to resume.
