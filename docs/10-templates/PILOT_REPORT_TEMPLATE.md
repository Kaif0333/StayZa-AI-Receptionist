# Pilot Report Template

Create one report per milestone cohort. M17 and M18 properties, minutes,
commercial events, samples, and outcomes must never be pooled.

## Identity and authorization

- Pilot report ID:
- Cohort: `M17` / `M18`
- Property or frozen property set:
- Same-wedge qualification:
- Signed dates and observation window:
- Product commit / configuration / manifest:
- Inventory-authority arrangement and room/channel scope:
- Current human decisions:
- Owner:
- Independent reviewer:
- Approver:

## Execution boundary

- Environment:
- Data class:
- Provider instances and exact routes / models:
- Enabled language profiles:
- Spend cap, funded minutes, observed Spend, and reconciliation:
- StayZa fee collection and verified settlement:
- Guest payment merchant separation:
- Support coverage and named property staff:

## Frozen cohort contract

- Gate ID:
- Evidence ID: `EVID-M17-PAID-SUPERVISED-PILOT` or
  `EVID-M18-COMMERCIAL-VALIDATION`
- Stage and transition criteria:
- Threshold:
- Threshold source:
- Numerator / denominator:
- Minimum sample and strata:
- Complaint-materiality and disposition rule:
- Contribution percentile / allocation rule:
- Renewal or equivalent-continuation rule:
- Exclusions and deduplication:

## M17 boundary

- Exactly one paid property:
- Maximum 14 days:
- Maximum 150 included live AI minutes unless separately approved:
- Staff test result:
- Shadow/after-hours result:
- Supervised result:
- Inventory behavior, including zero automatic confirmations for arrangement 3:

## M18 boundary

- Separate 2-3 same-wedge properties:
- Separate cumulative 500-1,000 funded minutes:
- Each property's non-negative contribution result:
- At least two renewals, paid second cycles, or accepted equivalent:
- Average staff satisfaction at least 4/5 at the frozen minimum sample:
- Every material complaint and disposition:

## Safety, operations, and commercial results

- Calls / connected minutes / profile strata:
- Critical-field and incorrect-confirmation results:
- Booking, inventory, payment, refund, tenant, permission, and audit results:
- Transfer, fallback, WhatsApp, callback, pause, and manual-operation results:
- Provider failures, latency, quota, and cost results:
- Staff load, satisfaction, complaints, incidents, and support results:
- Financial / usage reconciliation and property-level contribution:

## Deviations and closeout

- Deviation from frozen method or signed scope:
- Incident / complaint disposition:
- Residual risk and expiry:
- Stop / pause / rollback invoked:
- Outstanding booking, payment, message, fee, data, and access reconciliation:
- Property communication and closeout:

## Disposition

- Report execution state: `not-run` / `blocked` / `failed` / `passed`
- Evidence state: `verified` / `pending-human` / `planned` / `stale` / `rejected`
- Go / revise / stop recommendation with evidence:
- Human decision and date:
- Revalidation trigger and blocked next milestone:

`pending-human` maps to machine value `pending_human`. `not-run` and `blocked`
are report execution states and must not be indexed as evidence states. This
template never supplies a customer, performance, revenue, or acceptance claim.
