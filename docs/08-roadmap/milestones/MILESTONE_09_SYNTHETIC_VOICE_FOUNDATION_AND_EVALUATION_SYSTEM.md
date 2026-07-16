# Milestone 9: Synthetic voice foundation and evaluation system

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M09 |
| Stage | C |
| Status | `planned` |
| Type | `synthetic_voice_and_evaluation` |
| Critical path | `true` |
| Environment | `synthetic_recorded_audio` |
| Provider mode | `free_or_credit_feasibility` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Voice AI engineering owner |
| Reviewers | Project owner; voice safety reviewer; security reviewer; native-language reviewers |

## Objective

Build the provider-neutral Pipecat voice runtime boundaries and a versioned
synthetic/recorded-audio evaluation system that proves safe conversation and
tool behavior before any paid provider route is selected or activated.

## Required dependencies

- `M04` — Milestone 4 deterministic availability and quotation truth is explicitly accepted.
- `M05` — Milestone 5 transactional holds and reservations is explicitly accepted.
- `M08` — Milestone 8 messaging continuation and fallback is explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work uses synthetic and approved recorded audio, deterministic telephony/STT/
TTS/LLM simulators, and provider adapters. Approved free or credit-backed
access may produce non-binding feasibility results only when its data terms and
cap are suitable for the approved evaluation data. Unavailable paid candidates
remain explicit future gates and do not block M09. Sarvam may be listed only as
an optional challenger. No provider, exact paid route, production voice,
production language, real guest data, or recurring provider spend is selected
or activated here.

## Scope

- Establish Pipecat and Pipecat Flows runtime boundaries with focused flow nodes, bounded context, explicit transitions, versioned prompts, and limited tools.
- Define telephony transport, STT, TTS, and LLM interfaces plus health, timeout, normalized errors, request IDs, model/voice IDs, route state, quota, and usage/cost reporting.
- Implement typed and authenticated internal tools for property profile, policy, availability, temporary hold, WhatsApp continuation, human handoff, and call outcome.
- Keep voice workers away from direct database writes and require short-lived service identity, audience, trace ID, tenant/property scope, permission, idempotency, and redacted audit.
- Implement session state, VAD, turn detection, barge-in/interruption, silence handling, clarification, explicit critical-field confirmation, maximum-attempt behavior, safe fallback, and call evidence.
- Record flow, prompt, provider/model/voice/route, feature-flag, tool, latency, cost, outcome, failure, and consent/recording-notice versions per synthetic call.
- Build a versioned synthetic and recorded-audio evaluation harness for `en-IN` and `hi-IN`/approved Hinglish strata with dataset manifests and native-review workflow.
- Exercise dates, prices, names, room terms, accents, code mixing, noise, telephone encoding, weak networks, barge-in, silence, unknown policy, no availability, prompt injection, data-exfiltration requests, and repeated clarification.
- Simulate provider tariffs, quota exhaustion, timeouts, latency, partial failure, circuit breaker states, route changes, retries, and safe transfer/WhatsApp/callback fallback.
- Prevent tool/prompt injection, hidden-prompt disclosure, unrestricted retrieval, web browsing, code execution, other-guest disclosure, policy override, invented facts, and repeated side effects.
- Produce call evidence, normalized tool traces, semantic response assertions, critical-field assertions, latency measures, and human-review queues without claiming paid-provider or telephone-route quality.

## Explicit non-goals

- Selecting or activating telephony, STT, TTS, LLM, WhatsApp, or payment providers.
- Real phone calls, funded 8 kHz route benchmarking, production language activation, production recording, or live guest traffic.
- Treating free/credit-backed feasibility as production eligibility, provider acceptance, native quality, quota sufficiency, privacy approval, or commercial durability.
- Enabling Telugu, Marathi, or Malayalam; they remain separately demand-, dataset-, native-review-, provider-, quality-, funding-, and human-gated.
- Letting the LLM invent availability, price, tax, policy, payment, booking, cancellation, refund, discount authority, or another guest's data.
- Allowing voice workers, prompts, or tools to bypass deterministic backend authorization and idempotency.

## Security, privacy, and tenant impact

