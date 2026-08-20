# CR-0004: Assumption-gated Milestone 3 preparation before field validation

## Identity

- ID: `CR-0004`
- Status: `Implemented`
- Category: Product behavior
- Proposed date: 11 August 2026
- Decision owner: project owner / responsible human
- Implementation state: synchronized propagation validated and separately accepted; bounded preparation authority active

## Affected authority

- `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`
- `docs/08-roadmap/ROADMAP.md`
- `docs/08-roadmap/milestones/MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md`
- `docs/08-roadmap/milestones/MILESTONE_03_PROPERTY_AND_COMMERCIAL_CONFIGURATION.md`
- `AGENTS.md` and equivalent execution guidance
- `docs/implementation/status.md` as the project change log
- `docs/00-governance/change-requests/README.md` as the change-request register
- applicable machine-readable roadmap, dependency, traceability, evidence, and
  documentation records

No authority file is changed while this request is `Proposed`.

## Problem

Milestone 2's technical public-experience candidate exists, but the project
currently lacks the people and access needed for 15–20 hotel-owner/manager
interviews, 5–8 front-desk observations, five sanitized property baselines,
three same-wedge LOIs, and two technical-pilotability reviews.

The current dependency blocks all Milestone 3 entry until Milestone 2 is
accepted. Waiting preserves evidence quality but also prevents work on broadly
applicable, reversible, deterministic property-configuration foundations.

Public secondary research can reduce design uncertainty. It cannot substitute
for the missing field sample or close `COM-M2-ICP` or `COM-M2-LOI`.

## Current requirement

Milestone 3 depends on fully accepted Milestone 2. Both commercial gates and
all Milestone 2 acceptance evidence therefore block Milestone 3 entry.

## Proposed change

Only after this change request reaches `Implemented`—including acceptance of
this exact decision, complete authority/derivative propagation, validation,
and separate responsible-human acceptance of the synchronized final diff—permit
a bounded **Milestone 3 preparation lane** before Milestone 2 field acceptance.

The lane may implement only:

- tenant-scoped property basics;
- optional building/wing/floor hierarchy;
- room types and physical rooms;
- amenities, meal plans, taxes, policies, knowledge, contacts, timezone,
  currency, and locale configuration;
- draft/review/publish versioning, optimistic concurrency, audit, and RBAC;
- manual configuration and deterministic synthetic fixtures; and
- tests for validation, stale edits, tenant isolation, permissions, recovery,
  accessibility, and rollback.

The lane must remain local/CI/preview, synthetic-only, zero-recurring-spend,
provider-free, and reversible. It may not:

- accept or promote Milestone 2 or Milestone 3;
- begin Milestone 4;
- use customer, candidate, guest, or hotel-operational data;
- select or activate telephony, speech, LLM, WhatsApp, payment, email, SMS, or
  storage providers;
- enable controlled imports;
- implement live availability, rates, holds, reservations, payments, booking
  writes, cancellations, refunds, or provider traffic;
- hard-code the provisional wedge, room band, geography, language pair,
  booking-channel mix, staffing model, call volume, or willingness to pay; or
- change public website claims from synthetic/hypothesis to live or verified.

Milestone 3 acceptance remains blocked until Milestone 2 is accepted and the
complete Milestone 3 scope is reconciled against reviewed field evidence.
Milestone 4 remains blocked until Milestone 3 is accepted.

## Reason

The allowed configuration entities and safety boundaries are useful across the
plausible independent-hotel cohorts and already inherit accepted tenancy, RBAC,
audit, and simulator foundations. Building them behind strict synthetic and
revalidation boundaries can create progress without inventing market evidence
or exposing live hotel operations.

The approach accepts a real rework risk. That risk is preferable only if the
model remains configurable and field evidence is required before acceptance.

## Alternatives

1. **Keep the current hard stop.** Lowest rework risk, but no product-domain
   engineering begins until field resources exist.
2. **Pretend desk research completes Milestone 2.** Rejected; it would fabricate
   interviews, baselines, LOIs, and product-market evidence.
3. **Start all of Milestone 3 and Milestone 4 in parallel.** Rejected; it would
   allow unvalidated transactional and inventory behavior.
4. **Build a provider/voice prototype first.** Rejected; voice depends on later
   deterministic truth, evaluation, legal, and funding gates.

## Product impact

- Enables a real, testable property-configuration foundation earlier.
- Preserves the current public website and all synthetic/hypothesis labels.
- Does not claim product-market fit, customer readiness, or launch readiness.
- Requires a field-evidence reconciliation before Milestone 3 acceptance.

## Architecture impact

No new architecture boundary is proposed. Existing Next.js/React, FastAPI,
PostgreSQL/Alembic, tenant isolation, RBAC, audit, and deterministic simulator
decisions remain authoritative. No ADR is required unless implementation later
changes a data, provider, infrastructure, state-machine, or security boundary.

