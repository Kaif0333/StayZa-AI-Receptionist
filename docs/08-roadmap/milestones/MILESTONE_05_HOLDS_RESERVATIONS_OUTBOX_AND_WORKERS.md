# Milestone 5: Holds, reservations, outbox, and workers

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M05 |
| Stage | B |
| Status | `planned` |
| Type | `transactional_booking_core` |
| Critical path | `true` |
| Environment | `local_ci` |
| Provider mode | `none` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Booking-domain engineering owner |
| Reviewers | Project owner; security reviewer; database reviewer; operations reviewer |

## Objective

Build the transactionally safe enquiry-to-reservation core, including
inventory-protecting holds, explicit state transitions, idempotent commands,
transactional outbox delivery, shared-domain workers, and auditable repair
paths.

## Required dependencies

- `M04` — Milestone 4 availability and quotation truth is explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work runs in local and CI environments with PostgreSQL, Redis, Celery, and
Celery Beat local services. Redis is non-authoritative. No external provider or
recurring provider spend is required. All booking and worker scenarios use
synthetic or approved test data.

## Scope

- Model enquiries, quotes, holds, hold extension and expiry, approval, reservations, manual confirmation, cancellation intake, no-show, check-in, checkout, room movement, and audited repair commands.
- Enforce the approved reservation and room-allocation state machines and explicit payment-requirement modes.
- Protect active room allocations with PostgreSQL exclusion and concurrency controls over property-local half-open stay ranges.
- Recheck deterministic availability and quote/version requirements before creating a hold and before any late confirmation after expiry.
- Require idempotent commands for retryable side effects and reject reuse of an idempotency key with a different request.
- Persist domain state, immutable audit, and transactional outbox events in the same database transaction.
- Implement Celery worker and Celery Beat scheduler entry points that import the shared backend domain package instead of duplicating business logic.
- Process hold expiry, outbox publication, retries, reconciliation triggers, and repair queues with bounded attempts, backoff, dead-letter visibility, and safe replay.
- Keep workers, routes, UI, voice, n8n, and provider adapters unable to bypass domain authorization, transition rules, inventory constraints, or payment requirements.
- Provide explicit degraded operation when Redis, workers, notification delivery, or read models fail while preserving PostgreSQL booking truth and manual hotel operation.
- Cover last-room concurrency, overlapping allocation, expiry during payment, duplicate command, invalid transition, stale version, worker crash, outbox replay, poison event, repair denial, and cross-tenant access.

## Explicit non-goals

- Real payment gateways, messaging providers, telephony, voice runtime, or n8n deployment.
- Confirming an online prepayment or deposit without a later verified provider event.
- Automatic confirmation under inventory-authority arrangement 3.
- Allowing the LLM, n8n, routes, workers, or UI components to mutate booking truth outside authorized domain commands.
- Treating Redis, Celery, read models, messages, screenshots, or transcripts as booking authority.

## Security, privacy, and tenant impact

- Every command, query, allocation, reservation, audit event, outbox event, task, and worker execution carries validated organization/property scope.
- Enforce backend permissions, service identity/audience for internal workers, RLS where applicable, idempotency scope, optimistic concurrency, and foreign-key tenant consistency.
- Redact PII from logs, traces, queue error payloads, dead-letter views, and operational alerts.
- Prevent unsafe serialization, arbitrary task invocation, unbounded retries, poison-message loops, and cross-tenant queue consumption.
- Preserve an immutable history for transitions and repairs; never delete or rewrite confirmed booking/payment facts to simplify recovery.

## Required work method

- Create the exact M05 implementation plan after inspecting accepted M04 services, final migrations, allocation rules, worker entry points, and repository instructions.
- Write failing tests first for every state transition, inventory constraint, idempotency rule, concurrency case, outbox transaction, worker retry, recovery, degraded path, and tenant boundary.
- Keep business logic in domain/application services and share it across API, worker, and scheduler entry points.
- Make migrations forward- and rollback-safe and test the exclusion strategy against the final schema.
- Run focused and full booking/repository/API/worker suites, migrations, lint, strict types, concurrency/load checks, security tests, and repository validation before acceptance.

## Quantitative exit gates

- `QG-M05-ZERO-ALLOCATION-OVERLAP` — zero overlapping active allocations occur across all last-room, manual-booking, move, extension, expiry, and retry scenarios.
- `QG-M05-IDEMPOTENT-STATE-TRANSITIONS` — every retryable command and provider-independent transition is idempotent and every invalid transition is denied.
- `QG-M05-OUTBOX-RECOVERY` — all crash, retry, duplicate, poison-event, backlog, and replay scenarios preserve one authoritative domain outcome and auditable delivery state.
- `QG-M05-TENANT-DEGRADED-OPERATION` — all cross-tenant attempts are denied and booking truth remains operable or safely manual when Redis/workers/read models are degraded.

## Required evidence

- `EVID-M05-BOOKING-INTEGRITY` — planned: state-machine, payment-mode, concurrency, overlap, expiry, manual confirmation, movement, no-show, check-in/out, and repair evidence.
- `EVID-M05-IDEMPOTENCY-OUTBOX` — planned: request-hash, duplicate, transaction, outbox, replay, worker, scheduler, retry, and dead-letter evidence.
- `EVID-M05-TENANT-RECOVERY` — planned: authorization, RLS, service identity, redaction, degraded operation, manual fallback, and cross-tenant denial evidence.

## Rollback and disable path

Disable new automated holds or affected transitions, preserve existing
reservation and allocation truth, route new requests to authorized staff/manual
approval, stop or drain affected workers, retain outbox/dead-letter evidence,
repair only through audited commands, and revert the affected implementation
without dropping constraints or rewriting immutable history.

## Ownership and acceptance

- Owner: Booking-domain engineering owner.
- Reviewers: Project owner, security reviewer, database reviewer, and operations reviewer.
- Acceptance authority: Project owner / responsible human after all quantitative gates and required evidence are current.
- Next milestone boundary: Dependent Milestones 6 and 7 remain blocked until Milestone 5 is explicitly accepted.