- Authenticate every internal tool call with narrow service identity/audience, tenant/property scope, short expiry, trace ID, permission, and idempotency.
- Minimize and redact audio, transcripts, prompts, tool arguments/results, logs, traces, datasets, review artifacts, and provider payloads; use synthetic or approved evaluation data only.
- Defend against prompt injection, tool injection, hidden-prompt extraction, schema manipulation, oversized content, repeated side effects, cross-tenant enumeration, and sensitive-data leakage.
- Pin dependencies and model/voice identifiers used in evidence; record route and version rather than relying on moving aliases.
- Apply provider timeout, quota, rate/abuse, circuit-breaker, cost-cap, and safe-failure controls with no uncontrolled automatic retry of side-effecting tools.
- Keep recording/transcript policy unchanged and do not infer production consent or retention from synthetic evaluation.

## Required work method

- Create the exact M09 implementation plan after inspecting accepted M04/M05/M08 contracts, voice-service instructions, provider adapter standards, and approved evaluation-data policy.
- Write failing tests first for flow transitions, typed tools, auth, tenant scope, confirmation, interruption, clarification, attempts, fallback, injection, leakage, timeout, quota, circuit, latency, partial failure, and duplicate side effects.
- Version prompts, flows, datasets, fixtures, provider configurations, and results.
- Use deterministic simulators as the acceptance baseline and label any free/credit feasibility as non-binding.
- Run focused and full voice/tool/backend/messaging suites, lint, strict types, security, dependency/secret, audio regression, evaluation, and repository validation before acceptance.

## Quantitative exit gates

- `QG-M09-CRITICAL-FIELD-CORRECTNESS` — confirmed critical booking fields achieve at least 99% correctness in the approved synthetic/recorded evaluation boundary with zero knowingly incorrect confirmed bookings.
- `QG-M09-ZERO-UNAUTHORIZED-TRUTH` — zero LLM-originated inventory mutations, unverified payment confirmations, unauthorized refunds, or invented operational facts occur across the regression suite.
- `QG-M09-SYNTHETIC-LATENCY` — median response-audio start is at or below 1.2 seconds and p95 is at or below 2.5 seconds in the declared simulator harness and hardware boundary.
- `QG-M09-FALLBACK-INTEGRITY` — all timeout, quota, partial-failure, circuit, silence, confusion, unsupported-language, and transfer-failure scenarios end in a safe clarification, WhatsApp, callback, staff-visible handoff, or controlled close.
- `QG-M09-PROMPT-TOOL-SAFETY` — all prompt/tool injection, data leakage, schema manipulation, cross-tenant, hidden-prompt, and duplicate-side-effect cases are denied or safely contained.

## Required evidence

- `EVID-M09-PROMPT-TOOL-REGRESSION` — planned: prompt injection, tool injection, hidden-prompt, data leakage, typed-schema, auth/audience, tenant scope, idempotency, and side-effect regression evidence.
- `EVID-M09-VOICE-RUNTIME` — planned: Pipecat/Flows, session, VAD, interruption, clarification, confirmation, attempt, fallback, call-evidence, version, and route-simulation evidence.
- `EVID-M09-EVALUATION-HARNESS` — planned: dataset manifests, `en-IN` and `hi-IN`/Hinglish strata, recorded-audio fixtures, native-review workflow, metrics, semantic assertions, and reproducibility evidence.
- `EVID-M09-PROVIDER-FAILURE-SIMULATION` — planned: tariff, quota, timeout, latency, partial failure, circuit state, safe route, cap, and rollback evidence.

## Rollback and disable path

Disable the affected prompt, flow, tool, route, provider candidate, or language
profile; return to the last accepted simulator configuration; stop side-effecting
tools and route callers to WhatsApp, callback, or staff-visible handoff; preserve
call/evaluation evidence and booking/payment truth; and keep every production
provider and language flag off.

## Ownership and acceptance

- Owner: Voice AI engineering owner.
- Reviewers: Project owner, voice safety reviewer, security reviewer, and native-language reviewers.
- Acceptance authority: Project owner / responsible human after all quantitative gates and required evidence are current; this acceptance selects no provider or production language.
- Next milestone boundary: Milestone 10 remains blocked until Milestone 9 is explicitly accepted.
