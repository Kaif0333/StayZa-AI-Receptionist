# Milestone 11: Staging, deployment, reliability, and cost controls

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M11 |
| Stage | D |
| Status | `planned` |
| Type | `customer_funded_staging` |
| Critical path | `true` |
| Environment | `customer_funded_staging` |
| Provider mode | `funded_staging` |
| Spend class | `customer_funded` |
| Funding gate | `COM-D-FUNDS` |
| Owner | Platform and reliability engineering owner |
| Reviewers | Project owner; security reviewer; finance/commercial reviewer; operations reviewer |

## Objective

Create a production-like, customer-funded staging environment with bounded
spend, approved test data, recovery evidence, and independently controllable
voice operation before any real guest traffic or paid supervised pilot.

## Required dependencies

- `M05` — the transactional booking core is explicitly accepted.
- `M06` — the guided hotel workspace is explicitly accepted.
- `M07` — the property-payment simulator and mobile booking contract are explicitly accepted.
- `M08` — messaging continuation and fallback are explicitly accepted.
- `M09` — synthetic voice runtime and evaluation are explicitly accepted.
- `M10` — usage, cost, quotas, and platform-billing foundations are explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- `COM-D-FUNDS` — an executed paid-pilot order/agreement and cleared eligible funding cover setup plus 125% of the P90 30-day incremental-cost forecast.
- `LEGAL-D-ACTIVATION` — privacy, recording, terms, invoicing/GST, support hours, cancellation, and refund handling have current responsible-human and legal review.

## Environment, provider, and spend boundary

Customer-funded staging uses approved test data only. Real guest data,
hotel-operational data, live guest traffic, and production-language activation
remain prohibited. Every paid capacity activation must record its owner, INR
cap, expiry date, quota-alert path, and shutoff or fallback rule. Eligible
funding is cleared spendable cash net of GST liability, collection fees,
expected credits/refunds, and refundable obligations; no uncapped founder
liability is permitted.

## Scope

- Confirm that two additional qualified design-partner candidates remain available and record this as Stage D entry-scope evidence, not as an additional external gate ID.
- Confirm one signed inventory-authority arrangement with reconciliation interval, responsible person, stale-data behavior, and emergency stop; record it as entry-scope evidence, not as an additional external gate ID.
- Build immutable, checksum-verifiable artifacts and controlled forward/rollback migration jobs with promotion records.
- Inject runtime secrets from the approved secret system, separate them by environment and audience, rotate safely, and keep them out of source, logs, artifacts, and prompts.
- Provide managed PostgreSQL backup and point-in-time recovery, non-authoritative Redis, private object storage, lifecycle controls, and tested restore paths.
- Provide logs, metrics, traces, redaction, health, alerts, quota and cost budgets, error tracking, and incident correlation without exposing guest, hotel, payment, or secret data.
- Permit compact first-pilot-compatible web/API compute only when measured capacity, monitoring, rollback, and manual fallback pass and logical domain, cookie, audience, webhook, database, and tenant boundaries remain intact.
- Run Celery worker and Celery Beat as separate processes where safe while importing the shared backend domain package and preserving PostgreSQL authority.
- Isolate the voice worker so it can be paused, rolled back, or replaced without coupling failures to booking or payment truth.
- Rehearse deployment, rollback, restore, degraded operation, credential compromise, provider outage, quota exhaustion, and staff manual operation.
- Preserve the approved cardless StayZa pilot-fee path: a StayZa-owned bank transfer, UPI, invoice, or payment link only after verified settlement, GST treatment, reconciliation, refund/credit terms, and audit evidence.
- Keep hotel merchant credentials exclusively for hotel guest payments; they never collect StayZa fees.

## Explicit non-goals

- Live guest calls, real guest or hotel-operational data, production deployment, or Milestone 17 activation.
- Selecting or activating telephony, STT, LLM, TTS, WhatsApp, or property-payment providers.
- Treating cleared funds, staging availability, or successful deployment as provider, security, language, or go-live acceptance.
- Requiring an oversized multi-instance topology before measured capacity justifies it.
- Deploying n8n or weakening its later licence and non-authoritative boundary.
- Placing production secrets in Markdown, source control, CI output, screenshots, prompts, fixtures, or cloud-agent context.

## Security, privacy, and tenant impact

- Preserve tenant isolation, RBAC, RLS where applicable, service audiences, CSRF/cookie boundaries, webhook isolation, audit, idempotency, and least privilege across every staged process.
- Use approved test data only and keep production/customer credentials absent until their independently accepted slice requires them.
- Encrypt data in transit and at rest, keep storage private, redact telemetry, and test backup access, restore authorization, secret compromise, and cross-tenant denial.
- Apply hard spend caps, rate/abuse controls, quota alerts, circuit breakers, and kill switches before enabling paid capacity.
- Fail closed when backup, restore, monitoring, secret injection, tenant protection, cost control, or manual fallback evidence is missing or stale.

## Required work method

- Create the exact M11 implementation plan only after all required dependencies and both named gates are current and the two entry-scope facts are evidenced.
- Write failing tests first for deployment promotion, migration rollback, secret boundaries, backup/PITR, restore, tenant isolation, observability redaction, cost caps, process isolation, degraded operation, and manual fallback.
- Use provider simulators and approved test data; no documentation or staging result may select a provider.
- Run focused and full suites, migrations, restore drills, lint, strict types, builds, dependency/secret/container/IaC checks as applicable, capacity tests, and repository validation before acceptance.

## Quantitative exit gates

- `QG-M11-STAGE-D-ENTRY` — both named decisions are current, two additional qualified candidates remain available, one inventory-authority arrangement is signed, and eligible funding covers setup plus 125% of the P90 30-day incremental-cost forecast.
- `QG-M11-RECOVERY` — backup/PITR, measured restore, migration rollback, credential-compromise, degraded-operation, and manual-fallback exercises all pass at the approved targets.
- `QG-M11-CAPACITY-COST` — the approved compact topology passes the frozen capacity boundary and every paid resource has an owner, INR cap, expiry, quota alert, and tested shutoff/fallback.
- `QG-M11-ZERO-LIVE-DATA` — zero real guest or hotel-operational records and zero live guest sessions enter customer-funded staging.

## Required evidence

- `EVID-M11-STAGING-ENTRY` — planned: cleared-funding calculation, legal review, two-candidate availability, signed inventory authority, fee-collection, GST, reconciliation, refund/credit, cap, and audit evidence.
- `EVID-M11-DEPLOYMENT-RECOVERY` — planned: immutable build, migration, secret injection, backup/PITR, restore, rollback, incident, credential-compromise, degraded, and manual-operation evidence.
- `EVID-M11-CAPACITY-OBSERVABILITY` — planned: compact compute, separate worker/Beat, voice isolation, capacity, monitoring, redaction, alert, quota, cost, expiry, and shutoff evidence.

## Rollback and disable path

Stop promotion, disable every paid route, pause voice independently, drain or
stop workers, restore the last accepted artifact/database state, revoke or
rotate affected secrets, retain audit and recovery evidence, and return to
local/CI/preview simulators or staff manual operation without changing booking
or payment truth.

## Ownership and acceptance

- Owner: Platform and reliability engineering owner.
- Reviewers: Project owner, security reviewer, finance/commercial reviewer, and operations reviewer.
- Acceptance authority: Project owner / responsible human after all required dependencies, decisions, quantitative gates, and planned evidence become current and verified.
- Next milestone boundary: Milestone 12 remains slice-by-slice disabled until Milestone 11 is accepted and each applicable provider decision independently passes.
