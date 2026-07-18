# Queue Retry and Dead-Letter Policy

## Authority and payload boundary

Redis remains non-authoritative. Queue availability, delivery, or message
contents never prove tenant scope, booking, inventory, payment, refund,
permission, or provider state.

All queue and DLQ messages carry minimum tenant-bound references plus stable
command/event ID, idempotency key, schema version, trace ID, issue/expiry time,
attempt, and integrity metadata. They carry never secrets, raw credentials,
unnecessary guest/provider payloads, recordings, transcripts, or unrestricted
model output.

## Execution and replay

Workers load durable state and reauthorize organization/property scope, service
identity, action, policy, consent, feature flags, provider eligibility, evidence,
and funding before every execution. Delayed retry, scheduled work, operator
repair, and DLQ replay fail closed after authorization, state, policy, consent,
provider, feature, funding or evidence changes. Manual replay requires an
authorized actor, reason, previewed scope, current evidence, and immutable audit.

## Classification and backoff

Retryable failures are bounded timeouts, temporary dependency failures, explicit
provider retry responses, rate limits with a valid retry window, and recoverable
transport/database outages. Invalid signatures, unknown/cross-tenant resources,
expired commands, permission/policy/consent failures, permanent provider
rejections, unsafe payloads, and deterministic business conflicts are not
automatically retried.

Use bounded exponential backoff with jitter, maximum attempts, absolute deadline,
per-attempt timeout, circuit state, and provider quota/cost checks. Expired work
moves to an audited terminal state; it is not silently dropped or extended.

## Idempotency and dead-letter handling

Retries and concurrent delivery must not duplicate holds, reservations, booking
confirmation, payment state, refunds, messages, room state, or usage charges.
PostgreSQL uniqueness/locking and provider-scoped inbox records protect critical
effects; Redis locks alone are insufficient.

After the bounded attempt/deadline policy, retain a minimal failure record and
payload reference, normalized error, original event/command identity, attempts,
trace, scope, and audit. Alert the owning M5/M7/M8 operation, surface an explicit
repair task, and preserve the approved manual fallback. DLQ data follows the
same tenant isolation, access, redaction, retention, and deletion rules.

Separate reservation/payment, messaging, document, voice post-processing,
analytics, and low-priority queues so non-critical load cannot starve critical
work. Queue priority never overrides deterministic domain checks.
