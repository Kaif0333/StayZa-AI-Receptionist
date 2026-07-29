# Milestone 2 candidate-property baseline template

**Template state:** Blank template; candidate-property baseline evidence is
pending.

**Supported evidence:** `EVID-M02-DISCOVERY`

**Supported gate and decision:** `QG-M02-DISCOVERY-SAMPLE`,
`COM-M2-ICP`

Use this template for one sanitized candidate-property baseline. It does not
authorize a data export, integration, customer claim, or pilot.

A completed baseline remains Confidential even after aggregation and
sanitization. Keep it only in the approved restricted evidence system; never
commit it to this repository.

**Repository boundary:** This tracked file is a blank instrument only. Never
complete it in this repository, any worktree, or any OneDrive-synced path. Every
real-candidate-derived record—including pseudonymized, de-identified,
sanitized, aggregated, banded, category-level, or opaque-reference/digest-only
material—is at least Confidential and must remain in the approved encrypted,
access-controlled, non-synced restricted evidence system. Only deliberately
synthetic examples that cannot identify a real person or property may appear in
Git, and they must be labeled `synthetic`.

## Candidate and method identity

| Field | Entry |
|---|---|
| Baseline record code |  |
| Candidate code |  |
| Property-type band |  |
| Room-count band |  |
| Geography band |  |
| Language context |  |
| Observation window band |  |
| Baseline method version |  |
| Property authorization reference |  |
| Source category | `approved_aggregate` / `manual_tally` / `sanitized_report` |
| Evidence owner code |  |
| Independent reviewer code |  |
| Baseline execution state | `not_run` |

The property authorization reference must be an opaque pointer to an approved
restricted system. Do not include a source URL, email, signature, hotel name,
or uploaded business record.

## Measurement contract

- Purpose:
- Population:
- Observation window:
- Included enquiry channels:
- Excluded channels and reason:
- Unit of analysis:
- Time-band method:
- Deduplication method:
- Missing-data rule:
- Small-cell suppression rule:
- Outlier rule:
- Known method limitations:
- Revalidation trigger:

Define each item before entering results. Do not reverse-engineer a method to
support a preferred wedge.

## Sanitized baseline measures

| Measure | Definition | Numerator | Denominator | Result or band | Completeness | Source category | Limitation |
|---|---|---:|---:|---|---|---|---|
| Enquiry volume |  |  |  |  |  |  |  |
| Enquiry channel mix |  |  |  |  |  |  |  |
| Answered/handled enquiries |  |  |  |  |  |  |  |
| Missed or abandoned enquiries |  |  |  |  |  |  |  |
| After-hours enquiries |  |  |  |  |  |  |  |
| First-response time band |  |  |  |  |  |  |  |
| Resolution time band |  |  |  |  |  |  |  |
| Clarification frequency |  |  |  |  |  |  |  |
| Human-handoff frequency |  |  |  |  |  |  |  |
| Callback or message continuation |  |  |  |  |  |  |  |
| Enquiry-to-booking continuation |  |  |  |  |  |  |  |
| Exception frequency |  |  |  |  |  |  |  |
| Rework or duplicate entry |  |  |  |  |  |  |  |
| Staff-effort band |  |  |  |  |  |  |  |

Leave a row blank when the property cannot lawfully or reliably provide a
measure. Do not estimate missing values.

## Current operating alternative

- Responsible role bands:
- Channel categories:
- System categories:
- External-service categories:
- Manual fallback categories:
- Strengths worth preserving:
- Constraint categories:
- Cost evidence type and period:
- Cost result: `not_collected`
- Switching-risk categories:

Do not include salary, contract, vendor-account, telephone, or other
commercially identifying values unless they are approved, aggregated, and
required by the measurement contract.

## Source-of-truth and authority map

| Fact or decision category | Approved source category | Responsible role band | Update frequency band | Failure/manual path | Evidence limitation |
|---|---|---|---|---|---|
| Room and room type |  |  |  |  |  |
| Availability |  |  |  |  |  |
| Rate and offer |  |  |  |  |  |
| Tax |  |  |  |  |  |
| Policy |  |  |  |  |  |
| Payment state |  |  |  |  |  |
| Booking state |  |  |  |  |  |
| Exception approval |  |  |  |  |  |

Record categories only. Do not copy inventory, prices, tax values, policy text,
payment events, or booking records.

## Quality and privacy review

- [ ] Every result has a predeclared definition and source category
- [ ] Numerators and denominators are present where a rate is reported
- [ ] Missing data is blank, not estimated
- [ ] The window and channel coverage are disclosed
- [ ] Small cells and identifying combinations are suppressed
- [ ] No direct identifiers, guest/booking/payment content, credentials, exact
      inventory/rates/policies/schedules, or identifying combinations are
      present
- [ ] Remaining candidate-derived operational fields are still Confidential
      and remain in the restricted evidence system
- [ ] No value is presented as StayZa performance or customer evidence
- [ ] Independent reviewer disposition is recorded outside this blank template

## Baseline disposition

- Baseline execution state: `not_run`
- Privacy review state: `pending`
- Evidence state: `planned`
- Included in five-property minimum: `no`
- ICP implication: `none_recorded`

A baseline counts toward the M2 minimum only after method, completeness,
privacy, and independent review are current.
