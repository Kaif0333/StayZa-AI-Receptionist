# Webhook Contracts

## General ingress

All provider webhooks enter through `hooks.stayza.ai`. Browser cookies and
model-supplied scope are never accepted at this boundary.

The fail-closed ingress order is:

1. Select the configured endpoint/provider binding and enforce HTTPS, method,
   headers, and a compressed raw body-size limit before buffering.
2. Capture the exact raw body bytes required by the provider's signing
   contract. Perform signature verification before parsing business content.
3. Validate the signed timestamp and replay window plus the tenant, property,
   provider, and endpoint binding available from the authenticated route and
   signed headers. Body-carried account, merchant, number, sender, and resource
   bindings are validated after the body is safely parsed.
4. If content encoding is permitted, enforce separate compressed and
   decompressed body-size limits; perform bounded decompression before provider-schema parsing.
   The signature remains bound to the exact raw bytes required by the provider
   contract.
5. Parse and validate the provider-specific schema, then derive and validate the
   provider event ID and all body-carried account, merchant, number, sender,
   tenant, property, resource, amount, currency, and route bindings applicable
   to that webhook type.
6. In one durable transaction, transactionally persist the verified raw event,
   signature metadata, provider binding, receive time, trace ID, protected audit
   record, and a unique provider-scoped deduplication identity. A uniqueness
   conflict is a recognized duplicate and never repeats a business transition.
   Header-carried event IDs may be checked earlier only when the provider's
   signed-header contract authenticates them; that optimization cannot replace
   schema/binding validation or the transactional uniqueness record.
7. Acknowledge success only after that transaction commits. Queue bounded
   asynchronous normalization/processing only after durable
   intake. Reauthorize tenant/property scope when the worker executes.

The tenant, property, and provider binding is authoritative only after all
applicable authenticated-route, signed-header, and validated-body checks agree.

The verified raw event and deduplication state must be persisted before success.
If durable intake is unavailable, fail so the provider retries; an
in-memory acknowledgement is prohibited. Retain replay/deduplication state and
the protected raw event through the provider's complete retry and reconciliation horizon,
subject to the unchanged approved retention policy.

Invalid, stale, replayed, malformed, oversized, wrongly bound, or
unsafe-destination events fail closed and cannot change availability, booking,
payment, refund, permission, or inventory truth. Duplicate valid events follow
the provider's documented response convention only after the durable identity
is recognized; their business effect remains idempotent.

## Signature and key lifecycle

- Use the provider's documented cryptographic algorithm and exact signed-byte contract.
- Compare signatures in constant time where applicable.
- Keep current and previous verification keys only for a bounded rotation window.
- Test dual-key or equivalent key rotation, old-key rejection after the window, and emergency disablement.
- Redact signatures, secrets, credentials, guest payloads, and unrestricted raw content from logs and traces.

## Outbound URL, callback, and media-fetch safety

Any provider URL, callback, media fetch, reconciliation endpoint, or redirect
uses an explicit scheme/host/port allowlist; credentials in URLs are rejected.
The client disables automatic redirect following or revalidates every redirect
target before use. Resolve DNS through the approved resolver, validate every
answer immediately before each connection, and bind the connection to the
validated address to resist DNS rebinding.

Reject private, loopback, link-local, or metadata IP destinations, plus
unspecified, multicast, reserved, documentation, carrier-grade NAT, and other
non-public/unsafe address classes for IPv4 and IPv6. A later redirect, DNS
answer, or rebinding result receives the same checks. Enforce bounded response
size, media/content type, timeout, redirect count, and egress policy.

## Binding by webhook type

### Guest payment

Bind provider, endpoint, merchant/property connection, event ID, payment and
reservation references, amount, currency, and expected payment mode. A valid
signature alone does not confirm payment. Deterministic payment services and
PostgreSQL validate the event and any late-hold conflict.

### Platform billing

Use a separate endpoint, account, secret/key set, idempotency scope, records,
invoices, and reconciliation from property guest payments.

### Telephony

Bind the configured account/number/route before normalizing call ID,
ring/connect/end, transfer, recording status, failure, and duration. Caller ID
is not authentication and never determines tenant/property scope.

### WhatsApp delivery

Bind account, sender, template, intended tenant/property recipient reference,
provider message ID, status, error category, and timestamp. Delivery status
does not establish booking or payment truth.

### n8n execution result

n8n reports a signed, sanitized execution status only. It cannot mutate
availability, booking, payment, refund, permissions, or live-call decisions.

## Evidence state

- `EVID-M07-WEBHOOK-SECURITY-SIMULATOR`: `planned`
- `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`: `planned`

M07 simulator acceptance must cover the complete raw-body, signature,
timestamp and replay window, deduplication and idempotency, tenant, property,
and provider binding, key rotation, body-size limit, and failure paths. Every
applicable M12 slice repeats the contract with its exact real account and route;
M07 evidence never proves an M12 real slice.

## Required tests

Cover valid, duplicate, reordered, delayed, stale, replayed, malformed,
invalid-signature, unknown-reference, wrong-tenant/property/account, wrong
amount/currency, compressed bomb, decompressed overflow, durable-store outage,
queue outage, key rotation, unsafe redirect, DNS rebinding, and every blocked
address class. Assert zero unauthorized state change and provider-retry-safe
behavior.
