# Background Jobs and Scheduling

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
>
> **Master Bible SHA-256:** `b033843510613220548514af8504cb3ba3f7200e315460519402014085fdfc1d`

## Milestone ownership

Milestone 5 introduces the transactional outbox, inbox/deduplication records,
Celery workers, Celery Beat, bounded expiry, generic retry/repair, and dead-letter
foundations. The domain change and outbox record commit in the same PostgreSQL
transaction. Redis transports work but is never the source of booking,
inventory, payment, permission, or tenant truth.

Milestone 7 owns property-payment reconciliation and late-hold conflict handling.
Milestone 8 owns messaging delivery, status, retry, duplicate prevention, and
fallback through deterministic adapters. Milestone 15 may consume signed,
sanitized events for approved non-authoritative n8n workflows; n8n is not a
Milestone 5 dependency.

## Worker authorization contract

Every worker must reauthorize at execution time using durable backend state. It
derives organization, property, resource, actor/service identity, permission,
current policy, feature flag, evidence, and funding eligibility from trusted
references, never from a queue payload assertion. Delayed, scheduled, retried,
or repaired work receives the same check. Unknown, stale, disabled, expired, or
cross-tenant state fails closed without a side effect.

Payloads contain only minimum tenant-bound resource references, command/event
ID, idempotency key, schema version, trace ID, issue/expiry time, attempt, and
integrity metadata. Secrets, raw credentials, unrestricted guest data, provider
payloads, transcripts, recordings, and model output do not travel in generic
job payloads.

## Core job groups

- Reservation: hold expiry, safe reservation repair, and outbox publication.
- Payments: M7 webhook normalization/reconciliation and audited conflict tasks.
- Messaging: M8 simulated/provider-adapter delivery and callback/handoff tasks.
- Voice: post-processing and approved redaction, never live-call decisions.
- Documents: quarantine scan and controlled parsing under M3 controls.
- Operations: usage rollups, retention deletion, export generation, and evidence
  checks under their owning milestones.

Celery Beat schedules only idempotent commands with bounded deadlines. A
schedule never bypasses a milestone, feature flag, consent, tenant, funding,
provider, or evidence gate.

## Outbox and inbox fields

Durable records include ID, organization/property references, event/aggregate
type and ID, minimal versioned payload or reference, occurred/available/expiry
time, publication state, attempt, normalized error, idempotency/deduplication
key, trace ID, and audit timestamps. Consumer inbox uniqueness is scoped to the
provider/source and event identity.

Publication success does not mean the business operation succeeded. Domain
state changes only through the authoritative deterministic service and its
PostgreSQL transaction.
