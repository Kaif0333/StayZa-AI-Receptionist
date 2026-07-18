# Milestone 12: One real provider vertical slice

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M12 |
| Stage | D |
| Status | `planned` |
| Type | `independent_real_provider_slices` |
| Critical path | `true` |
| Environment | `customer_funded_staging` |
| Provider mode | `funded_staging` |
| Spend class | `customer_funded` |
| Funding gate | `COM-D-FUNDS` |
| Owner | Provider integration engineering owner |
| Reviewers | Project owner; security/privacy reviewer; voice reviewer; payments reviewer; messaging reviewer |

## Objective

Validate one funded primary route by accepting six real provider capabilities
independently, with exact identities, bounded spend, dated eligibility,
security evidence, and a tested disable/fallback path for every slice.

## Required dependencies

- `M07` — the property-payment simulator contract is explicitly accepted.
- `M08` — messaging continuation and fallback are explicitly accepted.
- `M09` — provider-neutral synthetic voice and evaluation are explicitly accepted.
- `M10` — metering, cost attribution, quota, and billing separation are explicitly accepted.
- `M11` — customer-funded staging and reliability controls are explicitly accepted.

## Optional dependencies

- None.

A secondary paid route is optional and may be added only when reliability evidence or signed-customer requirements fund and justify it.

## External and human gates

- `PROVIDER-D-ELIGIBILITY` — parent decision governing the common funded provider-activation policy.
- `PROVIDER-D-ELIGIBILITY:telephony-transfer` — independent telephony number, routing, streaming, status, and staffed-transfer eligibility.
- `PROVIDER-D-ELIGIBILITY:streaming-stt` — independent streaming speech-recognition eligibility.
- `PROVIDER-D-ELIGIBILITY:exact-id-llm` — independent exact model-ID text LLM eligibility.
- `PROVIDER-D-ELIGIBILITY:streaming-tts` — independent streaming speech-synthesis and exact voice-ID eligibility.
- `PROVIDER-D-ELIGIBILITY:whatsapp` — independent WhatsApp account, sender, template, webhook, and messaging eligibility.
- `PROVIDER-D-ELIGIBILITY:property-payment` — independent property-owned merchant, payment-method, webhook, and settlement eligibility.

Each decision is independently resolvable and starts unresolved with planned
evidence; no row below claims acceptance or activation.

| Decision instance | Status | Evidence state/reference | Expiry/revalidation | Rollback or disable consequence |
|---|---|---|---|---|
| `PROVIDER-D-ELIGIBILITY` | `unresolved` | Planned common commercial/data/quota/region/support/exit record | Acceptance must set a dated expiry and material-change trigger | Keep every real slice disabled and use simulators. |
| `PROVIDER-D-ELIGIBILITY:telephony-transfer` | `unresolved` | Planned route, number, transfer, contract, and webhook evidence | Acceptance must set a dated expiry and route/terms trigger | Disable inbound route; use callback/WhatsApp/staff fallback. |
| `PROVIDER-D-ELIGIBILITY:streaming-stt` | `unresolved` | Planned exact model, streaming, data-term, quota, latency, and error evidence | Acceptance must set a dated expiry and model/terms trigger | Disable the STT route; use the last accepted route or callback. |
| `PROVIDER-D-ELIGIBILITY:exact-id-llm` | `unresolved` | Planned `EVID-M12-LLM-PROVIDER-ACTIVATION` and exact model-ID record | Acceptance must set a dated expiry and model/terms trigger | Disable the LLM route and side-effecting voice tools; use staff fallback. |
| `PROVIDER-D-ELIGIBILITY:streaming-tts` | `unresolved` | Planned exact voice/model, streaming, pronunciation, quota, and data-term evidence | Acceptance must set a dated expiry and voice/model/terms trigger | Disable the TTS route; use the last accepted route or callback. |
| `PROVIDER-D-ELIGIBILITY:whatsapp` | `unresolved` | Planned account, sender, template, webhook, consent, and delivery evidence | Acceptance must set a dated expiry and account/template/terms trigger | Disable real WhatsApp; use approved email/SMS/manual continuation. |
| `PROVIDER-D-ELIGIBILITY:property-payment` | `unresolved` | Planned merchant, settlement, payment-method, webhook, and reconciliation evidence | Acceptance must set a dated expiry and merchant/terms trigger | Disable new online payment intents; use approved staff/pay-at-property policy. |

## Environment, provider, and spend boundary

Every real slice remains off until its own decision is current. Activation is
limited to customer-funded staging and the approved test/controlled-data
boundary. Every slice records provider/account/model/voice/route IDs, owner,
INR cap, expiry, quota alert, payment method, data use/retention/region,
support, exit terms, and shutoff/fallback. One funded primary route is enough
unless evidence requires and funds a secondary. This contract names no vendor
and selects no provider.

## Scope

