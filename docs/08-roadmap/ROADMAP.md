# StayZa Development Roadmap

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
> **Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`
> **As of:** 13 August 2026
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.
> **Purpose:** Define the dependency-gated path from the accepted repository foundation to a safe paid pilot, evidence-controlled scale, and future-module selection.

---

## Current delivery boundary

- Milestone 0 | Accepted
- Milestone 1 | Accepted
- Milestone 2 | Planned — technical candidate verified; commercial and M2-specific human gates open
- Milestone 3 | Planned — full scope remains dependent on accepted M02;
  implemented `CR-0004` activates only its bounded preparation lane through
  11 November 2026 or an earlier revalidation trigger

On 29 July 2026 the project owner stated `i accept milestone 1` for the
Milestone 1 scope represented by recovery head `422e9e20`, later incorporated
in reviewed tree `28b4b3c1`. In direct response to the requested local
visual/manual review and keyboard, 200% zoom, and screen-reader checks, the
owner then stated `i accept it and i tested it also` for tested tree
`7109425dc341c6e6ce3e3057ebe8809080961902`. This closes
`HUM-M1-ACCESSIBILITY` and accepts Milestone 1. It satisfies the Milestone 2
entry dependency but does not accept Milestone 2, authorize merge or
deployment, or close any Milestone 2-specific gate.

Later on 29 July 2026, the owner accepted `CR-0002` for the current factual
`/company` scope and accepted `CR-0003` for the exact PR `#17` then PR `#18`
repository-integration sequence. Those later decisions do not accept Milestone
2, authorize hotel-product production use, or unblock Milestone 3. The
`/company` page must evolve as verified company and product facts progress.

On 11 August 2026, the owner accepted the exact `CR-0004` decision with the
statement `i accept everything begin milestone 3`. On 13 August 2026, the owner
separately accepted validated synchronized candidate `7341734e…2526f6` and
authorized the disclosed mechanical finalization. Implemented CR-0004 permits only bounded
local/CI/preview, synthetic, provider-free, zero-recurring-spend M03
preparation. M02 field and LOI gates, full M03 implementation and acceptance,
M04 entry, imports, rates, inventory/booking/payment state, provider traffic,
real hotel/guest/candidate data, and public-claim promotion remain blocked.

Optional work may run in parallel only where the dependency graph permits it,
but an acceptance gate cannot be bypassed. A later milestone number is not
permission to start work when a required dependency, external decision, or
blocking evidence is unresolved, expired, rejected, or stale.

## Stages

| Stage | Purpose |
|---|---|
| Stage A | Close and preserve the repository, source-of-truth, authentication, tenancy, and RBAC foundation. |
| Stage B | Validate founding-hotel demand and build deterministic property, inventory, quotation, hold, and reservation truth without recurring provider spend. |
| Stage C | Complete an integrated synthetic digital journey for hotel operations, guest payment, messaging, voice evaluation, usage, cost, and platform-billing foundations. |
| Stage D | Enter customer-funded staging and validate real provider slices only after commercial, legal, inventory-authority, and funding gates pass. |
| Stage E | Complete independent production assurance, one supervised paid pilot, commercial validation, and capped expansion to five, ten, and twenty hotels. |
| Stage F | Select one future module at a time through evidence, funding, security review, and a paid supervised pilot. |

## M0–M22 dependency roadmap

