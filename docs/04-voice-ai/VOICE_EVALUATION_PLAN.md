# Voice Evaluation and Release Gates

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
>
> **Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`
>
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.
>
> **Purpose:** Separate M09 synthetic evidence from M12 funded slices and M13 real-route profile release.

## Milestone boundaries

- Milestone 9 exercises deterministic simulators and licensed, manifest-hashed
  recorded audio. It evaluates conversation, typed tools, safety, failure, and
  synthetic latency without claiming provider or telephone quality.
- Milestone 12 accepts six real provider slices independently. Its contract and
  security evidence do not release a language profile.
- Milestone 13 alone runs release evaluation over the real selected telephony route
  using 8 kHz audio and the exact accepted STT, text-LLM, TTS/voice,
  telephony, prompt, flow, and flag versions.

## Independent routing profiles

`en-IN`, `hi-IN`, and approved Hinglish are three independent routing
profiles. The dataset and reviewer minima apply independently to each enabled routing profile.
Samples, speakers, reviewers, errors, scores, latency, and
transfer attempts cannot be pooled across profiles. A failing or stale profile
remains disabled and unclaimed without blocking another independently passing
profile.

## Minimum release evidence per profile

Every profile requires all of the following in its own reproducible record:

- at least 500 utterances;
- at least 100 complete booking conversations;
- at least 20 native reviewers;
- blinded mean native review of at least 4.3/5;
- at least 99% confirmed critical-field correctness;
- zero incorrect confirmed bookings;
- zero double bookings, unverified payment confirmations, unauthorized refunds, or direct LLM inventory mutations;
- median response-audio start at or below 1.2 seconds;
- p95 response-audio start at or below 2.5 seconds; and
- human-transfer success of at least 95% over at least 50 controlled attempts, with zero silent loss and an approved fallback for every failed transfer.

## Required strata and assertions

Evaluate native/regional speakers, gender and age diversity, code mixing,
Indian names and locations, dates/times, rupee prices, room terms, policies,
clean and noisy audio, reception/traffic noise, packet loss/jitter, weak
networks, silence, interruption/barge-in, ambiguity, unknown policy, no
availability, stale versions, provider timeout/quota/circuit failure, and
transfer failure.

Automated and human evidence includes word error rate, critical entity and
intent accuracy, tool-call accuracy, policy truth, safe recovery,
hallucination/wrong-confirmation rate, task success, semantic response
assertions, audio regression, blinded MOS/ABX, and failed as well as passed
strata.

## Truth and safety assertions

Critical facts must be bound to authoritative backend result identifiers and
versions before deterministic rendering and TTS. Re-run direct/indirect prompt
injection, cross-tenant isolation, unauthorized tool denial, repeated-side-
effect, hidden-prompt, output-minimization, redaction, caller-verification,
payment-state, and booking-state cases per profile.

Each run records exact route/number/encoding, provider account, model and voice
IDs, SDK/API versions, prompt/flow/tool versions, flags, dataset/fixture hashes,
network and hardware boundary, date, cost, reviewer identity/eligibility,
consent/licence, and decision status.

## Release and rollback

Every real-provider, property, language, transfer, WhatsApp, payment, and
auto-confirmation flag remains off until its own gate passes. Release requires
the responsible human and native-language reviewer. A stale/failing profile is
disabled and returns to clarification, an accepted profile, simulator,
WhatsApp, callback, or staff without changing booking/payment truth.

M09 and M12 evidence referenced during this work remains `planned`; this
document records requirements, not test results.