- Integrate the telephony/transfer, streaming STT, exact-ID text LLM, streaming TTS, WhatsApp, and property-payment adapters as six independently testable and disableable slices.
- Pin exact provider, API, account, model, voice, number, sender, merchant, route, SDK, and contract versions used by any future evidence; moving aliases cannot establish acceptance.
- Normalize health, latency, timeouts, retries, quota, cost, request/event IDs, circuit state, error categories, usage, and fallback across adapters.
- Require credentials/KYC, commercial and payment-method eligibility, data use/training/retention/region terms, support, quotas, exit/export/deletion, and dated revalidation independently per slice.
- Apply `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` to each applicable telephony, WhatsApp, or property-payment webhook slice.
- Apply `EVID-M12-LLM-PROVIDER-ACTIVATION` to the exact-ID LLM slice, including prompt/tool regression, tenant-bound context, redaction, retention/training terms, output minimization, and rollback.
- Verify raw-body signature checks before parsing, replay windows, idempotency, tenant/property/account binding, key rotation, body limits, safe redirects/DNS, and SSRF controls for applicable webhooks.
- Verify a tested staff transfer destination and explicit fallback for every transfer failure before telephony acceptance.
- Verify property-owned merchant setup and keep hotel guest payments separate from StayZa platform fees.
- Preserve metering, per-property attribution, hard caps, expiry, quota alerts, circuit breakers, and staff-visible disable status for every slice.
- Keep all unaccepted slices on deterministic simulators so one slice cannot inherit another slice's eligibility or evidence.

## Explicit non-goals

- Selecting a vendor through documentation, benchmark reputation, prior experience, or a concurrent research result.
- Activating all six slices because one slice passes or because the parent decision exists.
- Requiring a secondary paid provider without reliability or signed-customer evidence and eligible funding.
- Treating free/credit feasibility, credentials/KYC, a successful request, or provider marketing as quality, privacy, quota, support, or commercial acceptance.
- Allowing provider adapters, the LLM, messaging, payment events, or telephony status to override deterministic booking/payment truth.
- Production language activation, live guest traffic, public pricing change, or go-live.

## Security, privacy, and tenant impact

- Bind every request, webhook, callback, media fetch, event, credential, account, model, merchant, and route to its intended tenant/property and narrow service audience.
- Keep credentials in approved secret systems, redact payloads and identifiers, minimize provider data, and prohibit secrets or unrestricted guest context in prompts and logs.
- Fail closed on invalid/stale signatures, replays, unsafe destinations, expired decisions, wrong account/property/amount/currency, unavailable evidence, quota exhaustion, and unsupported provider state.
- Apply rate/abuse controls, bounded retries, circuit breakers, cost caps, key rotation, raw-event protection, idempotency, retention/deletion, and auditable shutdown.
- Keep booking, availability, price, tax, policy, payment, refund, permission, and inventory authority in deterministic backend services.

## Required work method

- Create one file-level implementation and evidence plan per independently funded slice after its exact decision record is ready for review.
- Write failing contract/security tests first for the adapter, webhook or streaming boundary, identities, timeout, quota, normalized errors, metering, tenant/account binding, cost cap, expiry, and fallback.
- Compare candidates only through versioned datasets and declared route conditions; documentation alone may not select or replace a provider.
- Run focused and full provider/backend/voice/messaging/payment suites, webhook and SSRF tests, lint, strict types, dependency/secret checks, cost reconciliation, and repository validation before requesting any slice acceptance.

## Quantitative exit gates

- `QG-M12-SLICE-INDEPENDENCE` — all six slice flags, decisions, credentials, evidence, expiry, caps, alerts, and rollback paths operate independently with unaccepted slices disabled.
- `QG-M12-WEBHOOK-REAL-SLICE` — every applicable real webhook slice passes the complete signed raw-body, replay, idempotency, binding, rotation, size, redirect/DNS, and SSRF boundary.
- `QG-M12-LLM-ACTIVATION` — the exact-ID LLM slice passes all required prompt/tool, tenant, privacy, retention/training, output, quota, and rollback evidence without acquiring deterministic authority.
- `QG-M12-BOUNDED-PRIMARY-ROUTE` — one complete funded primary route has reconciled metering and every active slice has an owner, INR cap, expiry, quota alert, and tested shutoff/fallback.

## Required evidence

- `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` — planned: applicable real-slice raw-body signature, replay, idempotency, binding, rotation, size, safe redirect/DNS, SSRF, audit, and disable evidence.
- `EVID-M12-LLM-PROVIDER-ACTIVATION` — planned: exact model-ID, prompt/tool regression, tenant-bound context, data terms, redaction, output minimization, quota, cost, circuit, and rollback evidence.

## Rollback and disable path

Disable only the affected slice, revoke or rotate its credentials, stop new
requests and unsafe retries, preserve raw-event/usage/audit evidence, return to
the last accepted route or deterministic simulator, and route the guest to
WhatsApp, callback, staff handoff, approved payment fallback, or a controlled
close without changing booking or payment truth.

## Ownership and acceptance

- Owner: Provider integration engineering owner.
- Reviewers: Project owner, security/privacy reviewer, voice reviewer, payments reviewer, and messaging reviewer.
- Acceptance authority: The responsible human for each slice after its own current decision and evidence pass; no acceptance propagates to another slice.
- Next milestone boundary: Milestone 13 remains blocked until the selected funded primary route is accepted for telephone-quality evaluation; this contract itself selects no provider.
