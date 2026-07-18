# Milestone 20: Ten-hotel readiness gate

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M20 |
| Stage | E |
| Status | `planned` |
| Type | `ten_hotel_expansion_gate` |
| Critical path | `true` |
| Environment | `revenue_scale_ten` |
| Provider mode | `real_scaled` |
| Spend class | `revenue_funded` |
| Funding gate | None |
| Owner | Scale platform and operations owner |
| Reviewers | Project owner; security/reliability reviewer; database reviewer; finance/commercial reviewer; customer-success owner |

## Objective

Raise the accepted activation cap from five to at most ten active hotels only
through a frozen readiness decision, adding topology, database, recovery, SLO,
incident, customer-success, or route capacity solely when measured evidence
requires it.

## Required dependencies

- `M19` — the five-hotel readiness gate is explicitly accepted and its evidence remains current.

## Optional dependencies

- None.

Multiple application instances, stronger database controls, a formal SLO process, or a second provider route are optional until measured need, contract terms, or error-budget evidence justifies and funds them.

## External and human gates

- None.

## Environment, provider, and spend boundary

Revenue-funded operation remains capped at five active hotels until this gate
is accepted. Acceptance authorizes at most ten active hotels, with per-property
activation still gated. New infrastructure/provider spend requires measured
capacity or reliability evidence, an owner, INR cap, expiry, quota alert,
reconciliation, and tested shutoff/fallback.

## Scope

- Revalidate all current safety, contribution, retention, onboarding, support, reliability, capacity, inventory, provider, language, legal, and complaint evidence at the five-hotel boundary.
- Freeze before acceptance the minimum sample and numeric safety, retention, contribution, onboarding-time, support-load, reliability, and capacity thresholds, including owners, sources, periods/strata, evidence, and revalidation triggers.
- Treat any unset, unfunded, stale, rejected, or missed required threshold as a hard condition that blocks expansion.
- Add multiple compatible web/API/worker instances only when measured utilization, concurrency, availability, deployment, or error-budget evidence requires them; preserve logical domain/audience/cookie/webhook/voice boundaries.
- Add stronger database connection, pooling, replica, failover, backup, PITR, restore, or maintenance controls only when measured load/recovery evidence requires them.
- Establish formal SLO, error-budget, incident, on-call/coverage, status communication, and customer-success processes at the evidence-supported level.
- Add a secondary provider/route only when measured failure, contract, continuity, quality, or capacity evidence requires and funds it; accept it independently.
- Maintain per-property flags, tenant isolation, inventory authority, staff coverage, support load, cost/contribution, and emergency pause before each activation.
- Forecast the next-property impact and stop when reliability, support, cost, quality, capacity, or complaint thresholds would be exceeded.

## Explicit non-goals

- Activating more than ten hotels or treating gate acceptance as automatic activation of hotels six through ten.
- Requiring multi-instance infrastructure, database complexity, formal process breadth, or a second paid route merely because the cap increases.
- Inventing numeric thresholds in this contract or weakening the frozen sample/metric definitions during the decision.
- Sacrificing deterministic authority, quality, privacy, support, or contribution for utilization or growth.
- Duplicating M16 assurance instead of revalidating current evidence and every topology/exposure delta.

## Security, privacy, and tenant impact

- Threat-model and test every new instance, database path, credential, service identity, load balancer, cache, provider route, operational role, status channel, and customer-success access boundary.
- Preserve tenant/property isolation, RLS where applicable, idempotency, audit, booking overlap, payment verification, provider/account binding, secret separation, redaction, backup/PITR, and scoped pause.
- Verify load distribution, session/cookie/audience isolation, webhook routing, worker/task scope, connection exhaustion, failover, stale reads, and telemetry integrity.
- Keep expansion blocked when any new topology or shared dependency lacks current security, recovery, capacity, cost, support, or rollback evidence.

## Required work method

- Create the exact M20 decision/implementation plan after M19 evidence is current and before freezing thresholds or adding scale topology.
- Write failing tests first for the ten-hotel cap, threshold completeness, multi-instance/session/audience behavior, database exhaustion/recovery, provider fallback, SLO/error-budget decisions, tenant isolation, and pause.
- Implement only evidence-triggered changes and record their measured need, expected benefit, cost, owner, expiry/review, and rollback.
- Run focused and relevant full safety, booking, payment, tenant, provider, load, database, restore, deployment, support, SLO, cost, accessibility, and repository checks before the decision.

## Quantitative exit gates

- `QG-M20-FROZEN-EXPANSION-THRESHOLDS` — every required minimum sample and numeric threshold is set, evidenced, current, and accepted; absence blocks expansion.
- `QG-M20-CAPACITY-RELIABILITY` — the approved topology/database/provider route passes the frozen next-property, peak, failure, restore, and error-budget thresholds.
- `QG-M20-SUPPORT-CONTRIBUTION` — support/customer-success load and property/cohort contribution pass the frozen thresholds through the required sample.
- `QG-M20-ACTIVATION-CAP` — active hotels never exceed ten after acceptance and never exceed five before acceptance.

## Required evidence

- `EVID-M20-TEN-HOTEL-READINESS` — planned: frozen sample/numeric gates, capacity forecast/load, evidence-triggered topology/database/SLO/provider decisions, tenant/security/recovery, support/customer-success, contribution, cap enforcement, and rollback evidence.

## Rollback and disable path

Stop onboarding, retain or return to the last accepted cap/topology/route,
disable the affected instance/provider/property, route guests to the safe
accepted/manual path, restore trusted data when required, preserve evidence
and booking/payment truth, and repeat the affected threshold review before
resuming.

## Ownership and acceptance

- Owner: Scale platform and operations owner.
- Reviewers: Project owner, security/reliability reviewer, database reviewer, finance/commercial reviewer, and customer-success owner.
- Acceptance authority: Project owner / responsible human after the complete frozen decision record and planned evidence are current and verified.
- Next milestone boundary: M21 remains blocked and the cap remains ten until its separate twenty-hotel readiness gate is accepted.
