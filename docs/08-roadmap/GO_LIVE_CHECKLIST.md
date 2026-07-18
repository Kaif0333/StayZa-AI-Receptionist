# M17 Go-Live Checklist

This is a preactivation checklist, not proof that any item passed. Every item is
unchecked. Missing, stale, rejected, expired, or out-of-scope evidence blocks
new pilot sessions; no critical item may be waived silently.

## M16 and Stage D entry

- [ ] `HUM-M16-SECURITY-ACCEPTANCE` is current and accepted for the exact build,
  environment, provider routes, data classes, and pilot scope.
- [ ] `HUM-M16-GO-LIVE` is current and accepted for the exact property and pilot
  window. It is distinct from the security decision; both decisions are current
  and accepted before activation, and neither substitutes for the other.
- [ ] `COM-D-FUNDS`, `LEGAL-D-ACTIVATION`, and every used
  `PROVIDER-D-ELIGIBILITY:<service>` instance are current and accepted.
- [ ] At least two additional qualified design-partner candidates are documented
  for the same wedge. Each is an eligible pilot candidate with qualification and
  technical pilotability evidence.
- [ ] Setup and the approved funded capacity envelope, including the Stage D
  125% P90 30-day requirement, are cleared and reconciled.

## Commercial and payment separation

- [ ] An executed paid-pilot order identifies the exact property, scope, dates,
  included minutes, price/fees, support, stop behavior, and closeout.
- [ ] Cleared eligible funding covers the executed order and approved provider
  capacity through the hard cap; invoice/order, bank/processor result, ledger,
  and reconciliation references agree.
- [ ] The pilot fee uses an accepted bank transfer, UPI, invoice, or payment link
  method with verified settlement, GST/tax treatment, reconciliation,
  refund/credit behavior, and audit ownership.
- [ ] StayZa fee credentials and settlement are separate from the guest payment
  merchant. Property-owned merchant verification confirms the exact account,
  property binding, verified-provider-event path, settlement and reconciliation
  owner. Guest payment funds continue to settle to the property's accepted
  merchant context; a screenshot never confirms payment.
- [ ] Pricing, included minutes, overage behavior, pause thresholds, and support
  expectations match the signed property agreement and funded spend cap.

## Inventory-authority arrangement

Exactly one signed arrangement is selected for each scoped room/channel set:

- [ ] **StayZa authoritative** - StayZa is authoritative only for the signed
  rooms/channels; property-specific transactional tests permit scoped automatic
  confirmation.
- [ ] **Dedicated pilot inventory** - a signed exclusive allotment is reserved
  for the pilot; property-specific tests permit confirmation only inside it.
- [ ] **Reconciliation/manual approval** - every reservation remains permanently
  `PENDING_APPROVAL` until named property staff audit and reconcile it; there are
  zero automatic confirmations under this arrangement.
- [ ] **Transactional integration** - the specific accepted external integration
  supplies validated transactional inventory truth for the signed scope.

- [ ] The chosen arrangement, exact room/channel scope, fixtures, concurrency
  results, staff owner, expiry, and rollback are attached to the property record.

## Product and safety

- [ ] Property identity, rooms, rates, taxes, fees, policies, check-in/out,
  cancellation, inventory scope, staff contacts, and every other critical
  booking field are explicitly approved and versioned.
- [ ] Availability, quotation, holds, booking confirmation, payment state,
  cancellation, refund, tenant isolation, RBAC, audit, and idempotency tests pass
  for the exact product commit and property configuration.
- [ ] AI pause, clarification, WhatsApp continuation, callback, staffed handoff,
  manual property operation, and kill switches are exercised.
- [ ] n8n has no live-call, inventory, booking, payment-verification, refund,
  permission, or confirmation authority.

## Provider and voice routes

- [ ] Telephony transfer, streaming STT, exact-ID LLM, streaming TTS, WhatsApp,
  and property-payment routes used by the pilot have current dated eligibility,
  contractual, privacy, retention, region, quota, timeout, failure, cost, and
  simulator/real-slice evidence.
- [ ] Each enabled language profile meets its frozen dataset, native-review,
  correctness, latency, transfer, safe-recovery, and spend gates. Unapproved
  languages and custom/cloned voices remain disabled.
- [ ] Provider fallback never invents price, policy, availability, payment, or
  booking truth and has an explicit disable/rollback path.

## Privacy, recording, and legal setup

- [ ] Current privacy, data-processing, retention/deletion, recording/transcript,
  consent/notice, region/subprocessor, identity, and legal activation decisions
  match the exact property, languages, providers, data classes, staff access, and
  pilot window. Unapproved recording and transcription remain disabled.
- [ ] Recording/privacy setup is exercised on the real route, including consent,
  redaction, access, export, deletion/retention, incident, and disable behavior;
  the evidence and decision expiry are recorded.

## Operations and recovery

- [ ] Named property and StayZa contacts cover the approved hours; staff training,
  escalation, incident, complaint, guest-support, and status-communication paths
  are acknowledged.
- [ ] Monitoring, alerts, usage thresholds at 70% / 85% / 100%, spend caps,
  capacity controls, backup/restore, RPO/RTO, queue recovery, and reconciliation
  are exercised in the exact environment.
- [ ] The M17 maximum property count, 14-day window, 150 included live AI minutes,
  staged exposure, stop conditions, and rollback are enforced.
- [ ] Outstanding holds, bookings, payments, messages, incidents, and audit records
  have safe closeout behavior if activation is paused or withdrawn.

## Activation record

The record includes product commit, configuration versions, property, inventory
arrangement, cohort window, environment, data classes, provider instances,
funded spend, gate/evidence IDs, current human decisions, approver, activation
time, expiry, and rollback owner. Until that record is complete, the disposition
is `blocked / not assessed`.
