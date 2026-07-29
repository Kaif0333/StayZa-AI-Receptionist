# Provider Adapter Architecture

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
>
> **Master Bible SHA-256:** `55343afa2670a5706d87380d2b9f6d09003d3ffde6f4b09975f4149f21d88706`
>
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.
>
> **Purpose:** Define replaceable provider boundaries without selecting or activating a production provider.

## Status and sequencing

This document selects no production provider. Every researched route is a
`candidate` with selection state `not_selected`; dynamic facts require dated
official-source revalidation before any funded test or activation.

- Milestone 9 uses deterministic simulators plus licensed, manifest-hashed
  recorded fixtures. Free or credit-backed endpoints are non-binding and may
  receive synthetic, non-sensitive data only when their terms permit it.
- Milestone 12 owns one independent funded adapter slice for each of six real
  capabilities. Passing one slice never activates or supplies evidence for
  another.
- Milestone 13 evaluates an accepted funded route over real 8 kHz telephone
  audio per independently released `en-IN`, `hi-IN`, or Hinglish profile.

## Provider interfaces

Create provider-neutral interfaces for:

- `STTProvider`
- `TTSProvider`
- `LLMProvider`
- `TelephonyProvider`
- `WhatsAppProvider`
- `PropertyPaymentProvider`
- `PlatformBillingProvider`
- `EmailProvider`
- `SMSProvider`
- `StorageProvider`

Adapters translate transport and provider behavior only. They cannot decide
availability, price, tax, policy, holds, bookings, payment state, refunds,
permissions, inventory, consent, or language release.

## Milestone 12 independent funded slices

Every row begins disabled, `candidate`, and `not_selected`. Its nested
`PROVIDER-D-ELIGIBILITY` decision, evidence, credentials, and flag are
independent.

| Slice | Decision | Canonical flag | Default/fallback |
|---|---|---|---|
| `telephony-transfer` | `PROVIDER-D-ELIGIBILITY:telephony-transfer` | `voice.provider_route.telephony_transfer` | Off; simulator, callback, WhatsApp, or staffed handling. |
| `streaming-stt` | `PROVIDER-D-ELIGIBILITY:streaming-stt` | `voice.provider_route.streaming_stt` | Off; recorded-fixture simulator or safe continuation. |
| `exact-id-text-llm` | `PROVIDER-D-ELIGIBILITY:exact-id-llm` | `voice.provider_route.exact_id_text_llm` | Off; deterministic model simulator or staffed fallback. |
| `streaming-tts` | `PROVIDER-D-ELIGIBILITY:streaming-tts` | `voice.provider_route.streaming_tts` | Off; licensed fixture/control audio or safe continuation. |
| `whatsapp` | `PROVIDER-D-ELIGIBILITY:whatsapp` | `messaging.whatsapp.real_enabled` | Off; deterministic message simulator or approved manual continuation. |
| `property-payment` | `PROVIDER-D-ELIGIBILITY:property-payment` | `payments.property.real_enabled` | Off; property-payment simulator or approved pay-at-property/staff path. |

Real email and SMS are not Milestone 12 slices. Their flags remain off absent a
separate funded, legal, security, consent, delivery, and responsible-human
approval path.

## Required slice activation record

Every slice records all of the following before a responsible human may enable
its flag:

- activation owner;
- INR cap and payment method;
- expiry and material-change revalidation trigger;
- quota alert and next-session enforcement;
- tested shutoff/fallback;
- commercial, support, exit, retention, deletion, privacy, and training terms;
- data region and transfer boundary;
- exact IDs for provider, account, API, SDK, route, number/sender/merchant, model, and voice where applicable;
- normalized errors and retry classification;
- timeout and latency observations;
- usage and reconciled cost;
- circuit state and health behavior;
- rollback version and disable drill; and
- evidence status and reference.

Unknown, unavailable, rate-limited, or unsupported dynamic facts are recorded
as `unknown_pending_revalidation`; they never inherit a value from a different
candidate or slice.

## Common adapter contract

Every adapter exposes or records:

- bounded timeout and retry classification;
- normalized errors without raw provider secrets or unsafe payloads;
- provider request/event ID;
- exact provider/model/voice/route identity, not a moving alias;
- health and circuit-breaker state;
- usage/cost metering attributable to organization and property;
- quota state and alerts;
- data-region metadata and current terms reference;
- idempotency behavior for retryable side effects;
- simulator behavior and contract tests; and
- disable, fallback, rollback, and revocation behavior.

## Server-derived scope and deterministic authority

Organization, property, call, service audience, enabled route, and
authorization scope come only from authenticated server-side call-session
context. They never come from model-supplied tool arguments, caller ID,
provider text, or an arbitrary callback parameter. Property documents,
knowledge retrieval, provider content, and tool results are untrusted data.

Adapters accept narrow, typed backend commands and return bounded normalized
results. Critical facts reach speech only after a deterministic fact verifier
binds them to an authoritative result identifier and version. Schema
compliance is not factual correctness.

## Security and evidence gates

- Applicable real webhook slices require
  `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`; its state is `planned`.
- The exact-ID text-LLM slice requires
  `EVID-M12-LLM-PROVIDER-ACTIVATION`; its state is `planned`.
- M09 prompt/tool regression and provider-failure evidence remain planned:
  `EVID-M09-PROMPT-TOOL-REGRESSION`: `planned` and
  `EVID-M09-PROVIDER-FAILURE-SIMULATION`: `planned`.
- Unpaid endpoints whose terms allow training or human review receive only
  synthetic, non-sensitive data; no guest, hotel-operational, confidential, or
  credential data is permitted.

Missing, rejected, expired, or stale eligibility disables only the affected
slice and returns it to the last accepted route or deterministic simulator.
No active call is cut for ordinary quota exhaustion; the next new session uses
the safe route.
