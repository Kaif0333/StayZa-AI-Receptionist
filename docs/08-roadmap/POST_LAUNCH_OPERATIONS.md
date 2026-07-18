# Post-Launch Operations

This operating contract applies only to an accepted, bounded pilot or scaling
cohort. “Launch” does not mean general availability. Every active property stays
inside the latest accepted milestone cap, inventory authority, language/provider
scope, funded capacity, support window, and human decisions.

## Always-on controls

- Deterministic services and PostgreSQL remain authoritative for tenant,
  inventory, price, tax, policy, holds, bookings, payment, cancellation, refund,
  permissions, and audit. Verified provider events protect online payment state.
- Monitor transactional errors, tenant/RBAC denials, allocation conflicts,
  unverified-payment attempts, webhook replay/signature failures, queues,
  provider timeout/error/latency, transfer outcomes, safe recovery, usage, spend,
  data/retention controls, complaints, and staff intervention.
- Apply provider timeouts, idempotency, backpressure, reconciliation, kill
  switches, and property/profile-specific new-session admission. n8n has no
  authority over live calls or critical state.
- A pause preserves safe active-call handling and authoritative records, blocks
  affected new sessions, routes to named staff or an accepted continuation, and
  opens an audited incident/reconciliation record.

## M17 cadence

For the one paid property, maximum 14-day, maximum 150-included-minute cohort:

- **At each stage transition:** named operations and safety owners review the
  exact build/configuration, property tests, inventory arrangement, funded
  minutes, support coverage, provider eligibility, current M16 decisions, and
  outstanding incidents before moving from staff test to shadow/after-hours or
  supervised operation.
- **Daily:** reconcile calls/minutes, spend, booking and payment states,
  inventory, handoffs, failures, complaints, staff load, data handling, alerts,
  and stop conditions by property, profile, route, and stage.
- **At stop or closeout:** disable affected new intake, return control to staff,
  reconcile outstanding transactional work and fees, preserve required audit
  evidence, and disposition every incident and material complaint.

No daily review, dashboard, or operational log is automatically
`EVID-M17-PAID-SUPERVISED-PILOT`; it becomes part of that evidence package only
through the approved evidence-index process.

## M18 cadence

For the separate 2-3 same-wedge property, 500-1,000 funded-minute cohort:

- review safety, operations, cost, support, and complaint signals per property;
- calculate contribution under the frozen percentile and allocation policy, with
  every property non-negative rather than hiding failure in a cohort average;
- collect staff satisfaction under the frozen instrument and minimum sample;
- verify renewals, paid second cycles, or an accepted equivalent from commercial
  records; and
- assign and disposition every material complaint before the cohort decision.

M17 samples and minutes do not satisfy M18. The reconciled package remains
`planned` as `EVID-M18-COMMERCIAL-VALIDATION` until accepted review.

## Scaling cadence

- Before M19 acceptance, keep at most 3 active properties. M19 additionally
  requires two consecutive green weeks, forecast voice utilization strictly
  below 60%, and cohort contribution strictly greater than zero under samples
  and thresholds frozen before observation.
- After M19 acceptance keep at most 5; after M20 keep at most 10; after M21 keep
  at most 20. Each new property still requires its own current activation record.
- Weekly expansion reviews examine capacity, availability, latency, queue and DB
  behavior, provider health, recovery, support load, incidents, contribution,
  reconciliation, security, privacy, and complaint disposition. A failing gate
  holds the prior cap and invokes its rollback.
- Usage alerts at 70% / 85% / 100% notify named owners but never replace hard
  funded-capacity or spend enforcement.

## Incident severity and response

| Condition | Immediate action | Required disposition |
|---|---|---|
| Possible cross-tenant access, unauthorized mutation, confirmed overlap, unverified payment confirmation, or incorrect confirmed booking | Stop affected new sessions and critical writes; preserve evidence; engage security/operations and manual property control | Independent incident review, authoritative reconciliation, affected-party/legal assessment, control fix, revalidation, and responsible-human reactivation |
| Provider, voice, transfer, WhatsApp, queue, or dashboard degradation with transactional truth intact | Use accepted fallback, backpressure, callback, WhatsApp, or staffed operation; do not invent status | Provider and route evidence, guest/property communication, reconciliation, threshold review, and scoped reactivation |
| Cost, quota, funded-capacity, or support threshold breach | Reject or route new work according to the accepted safe path; never continue unfunded operation silently | Reconcile spend/usage, revise approved capacity or reduce scope, and rerun the activation check |
| Material complaint or staff-safety concern | Pause the affected flow/property when required and assign an owner | Record materiality, impact, response, corrective action, approver, and whether continuation is blocked |

## Change and decision control

Provider/model IDs, region, enabled language, recording, retention, identity
policy, public pricing, inventory arrangement, state machine, production secrets,
or architecture boundaries follow their owning approval and revalidation gates.
An incident, expiry, material change, control failure, or expanded scope can make
earlier evidence stale and withdraw activation.

## Evidence and communication

Reports record exact commit/configuration, environment, provider, data class,
spend, cohort, numerator/denominator, frozen sample, threshold, deviations,
gate/evidence IDs, evidence state, owner, approver, and expiry. `not-run` and
`blocked` are report execution states and must not be indexed as evidence.
Status communication is factual and audience-appropriate; no document may imply
unverified customer, revenue, accuracy, security, availability, or outcome claims.