## Security and privacy impact

- Synthetic data only; no real candidate or hotel data enters Git, CI, chat, or
  preview.
- Every record, query, mutation, job, and audit event remains organization- and
  property-scoped.
- No file import or untrusted upload is enabled under this lane.
- No external provider credentials or recurring spend is permitted.
- Logs and errors remain redacted and tenant-safe.
- A field contradiction cannot be “fixed” by weakening isolation, authority,
  audit, payment, booking, or legal controls.

## Explicit supersessions

If accepted and implemented, this request narrowly supersedes only the blanket
M02-to-M03 entry prohibition for the preparation lane above. It does not
supersede:

- Milestone 2 sample sizes, `COM-M2-ICP`, or `COM-M2-LOI`;
- the requirement for accepted Milestone 2 before Milestone 3 acceptance;
- the requirement for accepted Milestone 3 before Milestone 4 entry;
- any booking, payment, provider, voice, security, privacy, tenant, or evidence
  gate; or
- responsible-human acceptance checkpoints.

## Gates and evidence

- New preparation evidence: `EVID-M03-PREP-SYNTHETIC-CONFIGURATION`
- Existing M2 gates remain unresolved: `COM-M2-ICP`, `COM-M2-LOI`,
  `QG-M02-DISCOVERY-SAMPLE`, and `QG-M02-LOI-SAMPLE`
- Existing M3 acceptance gates remain unchanged and cannot be satisfied solely
  by preparation-lane evidence.

Required preparation evidence would include:

- file-level implementation plan;
- assumption-to-schema traceability;
- migrations and rollback/reapply;
- tenant/RBAC/audit/version/concurrency tests;
- synthetic-fixture provenance;
- accessibility and recovery checks; and
- a field-reconciliation checklist that blocks M3 acceptance.

## Expiry and revalidation

If implemented, the preparation authority expires at the earliest of:

- 90 days after `Implemented` status without a responsible-human revalidation;
- receipt of reviewed field evidence that materially contradicts the model;
- any real hotel/customer data entering the lane;
- any proposed provider activation, recurring spend, import enablement, or
  Milestone 4 work; or
- Milestone 2 acceptance, at which point the normal dependency and a refreshed
  Milestone 3 plan apply.

Provider, legal, pricing, and market facts are separately revalidated before
use and at least every 90 days while time-sensitive.

## Data migration

This record authorizes no migration by itself. Every later preparation
migration must have tested downgrade/reapply behavior, preserve accepted
Milestone 1 tenancy/audit history, and avoid real or candidate-derived seed
data.

## Coherent rollback set

Rollback disables the preparation feature surface, removes only its synthetic
fixtures, downgrades its migrations through the tested path, preserves accepted
Milestone 0 and Milestone 1 history, and returns the roadmap to the strict
M02-accepted-before-M03-entry rule. It must not delete audit history or weaken
tenant isolation.

## Tests

Before any later implementation request may claim completion:

- documentation precedence and machine-roadmap consistency;
- schema/model drift and migration downgrade/reapply;
- cross-tenant denial and permission matrices;
- property hierarchy and duplicate-identity validation;
- draft/published versioning and stale-write denial;
- timezone, locale, tax, policy, and missing-authority validation;
- audit immutability and redaction;
- synthetic-only fixture and no-production-secret checks;
- no-import/no-provider/no-booking-state boundary tests;
- accessibility, build, security, SBOM, and repository validation; and
- rollback proof.

## Approval record

- Reviewer: project owner / responsible human
- Decision: accepted
- Decision date: 11 August 2026
- Exact approval wording: `i accept everything begin milestone 3`
- Exact approved scope: the complete CR-0004 decision and its narrowly bounded,
  synthetic-only Milestone 3 preparation lane; implementation authority is
  limited to the lane and exclusions recorded in this change request
- Explicit exclusions: no M2 acceptance, no M3 acceptance, no M4 entry, no
  field-evidence substitution, no live/customer data, no provider activation,
  no recurring spend, no import, and no public claim promotion
- Final synchronized-diff acceptance: completed by the project owner / responsible human
- Final synchronized-diff acceptance wording: `I accept the complete validated CR-0004 synchronized propagation candidate 7341734e0c573c3113e108b8f7cc8367fcd84bd545acd1bb8c074cee8f2526f6 and authorize the disclosed mechanical finalization set to mark CR-0004 Implemented.`
- Implementation date: 2026-08-13
- Reviewed candidate identifier: `7341734e0c573c3113e108b8f7cc8367fcd84bd545acd1bb8c074cee8f2526f6`
- Revalidation date: 2026-11-11

The separately accepted synchronized propagation activates only the bounded
preparation lane. Milestones 2 and 3 remain planned, full Milestone 3 remains
dependent on accepted Milestone 2, and Milestone 4 remains blocked. This
authority expires or requires revalidation at the earliest trigger in the
expiry section above.
