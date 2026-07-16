# Milestone 8: Messaging and WhatsApp continuation

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M08 |
| Stage | C |
| Status | `planned` |
| Type | `guest_messaging` |
| Critical path | `true` |
| Environment | `preview_synthetic` |
| Provider mode | `simulator` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Messaging engineering owner |
| Reviewers | Project owner; security/privacy reviewer; product reviewer; localization reviewer |

## Objective

Provide a safe, localized, consent-aware continuation layer for booking,
payment, confirmation, callback, and human handoff using deterministic
WhatsApp, email, and SMS simulators.

## Required dependencies

- `M07` — Milestone 7 guest payment and mobile booking is explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work runs in synthetic preview through `WhatsAppProvider`, email, and SMS
interfaces backed by deterministic simulators. No real WhatsApp Business
account, approved production template, email/SMS credential, live recipient,
production message, or recurring provider spend is permitted. Free or
credit-backed access may support non-binding synthetic feasibility only.

## Scope

- Define `WhatsAppProvider`, email, and SMS provider interfaces with health, timeout, normalized error, request ID, usage/cost, and deterministic simulator behavior.
- Create a versioned template catalog for booking card, payment continuation, payment reminder, confirmation, expiry/failure, arrival, late arrival, checkout, callback, human handoff, critical fallback, and staff/owner alerts.
- Support localization, locale-aware dates/times/currency, approved message variables, longer labels, and native-review status without publishing unreviewed production translations.
- Record channel consent, purpose, opt-out, recipient scope, template version, and the lawful/approved send boundary.
- Store provider delivery status, attempts, normalized failure, retry time, deduplication/event ID, trace ID, and final outcome.
- Implement bounded retry, duplicate prevention, idempotent send commands, provider timeout handling, dead-letter visibility, and staff-visible permanent failure.
- Apply approved retention/deletion and redaction to message content, metadata, provider payloads, and delivery events.
- Support booking card, payment continuation, verified booking confirmation, callback, human handoff, and critical fallback messages.
- Prevent messaging from changing availability, quote, hold, booking, payment, refund, permission, or inventory truth.
- Cover duplicate events, recipient correction, opt-out, withdrawn consent, invalid template variables, provider timeout, transient/permanent failure, missing delivery update, retry exhaustion, cross-tenant target, retention expiry, and manual fallback.

## Explicit non-goals

- Commercial WhatsApp verification, production template approval, real sender activation, or production messaging.
- Selecting a WhatsApp, email, or SMS provider.
- Using messages, screenshots, delivery receipts, or n8n as booking or payment authority.
- Sending full identity numbers, payment credentials, unrestricted transcripts, internal notes, or another tenant's data.
- Deploying n8n or making it a messaging critical-path dependency.
- Enabling unreviewed machine translations as production language support.

## Security, privacy, and tenant impact

- Scope every template, consent, opt-out, conversation, message, delivery event, retry, and recipient to the authenticated organization/property and intended guest/staff purpose.
- Encrypt or tokenize sensitive recipient fields, mask them in broad UI, and redact message content from logs, traces, analytics, and error reports.
- Require authenticated internal send commands, strict template variables, content validation, link safety, rate/abuse controls, and idempotency.
- Honor opt-out and consent withdrawal before retrying; ensure one tenant cannot reference another tenant's template, recipient, booking, or provider route.
- Keep simulator credentials and production credentials separate; production secrets never enter preview, fixtures, logs, screenshots, prompts, or n8n exports.
- Make retention/deletion jobs and provider payload handling auditable and recoverable.

## Required work method

- Create the exact M08 implementation plan after inspecting M07 booking/payment events, consent requirements, localization resources, retention policy, and provider adapter standards.
- Write failing tests first for templates, variables, localization, consent, opt-out, duplicate prevention, retry, delivery status, timeout, retention, tenant scope, redaction, and fallback.
- Keep messaging asynchronous and non-authoritative through backend commands, outbox events, and auditable delivery records.
- Use simulators and synthetic recipients only; claim no real account or template approval.
- Run focused and full messaging/booking/payment/API/UI suites, lint, strict types, accessibility/localization, privacy/security, secret, and repository validation before acceptance.

## Quantitative exit gates

- `QG-M08-DELIVERY-IDEMPOTENCY` — all duplicate event, retry, timeout, delivery-status, and replay scenarios produce at most one intended message outcome per idempotency scope.
- `QG-M08-CONSENT-OPTOUT` — all consent, withdrawn-consent, opt-out, channel-purpose, and retry-stop scenarios pass.
- `QG-M08-FALLBACK-RECOVERY` — every permanent or exhausted critical-message failure creates an approved staff-visible fallback without altering booking/payment truth.
- `QG-M08-TENANT-RETENTION` — all cross-tenant, redaction, retention, deletion, and provider-payload scenarios pass.

## Required evidence

- `EVID-M08-MESSAGING-CONTRACT` — planned: provider-interface, simulator, template, localization, booking/payment continuation, confirmation, callback, handoff, and critical-fallback evidence.
- `EVID-M08-CONSENT-DELIVERY` — planned: consent, opt-out, status, duplicate prevention, idempotency, timeout, retry, dead-letter, and manual-fallback evidence.
- `EVID-M08-PRIVACY-TENANCY` — planned: tenant scope, recipient protection, redaction, retention/deletion, secret separation, abuse controls, and audit evidence.

## Rollback and disable path

Disable the affected channel, template, property, or message category; stop new
sends and retries where consent or safety is uncertain; preserve delivery and
audit history; route critical communication to the approved staff-visible
manual/callback path; keep booking/payment truth unchanged; and revert the
adapter or template version to the last accepted simulator configuration.

## Ownership and acceptance

- Owner: Messaging engineering owner.
- Reviewers: Project owner, security/privacy reviewer, product reviewer, and localization reviewer.
- Acceptance authority: Project owner / responsible human after all quantitative gates and required evidence are current.
- Next milestone boundary: Milestone 9 and the M10 dependency path remain blocked until Milestone 8 is explicitly accepted.
