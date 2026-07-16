# ADR-0012: Revenue-gated environment and provider promotion

## Status

Accepted

## Context

StayZa must preserve deterministic operational truth and production-grade
safety without assuming founder-funded recurring provider or infrastructure
spend. The existing roadmap moves through local development toward the first
5–20 hotels, but it does not yet define a revenue-gated environment ladder,
slice-specific provider activation, or the minimum first-pilot topology as an
explicit architecture decision.

The approved revenue-gated roadmap design proposes a smaller initial compute
footprint while retaining logical trust boundaries, real-data protections,
backup, monitoring, rollback, and independently controllable voice operation.
It also phases n8n until demand and licensing evidence exist. Those changes
required this ADR and coupled CR-0001 before they could affect authoritative
product truth. Both records were accepted atomically on 16 July 2026.

## Decision

StayZa promotes work through Local -> CI -> Preview -> Pre-revenue public ->
Customer-funded staging -> Paid supervised pilot -> Revenue scale.

Pre-revenue public stores only consented business-contact leads. Real guest or
hotel-operational data requires the customer-funded staging controls.
Customer-funded staging itself uses approved test data only. Real guest or
hotel-operational data may begin only in the paid supervised pilot after all
applicable funding, legal, inventory-authority, provider, security, and go-live
gates pass.

For the first paid pilot, logical domain, cookie, audience, webhook, voice, and
database boundaries remain mandatory, while compatible web/API/worker
processes may share minimal compute. Managed PostgreSQL backup/PITR, private
storage, monitoring, rollback, and an independently controllable voice worker
remain required before live traffic.

n8n remains an internal non-authoritative automation engine. Its production
deployment is demand- and license-gated and is not on the first booking-path
critical path.

Provider slices remain simulated until eligible funding, dated eligibility,
commercial terms, data terms, quotas, payment method, and rollback are
approved. This ADR selects no provider and authorizes no production deployment.

No production deployment is authorized by this ADR. Acceptance authorizes only
the coherent documentation rewrite, not a deployment, provider selection,
provider replacement, live guest traffic, production secret change, or
production-language activation.

## Alternatives

### Keep the unchanged serial roadmap

Rejected because an unchanged Milestone 2 through Milestone 16 sequence hides
commercial, provider, security, inventory-authority, and funding dependencies
inside broad milestone transitions and delays evidence-based stop decisions.

### Use unsafe free-tier production

Rejected because free or credit-backed access does not establish real-data
eligibility, durable commercial terms, adequate quotas, data-use and retention
terms, support, a compatible payment method, or a safe exit. Free tiers remain
limited to approved synthetic evaluation unless separately proven eligible.

### Require an oversized first-pilot topology

Rejected because mandating multiple web/API instances and the full n8n
main/worker queue topology before measured demand adds fixed cost without
removing the need for logical isolation, backup, monitoring, rollback, capacity
measurement, voice isolation, and manual fallback.

### Deliver a manual-only product

Rejected because manual concierge work can support sales and fallback but
cannot replace deterministic inventory, quotation, hold, reservation, payment,
tenant, permission, audit, and provider-control systems.

## Consequences

- Environment promotion becomes an explicit evidence and funding decision
  rather than an assumed consequence of feature completion.
- Pre-revenue public operation is narrowly scoped to consented business-contact
  lead intake and must not receive guest or hotel-operational data.
- The first paid pilot may use compact compatible compute only after measured
  capacity, monitoring, rollback, backup, and manual fallback pass.
- The voice worker remains independently controllable before live calls.
- n8n may arrive later than the first booking vertical slice, but ADR-0005's
  non-authoritative safety and licensing boundaries remain unchanged.
- Every real provider slice needs its own dated commercial, data, quota,
  payment-method, funding, and rollback evidence.
- Scaling topology is added by measured reliability, capacity, fallback, and
  contribution triggers rather than forecast alone.

## Security/privacy impact

- Pre-revenue lead intake minimizes fields to consented business-contact data
  and requires a documented purpose, retention and deletion, encryption,
  access controls, abuse protection, monitoring, export/backup, and manual
  fallback. Guest and hotel-operational data are prohibited.
- Logical domain, cookie, audience, webhook, voice, and database separation
  remains mandatory even when compatible processes share compute.
- Tenant isolation, RBAC, audit, idempotency, private storage, managed database
  backup/PITR, recovery evidence, secret-manager injection, environment secret
  separation, redaction, and least privilege remain required.
- Every provider activation requires approved data-use, retention, region,
  support, commercial, quota, payment-method, and exit terms with dated
  revalidation.
- Owner, INR cap, expiry, quota alerts, rate and abuse controls, and a shutoff
  or fallback rule are required before paid capacity is enabled.
- Compact compute does not permit shared credentials, cross-audience sessions,
  unscoped webhooks, public storage, database tenancy bypass, or coupling a
  voice failure to booking/payment truth.

## Migration/rollback

There is no data, infrastructure, provider, or production migration in this
acceptance checkpoint. Because CR-0001 and ADR-0012 are accepted, the Master
Bible, derived specifications, roadmap, milestone contracts, and
machine-readable governance must change together and pass their complete
validation before product work resumes.

Rollback is a coherent reversion of ADR-0012, CR-0001, the Master Bible, every
affected derivative and machine-readable record, and the refreshed
documentation manifest while preserving Milestone 0 and Milestone 1 history.
No partial environment or provider policy may remain.

## Approval

- Reviewer: Project owner / responsible human
- Decision date: 16 July 2026
- Exact decision wording: “i accept everything and you have all my permissions so fastly complete this along simultaneously arrange files in structured way. complete this fastly and correctly in a single go. so, that we can actually start building the product ( coding ).”

- Coupled record:
  `docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md`
- Decision context: This message directly followed the controller's statement
  that it would be treated as atomic acceptance of CR-0001 and ADR-0012.
- Exact approval scope: Accept ADR-0012 and CR-0001 together so their decisions
  may be propagated coherently through the documentation authority chain.
- Explicit exclusions: This acceptance does not accept Milestone 1, start
  Milestone 2 product implementation, deploy production, select or replace a
  provider, change public pricing, enable a production language, change
  retention/recording/identity policy, rotate production secrets, or satisfy
  Task 13 synchronized-candidate acceptance or Task 14 final acceptance.
- Decision: Accepted atomically with CR-0001 on 16 July 2026.
- Implementation state: `Accepted`, not completed propagation.
