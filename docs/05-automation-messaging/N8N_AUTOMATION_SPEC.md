# n8n Automation Specification

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
>
> **Master Bible SHA-256:** `b033843510613220548514af8504cb3ba3f7200e315460519402014085fdfc1d`
>
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.

## Status and milestone boundary

n8n is disabled and is not required for Milestone 2 lead intake. Milestone 5
implements core background-job and transactional-outbox foundations; Milestone
8 implements simulated messaging; Milestone 12 may activate only the separately
funded real WhatsApp provider slice. Milestone 15 is the first point at which a
minimal n8n deployment may be evaluated for proven internal-operation or
communication demand.

n8n is optional infrastructure, not a domain authority. It never owns lead
acceptance, availability, reservation confirmation, payment or refund truth,
room overlap, price/tax calculation, permissions, or live-call decisions. The
FastAPI domain services and PostgreSQL remain authoritative. Disabling n8n must
leave core hotel operation available through the backend, provider adapters, or
an approved manual path.

## Activation gates

All of the following must be current and accepted before n8n is enabled:

- `M05` transactional booking, outbox, worker, idempotency, and audit foundations
  are explicitly accepted;
- `M08` messaging interfaces, consent, delivery, and fallback are explicitly
  accepted;
- `M11` customer-funded staging, secrets, recovery, monitoring, and cost
  controls are explicitly accepted;
- current `COM-D-FUNDS`, including funded runtime capacity and a recorded
  owner/cost cap;
- measured workflow demand that cannot be met safely by the core worker or a
  provider adapter;
- written `LEGAL-M15-N8N-LICENSE` approval for the exact commercial-use model;
- an approved workflow, topology, data-flow, rollback, and disable record; and
- verified `EVID-M15-N8N-HARDENING` for the exact deployed version and topology.

Evidence state: `EVID-M15-N8N-HARDENING`: `planned`. Missing, stale, expired, or
rejected evidence keeps n8n disabled.

## Minimal deployment progression

Begin with a minimal single-node deployment behind authenticated backend
ingress. Add queue mode only after measured execution volume, reliability, or
isolation evidence shows it is necessary. Do not deploy a main/worker/Redis
topology merely because it is a common n8n pattern. No staging or production
n8n deployment is represented as completed by this document.

Every ingress call authenticates a dedicated StayZa service identity with a
signed, short-lived, audience-bound token, carries a trace ID, and passes an
allowlisted network restriction where possible. Browser or dashboard sessions
are not valid internal-service credentials.

The only accepted input is a sanitized authenticated event emitted by StayZa.
The event contains a stable event ID, minimum tenant/property references,
workflow type, expiry, issued time, nonce, schema version, and integrity proof.
n8n loads no hotel truth from model arguments and cannot write authoritative
booking, inventory, payment, refund, permission, or voice state.

n8n returns execution results only through an authenticated, idempotent,
non-authoritative result callback to an allowlisted StayZa backend endpoint.
The callback authenticates the same service identity with a signed, short-lived,
audience-bound token, carries a trace ID, event ID, workflow ID/version, attempt
ID, and normalized outcome, and passes an allowlisted network restriction where
possible. The backend reauthorizes any downstream work and records the outcome
only as execution telemetry; callback success or failure never becomes booking,
availability, payment, refund, permission, or live-call truth.

## Hardening contract

The exact deployment requires:

- network and admin isolation, least-privilege operator access, and no public
  editor;
- MFA or SSO where supported by the approved deployment and license;
- an explicit node and plugin allowlist;
- no arbitrary community nodes; each community node needs security, license,
  maintenance, provenance, and version review;
- sanitized authenticated inputs with expiry and replay protection;
- an explicit scheme/host/port egress allowlist with redirect and DNS-rebinding
  controls;
- execution-data redaction and retention, tenant-scoped access, and deletion
  evidence;
- secret references rather than credentials in payloads, logs, exports, or
  execution records;
- resource/time limits, bounded retries, idempotency, and a tested kill switch;
  and
- negative authority tests proving a compromised workflow cannot confirm or
  mutate lead, booking, availability, payment, refund, permission, or live-call
  truth.

## Workflow promotion and rollback

Every promoted workflow has a stable workflow ID and workflow version,
versioned export, reviewer approval, dependency inventory, signature or
integrity verification, sanitized test fixtures, expected egress destinations,
and a known-good rollback version. Promotion uses the same reviewed artifact;
editing the live workflow is prohibited.

On invalid input, signature/replay failure, unknown scope, unavailable durable
state, unexpected egress, node drift, evidence expiry, or policy/funding change,
reject execution and alert the owner. Rollback disables ingress and the
workflow, stops further retries, preserves bounded audit evidence, and routes
the operation to the core backend or approved manual fallback.
