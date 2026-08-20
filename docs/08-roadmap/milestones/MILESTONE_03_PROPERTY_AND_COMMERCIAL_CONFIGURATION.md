# Milestone 3: Property and commercial configuration

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.
> **Implemented sequencing amendment:** `CR-0004` was implemented on
> 13 August 2026 after separate acceptance of validated synchronized candidate
> `7341734e…2526f6`. Only its bounded preparation lane is active through
> 11 November 2026 or an earlier revalidation trigger.

| Field | Value |
|---|---|
| Stable ID | M03 |
| Stage | B |
| Status | `planned` |
| Type | `deterministic_configuration` |
| Critical path | `true` |
| Environment | `local_ci_preview` |
| Provider mode | `simulator` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Product and backend engineering owner |
| Reviewers | Project owner; security reviewer; data reviewer; accessibility reviewer |

## Objective

Build the deterministic, tenant-isolated property and commercial
configuration foundation needed by later inventory, quotation, booking, and
provider milestones without treating configuration completion as provider
activation or go-live readiness.

## Required dependencies

- `M02` — Milestone 2 is explicitly accepted with both commercial gates
  satisfied before full Milestone 3 implementation or acceptance.

Exception: only after `CR-0004` reaches `Implemented`, its bounded
  preparation lane may run while M02 remains planned. This exception does not
  satisfy the M02 dependency or any M03 acceptance gate.

## Optional dependencies

- None.

## External and human gates

- `CR-0004` — implemented; synchronized propagation evidence is `verified` and
  the bounded pre-M02 preparation exception is active until 11 November 2026 or
  an earlier revalidation trigger.

## Environment, provider, and spend boundary

Work runs in local, CI, and synthetic preview environments with deterministic
simulators and no paid-provider activation. Incremental recurring spend remains
zero. Preview uses synthetic data only and no production secrets. Controlled
import remains disabled by default and cannot be enabled by documentation,
feature presence, or partial scan coverage.

### Assumption-gated preparation lane

Before M02 acceptance, implemented `CR-0004` permits only:

- tenant-scoped property basics and optional building/wing/floor hierarchy;
- room types, physical rooms, amenities, meal plans, taxes, policies,
  knowledge, contacts, timezone, currency, and locale;
- manual configuration, deterministic synthetic fixtures, bulk room
  generation, plain-language validation, draft/review/publish versioning,
  optimistic concurrency, RBAC, immutable audit, accessibility, recovery, and
  rollback tests.

The lane remains local/CI/preview, synthetic-only, zero-recurring-spend,
provider-free, and reversible. It excludes real or candidate hotel data,
imports/uploads, rate plans, availability, quotes, holds, reservations,
payments, providers, public-claim promotion, M02 or M03 acceptance, and M04
entry. Field evidence must later reconcile every assumption before M03 can be
accepted.

## Scope

- After `CR-0004` reaches `Implemented`, permit only its bounded pre-M02 preparation lane; keep full implementation and acceptance dependent on M02.
- Connect organizations and properties to the Milestone 1 authentication, tenancy, permission, membership, audit, and support-grant model.
- Configure property basics, buildings, optional wings, floors, room types, rooms, amenities, meal plans, taxes, policies, knowledge, contacts, and property-local time.
- Support bulk room generation and guided configuration without creating duplicate room identity or cross-property references.
- Provide autosave, plain-language validation, draft and published versions, optimistic concurrency, effective dates, review status, and immutable audit events.
- Enforce tenant isolation and permission checks on every object, query, mutation, job, file, and audit record.
- Add controlled import only behind reviewed allowlisted file types and per-type size limits frozen in the later M03 implementation plan from operational evidence.
- Store uploads in private quarantine storage with tenant/property binding on every object and job.
- Perform malware scanning before parsing or publication and keep untrusted bytes unavailable to active configuration.
- Canonicalize, normalize, and validate every archive entry before extraction; reject the entire archive before extracting any entry if a normalized entry is absolute, contains path traversal, resolves outside the private quarantine root, or uses an unsafe link/reparse-point target.
- Defend against archive-bomb payloads, nested archive abuse, decompression/resource exhaustion, path collisions, and platform-specific path ambiguity.
- Neutralize CSV/formula-injection risks for both imported and exported spreadsheet data.
- Produce redacted audit events for upload, scan, parse, validation, publication, rejection, deletion, and administrative review.
- Implement safe deletion from quarantine, active storage, derived artifacts, retry/dead-letter paths, and lifecycle queues.
- Unscanned, scan-failed, unsupported, oversized, malformed, cross-tenant, or deletion-failed objects remain unavailable.
- Cover negative paths for invalid timezone/date data, duplicate room numbers, stale versions, partial autosave, import failure, storage failure, scanner timeout, audit failure, denied permission, and cross-tenant access.

## Explicit non-goals

