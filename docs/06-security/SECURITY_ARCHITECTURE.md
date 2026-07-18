# Security Architecture

**Current approved Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`

> **Authority:** Derived from the StayZa Master Product & Development Bible 1.4, ADR-0012, and milestone contracts. The Master Bible wins on conflict.
> **Deployment truth:** Local/CI foundations exist; this document does not claim that customer-funded staging, paid supervised pilot, revenue-scale, provider accounts, protected environments, or production security services are deployed.

## Authority and fail-closed principles

- The FastAPI domain/application layer and PostgreSQL own authorization and operational truth. Database constraints protect inventory; verified provider events protect online payment state; humans approve exceptions.
- The LLM, UI, voice worker, Redis, read models, queues, messages, screenshots, provider adapters, telemetry, and n8n cannot invent or override availability, price, tax, policy, payment, booking, refund, discount, inventory, permission, or exception truth.
- Every boundary validates identity, audience, tenant/property scope, permission, data class, input, idempotency, and state/version. Missing or ambiguous context is denial, not a default tenant.
- Required coverage or evidence that is missing, rejected, expired, stale, unfunded, unavailable, or not deployed disables the affected feature, provider slice, environment, release, or activation.

## Environment and topology boundary

The exact promotion order is Local -> CI -> Preview -> Pre-revenue public -> Customer-funded staging -> Paid supervised pilot -> Revenue scale. Local/CI/Preview use synthetic data; Preview has no production secrets or guest/hotel-operational data. Pre-revenue public stores only separately scoped consented business-contact leads. Customer-funded staging, when funded and created, uses approved test data only. Real guest/hotel-operational data begins only in an approved paid supervised pilot after M16 and both distinct human decisions.

The source repository/worktrees remain source-only, including when OneDrive-synced. Production secrets, real guest data, provider exports, recordings, screenshots, ignored `.env`, and sensitive runtime artifacts stay in authorized non-synced runtime/secret/evidence systems.

Compact first-pilot compute is permitted only while logical domain, cookie, audience, webhook, voice, database, credential, and tenant boundaries remain enforceable. Before live calls, require managed PostgreSQL backup/PITR, private object storage, non-authoritative Redis, monitoring, rollback/manual fallback, Celery worker and Beat as separate processes where safely co-located, and an independently controllable voice worker. n8n is not a first-pilot prerequisite.

## Identity, session, and step-up

- Human sessions use secure HTTP-only cookies, explicit CSRF protection for cookie-authenticated state changes, safe redirects, narrow audiences, central revocation, rate/brute-force controls, Argon2id password hashing, and MFA according to approved role policy.
- StayZa administrators require MFA. Sensitive owner/admin actions require recent step-up authentication in addition to an active session and base permission: data exports; provider credentials; billing/integration changes; support grants; security/readiness evidence changes; property/language/provider/payment/n8n activation; and emergency-pause/resume controls.
- Step-up is action- and audience-bound, short-lived according to the approved implementation policy, replay-resistant, and invalidated on account/session/grant/credential risk. It never expands tenant/property scope or permission.
- Service identities are workload-specific, short-lived where supported, audience-bound, least privilege, non-interactive, and tenant/property scoped. Voice, worker, scheduler, webhook, n8n, CI, telemetry, and restore identities do not share a broad credential.

## Authorization, tenant isolation, and support

The canonical surface matrix and role/permission contract are in `MULTI_TENANCY_AND_RBAC.md`. Defense in depth requires:

- tenant claims and selected property context validated against current membership;
- explicit backend permission checks and service-layer policy;
- repository-scoped queries and PostgreSQL RLS for tenant-owned production tables;
- application database roles that cannot bypass RLS, with narrowly controlled migration/maintenance roles;
- organization/property-consistent foreign keys and idempotency keys;
- tenant-safe object keys, cache keys, events, jobs, provider/account bindings, exports, feature flags, and evidence;
- object-storage isolation with private buckets/prefixes, authorization before short-lived signed access, and denial for guessed/cross-property keys;
- immutable redacted audit plus automated cross-tenant denial/non-enumeration tests.

Any intentional RLS exception requires an approved ADR, explicit service protection, test evidence, and review. Time-bounded support access is disabled by default, reason-specific, least privilege/read-only by default, owner/authorized-manager granted where possible, visible, audited, revocable, and automatically denied at expiry. Separation of duties prevents the same actor from silently granting access and approving their own sensitive use or risk/evidence change.

## Storage, cache, event, and worker boundaries

PostgreSQL is the transactional source of truth. Tenant scope and durable state, immutable audit, idempotency, and transactional outbox are committed together where required. Redis/cache is non-authoritative: keys include tenant/property and version where applicable, values are minimized, TTL/invalidation/staleness are explicit, and cache failure cannot create booking/payment truth.

Every queue, task, outbox, inbox, retry, and DLQ item carries validated organization/property, event identity/version, purpose, trace, idempotency, and authorized service audience. Use bounded retries/backoff, poison-message containment, safe serialization, redacted errors, staff-visible DLQ, and reviewed replay. A worker cannot widen scope or call domain mutations outside its service permission. Celery worker and Beat import the shared domain package; no duplicated business authority exists in task code.

Private uploads begin in tenant/property-bound quarantine. Content signatures and a single immutable digest bind upload, scan, parse, publish, derivatives, retry/DLQ, and deletion. Processing is isolated non-root/no-egress with bounded resources and current scanner definitions. Active/macro content, unsafe links, device/reparse/link entries, ambiguous/absolute/drive/UNC/traversal/colliding paths, archive bombs, and spreadsheet formulas fail closed before extraction/publication.

## Browser, API, webhook, and provider boundaries

- Browser views are non-authoritative and receive only permission-minimized data. Frontend hiding is not authorization. Browser logs, analytics, cache, errors, and telemetry exclude secrets and unnecessary PII.
- APIs validate typed schemas, content type/size, authorization, tenant/property ownership, state/version, rate/quota, idempotency, and safe error responses. Identifiers, timing, counts, and errors do not enumerate another tenant.
- SSE is authenticated and tenant scoped, with bounded replay and revocation on session/membership/support-grant expiry. WebSockets require a separately demonstrated need and equivalent controls.
- Webhooks are cookie-independent. Verify the raw-body signature before parsing business meaning, then enforce timestamp/replay, event and command idempotency, tenant/property/provider-account/reference binding, size/decompression limits, redaction, durable intake, and reconciliation.
- Server-side fetches use scheme/host allowlists, reject URL credentials, revalidate every redirect and DNS result, and block private, loopback, link-local, reserved, and metadata destinations including rebinding.
- Each real provider slice has separate credentials, account/merchant/number/sender/model/voice/route identity, data/retention/region terms, cap, quota alert, expiry, circuit, evidence, and tested disable/fallback. Guest-payment and StayZa platform-billing contexts never share credentials, webhooks, invoices, idempotency, or reconciliation.

## Voice, AI, and messaging boundaries

Voice uses versioned bounded Pipecat/Flows nodes and typed allowlisted tools. A call-session service identity supplies tenant/property scope; model output never supplies scope. Tools enforce permission, audience, idempotency, bounded output, and read/prepare/confirm/commit patterns. Voice workers do not write the database directly. Prompts exclude secrets/unnecessary PII and resist direct/indirect injection, hidden-prompt/schema extraction, cross-tenant retrieval, repeated effects, browsing, SQL, and code execution. Timeout, quota, circuit, uncertainty, and maximum-attempt paths lead to clarification, WhatsApp, callback, staff handoff, or controlled close.

Messaging is purpose/consent/opt-out bound, template constrained, link validated, idempotent, and asynchronous. Delivery receipts, message text, screenshots, and n8n callbacks never confirm booking or payment. Recipient/provider payloads are minimized, encrypted/tokenized where appropriate, redacted, and subject to approved retention/deletion.

## n8n boundary

n8n is a licence-, demand-, funding-, and security-gated internal non-authoritative automation service. It accepts signed, versioned, sanitized, allowlisted events with source/schema/replay/idempotency/tenant validation and returns authenticated non-authoritative status. Network, identity, database, storage, credential, and admin access are isolated; unsafe community nodes, arbitrary code/URLs, dynamic credentials, and authoritative-table access are prohibited. Use approved StayZa-owned credentials only unless a separate hotel-credential licensing path is approved. Missing `EVID-M15-N8N-HARDENING` keeps it disabled.

## Secrets, encryption, telemetry, and backup

- Secrets originate in an approved non-synced secret system, are injected only into authorized runtime/protected CI audiences, and never enter source, images, Markdown, logs, traces, artifacts, screenshots, prompts, fixtures, or n8n exports.
- Use TLS, encryption at rest, envelope encryption/version tracking for restricted fields, encrypted backups, and approved signing/encryption key custody. Audit access, rotation, revocation, recovery, and rollback without recording values.
- Telemetry is structured, minimized, redacted, access controlled, integrity/clock aware, and correlated through opaque trace/request/event IDs. Observability failure yields explicit degraded/manual behavior; it cannot silently approve activation.
- Backup access is separated from ordinary application/support access. M16 restore evidence covers measured RPO/RTO, audit-log integrity and clock assumptions, trusted recovery points, and recovery of required encryption/signing keys without exposing them.

## Audit and evidence

Audit events record actor type/ID, organization, property, action, resource, redacted before/after summary, reason, IP/user agent where appropriate, trace ID, timestamp, outcome, evidence/version, and support/step-up context. They are immutable and tenant safe; the platform must not delete or rewrite booking, payment, usage, or incident truth to simplify recovery.

M16 revalidates the exact release candidate through `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` and the named release, DAST/API, CI trust, import, and risk evidence. `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE` remain separate human decisions. No automated result or document accepts either decision.
