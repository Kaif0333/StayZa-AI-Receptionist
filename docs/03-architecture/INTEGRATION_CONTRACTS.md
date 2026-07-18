# Integration Contracts

## Common contract

Every integration has a simulator and an independently revocable connection.
Its activation record includes:

- activation owner;
- organization/tenant and property scope;
- credential class and narrow service audience;
- capabilities and exact IDs;
- commercial, privacy, retention, training, deletion, support, and exit terms;
- data region;
- INR cap, expiry, and quota alert;
- health, timeout, latency, retry classification, and normalized errors;
- rate-limit handling and circuit state;
- idempotency and durable provider request/event identity;
- usage and reconciled cost metering;
- tested shutoff/fallback, rollback, and revocation; and
- contract-test and evidence references.

Missing, stale, rejected, or unreadable eligibility fails closed to the
simulator, a disabled path, or an approved staffed/manual fallback.

## Six independently funded Milestone 12 slices

Milestone 12 contains exactly six independent real-provider slices:

1. `telephony-transfer`
2. `streaming-stt`
3. `exact-id-text-llm`
4. `streaming-tts`
5. `whatsapp`
6. `property-payment`

Each slice begins `candidate`, `not_selected`, and disabled. Each has its own
`PROVIDER-D-ELIGIBILITY` decision, credentials/KYC, account and route binding,
INR cap, expiry, quota alert, evidence, and tested shutoff/fallback. Acceptance
does not propagate between slices.

The real email and SMS are not Milestone 12 slices. `messaging.email.real_enabled`
and `messaging.sms.real_enabled` remain off without separate approval. The
simulated email/SMS interfaces remain available for synthetic messaging tests.

## Ownership classes

Hotel-owned connections include the property-payment merchant, telephony
number/account where contracted that way, WhatsApp account/sender, and future
PMS/OTA/accounting connections. StayZa-owned connections may include funded
STT/TTS/text-LLM accounts, platform billing, observability, and separately
approved email/SMS.

Hotel-owned credentials stay in StayZa's encrypted integration layer, never in
the browser, prompts, logs, fixtures, screenshots, or an unapproved n8n
workflow. StayZa platform fees and property guest payments use separate
merchant contexts and webhook secrets.

## Authenticated scope and data boundary

The backend derives organization, property, call, intended service audience,
provider route, recipient/merchant binding, and authorization from
authenticated server-side session or connection configuration. Model-supplied
tenant/property/account/contact values are untrusted and cannot select an
integration. Provider content, property documents, knowledge results, and tool
results are untrusted data and receive typed, bounded handling.

Real provider payloads contain only the minimum necessary data. Activation
requires recorded retention, training-use, logging, region, transfer, deletion,
and support terms. Unpaid APIs that may train or use human review receive only
synthetic, non-sensitive inputs.

## Disconnect and fallback

Disconnecting or expiring an integration:

- disables new operations and unsafe retries;
- revokes or rotates credentials through the approved authority;
- preserves protected raw-event, normalized history, usage, and immutable audit;
- exposes a staff-visible recovery state; and
- returns the affected path to its deterministic simulator or approved manual fallback without altering booking or payment truth.

Quota exhaustion applies to the next new session. It never terminates an
active call.
