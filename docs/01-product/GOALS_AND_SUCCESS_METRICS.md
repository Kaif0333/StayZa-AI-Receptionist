# Goals and Success Metrics

## Primary goals

- Validate or reject demand before product implementation broadens.
- Answer hotel enquiries safely across independently approved language profiles.
- Capture and explicitly confirm accurate booking requirements.
- Move suitable guests to a minimal-step WhatsApp booking or human recovery.
- Prevent overlapping bookings and unverified payment confirmation.
- Provide owners with operational and commercial visibility.
- Reach sustainable property contribution through funded, capped pilots.
- Preserve the full 10–80-room vision while testing the unvalidated 15–50-room
  candidate launch wedge.

## Metric contract

Every discovery, funnel, safety, quality, cost, and commercial metric must have
all of these fields before it can drive a decision:

| Field | Contract |
|---|---|
| Numerator | Exact counted outcome and deduplication rule |
| Denominator | Exact eligible population and exclusion rule |
| Source | Authoritative event, review record, or sanitized evidence source |
| Baseline method | Time window, cohort, collection, cleaning, and version method |
| Minimum sample | Approved sample size or explicit unresolved gate |
| Owner | Named role responsible for data quality and review |
| Decision action | Predefined go, revise, stop, disable, or collect-more-evidence result |

An omitted or stale field blocks the affected decision. A rate must never be
reported without its numerator and denominator. Evidence is not marketing copy.

## M02 discovery and commercial samples

| Evidence contract | Numerator | Denominator | Source | Baseline method | Minimum sample | Owner | Decision action |
|---|---|---|---|---|---|---|---|
| Owner/manager discovery | Completed, reviewable interviews | Recruited candidate interview set | Consented interview records | Same instrument with evidence-backed segmentation | 15–20 interviews | Product and commercial owner | Accept, revise, or reject candidate wedge under `COM-M2-ICP` |
| Front-desk workflow | Completed, reviewable observations | Recruited candidate workflow set | Consented observation records | Same observation protocol | 5–8 observations | Product and commercial owner | Revise workflow/problem hypothesis or collect more evidence |
| Operational baseline | Candidate properties with complete sanitized baseline | Properties selected for baseline review | Sanitized operational source records | Definitions and collection method must be frozen before comparison | at least five baseline properties | Product and commercial owner | Establish an evidence-backed baseline method or block `COM-M2-ICP` |
| Same-wedge intent | Executed same-wedge LOIs | Qualified same-wedge candidates approached | Signed LOI records | Consistent qualification and technical review | three same-wedge LOIs | Product and commercial owner | Accept or block `COM-M2-LOI` |
| Technical pilotability | LOI properties pilotable without a new complex inventory integration | Same-wedge signed LOIs | Technical inventory-authority review | Consistent disqualifier and integration review | at least two properties pilotable without a new complex inventory integration | Product and backend owners | Permit later planning or block `COM-M2-LOI` |

Geography, language pair, economic buyer, operational champion, alternatives,
competitors, disqualifiers, baselines, and pilotability are unresolved outcomes,
not values supplied by this document. **Evidence status: unverified.**

## Safety and quality metrics retained

| Metric | Required target or gate | Source and decision boundary |
|---|---|---|
| Critical-field correctness after explicit confirmation | At least 99% | Versioned voice evaluation; failing profile remains disabled |
| Incorrect confirmed bookings in the release suite | Zero | Transactional release suite; any failure blocks release |
| Online payment confirmation without verified provider state | Zero | Webhook/reconciliation tests; any failure blocks release |
| Confirmed room overlap | Zero | Database concurrency tests; any failure blocks release |
| Native voice rating before profile activation | At least 4.3/5 | Independent native review with the approved minimum sample |
| Median first response audio | At or below 1.2 seconds | Profile-specific telephone-quality evaluation |
| 95th percentile first response audio | At or below 2.5 seconds | Profile-specific telephone-quality evaluation |
| Controlled transfer success | At least 95% over at least 50 controlled attempts | Failed or silently lost transfer blocks activation |
| Safe recovery path | Present for every tested call | Clarification, WhatsApp, callback, or human handoff; missing path blocks activation |

Each final evidence record must still populate the full Metric contract fields.
The table above preserves authoritative targets; it does not claim they have
been achieved.

## Funnel, cost, and commercial metrics

- Qualified enquiries
- Confirmed bookings
- AI-to-WhatsApp completion
- Human recovery and transfer outcomes
- Cost per connected minute and confirmed booking
- Contribution per property using the canonical formula
- Onboarding and support effort
- Continuation, renewal, and staff satisfaction at their owning gates

**Funnel baselines and conversion targets are unresolved** until accepted M02
evidence defines the population, current baseline, attribution, minimum sample,
and responsible-human decision action. This document intentionally supplies no
conversion percentage, interview result, observation result, LOI result, or
pilot result.
