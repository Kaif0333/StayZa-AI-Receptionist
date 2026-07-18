# Customer Onboarding and Success Playbook

This playbook applies only after the milestone, commercial, legal, provider,
inventory, funding, and human gates for the property are current and accepted.
It does not imply that any customer is onboarded, that any provider is selected,
or that any result has been achieved.

## Roles and records

Each property record names the economic buyer, operational champion, property
administrator, front-desk leads, escalation contacts, finance contact, privacy
contact, and StayZa owners for onboarding, technical safety, voice quality,
support, billing, and incidents. Access is tenant-bound, least-privilege, MFA-
protected where required, time-bounded for support, and audited.

Every stage records its owner, approver, due boundary, environment, data class,
provider instances, spend cap, gate/evidence IDs, evidence state, expiry,
revalidation trigger, blockers, and rollback consequence.

## 1. Qualification

- Confirm the candidate belongs to the accepted same-wedge ICP and document the
  operational baseline, disqualifiers, willingness to pay, staff capacity, and
  technical pilotability without inventing values for unresolved M2 decisions.
- Identify the exact room/channel scope and select one signed inventory-
  authority arrangement: StayZa authoritative, Dedicated pilot inventory,
  Reconciliation/manual approval, or Transactional integration.
- Verify that provider, language, region, retention, recording, legal, privacy,
  support, and funding needs fit already accepted scopes. Any new scope returns
  to the owning decision rather than being accepted during onboarding.
- Keep at least two additional eligible pilot candidates documented before M17
  activation; no candidate count is a customer or success claim.

## 2. Contract and funding

- Record signed scope, pilot stage, dates, included minutes, overage/pause
  behavior, support boundary, data-processing terms, retention/recording,
  property responsibilities, closeout, and rollback.
- Collect StayZa fees through an accepted method with cleared funds, verified
  settlement, tax/GST treatment, reconciliation, refund/credit rules, and audit.
  Fee credentials remain separate from the property's guest payment merchant.
- Establish the funded provider-capacity envelope and hard spend cap before
  credentials or live routes are enabled.

## 3. Property discovery and configuration

- Gather property identity, rooms, inventory scope, rates, taxes, fees, policies,
  check-in/out, cancellation, escalation, handoff, and staff contacts from named
  authorized people. Critical booking fields are versioned and explicitly
  confirmed.
- Minimize imported data; preserve provenance and consent; scan uploads; reject
  unsafe or ambiguous input; and never treat screenshots or model output as
  transactional truth.
- Configure roles, named staff, language profiles, telephony, WhatsApp, guest
  payment, fee settlement, usage alerts, support hours, pause controls, and
  deletion/retention only within accepted decisions.

## 4. Verification and training

- Treat guided configuration, readiness review, provider activation, staff
  testing, pilot support, and early-call review as separate checkpoints with
  separate owners and rollback consequences.
- Use simulators first, then the exact accepted provider slice. Run property-
  specific inventory, booking, payment, tenant, RBAC, audit, idempotency,
  webhook, voice, handoff, recovery, accessibility, and low-cost-device checks.
- Train named staff on `PENDING_APPROVAL`, authoritative booking/payment states,
  uncertainty and handoff, AI pause, manual operation, incidents, complaints,
  guest communication, reconciliation, and closeout.
- Obtain staff acknowledgement through teach-back and a controlled rehearsal;
  attendance alone is not acceptance evidence.

## 5. Staged activation

Activation follows the M17 order in `PILOT_PLAN.md`: staff test,
shadow/after-hours, and supervised. The exact build, configuration, property,
window, provider routes, data classes, funded spend, gates, evidence, and two
distinct M16 decisions are recorded before each transition. A failure pauses the
affected new sessions and returns to the last accepted stage or manual operation.

## 6. Success cadence

During M17, pilot support includes an early-call review at the frozen cadence;
review safety and operations daily and reconcile minutes, cost,
inventory, bookings, payments, support, complaints, and staff feedback against
the frozen cohort. During M18, preserve property-level results and the separate
2-3 property, 500-1,000 funded-minute commercial-validation contract.

Renewal/continuation evidence is kept separate from onboarding progress. No
average may hide a property, language, tenant, safety, payment, inventory, or
provider failure. Material complaints have an owner and disposition. Renewal or
second-cycle evidence is recorded only after verified commercial events.

Support-load measurement records the frozen observation window, eligible staff
work, denominator, property/profile strata, exclusions, owner, and decision
action; a guessed support threshold cannot authorize expansion.

## 7. Renewal, closeout, or pause

- **Renewal:** requires reconciled funds, accepted next-cycle scope and capacity,
  current provider/legal/security decisions, and an explicit responsible-human
  authorization. It is not automatic.
- **Pause:** disables new AI intake for the affected scope, preserves safe active-
  call recovery, returns operational control to staff, and reconciles outstanding
  holds, bookings, payments, messages, costs, and incidents.
- **Closeout:** revokes access and credentials in scope, exports or deletes data
  under the accepted policy, records financial reconciliation, preserves required
  audit evidence, communicates guest/property obligations, and documents whether
  the candidate can be reconsidered and under which new gate.

Customer stories, conversion claims, uptime claims, savings, revenue, accuracy,
or satisfaction claims require separately reviewed, representative evidence and
approved wording.
