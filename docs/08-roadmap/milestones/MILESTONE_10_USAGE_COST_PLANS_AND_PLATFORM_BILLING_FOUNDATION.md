# Milestone 10: Usage, cost, plans, and platform-billing foundation

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M10 |
| Stage | C |
| Status | `planned` |
| Type | `usage_cost_and_platform_billing` |
| Critical path | `true` |
| Environment | `synthetic_instrumented` |
| Provider mode | `simulator` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Billing and FinOps engineering owner |
| Reviewers | Project owner; finance/commercial reviewer; security reviewer; operations reviewer |

## Objective

Create an immutable, reconcilable usage and cost foundation plus configurable
plans/offers and a simulated StayZa platform-billing boundary that remains
strictly separate from hotel guest payments.

## Required dependencies

- `M07` — Milestone 7 property guest-payment and mobile booking is explicitly accepted.
- `M08` — Milestone 8 messaging continuation is explicitly accepted.
- `M09` — Milestone 9 synthetic voice foundation and evaluation system is explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work runs in a synthetic, instrumented environment with deterministic tariffs,
usage fixtures, provider-invoice fixtures, and a `PlatformBillingProvider`
simulator. It incurs no recurring provider spend, receives no real guest money
or StayZa subscription money, and does not activate checkout, merchant accounts,
or production billing. Basic adapter metering is consumed from each earlier
adapter and is not postponed to this milestone. Approved free or credit-backed
infrastructure may support bounded synthetic instrumentation only and does not
establish production eligibility.

## Scope

- Record immutable granular usage for connected telephony seconds, AI session seconds, STT seconds, LLM input/output tokens, TTS characters/audio, messaging, storage, chargeable retries, and infrastructure allocation.
- Attribute every record to organization/property, provider, service, model/voice/route where applicable, unit, quantity, currency, tariff/version, source event, idempotency key, trace ID, and event time.
- Aggregate per-property and per-provider cost attribution without losing the immutable source records.
- Implement quotas and 70%, 85%, and 100% usage alerts with deduplication, audit, and staff-visible delivery state.
- Protect every active call from mid-call termination and apply exhaustion/overage/overflow policy only to the next session.
- Configure plans, limits, prices, overage, top-ups, pilot terms, and commercial-offer versions without scattering plan conditionals.
- Preserve all existing public numeric prices as configurable hypotheses; do not change, hide, or remove them.
- Define `PlatformBillingProvider` simulator records for StayZa pilot fees, subscriptions, top-ups, overages, invoices, GST fields, payment events, failed payment, grace, suspension, reactivation, reconciliation, refund/credit terms, and audit.
- Keep platform billing and property guest payments in separate providers, credentials, webhooks, idempotency scopes, transactions, invoices, reconciliation, permissions, and accounting records.
- Calculate canonical property contribution as recognized subscription revenue plus overage/top-up revenue minus telephony, STT, TTS, LLM, messaging, infrastructure allocation, payment collection, and support allocation.
- Reconcile internal usage/cost records to provider-invoice fixtures and surface missing, duplicate, misattributed, wrong-unit, wrong-tariff, and unexplained variance.
- Cover late events, duplicates, corrections, tariff-version change, timezone boundary, retry cost, cap exhaustion, active-call behavior, failed alert, billing simulator webhook, cross-tenant access, and export/audit recovery.

## Explicit non-goals

- Selecting or activating a StayZa platform billing provider or merchant account.
- Collecting pilot fees, subscriptions, top-ups, overages, or real guest payments.
- Changing public pricing or treating hypothesis values as commercially approved.
- Using hotel merchant credentials to collect StayZa fees or StayZa credentials to collect hotel room revenue.
- Terminating an active call when a quota is exhausted.
- Treating estimates as recognized revenue, net profit, or provider-invoice truth.
- Building recurring checkout, self-service upgrades, or production suspension before commercial repeatability and later gates.

