# Provider simulators

Simulators are deterministic contract fixtures, not claims of provider certification. They use synthetic, non-sensitive data and expose normalized success/error/usage/circuit state through the same adapter interfaces as future real slices.

## M07–M10 scenario matrix

Every applicable payment, messaging, telephony, STT, TTS, LLM, storage, and platform-billing adapter can reproduce:

- success, bounded latency, timeout, unavailable, quota exhausted, rate limited, malformed response, partial failure, and circuit open/half-open/closed;
- webhook invalid signature, stale timestamp, retry, duplicate, reordering, replay, durable-intake failure, and conflicting payment state;
- payment authorization/capture/settlement/refund conflict while screenshots remain non-authoritative;
- messaging accepted/delivered/failed ambiguity, idempotent retry, opt-out, and WhatsApp-to-human fallback;
- voice disconnect, one-way audio, STT silence/low confidence, TTS failure, LLM timeout/tool rejection, provider switch, safe prompt, staffed transfer, and active-call drain;
- usage duplication, delayed metering, budget/quota exhaustion, cost spike, and new-session shutoff without cutting active calls.

Scenario inputs, virtual time, expected normalized errors, retries, idempotency keys, usage units, trace IDs, and assertions are versioned. Simulators must not contain real credentials, guest/provider payloads, or mutable network dependencies. M12 repeats the relevant tests against each separately funded real slice before activation.
