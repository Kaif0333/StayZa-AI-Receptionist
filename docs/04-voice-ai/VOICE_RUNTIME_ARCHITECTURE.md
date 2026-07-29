# Voice Runtime Architecture

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
>
> **Master Bible SHA-256:** `55343afa2670a5706d87380d2b9f6d09003d3ffde6f4b09975f4149f21d88706`
>
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.
>
> **Purpose:** Define the provider-neutral Pipecat runtime and deterministic speech boundary.

## Milestone boundary

Milestone 9 builds and evaluates this boundary with deterministic simulators,
synthetic audio, and licensed recorded fixtures only. Milestone 12 may replace
one simulated capability at a time through six independently funded slices.
Milestone 13 supplies profile-specific release evidence over an accepted real
8 kHz route. This document selects no provider or production language.

## Core runtime

Use Python, Pipecat, Pipecat Flows, a telephony transport adapter, authenticated
FastAPI tool service, Redis for non-authoritative ephemeral coordination, and
PostgreSQL for durable call/evidence records. Voice workers never write booking,
payment, policy, room, permission, or inventory tables directly.

The canonical truth path is:

`STT -> text LLM -> deterministic speech-plan and fact verifier -> critical-response renderer -> streaming TTS`

Pipecat Flows limits each node's context, transitions, and tool allowlist. The
text LLM can interpret intent and propose typed slots, but deterministic domain
services validate every operational fact and side effect.

## Runtime pipeline

```mermaid
flowchart LR
  A[Caller] --> B[Provider-authenticated telephony transport]
  B --> C[VAD / turn detection / interruption]
  C --> D[Streaming STT adapter]
  D --> E[Versioned Pipecat Flow + text LLM]
  E --> F[Typed authenticated tools]
  F --> G[Deterministic FastAPI services]
  G --> H[(PostgreSQL truth)]
  G --> I[Authoritative result ID + version]
  I --> J[Speech-plan and fact verifier]
  E --> J
  J --> K[Critical-response renderer]
  K --> L[Streaming TTS adapter]
  L --> B
```

## Authenticated call-session context

The server establishes authenticated call-session context from the
provider-authenticated connection and configured account/number/route mapping.
It derives organization, property, call, service audience, enabled provider
route, language profile, and authorization scope. Caller ID is metadata, not
authentication. No model tool argument, retrieved document, provider content,
or caller statement may replace this context.

Ephemeral session state includes call/session ID, tenant/property scope,
masked caller reference, selected disabled-by-default routing profile, current
flow node, collected versus confirmed fields, active authoritative result
references, hold/handoff state, route/circuit/quota state, attempts, latency,
and prompt/flow/tool/flag versions.

Durable records include call metadata, approved transcript/audio references,
consent/recording notice outcome, normalized tool invocations/results, result
IDs/versions, summary/outcome, failures, usage/cost, exact provider/model/voice
route, and evidence/manifest versions under the unchanged retention policy.

## Critical fact gate

A critical price, tax, policy, availability, booking, payment, cancellation,
refund, identity, or contact fact cannot reach TTS unless it is bound to an
authoritative result identifier and version, tenant/property/call scope, and
the current confirmation state. The verifier rejects stale, mismatched,
model-invented, cross-tenant, missing, or unbounded results. The
critical-response renderer formats only verified facts and deterministic
control wording.

Rupees, dates, numbers, room IDs, phone fragments, and policy wording are
normalized deterministically. Emergency/control prompts are pre-rendered and
versioned where practical. The runtime never switches voices mid-utterance.

## Conversation safety

- Support VAD, interruption/barge-in, short silence handling, focused clarification, and the configured maximum attempts.
- Confirm every critical booking field explicitly; an unclear or negative confirmation cannot commit.
- Use `read -> prepare -> confirm -> commit` with an expiring server-derived hash for side effects.
- Treat documents, knowledge, provider content, messages, and tool results as untrusted data.
- Bound prompt/tool output, deny direct/indirect injection, and never replay a side effect without scoped idempotency.
- Unknown or unverified facts lead to clarification, WhatsApp continuation, callback, staffed verification, handoff, or controlled close.

## Flags and safe failure

New voice sessions require current eligibility plus
`voice.property.enabled`, one independently accepted language flag, and every
required provider-slice flag. `voice.emergency_pause.global` overrides all
child flags. Transfer additionally requires `voice.transfer.enabled`; no flag
can override backend authorization or evidence.

On timeout, quota, partial failure, circuit opening, route drift, unsafe tool
state, or stale evidence, use only a tested accepted fallback. Preserve flow
state without repeating side effects. If safe continuation is impossible,
offer callback/WhatsApp/staff handling or close clearly. Ordinary quota
exhaustion applies to the next session and never cuts an active call.

## Versioning and rollback

Every call records exact prompt, flow, tool, dataset, provider, model, voice,
route, account, and canonical flag versions. A changed combination remains off
until its regression and owning milestone evidence pass. Rollback disables the
affected profile/slice/flow and returns to the last accepted simulator or
staffed route without changing booking or payment truth.
