# Milestone 19: Five-hotel readiness gate

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M19 |
| Stage | E |
| Status | `planned` |
| Type | `five_hotel_expansion_gate` |
| Critical path | `true` |
| Environment | `revenue_scale_five` |
| Provider mode | `real_scaled` |
| Spend class | `revenue_funded` |
| Funding gate | None |
| Owner | Scale readiness and customer-success owner |
| Reviewers | Project owner; security/reliability reviewer; finance/commercial reviewer; support owner; hotel-operations reviewer |

## Objective

Raise the accepted activation cap from at most three to at most five active
hotels only after a frozen, evidence-backed readiness decision proves safety,
capacity, support, reliability, and positive projected cohort contribution.

## Required dependencies

- `M18` — the two-to-three-hotel same-wedge commercial validation milestone is explicitly accepted.

## Optional dependencies

- None.

Capacity or provider changes are optional and must be justified by measured evidence rather than the milestone number.

## External and human gates

- None.

## Environment, provider, and spend boundary

Revenue-funded operation remains capped at the previously accepted property
count until this gate is accepted. Acceptance authorizes at most five active
hotels, never an automatic fifth activation. Every proposed property still
requires current inventory, provider, language, security, commercial, support,
cap, expiry, and responsible-human activation evidence.

## Scope

- Require two consecutive green weeks across the frozen cohort measurement boundary before the expansion decision.
- Require no unresolved critical security, booking, payment, tenant, inventory, voice, provider, legal, or support issue.
- Require forecast voice utilization below 60% after adding the next property; the strict requirement is below 60%, not less than or equal to 60%.
- Require documented staffed support coverage, escalation, provider/route fallback, manual operation, emergency pause, and customer communication.
- Require projected cohort contribution strictly greater than zero (`> 0`) using the canonical formula, approved forecast assumptions, and explicit expected-usage percentile.
- Freeze before acceptance the minimum sample and numeric safety, retention, contribution, onboarding-time, support-load, reliability, and capacity thresholds, including owners, sources, periods/strata, evidence, and revalidation triggers.
- Treat any unset, unfunded, stale, rejected, or missed required threshold as a hard condition that blocks expansion.
- Review each candidate property's wedge fit, inventory authority, language/profile, provider/account, staff readiness, cost cap, emergency pause, and support load before activation.
- Preserve per-property isolation and pause while evaluating shared route, capacity, provider, and support risks at cohort level.

## Explicit non-goals

- Activating more than five hotels, automatically activating a property after gate acceptance, or widening the selected wedge without discovery.
- Weakening below 60% to an at-or-below comparison or substituting average/current utilization for the forecast after the next property.
- Inventing threshold values in this roadmap contract; values must be frozen from current evidence in the M19 decision record.
- Treating planned infrastructure, a second provider, revenue, or a quiet week as proof of readiness.
- Duplicating the complete M16 assurance matrix; M19 consumes current assurance and revalidates exposure-specific changes.

## Security, privacy, and tenant impact

- Revalidate tenant/property isolation, access, RLS where applicable, provider/account/merchant binding, flags, audit, idempotency, booking overlap, payment verification, and emergency pause for each proposed property.
- Review threat, capacity, quota/cost, support, backup/restore, telemetry, incident, provider, language, and shared-failure deltas caused by the next property.
- Keep cohort analytics minimized and authorized; property and guest data cannot leak through metrics, support, exports, logs, or shared provider identifiers.
- Stop expansion and pause affected/shared paths when any required evidence or threshold becomes stale or unsafe.

## Required work method

- Create the exact M19 decision/implementation plan after M18 evidence is accepted and before freezing numeric thresholds or onboarding another property.
- Write failing tests first for the five-hotel cap, property flags, tenant/account binding, utilization forecast comparator, threshold completeness, support fallback, and pause behavior.
- Record the source, formula, sample, strata, observation period, owner, evidence, and revalidation trigger for every frozen threshold.
- Run focused and relevant full safety, booking, payment, provider, load/capacity, restore, support, cost, tenant, accessibility, and repository checks before the responsible-human decision.

## Quantitative exit gates

- `QG-M19-GREEN-WEEKS` — two consecutive weeks pass every frozen safety, quality, reliability, support, and complaint threshold with no unresolved critical issue.
- `QG-M19-VOICE-UTILIZATION` — forecast voice utilization remains below 60% after the next property under the frozen forecast method and sample.
- `QG-M19-CONTRIBUTION-SUPPORT` — projected cohort contribution is strictly greater than zero (`> 0`) and support/fallback capacity passes the frozen numeric thresholds.
- `QG-M19-FROZEN-EXPANSION-THRESHOLDS` — every required minimum sample and numeric threshold is set, evidenced, current, and accepted; absence blocks expansion.
- `QG-M19-ACTIVATION-CAP` — active hotels never exceed five after acceptance and never exceed the prior cap before acceptance.

## Required evidence

- `EVID-M19-FIVE-HOTEL-READINESS` — planned: green weeks, critical-issue register, below-60% utilization forecast, support/fallback, contribution, frozen sample/numeric thresholds, candidate-property review, cap enforcement, and decision evidence.

## Rollback and disable path

Stop onboarding, retain the last accepted cap, pause the affected property or
shared provider/language route, return guests to staff/WhatsApp/callback/manual
operation, preserve and reconcile evidence, and lower active exposure when
required until the failed threshold or control is revalidated.

## Ownership and acceptance

- Owner: Scale readiness and customer-success owner.
- Reviewers: Project owner, security/reliability reviewer, finance/commercial reviewer, support owner, and hotel-operations reviewer.
- Acceptance authority: Project owner / responsible human after the complete frozen decision record and planned evidence are current and verified.
- Next milestone boundary: M20 remains blocked and the cap remains five until its separate ten-hotel readiness gate is accepted.