| ID | Stage | Status | Required dependencies | External and human gates | Environment / provider mode | Spend class | Outcome |
|---|---|---|---|---|---|---|---|
| M00 | A | Accepted | None | None | Local platform and repository evidence | Historical accepted baseline | Repository, source of truth, local services, CI, brand, and theme foundation preserved unchanged. |
| M01 | A | Accepted | M00 | `HUM-M1-ACCESSIBILITY` | Local/CI/preview; deterministic auth and tenancy services | Historical implementation baseline | Authentication, tenancy, RBAC, audit, support-access, automated evidence, and responsible-human accessibility review accepted. |
| M02 | B | Planned — technical candidate verified; own gates open | M01 | `HUM-M1-ACCESSIBILITY`, `COM-M2-ICP`, `COM-M2-LOI` | Pre-revenue public; internal/manual lead path and synthetic demo | `zero_recurring` | Founding-hotel discovery evidence, lean public experience, secure business-lead boundary, and unchanged hypothesis pricing. |
| M03 | B | Planned | M02 | CR-0004 | Local/CI/preview; deterministic simulators | `zero_recurring` | Property and commercial configuration; implemented CR-0004 may permit bounded pre-M02 preparation that excludes imports, rates, transactional state, providers, real data, public-claim promotion, and milestone acceptance. |
| M04 | B | Planned | M03 | None | Local/CI; deterministic data | `zero_recurring` | Inventory authority, availability, quotation, tax, rate, policy, timezone, and stale-data truth. |
| M05 | B | Planned | M04 | None | Local/CI; PostgreSQL, Redis, Celery, and Celery Beat local services | `zero_recurring` | Holds, reservations, concurrency protection, idempotent commands, outbox, workers, and repair paths. |
| M06 | C | Planned | M05 | None | Preview; synthetic data | `zero_recurring` | Guided readiness and a thin accessible hotel/admin workspace selected through usability evidence. |
| M07 | C | Planned | M05 | None | Preview; property-payment simulator | `zero_recurring` | Safe guest-payment contract plus mobile booking, recovery, and staff-help paths. |
| M08 | C | Planned | M07 | None | Preview; messaging simulators | `zero_recurring` | WhatsApp, email, and SMS continuation with consent, delivery, retry, handoff, and fallback controls. |
| M09 | C | Planned | M04, M05, M08 | None | Synthetic/recorded audio; simulator and approved free/credit feasibility only | `zero_recurring` | Pipecat voice boundaries, datasets, evaluation harness, safe tools, and failure simulation without provider selection. |
| M10 | C | Planned | M07, M08, M09 | None | Synthetic/instrumented; platform-billing simulator | `zero_recurring` | Immutable usage/cost attribution, quotas, offers, contribution, and platform billing separate from guest payments. |
| M11 | D | Planned | M05, M06, M07, M08, M09, M10 | `COM-D-FUNDS`, `LEGAL-D-ACTIVATION`, two additional qualified design-partner candidates, signed inventory-authority arrangement | Customer-funded staging; approved test data only | `customer_funded` | Production-like staging, backups/PITR, private storage, observability, rollback, restore, incident, and cost controls. |
| M12 | D | Planned | M07, M08, M09, M10, M11 | Applicable `PROVIDER-D-ELIGIBILITY` slice decisions | Customer-funded staging; one independently accepted real provider vertical slice | `customer_funded` | Telephony/transfer, streaming STT, exact-ID LLM, streaming TTS, WhatsApp, and property-payment slices accepted independently. |
| M13 | D | Planned | M12 | Native-review and responsible-human launch-profile acceptance | Funded selected telephony route; 8 kHz telephone evaluation | `customer_funded` | Independently accepted `en-IN`, `hi-IN`, or Hinglish telephone-quality release profiles; other languages stay disabled. |
| M14 | D | Planned | M06, M10, M13 | None | Customer-funded staging; accepted provider data | `customer_funded` | Insights, billing UI, usage balance, provider health, internal operations, audit, flags, and cost review. |
| M15 | D | Planned | M05, M08, M11 | `LEGAL-M15-N8N-LICENSE` | Minimal justified n8n topology; signed sanitized events | `customer_funded` | Non-authoritative communication/internal automation only, with hardening, backup, disable, and manual fallback. |
| M16 | E | Planned | M11, M12, M13, M14, M15 | Independent assurance review; go-live is still prohibited | Production-like assurance environment and controlled tests | `customer_funded` | Integrated security, reliability, accessibility, legal, recovery, load, supply-chain, and operational evidence. |
| M17 | E | Planned | M16 | `HUM-M16-SECURITY-ACCEPTANCE`, `HUM-M16-GO-LIVE` | Paid supervised pilot; one hotel | `revenue_funded` | One paid property for 14 days and up to the currently documented 150 included live AI minutes. |
| M18 | E | Planned | M17 | Commercial continuation decision | Paid supervised validation cohort; two-to-three same-wedge hotels | `revenue_funded` | 500–1,000 funded live minutes, at least two renewals/continuations, staff satisfaction, support, quality, and contribution evidence. |
| M19 | E | Planned | M18 | Five-hotel responsible-human expansion decision | Revenue scale capped at five active hotels | `revenue_funded` | Two consecutive green weeks, no unresolved critical issue, support/fallback readiness, utilization below 60%, and positive projected contribution. |
| M20 | E | Planned | M19 | Ten-hotel responsible-human expansion decision | Revenue scale capped at ten active hotels | `revenue_funded` | Measured multi-instance, database/recovery, SLO, incident, customer-success, and capacity improvements. |
| M21 | E | Planned | M20 | Twenty-hotel responsible-human expansion decision | Revenue scale capped at twenty active hotels | `revenue_funded` | Autoscaling, connection pooling, stronger DR, restore/load evidence, safe cost routing, and stable operations. |
| M22 | F | Planned | M21 | Future-module portfolio decision | Simulator first, then funded provider/infrastructure and paid pilot | `revenue_funded` | Select one future module through discovery, scope, architecture/security review, vertical slice, funded pilot, and evidence-controlled scale. |

