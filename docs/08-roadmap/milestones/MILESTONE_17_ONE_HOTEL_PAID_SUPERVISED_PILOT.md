# Milestone 17: One-hotel paid supervised pilot

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M17 |
| Stage | E |
| Status | `planned` |
| Type | `one_hotel_paid_supervised_pilot` |
| Critical path | `true` |
| Environment | `paid_supervised_pilot` |
| Provider mode | `real_supervised` |
| Spend class | `revenue_funded` |
| Funding gate | None |
| Owner | Pilot operations owner |
| Reviewers | Project owner; security owner; hotel owner/manager; voice quality reviewer; support owner |

## Objective

Operate one paid property for 14 days with up to the currently documented 150
included live AI minutes through a supervised, staged, immediately reversible
pilot that preserves inventory, booking, payment, tenant, and human authority.

## Required dependencies

- `M16` — the integrated production-readiness review is explicitly accepted and its evidence remains current.

## Optional dependencies

- None.

An approved commercial offer may change the 150-minute cap only through its separate pricing/commercial approval path.

## External and human gates

- `HUM-M16-SECURITY-ACCEPTANCE` — the independent, evidence-linked, time-bounded security-risk decision is current and accepted for the exact pilot scope.
- `HUM-M16-GO-LIVE` — the separate responsible-human operational go-live decision is current and accepted for the exact property, language, provider, and inventory scope.

## Environment, provider, and spend boundary

The pilot is revenue funded, limited to one paid property, 14 days, and up to
150 included live AI minutes unless separately approved terms change the cap.
Only accepted property, language, provider, transfer, WhatsApp, payment, and
inventory configurations are enabled. Every route retains owner, INR/minute
cap, quota alert, expiry, and property/language/provider/global shutoff.

## Scope

- Verify the signed property-specific inventory-authority arrangement, reconciliation interval, responsible staff, stale-data rule, emergency stop, and staff training before any call.
- Progress only from staff test calls to shadow/after-hours handling and then to supervised guest calls after the prior step remains green and the responsible pilot owner records progression.
- Review every early call using the frozen review sample/process and disposition critical fields, hallucinations, latency, voice, transfers, fallbacks, complaints, cost, and staff feedback.
- Permit automatic normal booking only for inventory-authority arrangements 1, 2, or 4 after all safety and property-specific gates stay green.
- Keep arrangement 3 permanently staff-approved for every confirmation with named staff and audited external-inventory reconciliation; cohort performance cannot remove this rule.
- Preserve explicit confirmation of all critical booking fields and deterministic availability, quote, hold, payment, and reservation authority.
- Provide property, language, provider-route, transfer, WhatsApp, payment, automation, and global pause controls with named 24/7-or-declared-coverage owners.
- Preserve callback, WhatsApp, staff handoff, payment-pending, manual booking, inventory reconciliation, and complete pause paths.
- Track answer, critical-field, booking/continuation, transfer, voice, latency, complaint, cost, contribution, onboarding, support, quota, failure, and manual-intervention evidence without publishing unsupported claims.

## Explicit non-goals

- Activating a second property, exceeding the approved minute cap, extending the 14-day window, or widening the wedge without a separate approved decision.
- Treating M16 acceptance, security acceptance, or go-live acceptance as a substitute for either of the other distinct requirements.
- Automatic confirmation under inventory-authority arrangement 3.
- Changing public pricing, selecting/replacing a provider, adding a language, changing retention/recording/identity policy, or rotating production secrets outside approved operations.
- Unsupervised scale, uncapped usage, silent failure, or continued traffic after a stop condition.

## Security, privacy, and tenant impact

- Limit live data, staff access, provider routes, recording/transcript behavior, retention, exports, and support grants to the accepted property and policy scope.
- Revalidate tenant isolation, permissions, RLS where applicable, audit, idempotency, secret/provider account binding, webhook verification, cost caps, and emergency pause throughout the pilot.
- Pause immediately for a wrong confirmed booking, overlap, unverified payment confirmation, tenant/security incident, repeated hallucination, stale inventory, silent transfer loss, unsafe latency/voice, provider outage without fallback, exceeded budget/quota, or support overload.
- Preserve immutable call, tool, booking, payment, usage, decision, pause, complaint, and recovery evidence with redaction and reviewer access controls.

## Required work method

- Create the exact M17 implementation/pilot plan only after verifying both distinct human decisions, current M16 evidence, the signed inventory mode, staff coverage, thresholds, caps, and stop rules.
- Write failing tests first for property/language/provider flags, cap enforcement, supervision progression, arrangement-specific confirmation, pause, transfer, payment verification, stale inventory, quota, and manual fallback.
- Conduct staff training and emergency-pause/manual-operation drills before progression and review each early call at the frozen cadence.
- Run daily focused safety, operational, cost, complaint, support, provider, and evidence review; stop or roll back rather than relaxing a gate.

## Quantitative exit gates

- `QG-M17-PILOT-BOUNDARY` — exactly one paid property operates for no more than 14 days and no more than the approved 150 included live AI minutes unless a separately approved offer explicitly changes the cap.
- `QG-M17-SUPERVISED-PROGRESSION` — staff tests, shadow/after-hours, and supervised guest-call stages advance only through recorded green reviews with no bypass.
- `QG-M17-INVENTORY-AUTHORITY` — automatic normal booking occurs only under arrangements 1, 2, or 4 after property-specific gates; arrangement 3 has zero automatic confirmations.
- `QG-M17-PAUSE-RECOVERY` — every declared stop scenario produces the correct property/language/provider/global pause and safe staff/WhatsApp/callback/manual path.

## Required evidence

- `EVID-M17-PAID-SUPERVISED-PILOT` — planned: both human decisions, order/funding, property/inventory scope, staff training, 14-day/150-minute cap, staged progression, early-call review, safety, quality, cost, support, complaints, pauses, fallback, and pilot outcome evidence.

## Rollback and disable path

Pause the affected property, language, provider, route, automation, payment, or
global system; stop new AI sessions; preserve active booking/payment truth;
route guests to named staff, callback, WhatsApp, or approved manual operation;
reconcile inventory and payments; retain evidence; and resume only after the
failed gate is revalidated and both decisions remain current.

## Ownership and acceptance

- Owner: Pilot operations owner.
- Reviewers: Project owner, security owner, hotel owner/manager, voice quality reviewer, and support owner.
- Acceptance authority: Project owner / responsible human and the named hotel representative after the planned pilot evidence is complete; neither M16 decision is retroactively altered.
- Next milestone boundary: M18 remains blocked until M17 is explicitly accepted with no unresolved critical issue.
