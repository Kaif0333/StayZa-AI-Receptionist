# User Stories and Acceptance Criteria

## US-001 — Account and tenancy

As a hotel owner, I can create an organization and property so that hotel data is isolated.

**Acceptance criteria**

- The owner sees only authorized properties; cross-tenant requests are denied and audited.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-002 — Onboarding

As an owner, I can save onboarding progress and continue later.

**Acceptance criteria**

- Every step autosaves, validation is explicit, and progress survives logout.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-003 — Bulk rooms

As an owner, I can enter 101–110 and create ten rooms.

**Acceptance criteria**

- Exactly ten unique room records and cards are created; duplicates are rejected.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-004 — Room map

As reception staff, I can see room status at a glance.

**Acceptance criteria**

- Status includes text, icon, color, and timing; updates arrive without full refresh.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-005 — Availability

As a guest, I can ask for dates and guest count.

**Acceptance criteria**

- Only valid live options are returned; blocked/overlapping rooms are excluded.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-006 — Quote

As a guest, I receive a clear final amount.

**Acceptance criteria**

- Backend returns subtotal, taxes, deposit, and total with versioned rules.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-007 — Hold

As a guest, I can temporarily reserve a room while paying.

**Acceptance criteria**

- Hold expiry is visible and overlap is prevented transactionally.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-008 — Guest payment

As a guest, I can pay through the hotel’s gateway.

**Acceptance criteria**

- Booking confirms only after valid provider state; screenshots do not confirm.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-009 — Platform billing

As an owner, I can pay StayZa subscription fees.

**Acceptance criteria**

- Platform billing uses a separate merchant context and invoice history.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-010 — Voice enquiry

As a caller, I can ask hotel questions in an enabled language.

**Acceptance criteria**

- Answers come only from approved property data or safe handoff.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-011 — Voice booking

As a caller, I can state dates and guests naturally.

**Acceptance criteria**

- Critical fields are confirmed before a hold or payment link.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-012 — Barge-in

As a caller, I can interrupt the AI.

**Acceptance criteria**

- TTS stops quickly and the new utterance is processed.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-013 — Low confidence

As a caller, I receive clarification rather than a guess.

**Acceptance criteria**

- Two failed clarifications lead to WhatsApp/callback/handoff.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-014 — WhatsApp booking

As a guest, I can complete booking with minimal typing.

**Acceptance criteria**

- The card is pre-filled and displays room, dates, guests, price, policy, and hold expiry.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-015 — Human handoff

As a guest, I can reach hotel staff.

**Acceptance criteria**

- Transfer is attempted; failure offers callback or WhatsApp.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-016 — Manual booking

As reception staff, I can create a walk-in/phone booking.

**Acceptance criteria**

- Permission, availability, price, audit, and payment mode are enforced.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-017 — Check-in/out

As reception staff, I can check guests in and out.

**Acceptance criteria**

- Only legal transitions occur; room presentation state updates.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-018 — Manager policy

As an authorized manager, I can publish a new policy version.

**Acceptance criteria**

- Draft/review/publish/effective-date/audit are preserved.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-019 — Automation

As an owner, I can enable reminders without seeing n8n.

**Acceptance criteria**

- Settings control signed workflows; n8n cannot alter reservation truth.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-020 — Daily summary

As an owner, I receive a daily operational summary.

**Acceptance criteria**

- Metrics use documented definitions and property timezone.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-021 — Usage

As an owner, I can see minutes and thresholds.

**Acceptance criteria**

- Usage is immutable/reconcilable; active calls are not cut off.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-022 — Support access

As an owner, I can grant temporary support access.

**Acceptance criteria**

- Scope, reason, expiry, actions, and revocation are auditable.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-023 — Theme

As staff, I can choose Light, Sunset, or Dark.

**Acceptance criteria**

- Preference persists, contrast remains accessible, and no reload is needed.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-024 — Mobile

As reception staff, I can handle urgent work on a phone.

**Acceptance criteria**

- Core booking, room, call, and handoff actions work at 360px.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.

## US-025 — Language rollout

As StayZa, I can enable a language only after approval.

**Acceptance criteria**

- Feature flag remains off until accuracy, latency, voice rating, and fallback pass.
- Permission, tenant, audit, error, loading, degraded, mobile, and accessibility implications are tested where applicable.