The Stage D entry boundary is fail closed. It requires `COM-D-FUNDS`,
`LEGAL-D-ACTIVATION`, two additional qualified design-partner candidates, a
signed inventory-authority arrangement, and current provider-slice eligibility
before any applicable real-provider activation. Eligible funding must cover
setup plus 125% of the P90 30-day incremental-cost forecast. Customer-funded
staging uses approved test data only; real guest or hotel-operational data
begins only in the paid supervised pilot after every applicable gate passes.

## Dependency graph

```text
M00 accepted
  -> M01 accepted + HUM-M1-ACCESSIBILITY accepted
       -> M02 discovery/public experience -> COM-M2-ICP + COM-M2-LOI
            -> M03 full property configuration and acceptance
                 -> M04 availability/quotation truth
                      -> M05 holds/reservations/outbox/workers
                           -> M06 hotel workspace
                           -> M07 guest payment/mobile booking
                                -> M08 messaging continuation

M04 + M05 + M08 -> M09 synthetic voice/evaluation
M07 + M08 + M09 -> M10 usage/cost/platform billing

M05 + M06 + M07 + M08 + M09 + M10
  + COM-D-FUNDS + LEGAL-D-ACTIVATION
  + two additional qualified design-partner candidates
  + signed inventory-authority arrangement
    -> M11 staging/reliability

M07 + M08 + M09 + M10 + M11 + provider-slice eligibility -> M12
M12 -> M13
M06 + M10 + M13 -> M14
M05 + M08 + M11 + LEGAL-M15-N8N-LICENSE -> M15
M11 + M12 + M13 + M14 + M15 -> M16
M16 + HUM-M16-SECURITY-ACCEPTANCE + HUM-M16-GO-LIVE -> M17
M17 -> M18 -> M19 -> M20 -> M21 -> M22

Implemented CR-0004 may branch from accepted M01 into bounded synthetic M03
preparation while M02 evidence remains open. That branch rejoins the normal
path only after M02 acceptance and field reconciliation; it has no edge to M04.
```

## Promotion and stop rules

- Local, CI, preview, and pre-revenue public work uses synthetic or approved
  business-contact data only and defaults to `zero_recurring` spend.
- CR-0004 preparation is active through 11 November 2026 or an earlier
  revalidation trigger. It remains synthetic-only and cannot be promoted to M03 acceptance or
  used to bypass M02, import, transactional-state, provider, or M04 gates.
- Free or credit-backed provider access may produce non-binding feasibility
  evidence only. It does not establish production eligibility, quality,
  privacy, quota, support, payment-method, or continuity.
- No provider, production language, public pricing change, retention/recording/
  identity-policy change, production secret, or production deployment is
  approved by this roadmap.
- Missing, rejected, expired, or stale blocking evidence keeps the affected
  feature, provider slice, automation, language, property, or rollout disabled.
- A wrong confirmed booking, allocation overlap, unverified payment
  confirmation, tenant/security incident, silent transfer loss, stale
  inventory, exceeded spend/quota, or unsafe quality regression triggers the
  applicable property, language, provider, or global pause path.
- Rollback preserves booking and payment truth and returns the affected path to
  staff approval, callback, WhatsApp, simulator, the prior accepted route, or a
  full pause.
