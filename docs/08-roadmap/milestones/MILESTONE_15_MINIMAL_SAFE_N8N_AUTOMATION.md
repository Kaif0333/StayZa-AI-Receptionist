# Milestone 15: Minimal safe n8n automation

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M15 |
| Stage | D |
| Status | `planned` |
| Type | `non_authoritative_automation` |
| Critical path | `true` |
| Environment | `customer_funded_staging` |
| Provider mode | `funded_staging` |
| Spend class | `customer_funded` |
| Funding gate | `COM-D-FUNDS` |
| Owner | Automation and platform engineering owner |
| Reviewers | Project owner; security reviewer; legal/licensing reviewer; operations reviewer |

## Objective

Deploy only a justified, licence-approved, hardened n8n capability for proven
communication and internal-operation workflows while preserving deterministic
backend authority and an immediate manual/disable path.

## Required dependencies

- `M05` — transactional booking, outbox, worker, idempotency, and audit foundations are explicitly accepted.
- `M08` — messaging interfaces, consent, delivery, and fallback are explicitly accepted.
- `M11` — customer-funded staging, secrets, recovery, monitoring, and cost controls are explicitly accepted.

## Optional dependencies

- None.

Queue mode is optional and may be introduced only after measured concurrency, backlog, recovery, and availability evidence justifies its added topology and cost.

## External and human gates

- `LEGAL-M15-N8N-LICENSE` — the exact intended commercial-use, hosting, credential, support, and redistribution model has current written licensing approval.

## Environment, provider, and spend boundary

n8n may run only in the customer-funded staging boundary after licence, demand,
funding, security, backup, and manual-fallback evidence exist. Use approved
StayZa-owned credentials and signed sanitized events. Hotel-owned third-party
credentials must not enter self-hosted n8n without a separately approved
licensing path. Every enabled workflow has an owner, INR cap where applicable,
expiry/review date, quota alert, disable switch, and manual fallback.

## Scope

- Identify a minimal catalog of communication or internal-operation workflows backed by measured demand and an explicit non-authoritative purpose.
- Receive signed, versioned, sanitized events from StayZa through allowlisted endpoints; validate signature, timestamp/replay window, schema, tenant/property binding, idempotency, and source before execution.
- Return execution status through authenticated, idempotent, non-authoritative callbacks or records without direct domain-table access.
- Use approved StayZa-owned credentials, narrow roles, secret injection, encryption, redaction, rotation, expiry, audit, and environment separation.
- Enforce workflow allowlists, versions, disabled state, timeouts, concurrency, rate limits, bounded retries, dead-letter visibility, input/output size limits, and safe expression/node use.
- Keep booking, availability, quotation, payment verification, refund, room overlap, permission, and live-call decisions outside n8n.
- Prohibit direct writes to authoritative booking/payment/inventory tables and prohibit n8n from converting a delivery/execution result into operational truth.
- Back up and restore approved workflow definitions, settings, credential references, and execution metadata without exporting plaintext secrets or unnecessary PII.
- Add queue mode only after measured need and then test worker identity, Redis non-authority, duplicate execution, recovery, poison jobs, backlog, and shutdown.
- Produce and review `EVID-M15-N8N-HARDENING` before any workflow is enabled.

## Explicit non-goals

- Making n8n required for lead intake, booking confirmation, payment verification, refunds, inventory, permission, room overlap, live-call behavior, or emergency operation.
- Deploying the old mandatory pre-pilot main/worker Redis-queue topology without measured need.
- Storing hotel-owned credentials without an approved commercial licensing path.
- Allowing arbitrary community nodes, code execution, unrestricted URLs, dynamic credentials, unbounded retries, unsanitized guest data, or cross-tenant workflows.
- Treating a workflow success, message, screenshot, or callback as booking/payment truth.
- Production go-live, provider selection, public pricing change, or language activation.

## Security, privacy, and tenant impact

- Isolate n8n network, identity, database, webhook, storage, credentials, and admin access from authoritative application services and production audiences.
- Minimize event fields, bind tenant/property/purpose, encrypt secrets, redact execution data, enforce retention/deletion, and prevent guest/payment/transcript content from broad workflow visibility.
- Test tampering, forged/stale/replayed events, SSRF and unsafe redirects/DNS, credential exfiltration, expression/node abuse, cross-tenant execution, duplicate side effects, quota abuse, backup compromise, and disabled-workflow bypass.
- Make scanner, dependency, secret, container, network, backup, and licence evidence fail closed; unavailable or stale required coverage keeps n8n disabled.
- Preserve the transactional outbox and deterministic backend as the only source of operational commands and truth.

## Required work method

- Create the exact M15 implementation plan after documenting measured workflow demand, accepted licence scope, credential ownership, event schemas, topology, threat model, evidence, and manual fallback.
- Write failing tests first for signature/replay/schema/binding, idempotency, disabled workflows, retries, timeouts, tenant scope, credential handling, SSRF, tampering, backup/restore, and no-authoritative-access guarantees.
- Export version-controlled sanitized workflow definitions and pin approved nodes/dependencies; never commit secrets or real payloads.
- Run focused and full automation/outbox/messaging/backend suites, lint, strict types, dependency/secret/container checks, restore drills, licence review, security tests, and repository validation before enablement.

## Quantitative exit gates

- `QG-M15-NON-AUTHORITY` — zero tested n8n paths can read or mutate authoritative booking, availability, payment, refund, permission, overlap, or live-call decisions outside authenticated allowlisted application contracts.
- `QG-M15-HARDENING` — every required signature, replay, schema, tenant, credential, network/SSRF, node, retry, retention, audit, backup, restore, tampering, and disable control passes with required evidence.
- `QG-M15-MANUAL-FALLBACK` — every enabled workflow has a tested disable switch and staff-visible manual path that preserves booking/payment truth.
- `QG-M15-QUEUE-BY-EVIDENCE` — queue mode remains off unless the approved measured-need threshold and its recovery/cost evidence pass.

## Required evidence

- `EVID-M15-N8N-HARDENING` — planned: licence, demand, topology, signed sanitized event, schema, tenant binding, idempotency, credential, SSRF/network, node, retry, tampering, dependency, backup/restore, retention, audit, disable, and manual-fallback evidence.

## Rollback and disable path

Disable the affected workflow or all n8n ingress, revoke/rotate credentials,
stop retries/workers, preserve redacted execution and audit evidence, replay
only from the authoritative outbox after review, and return operations to the
approved backend/manual communication path without changing booking or payment
truth.

## Ownership and acceptance

- Owner: Automation and platform engineering owner.
- Reviewers: Project owner, security reviewer, legal/licensing reviewer, and operations reviewer.
- Acceptance authority: Project owner / responsible human only after the licence gate and `EVID-M15-N8N-HARDENING` are current and verified.
- Next milestone boundary: M15 acceptance contributes to M16; it never authorizes n8n to become authoritative or bypass another gate.
