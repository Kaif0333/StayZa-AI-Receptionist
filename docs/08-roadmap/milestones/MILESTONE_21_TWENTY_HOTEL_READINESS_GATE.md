# Milestone 21: Twenty-hotel readiness gate

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M21 |
| Stage | E |
| Status | `planned` |
| Type | `twenty_hotel_expansion_gate` |
| Critical path | `true` |
| Environment | `revenue_scale_twenty` |
| Provider mode | `real_scaled` |
| Spend class | `revenue_funded` |
| Funding gate | None |
| Owner | Scale reliability and business-operations owner |
| Reviewers | Project owner; security/reliability reviewer; database/DR reviewer; finance/commercial reviewer; customer-success owner |

## Objective

Raise the accepted activation cap from ten to at most twenty active hotels only
after evidence proves scalable connections/instances, stronger disaster
recovery, recurring restore/load discipline, safe cost-aware routing, customer-
success capacity, and stable business and operational outcomes.

## Required dependencies

- `M20` — the ten-hotel readiness gate is explicitly accepted and its evidence remains current.

## Optional dependencies

- None.

Additional regions, providers, databases, queues, or service decomposition remain optional and require their own measured need, funding, security, reliability, and rollback evidence.

## External and human gates

- None.

## Environment, provider, and spend boundary

Revenue-funded operation remains capped at ten active hotels until this gate is
accepted. Acceptance authorizes at most twenty active hotels, never automatic
activation. Autoscaling, connection pooling, stronger DR, and cost-aware
routing must preserve safety and have bounded spend, quotas, alerts, expiry,
fallback, and rollback.

## Scope

- Revalidate all current safety, quality, security, retention, contribution, onboarding, support, reliability, capacity, provider, inventory, legal, and complaint evidence at the ten-hotel boundary.
- Freeze before acceptance the minimum sample and numeric safety, retention, contribution, onboarding-time, support-load, reliability, and capacity thresholds, including owners, sources, periods/strata, evidence, and revalidation triggers.
- Treat any unset, unfunded, stale, rejected, or missed required threshold as a hard condition that blocks expansion.
- Prove autoscaling and connection pooling behavior across expected/peak load, cold/warm changes, connection exhaustion, queue/backpressure, graceful degradation, failover, and scale-down without tenant/session leakage.
- Strengthen disaster recovery with documented failure domains, protected backups, regular measured restore, RPO/RTO evidence, load rehearsal, recovery ownership, communications, and manual operations.
- Run regular restore and load evidence at the frozen cadence, not only once at gate acceptance.
- Implement cost-aware routing only among independently accepted routes and only when it preserves or improves safety, critical-field correctness, language quality, latency, transfer, privacy, support, and rollback.
- Maintain formal status communication, incident/on-call coverage, support, onboarding, training, complaint handling, and customer-success capacity for the approved property count.
- Require stable property/cohort retention, contribution, onboarding time, support load, reliability, capacity, provider cost, and manual-intervention evidence through the frozen sample.
- Preserve per-property inventory authority, flags, emergency pause, provider/account/merchant binding, staff coverage, and activation review.

## Explicit non-goals

- Activating more than twenty hotels or treating acceptance as automatic activation of hotels eleven through twenty.
- Routing to a cheaper unaccepted provider/model/voice/language or weakening deterministic authority, safety, quality, privacy, or fallback to reduce cost.
- Assuming autoscaling, pooling, DR, a status page, or customer-success staffing is sufficient without measured current evidence.
- Inventing numeric thresholds in this contract or relaxing the frozen sample/metric definitions during expansion.
- Beginning broad future modules; M22 selects one evidence-gated module at a time.

## Security, privacy, and tenant impact

- Threat-model autoscaling identities, images/artifacts, connection pools, caches, queues, load balancing, routing decisions, DR copies, restore access, status tooling, support roles, and cross-property analytics.
- Preserve tenant/property isolation, RLS where applicable, booking/payment integrity, idempotency, audit, provider/account binding, secret separation, encryption, redaction, retention, and scoped pause through scale/failover.
- Verify capacity and failover cannot cross audiences, cookies, tenants, properties, provider accounts, merchants, languages, or inventory authority.
- Protect DR/backup and telemetry paths from unauthorized access, compromise, silent data loss, stale truth, or unsupported completion claims.

## Required work method

- Create the exact M21 decision/implementation plan after M20 evidence is current and before freezing thresholds or adding scale/DR/routing changes.
- Write failing tests first for the twenty-hotel cap, threshold completeness, autoscaling/pooling, load/failover, restore/RPO/RTO, routing safety/cost, tenant isolation, support capacity, and pause.
- Implement and verify each scale change against measured need, cost, evidence cadence, owner, revalidation, and rollback.
- Run focused and relevant full safety, booking, payment, voice, provider, tenant, load/soak, scale, database/pooling, DR/restore, incident/status, support, contribution, accessibility, and repository checks before the decision.

## Quantitative exit gates

- `QG-M21-FROZEN-EXPANSION-THRESHOLDS` — every required minimum sample and numeric threshold is set, evidenced, current, and accepted; absence blocks expansion.
- `QG-M21-SCALE-DR` — autoscaling, connection pooling, failover, load, backup, restore, RPO/RTO, and manual-operation evidence passes the frozen targets and cadence.
- `QG-M21-SAFE-COST-ROUTING` — every enabled cost-aware route is independently accepted and preserves all frozen safety, quality, latency, privacy, transfer, capacity, and rollback thresholds.
- `QG-M21-STABLE-OPERATIONS` — retention, contribution, onboarding, support, reliability, customer-success, complaint, and provider-cost evidence remains stable through the frozen sample.
- `QG-M21-ACTIVATION-CAP` — active hotels never exceed twenty after acceptance and never exceed ten before acceptance.

## Required evidence

- `EVID-M21-TWENTY-HOTEL-READINESS` — planned: frozen sample/numeric gates, autoscaling/pooling, load/failover, DR/restore/RPO/RTO cadence, safe cost routing, status/incident/customer-success capacity, stable business/operations, cap enforcement, and rollback evidence.

## Rollback and disable path

Stop onboarding, retain or return to the last accepted cap, topology, recovery
mode, or provider route; disable unsafe scaling/routing or affected properties;
restore trusted data when required; route guests to accepted/manual fallback;
preserve evidence and booking/payment truth; and revalidate before resuming.

## Ownership and acceptance

- Owner: Scale reliability and business-operations owner.
- Reviewers: Project owner, security/reliability reviewer, database/DR reviewer, finance/commercial reviewer, and customer-success owner.
- Acceptance authority: Project owner / responsible human after the complete frozen decision record and planned evidence are current and verified.
- Next milestone boundary: M22 may plan one future-module cycle only after M21 is accepted; the twenty-hotel cap remains unless a later approved roadmap changes it.
