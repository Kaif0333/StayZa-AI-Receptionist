# Milestone 14: Insights, billing UI, and operational administration

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M14 |
| Stage | D |
| Status | `planned` |
| Type | `insights_billing_and_operations` |
| Critical path | `true` |
| Environment | `customer_funded_staging` |
| Provider mode | `funded_staging` |
| Spend class | `customer_funded` |
| Funding gate | `COM-D-FUNDS` |
| Owner | Product operations and billing engineering owner |
| Reviewers | Project owner; finance/commercial reviewer; security reviewer; accessibility reviewer; support reviewer |

## Objective

Turn accepted operational and provider evidence into tenant-safe insights,
usage/billing views, and essential internal administration without expanding
pricing, self-service billing, or provider authority ahead of repeatability.

## Required dependencies

- `M06` — the essential hotel and internal-admin workspace is explicitly accepted.
- `M10` — immutable usage, cost, plans, quotas, and platform-billing foundations are explicitly accepted.
- `M13` — at least the intended pilot language profile and telephone-quality route are explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work runs in customer-funded staging against accepted provider evidence and
approved test data. It consumes deterministic usage, booking, payment, and
quality records but does not activate providers, collect new money, or authorize
live traffic. Provider mode remains `funded_staging`; recurring self-service
billing remains deferred until pricing and onboarding repeatability exist.

## Scope

- Provide tenant-scoped call, booking, continuation, conversion, quality, handoff, latency, complaint, and failure views with explicit definitions and source timestamps.
- Provide immutable usage, remaining balance, 70%/85%/100% thresholds, cost, provider health, route/circuit state, tariff/version, quota, expiry, and reconciliation views.
- Provide invoice, pilot/plan, commercial-offer, platform-billing, credit/refund-term, and contribution views while keeping property guest payments separate.
- Provide essential internal operational administration for readiness review, evidence inspection, property/language/provider flags, incidents, support access, audit search, cost review, and change requests.
- Preserve owner/manager/staff/internal-admin permission boundaries, masking, export controls, support-grant scope, reason, expiry, revocation, and audit.
- Show planned, pending, verified, stale, blocked, degraded, and unavailable states without converting missing evidence into success.
- Keep calculations in deterministic services and display source/version/measurement boundaries so UI aggregation cannot alter booking, payment, usage, or commercial truth.
- Support accessible mobile/desktop behavior, low-cost Android, slow networks, pagination, bounded exports, loading/empty/denied/error/recovery states, and plain-language explanations.
- Reconcile displayed totals to immutable source records and surface late, duplicate, corrected, missing, misattributed, or wrong-tariff events.

## Explicit non-goals

- Recurring self-service checkout, automatic top-ups, complex upgrades/downgrades, or production suspension/reactivation before repeatability evidence.
- Changing, hiding, or commercially approving existing public numeric pricing hypotheses.
- Activating providers, languages, properties, n8n, production secrets, or live guest traffic from an administrative screen.
- Giving dashboards, exports, n8n, the LLM, or internal admins direct authority over booking/payment truth outside authorized commands.
- Publishing unsupported customer, revenue, accuracy, uptime, certification, security, or conversion claims.

## Security, privacy, and tenant impact

- Enforce tenant/property scope, explicit permissions, RLS where applicable, MFA-ready sensitive actions, support-grant limits, immutable audit, and export authorization on every view/action.
- Minimize and mask guest, payment, transcript, provider, invoice, and staff data; redact browser logs, analytics, traces, errors, and exports.
- Separate hotel guest-payment and StayZa platform-billing credentials, references, webhooks, invoices, permissions, and reconciliation contexts.
- Prevent formula injection, unbounded export, cross-tenant filters, identifier enumeration, stale privileged sessions, and unauthorized flag or evidence changes.
- Treat UI state as non-authoritative and fail closed when source versions, tenant context, permission, or evidence status is missing.

## Required work method

- Create the exact M14 implementation plan after inspecting accepted M06 UI patterns, M10 accounting contracts, M13 route evidence, and final authorization/export boundaries.
- Write failing tests first for definitions, reconciliation, permissions, masking, support access, flags, evidence states, exports, slow networks, accessibility, and cross-tenant denial.
- Consume generated typed APIs and deterministic backend calculations; keep business rules out of components, routes, n8n, and provider adapters.
- Run focused and full usage/billing/booking/payment/voice/UI suites, lint, strict types, builds, accessibility, export-security, performance, and repository validation before acceptance.

## Quantitative exit gates

- `QG-M14-INSIGHT-RECONCILIATION` — every displayed call, booking, usage, cost, invoice, provider-health, and contribution value reconciles to versioned authoritative source records or shows an explicit investigated variance.
- `QG-M14-PERMISSION-TENANCY` — all hotel, internal-admin, support-grant, export, flag, and cross-tenant authorization scenarios pass and are auditable.
- `QG-M14-ACCESSIBLE-OPERATIONS` — critical views and actions pass the approved WCAG 2.2 AA, keyboard, 200% zoom, screen-reader, low-cost Android, slow-network, and recovery checks.
- `QG-M14-NO-UNAUTHORIZED-ACTIVATION` — zero UI or admin actions bypass provider, language, funding, security, booking, payment, or go-live gates.

## Required evidence

- `EVID-M14-INSIGHTS-BILLING` — planned: metric definitions, source/version mapping, usage/balance, thresholds, invoices, plans/offers, provider health, cost, contribution, and reconciliation evidence.
- `EVID-M14-OPERATIONAL-ADMIN` — planned: readiness, flags, incidents, support grants, audit, permissions, masking, export, tenant denial, accessibility, slow-network, and recovery evidence.

## Rollback and disable path

Disable the affected metric, export, administrative action, or route; fall back
to immutable reviewed source records and approved manual operations; revoke
unsafe support access or flags; preserve audit and billing/booking/payment
truth; and return to the last accepted UI/API version without activating any
provider or property.

## Ownership and acceptance

- Owner: Product operations and billing engineering owner.
- Reviewers: Project owner, finance/commercial reviewer, security reviewer, accessibility reviewer, and support reviewer.
- Acceptance authority: Project owner / responsible human after all quantitative gates and planned evidence are current and verified.
- Next milestone boundary: M14 acceptance contributes to M16 only; it does not authorize self-service recurring billing or go-live.
