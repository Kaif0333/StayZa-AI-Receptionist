# Milestone 3: Property and commercial configuration

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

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

- `M02` — Milestone 2 is explicitly accepted with both commercial gates satisfied.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work runs in local, CI, and synthetic preview environments with deterministic
simulators and no paid-provider activation. Incremental recurring spend remains
zero. Preview uses synthetic data only and no production secrets. Controlled
import remains disabled by default and cannot be enabled by documentation,
feature presence, or partial scan coverage.

## Scope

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

- Create the exact M03 implementation plan after inspecting M02 acceptance evidence, the M1 tenancy implementation, storage, queues, schemas, and operational import evidence.
- Write failing tests first for tenant scope, permissions, validation, versions, timezone, duplicate rooms, autosave recovery, import quarantine, malware failure, archive/path attacks, formula injection, deletion, audit, and cross-tenant denial.
- Freeze the actual allowlist and per-type size limits only in the approved implementation plan after security and operational review.
- Keep business rules in deterministic domain/application services, not routes, UI components, provider adapters, or n8n.
- Run migrations, focused and full suites, lint, strict types, file-security tests, storage/queue recovery tests, accessibility, and repository validation before requesting acceptance.

## Quantitative exit gates

- `QG-M03-CONFIGURATION-INTEGRITY` — all required property, room, rate/tax/policy precursor, timezone, validation, version, audit, permission, and tenant scenarios pass.
- `QG-M03-IMPORT-MALWARE-SAFETY` — comparator `all` with required-evidence semantics; every reviewed type/size, quarantine, malware, archive/path, formula-injection, tenant-binding, audit, and safe-deletion control passes.
- `QG-M03-CROSS-TENANT-DENIAL` — all unauthorized organization/property object, job, file, and audit access attempts are denied and auditable.

## Required evidence

- `EVID-M03-CONFIGURATION` — planned: property hierarchy, room generation, commercial configuration, timezone, autosave, validation, version, audit, permission, and tenant-isolation evidence.
- `EVID-M03-IMPORT-MALWARE-SAFETY` — planned: reviewed allowlist and size policy, private quarantine, scanner, archive/path, formula-injection, tenant binding, audit, deletion, failure, and disable evidence.
- `EVID-M03-RECOVERY` — planned: stale edit, partial save, storage, queue, scanner, lifecycle, deletion, and operator-recovery evidence.

## Rollback and disable path

Keep controlled import disabled until the required evidence is verified; on any
scan, storage, deletion, tenant, or audit regression, disable new uploads,
quarantine all unresolved objects, stop parsing/publication, preserve safe
manual form and bulk-generation configuration, revoke affected access, and
revert the milestone change without weakening tenant or audit history.

## Ownership and acceptance

- Owner: Product and backend engineering owner.
- Reviewers: Project owner, security reviewer, data reviewer, and accessibility reviewer.
- Acceptance authority: Project owner / responsible human after every blocking gate and required evidence is current.
- Next milestone boundary: Milestone 4 remains blocked until Milestone 3 is explicitly accepted.
