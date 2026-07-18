# Milestone 13: Pilot-language telephone-quality release

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M13 |
| Stage | D |
| Status | `planned` |
| Type | `telephone_quality_language_release` |
| Critical path | `true` |
| Environment | `funded_telephone_evaluation` |
| Provider mode | `funded_staging` |
| Spend class | `customer_funded` |
| Funding gate | `COM-D-FUNDS` |
| Owner | Voice quality and localization owner |
| Reviewers | Project owner; voice safety reviewer; native-language reviewers; security reviewer; hotel-operations reviewer |

## Objective

Release only independently passing `en-IN`, `hi-IN`, and approved Hinglish
routing profiles after evaluation through the funded selected 8 kHz telephone
route, while retaining safe transfer, clarification, and disable behavior.

## Required dependencies

- `M12` — the funded primary provider route required for evaluation is independently accepted and current.

## Optional dependencies

- None.

An additional language or provider route requires its own later demand, funding, dataset, native review, eligibility, quality, and approval path.

## External and human gates

- None.

## Environment, provider, and spend boundary

Evaluation runs only on the independently accepted, customer-funded route with
8 kHz telephone audio and hard minute/cost caps. Each routing profile remains
disabled until its own dataset, native review, quality, transfer, safety, and
responsible-human release record pass. Results never transfer between profiles
or select a new provider. Telugu, Marathi, and Malayalam remain disabled.

## Scope

- Define separate `en-IN`, `hi-IN`, and approved Hinglish routing profiles, datasets, prompts, pronunciations, reviewers, thresholds, results, flags, and rollback versions.
- Evaluate the real selected telephony route over 8 kHz audio with representative accents, code mixing, dates, times, prices, names, room terms, noise, interruption, silence, barge-in, weak networks, latency, packet impairment, and transfer behavior.
- Apply the approved dataset and native-review minima independently to each enabled routing profile; do not pool samples, reviewers, failures, or scores across profiles.
- Require, independently for every enabled profile, at least 500 utterances, at least 100 complete booking conversations, at least 20 valid native reviewers, a native-review score of at least 4.3/5, at least 99% critical-field correctness, zero incorrect confirmed bookings, median response-audio start no more than 1.2 seconds, and p95 no more than 2.5 seconds.
- Re-run critical-field confirmation, unknown-policy, no-availability, payment-state, booking-state, prompt/tool, cross-tenant, fallback, and repeated-clarification safety cases per profile.
- Require human-transfer success of at least 95% over at least 50 controlled attempts, zero silent loss, and an approved callback/WhatsApp/staff fallback for every failed transfer.
- Record exact route, number, telephony encoding, STT model, LLM model, TTS model/voice, prompt, flow, dataset, flags, network boundary, hardware, date, costs, and reviewer identities for reproducibility.
- Enable a profile only after its own current native-language and responsible-human release decision; leave every unpassed profile off.
- Preserve property, language, provider-route, transfer, and global emergency-pause controls.

## Explicit non-goals

- Selecting or replacing any provider or treating candidate reputation as telephone-quality evidence.
- Pooling `en-IN`, `hi-IN`, and Hinglish samples or allowing one passing profile to activate another.
- Enabling Telugu, Marathi, Malayalam, or any production language without its own approved path.
- Claiming human-native quality, STT accuracy, TTS naturalness, latency, or transfer reliability before the funded 8 kHz evidence and native review exist.
- Letting the voice model invent or decide availability, price, tax, policy, payment, booking, discount, cancellation, refund, or inventory truth.
- Live guest traffic or Milestone 17 activation.

## Security, privacy, and tenant impact

- Use approved evaluation data and consent/recording boundaries; minimize and redact audio, transcripts, prompts, tool traces, provider payloads, and reviewer artifacts.
- Authenticate and tenant/property-scope every tool call; preserve short-lived service audiences, permissions, idempotency, audit, and no direct database writes from voice workers.
- Revalidate prompt/tool leakage, hidden-prompt extraction, repeated side effects, other-guest disclosure, quota abuse, and provider timeout/failure per profile.
- Pin exact model and voice IDs and fail closed when a route, dataset, reviewer, threshold, provider decision, or evidence becomes stale.

## Required work method

- Create the exact M13 implementation/evaluation plan after inspecting M12's accepted route evidence and the M09 dataset/evaluation harness.
- Write failing evaluation assertions first for every profile's critical fields, accents/code mixing, noise/network, interruption, latency, transfer, prompt/tool safety, and fallback paths.
- Use versioned datasets, native reviewers, declared samples, and reproducible route captures; record failed as well as passed strata.
- Run focused and full voice/tool/backend suites, 8 kHz evaluations, native review, transfer tests, security/privacy checks, cost reconciliation, and repository validation before any profile release.

## Quantitative exit gates

- `QG-M13-PROFILE-QUALITY` — every enabled profile independently meets the inherited voice-safety, critical-field, dataset, native-review, pronunciation, and telephone-quality thresholds; no cross-profile pooling is allowed.
- `QG-M13-TRANSFER` — human transfer succeeds at least 95% across at least 50 controlled attempts with zero silent loss and an approved fallback for every failure.
- `QG-M13-TELEPHONE-ROUTE` — the enabled profile passes over the declared funded 8 kHz route under the approved accent, code-mixing, noise, interruption, weak-network, and latency strata.
- `QG-M13-DISABLED-BY-DEFAULT` — every unpassed or stale language/profile flag remains off at property, route, and global levels.

## Required evidence

- `EVID-M13-TELEPHONE-PROFILES` — planned: independent `en-IN`, `hi-IN`, and approved Hinglish dataset, native-review, 8 kHz route, quality, safety, latency, cost, and decision evidence.
- `EVID-M13-HUMAN-TRANSFER` — planned: at least 50 controlled attempts, success/failure classifications, zero-silent-loss proof, fallback, staff destination, and rollback evidence.

## Rollback and disable path

Disable the affected language/profile, route, model, voice, prompt, flow, or
transfer feature; return to the last accepted profile or simulator; route the
caller to clarification, WhatsApp, callback, or named staff; preserve
evaluation evidence; and keep booking/payment truth unchanged.

## Ownership and acceptance

- Owner: Voice quality and localization owner.
- Reviewers: Project owner, voice safety reviewer, native-language reviewers, security reviewer, and hotel-operations reviewer.
- Acceptance authority: Project owner / responsible human plus the responsible native-language reviewer for each independently passing profile.
- Next milestone boundary: M13 acceptance contributes to M14 and M16 but does not authorize live traffic, go-live, or any unpassed language.
