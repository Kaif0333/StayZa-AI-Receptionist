# Milestone 2 technical-pilotability checklist

**Template state:** Blank checklist; technical-pilotability evidence is
pending.

**Supported evidence:** `EVID-M02-LOI`

**Supported gate and decision:** `QG-M02-LOI-SAMPLE`, `COM-M2-LOI`

This checklist asks whether a same-wedge candidate could enter a future,
separately approved supervised pilot without a new complex inventory
integration. It does not authorize integration, provider activation, hotel
onboarding, production traffic, or go-live.

A completed checklist contains Confidential candidate evidence. Keep it only in
the approved restricted evidence system; source control may record only
approved non-identifying gate status.

**Repository boundary:** This tracked file is a blank instrument only. Never
complete it in this repository, any worktree, or any OneDrive-synced path. Every
real-candidate-derived record—including pseudonymized, de-identified,
sanitized, aggregated, banded, category-level, or opaque-reference/digest-only
material—is at least Confidential and must remain in the approved encrypted,
access-controlled, non-synced restricted evidence system. Only deliberately
synthetic examples that cannot identify a real person or property may appear in
Git, and they must be labeled `synthetic`.

## Assessment identity

| Field | Entry |
|---|---|
| Assessment code |  |
| Candidate code |  |
| ICP/wedge decision reference |  |
| Restricted LOI artifact reference |  |
| Assessment method version |  |
| Assessor code |  |
| Independent reviewer code |  |
| Assessment date |  |
| Revalidation trigger |  |
| Overall state | `not_assessed` |

## Hard-stop criteria

Marking any unresolved hard stop keeps the candidate out of the pilotable
minimum.

| Criterion | Evidence required | State | Limitation or action |
|---|---|---|---|
| Same-wedge qualification is current | Accepted ICP decision reference | `not_assessed` |  |
| Signed LOI is current and verified | Restricted artifact verification | `not_assessed` |  |
| Named buyer and operational champion exist | Restricted role verification | `not_assessed` |  |
| Approved inventory authority can be identified | Written authority category | `not_assessed` |  |
| No new complex inventory integration is required | Reviewed integration map | `not_assessed` |  |
| No guest data, hotel-operational payload, or hotel/provider credential enters M2 product environments, Git, prompts, or artifacts | Data/secret boundary review | `not_assessed` |  |
| A safe manual fallback is feasible | Staffed fallback outline | `not_assessed` |  |
| Property can pause and return to manual operation | Stop/rollback outline | `not_assessed` |  |
| Language requirement stays within a future evaluated profile | Language-scope review | `not_assessed` |  |
| Mandatory spend is funded before activation | Commercial/funding review | `not_assessed` |  |
| Legal/privacy/security review has no unresolved blocker | Review references | `not_assessed` |  |

Allowed states are `not_assessed`, `pass`, `fail`, and `blocked`. A `pass`
requires evidence; an assumption is `not_assessed`.

## Property and inventory boundary

- Property-type band:
- Room-count band:
- Single-property boundary:
- Inventory source category:
- Channel/source categories:
- Source-of-truth owner role:
- Update-frequency band:
- Manual reconciliation path:
- Expected initial scope band:
- Existing export/import category:
- New integration required: `not_assessed`
- Complex integration required: `not_assessed`

Do not attach inventory, rates, policies, credentials, exports, screenshots, or
system identifiers.

## Workflow feasibility

| Workflow | Current authority category | Intended StayZa boundary | Required dependency | Manual fallback | State |
|---|---|---|---|---|---|
| Enquiry intake |  | Communication only |  |  | `not_assessed` |
| Availability check |  | Deterministic service |  |  | `not_assessed` |
| Quote preparation |  | Deterministic service |  |  | `not_assessed` |
| Hold |  | Future deterministic service |  |  | `not_assessed` |
| WhatsApp continuation |  | Future provider adapter |  |  | `not_assessed` |
| Payment state |  | Verified provider event only |  |  | `not_assessed` |
| Booking state |  | Deterministic backend only |  |  | `not_assessed` |
| Human handoff |  | Named staffed path |  |  | `not_assessed` |
| Pause/rollback |  | Human-controlled |  |  | `not_assessed` |

## Environment and operations

| Area | Question | Evidence category | State | Owner/action |
|---|---|---|---|---|
| Connectivity | Can the future scoped workflow operate with measured fallback under the property's network conditions? | Sanitized connectivity band | `not_assessed` |  |
| Telephony | Can a later eligible route be introduced without unsafe call forwarding or number control? | Topology category | `not_assessed` |  |
| Messaging | Can hotel-owned messaging authority and opt-in rules be preserved? | Account/authority category | `not_assessed` |  |
| Payments | Can the hotel remain merchant and provider events remain authoritative? | Merchant-arrangement category | `not_assessed` |  |
| Support | Are named staff and escalation coverage feasible? | Role/coverage band | `not_assessed` |  |
| Training | Can required staff complete a bounded rehearsal? | Training plan category | `not_assessed` |  |
| Monitoring | Can alerts and human response be owned? | Ownership category | `not_assessed` |  |
| Recovery | Can manual operation continue through outage and rollback? | Recovery category | `not_assessed` |  |
| Security | Can least privilege, audit, secrets, and tenant boundaries be met? | Security-review category | `not_assessed` |  |
| Privacy/legal | Can approved purpose, retention, deletion, and incident handling be met? | Review category | `not_assessed` |  |
| Cost | Can all mandatory variable and fixed costs fit an approved cap? | Cost band and funding reference | `not_assessed` |  |

## Complexity classification

- Inventory integration class: `not_assessed`
- Provider dependency class: `not_assessed`
- Data migration class: `not_assessed`
- Operational change class: `not_assessed`
- Security/privacy class: `not_assessed`
- Support class: `not_assessed`
- Overall complexity: `not_assessed`

The reviewed method must define `simple`, `bounded`, and `complex` before
classification. A candidate requiring a new complex inventory integration does
not count toward the two-property pilotable minimum.

## Negative-path review

- [ ] Stale or unavailable inventory leads to clarification or handoff
- [ ] Provider outage keeps booking/payment claims unconfirmed
- [ ] Duplicate/replayed events cannot create duplicate state
- [ ] Network loss preserves manual operation
- [ ] Language uncertainty leads to clarification or handoff
- [ ] Staff can pause the workflow
- [ ] Credentials can be revoked without losing hotel operation
- [ ] Data export/deletion and incident escalation have owners
- [ ] Spend-cap exhaustion disables the affected path safely
- [ ] No screenshot or message acts as payment confirmation

These checks describe future evidence needs; blank boxes are not results.

## Assessment disposition

- Overall technical-pilotability state: `not_assessed`
- Independent review state: `pending`
- Evidence state: `planned`
- Requires new complex inventory integration: `not_assessed`
- Included in two-property pilotable minimum: `no`
- Residual blockers:
- Revalidation trigger:

Only an independently reviewed `pass` with no unresolved hard stop can count
toward `COM-M2-LOI`.
