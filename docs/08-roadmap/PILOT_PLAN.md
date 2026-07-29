# Paid Pilot Plan

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `55343afa2670a5706d87380d2b9f6d09003d3ffde6f4b09975f4149f21d88706`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define gated M17 and M18 pilot execution, evidence, stop conditions, and rollback.

This plan governs paid pilot execution after the prerequisite milestone gates
have been accepted. It is not authorization to start a pilot and records no
completed gate or verified result. Milestone 17 and Milestone 18 are separate
cohorts with separate evidence packages; their minutes, properties, or outcomes
must not be pooled.

## Entry controls

Before any property is activated:

- `COM-D-FUNDS`, `LEGAL-D-ACTIVATION`, the applicable
  `PROVIDER-D-ELIGIBILITY:<service>` instances, and both distinct M16 human
  decisions must be current and accepted.
- The fee collection path must use cleared, reconciled funds. StayZa pilot or
  subscription fees must use credentials separate from the guest payment
  merchant used by a property.
- The property must have a signed inventory-authority arrangement, named staff
  contacts, support and pause procedures, a funded provider capacity envelope,
  and a rollback path.
- Enabled language profiles, providers, data handling, retention, recording,
  and public wording remain limited to their accepted scopes.
- The cohort definition, observation window, minimum sample, exclusions,
  thresholds, and evidence identifiers must be frozen before observation.

## Milestone 17 - one paid property

M17 is one paid property for a maximum of 14 days and a maximum of 150 included
live AI minutes unless a separately approved commercial offer sets another
funded limit. The stages are staff test, then shadow/after-hours, then supervised
guest operation. Passing one stage permits only the next stage; it is not M17
acceptance.

Every early call is reviewed at the frozen cadence and process. The review must
disposition critical fields, hallucinations, latency, voice, transfers,
fallbacks, complaints, cost, and staff feedback before the next stage or wider
traffic within the same stage.

| Stage | Allowed exposure | Entry evidence | Stop or rollback |
|---|---|---|---|
| staff test | Named property staff and synthetic/test guests only | Accepted M16 decisions, property configuration review, provider-route tests, staff training record | Disable the affected profile or route and return to simulator or configuration work |
| shadow/after-hours | Approved observation or after-hours scope with staff visibility | Staff-test results reviewed against frozen gates; handoff, pause, and manual paths exercised | Pause new AI sessions; route to staff, WhatsApp, callback, or the accepted fallback |
| supervised | Bounded guest traffic with named staff able to intervene | Shadow/after-hours disposition accepted; funded minutes and support coverage remain available | Stop new sessions on a safety, inventory, payment, privacy, provider, cost, or support breach |

### Inventory behavior

- **StayZa authoritative:** automatic confirmation is allowed only inside the
  signed StayZa-authoritative room/channel scope after property-specific tests.
- **Dedicated pilot inventory:** automatic confirmation is allowed only inside
  the signed exclusive allotment after property-specific tests.
- **Reconciliation/manual approval:** reservations remain permanently
  `PENDING_APPROVAL` until named property staff audit and reconcile the request;
  this arrangement has zero automatic confirmations.
- **Transactional integration:** automatic confirmation is allowed only through
  the specifically accepted external integration and its validated transactional
  truth path.

No spreadsheet, screenshot, model response, n8n execution, or unverified
provider event can authorize availability, payment, or booking confirmation.

### M17 evidence boundary

The only M17 acceptance artifact is
`EVID-M17-PAID-SUPERVISED-PILOT`. It remains `planned` until the bounded paid
cohort has run and the evidence is independently reviewed. The package must
include the signed property scope, funded-minute ledger, frozen measurement
contract, staged activation record, every stop/pause event, complaints and
dispositions, inventory outcomes, payment and booking safety outcomes, support
coverage, cost reconciliation, and responsible-human decision.

### Exact M17 stop conditions

Pause the affected property, language, provider route, payment path, or all new
AI sessions immediately for any wrong confirmed booking, confirmed allocation
overlap, unverified payment confirmation, tenant or security incident, repeated
hallucination, stale inventory, silent transfer loss, unsafe latency or voice,
provider outage without an accepted fallback, exceeded budget or quota, or
support overload. Preserve safe in-flight recovery, route to named staff,
WhatsApp, callback, payment-pending/manual booking, or inventory reconciliation,
and require owner disposition plus revalidation before resuming.

## Milestone 18 - two-to-three-hotel commercial validation

M18 is a new commercial-validation cohort of 2-3 same-wedge properties with
500–1,000 funded minutes (the exact 500-1,000 range) cumulatively across that M18
cohort. M17 traffic is not counted toward the M18 minute range.

The frozen M18 acceptance contract requires:

- every property has non-negative contribution under the approved percentile
  and allocation policy;
- at least two renewals, paid second cycles, or the contractually accepted
  equivalent;
- average staff satisfaction of at least 4/5 at the frozen minimum sample; and
- every material complaint is dispositioned, including owner, corrective action,
  and whether it blocks continuation.

The cohort, percentile, cost allocation, satisfaction instrument, frozen
minimum sample, complaint materiality rule, renewal-equivalence rule, and
exclusions must be approved before results are observed. A property-level
failure cannot be hidden by a cohort average.

The M18 acceptance artifact is `EVID-M18-COMMERCIAL-VALIDATION`. It remains
`planned`; this document supplies no property, minute, contribution, renewal,
satisfaction, or complaint result.

## Monitoring and intervention

Named owners review safety, voice, booking, payment, inventory, privacy,
provider, usage, spend, staff-load, support, complaint, and recovery signals at
the cadence in `POST_LAUNCH_OPERATIONS.md`. A threshold breach pauses the
affected new sessions or property. Active calls use the accepted safe-recovery
path and are not cut merely to apply a new-session capacity limit.

## Exit behavior

- Successful review produces only the milestone evidence and human acceptance
  for that cohort; it does not activate the next cohort automatically.
- A blocked or stopped cohort preserves guest and property records according to
  the approved retention policy, reconciles outstanding booking/payment work,
  disables new AI intake, and returns control to named property staff.
- Expansion requires the next milestone contract, a new approved plan, funded
  capacity, and fresh evidence. Public success claims require separate approved
  substantiation.