## Security, privacy, and tenant impact

- Scope usage, cost, quota, plan, offer, invoice, transaction, reconciliation, alert, and export records to the authorized organization/property and billing context.
- Keep guest-payment and platform-billing credentials, webhook secrets, references, and service audiences separate.
- Make raw usage and billing events immutable, idempotent, auditable, redacted, and protected against tenant reassignment or silent deletion.
- Apply least privilege, MFA-ready sensitive actions, RLS where applicable, signed webhooks for simulator contracts, rate/abuse controls, and secure exports.
- Do not log payment secrets, full guest details, provider credentials, or sensitive invoice data.
- Preserve data/export access during configured suspension according to policy and never delete hotel data as a billing shortcut.

## Required work method

- Create the exact M10 implementation plan after inspecting adapter metering, M07/M08/M09 event contracts, billing domain boundaries, tax/invoice requirements, and canonical unit-economics definitions.
- Write failing tests first for immutability, attribution, units, tariff versions, duplicates, late events, quotas, alerts, active-call protection, next-session enforcement, context separation, simulator billing, reconciliation, permissions, and tenant denial.
- Keep calculations and enforcement in deterministic backend services and database constraints; UI and n8n consume results only.
- Use synthetic tariffs and invoice fixtures and label all results as non-production.
- Run focused and full usage/billing/payment/messaging/voice suites, migrations, lint, strict types, reconciliation/property tests, security, and repository validation before acceptance.

## Quantitative exit gates

- `QG-M10-USAGE-IMMUTABILITY` — all telephony, STT, LLM, TTS, messaging, storage, retry, and infrastructure records are immutable, idempotent, correctly attributed, and reconcilable.
- `QG-M10-USAGE-ALERTS` — 70%, 85%, and 100% alerts fire once per configured scope/version and remain auditable through delivery failure/retry.
- `QG-M10-ACTIVE-CALL-PROTECTION` — zero active calls are terminated by quota exhaustion; every tested enforcement action applies to the next session.
- `QG-M10-BILLING-SEPARATION` — all property guest-payment and StayZa platform-billing credential, webhook, reference, permission, invoice, and reconciliation boundaries remain separate.
- `QG-M10-CONTRIBUTION-RECONCILIATION` — canonical contribution inputs and every provider-invoice fixture reconcile or produce an explicit investigated variance.

## Required evidence

- `EVID-M10-USAGE-COST` — planned: immutable usage, unit, source-event, attribution, tariff-version, retry, infrastructure allocation, rollup, late-event, and correction evidence.
- `EVID-M10-QUOTA-ACTIVE-CALL` — planned: 70/85/100 alerts, deduplication, delivery, cap exhaustion, active-call protection, next-session enforcement, and fallback evidence.
- `EVID-M10-PLANS-PLATFORM-BILLING` — planned: plan/offer versioning, unchanged hypothesis pricing, platform-billing simulator, GST/invoice, failure/grace/suspension/reactivation, refund/credit, and guest-payment separation evidence.
- `EVID-M10-CONTRIBUTION-RECONCILIATION` — planned: canonical contribution calculation, provider-invoice reconciliation, variance, permission, tenant, export, and audit evidence.

## Rollback and disable path

Disable the affected tariff, rollup, quota enforcement, offer, or platform-
billing simulator path; retain immutable raw usage and billing events; fall
back to manual reviewed usage/export and the last accepted plan configuration;
never terminate an active call or merge payment contexts; and revert derived
calculations without rewriting source records.

## Ownership and acceptance

- Owner: Billing and FinOps engineering owner.
- Reviewers: Project owner, finance/commercial reviewer, security reviewer, and operations reviewer.
- Acceptance authority: Project owner / responsible human after all quantitative gates and required evidence are current.
- Next milestone boundary: Milestone 11 remains blocked until all required M05–M10 dependencies and Stage D external gates are current.