- Using preparation work to accept M02 or M03, begin M04, enable imports, rates, availability, booking/payment state or providers, use real hotel, guest or candidate data, or promote public claims.
- Telephony, STT, TTS, LLM, WhatsApp, email, SMS, payment, or n8n provider credentials and activation.
- Test calls, live calls, production messaging, payment collection, or final go-live readiness.
- Availability, quote, hold, reservation, payment-confirmation, or booking-state authority.
- Enabling controlled imports before the complete malware-safety gate and evidence pass.
- This roadmap contract invents no numeric upload threshold.
- Accepting extracted AI suggestions without responsible owner review and publication.

## Security, privacy, and tenant impact

- Every database record, object-storage key, import job, scan result, derivative, queue item, and audit event is organization/property scoped.
- Normal application paths must enforce service authorization and PostgreSQL RLS where applicable; support access remains time-limited, reason-specific, audited, and least privilege.
- Private files never use the public asset domain and never become accessible through predictable paths.
- Logs, traces, errors, and audit summaries must redact file contents, formulas, secrets, identity data, and unnecessary PII.
- Scanner failure, timeout, unavailable required coverage, or ambiguous result is a hard failure, not a pass.
- Deletion failure blocks completion and creates a staff-visible remediation path without exposing the object.

## Required work method

- Because `CR-0004` is `Implemented`, create the bounded preparation plan from
  the M1 tenancy/property implementation and synthetic assumptions. It
  must exclude imports, storage/quarantine work, providers, rates,
  transactional state, real data, and M04 work.
- After M02 acceptance and field reconciliation, replace or refresh that plan
  for full M03 by inspecting the accepted M02 evidence, M1 tenancy
  implementation, storage, queues, schemas, and operational import evidence.
- Write failing tests first for tenant scope, permissions, validation, versions, timezone, duplicate rooms, autosave recovery, import quarantine, malware failure, archive/path attacks, formula injection, deletion, audit, and cross-tenant denial.
- Freeze the actual allowlist and per-type size limits only in the approved implementation plan after security and operational review.
- Keep business rules in deterministic domain/application services, not routes, UI components, provider adapters, or n8n.
- Run migrations, focused and full suites, lint, strict types, file-security tests, storage/queue recovery tests, accessibility, and repository validation before requesting acceptance.

## Quantitative exit gates

- `QG-M03-CONFIGURATION-INTEGRITY` — all required property, room, rate/tax/policy precursor, timezone, validation, version, audit, permission, and tenant scenarios pass.
- `QG-M03-IMPORT-MALWARE-SAFETY` — comparator `all` with required-evidence semantics; every reviewed type/size, quarantine, malware, archive/path, formula-injection, tenant-binding, audit, and safe-deletion control passes.
- `QG-M03-CROSS-TENANT-DENIAL` — all unauthorized organization/property object, job, file, and audit access attempts are denied and auditable.

## Required evidence

- `EVID-M03-PREP-SYNTHETIC-CONFIGURATION` — planned: file-level preparation
  plan, assumption-to-schema traceability, migration downgrade/reapply,
  tenant/RBAC/audit/version/concurrency, synthetic-fixture provenance,
  accessibility, rollback, prohibited-boundary, and field-reconciliation
  evidence. This evidence cannot accept M02 or M03 by itself.
- `EVID-M03-CONFIGURATION` — planned: property hierarchy, room generation, commercial configuration, timezone, autosave, validation, version, audit, permission, and tenant-isolation evidence.
- `EVID-M03-IMPORT-MALWARE-SAFETY` — planned: reviewed allowlist and size policy, private quarantine, scanner, archive/path, formula-injection, tenant binding, audit, deletion, failure, and disable evidence.
- `EVID-M03-RECOVERY` — planned: stale edit, partial save, storage, queue, scanner, lifecycle, deletion, and operator-recovery evidence.

## Rollback and disable path

Keep controlled import disabled until the required evidence is verified; on any
scan, storage, deletion, tenant, or audit regression, disable new uploads,
quarantine all unresolved objects, stop parsing/publication, preserve safe
manual form and bulk-generation configuration, revoke affected access, and
revert the milestone change without weakening tenant or audit history.

If CR-0004 expires, is withdrawn, receives contradictory field evidence, or
crosses any prohibited boundary, disable the preparation surface, remove only
its synthetic fixtures, downgrade its migrations through the tested path,
preserve M00/M01 tenant and audit history, and return to the strict M02-before-
M03 entry rule.

## Ownership and acceptance

- Owner: Product and backend engineering owner.
- Reviewers: Project owner, security reviewer, data reviewer, and accessibility reviewer.
- Acceptance authority: Project owner / responsible human only after M02 is
  accepted, preparation assumptions are reconciled against reviewed field
  evidence, and every M03 blocking gate and required acceptance evidence is
  current. Preparation evidence alone cannot accept M02 or M03.
- Next milestone boundary: Milestone 4 remains blocked until Milestone 3 is explicitly accepted.
