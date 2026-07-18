# Milestone 18: Two-to-three-hotel commercial validation

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M18 |
| Stage | E |
| Status | `planned` |
| Type | `same_wedge_commercial_validation` |
| Critical path | `true` |
| Environment | `paid_supervised_validation` |
| Provider mode | `real_supervised` |
| Spend class | `revenue_funded` |
| Funding gate | None |
| Owner | Commercial validation and customer-success owner |
| Reviewers | Project owner; finance/commercial reviewer; security owner; hotel-operations reviewer; support owner |

## Objective

Validate repeatable value and safe operations across two-to-three same-wedge
properties using 500–1,000 cumulative funded live minutes, measured
contribution, continuation orders, staff satisfaction, and an explicit
go/revise/stop decision.

## Required dependencies

- `M17` — the one-hotel paid supervised pilot is explicitly accepted with no unresolved critical issue.

## Optional dependencies

- None.

A new wedge, complex integration, extra language, or unsupported inventory model requires its own discovery and assurance path.

## External and human gates

- None.

## Environment, provider, and spend boundary

Operate only two-to-three paid same-wedge properties and accumulate 500–1,000
cumulative funded live AI minutes across the cohort. Included minutes, paid
overage, or revenue-funded evaluation capacity may fund the sample; no unfunded
production usage or uncapped founder liability is assumed. Each property keeps
its own accepted inventory, language, provider, cap, expiry, and pause scope.

## Scope

- Onboard at most two-to-three properties matching the validated wedge, geography, language, buyer/champion, conventional inventory, and disqualifier boundary.
- Preserve supervised progression, early-call review, property-specific inventory authority, arrangement 3 staff approval, payment verification, and all pause/fallback controls.
- Accumulate and reconcile 500–1,000 funded live minutes across the cohort with property/provider/route cost attribution and no sample double counting.
- Calculate non-negative per-property contribution at the approved expected-usage percentile using the canonical formula and reviewed revenue/cost recognition boundaries.
- Require that at least two properties place a renewal, second paid cycle, or equivalent continuation order; intent, an LOI, free extension, or founder subsidy is not equivalent evidence.
- Achieve average staff satisfaction of at least 4/5 using the frozen instrument/sample and disposition every material complaint.
- Measure answer rate, critical-field correctness, booking/WhatsApp completion, handoff, voice, latency, failures, complaints, provider costs, contribution, onboarding time, support load, attribution, retention/continuation, and manual intervention.
- Record explicit go, revise, or stop decisions for price/offer, provider route, inventory model, onboarding, support offer, language scope, and expansion readiness.
- Stop expansion if any property's safety, contribution, support, complaint, inventory, provider, payment, security, or quality gate fails.

## Explicit non-goals

- Expanding beyond three active properties or outside the same validated wedge.
- Weakening safety, inventory, payment, tenant, voice, or support gates to obtain a commercial sample.
- Treating 500–1,000 minutes, average satisfaction, or cohort contribution as a substitute for per-property evidence and complaint disposition.
- Publishing retention, conversion, revenue, accuracy, uptime, security, or customer claims from incomplete or non-representative evidence.
- Automatic rollout to five properties; M19 is a separate frozen-threshold decision.

## Security, privacy, and tenant impact

- Preserve strict organization/property isolation, provider-account and merchant binding, permissions, support grants, flags, audit, idempotency, and per-property emergency pause.
- Minimize and redact cross-property reporting; broad cohort views expose only authorized aggregates and cannot reveal another property's guests, calls, payments, staff, or operational details.
- Revalidate security, webhook, provider, recording/retention, inventory, payment, quota, and evidence expiry at each new property before its first supervised call.
- Pause the affected property independently and pause the cohort/global route when a shared provider, security, capacity, or evidence failure makes isolation unsafe.

## Required work method

- Create the exact M18 cohort plan after freezing property eligibility, sample attribution, contribution percentile/formula, satisfaction instrument, complaint process, support coverage, caps, and decision owners.
- Write failing tests first for property caps, tenant isolation, per-property flags/costs/contribution, arrangement-specific confirmation, sample counting, quota, pause, and fallback.
- Review each property and the cohort at the approved cadence; retain negative, dropped, refunded, failed, paused, and support-heavy observations.
- Run focused and relevant full safety, booking, payment, voice, provider, usage/cost, support, accessibility, and repository checks before the final decision.

## Quantitative exit gates

- `QG-M18-COHORT-BOUNDARY` — two-to-three same-wedge properties produce 500–1,000 cumulative funded live minutes with reconciled property/provider attribution.
- `QG-M18-CONTRIBUTION` — every property has non-negative contribution at the approved expected-usage percentile using the canonical formula.
- `QG-M18-CONTINUATION` — at least two properties complete a renewal, second paid cycle, or equivalent continuation order.
- `QG-M18-STAFF-SATISFACTION` — average staff satisfaction is at least 4/5 at the frozen minimum sample and every material complaint is dispositioned.
- `QG-M18-GO-REVISE-STOP` — explicit evidence-linked decisions exist for pricing, provider route, inventory model, support, and whether M19 planning may proceed.

## Required evidence

- `EVID-M18-COMMERCIAL-VALIDATION` — planned: cohort eligibility, 500–1,000 funded minutes, per-property contribution, continuations, staff satisfaction, complaints, safety/quality, onboarding/support, provider costs, attribution, and go/revise/stop evidence.

## Rollback and disable path

Stop adding properties, pause the affected property or shared route, return
calls to staff/WhatsApp/callback/manual operation, preserve and reconcile
booking/payment/usage evidence, revise the offer/provider/inventory/support
model only through approval, and remain capped at the last accepted property
count until all failed gates are current.

## Ownership and acceptance

- Owner: Commercial validation and customer-success owner.
- Reviewers: Project owner, finance/commercial reviewer, security owner, hotel-operations reviewer, and support owner.
- Acceptance authority: Project owner / responsible human after all quantitative gates, complaints, and planned evidence are current and verified.
- Next milestone boundary: M19 cannot raise the cap until its separate minimum samples and numeric expansion thresholds are frozen and accepted.
