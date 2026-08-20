# End-to-End User Journeys

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define hotel acquisition, guest booking, handoff, pilot, and go-live journeys.

---

# 7. END-TO-END PRODUCT JOURNEYS

## 7.1 Hotel acquisition journey

### Public discovery and application — M02

1. An owner visits `stayza.ai`; no login is required for public marketing,
   product, pricing, the Synthetic demonstration, applications, help, contact,
   privacy, or terms.
2. The owner reviews unchanged numeric pricing as a commercial hypothesis, not
   an automatic-activation offer.
3. The owner submits consented business-contact qualification data or follows
   the documented manual contact route.
4. The StayZa backend applies minimization, encryption, abuse controls,
   retention/deletion, export/backup, monitoring, a hard spend cap, and manual
   fallback. n8n is not required.
5. Founder-led discovery records interviews, observations, baselines,
   alternatives, geography, language, buyer, champion, disqualifiers, and
   pilotability without inventing unresolved selections.
6. M02 remains unaccepted until `COM-M2-ICP` and `COM-M2-LOI` are accepted with
   their exact evidence samples.

### Existing-customer login

1. Login routes an existing customer to the authenticated hotel application.
2. Authentication never gates public marketing content or exposes hotel
   operations on the public origin.

### Guided configuration — M03

1. Only after M02 acceptance does an authorized customer create full guided
   property and commercial configuration. Once accepted `CR-0004` reaches
   `Implemented`, only its local/CI/preview, synthetic-only preparation lane
   may run earlier; it uses no customer, candidate, guest, or hotel-operational
   data and cannot enable imports or transactional state.
2. Drafts may be self-service and assisted; validation, tenant isolation,
   permissions, versions, audit, and safe import remain deterministic.
3. Configuration completion does not activate telephony, WhatsApp, payments,
   language profiles, test calls, or guest traffic.

### Human readiness approval and live-provider activation — M11–M17

1. Funding, legal, inventory, provider-slice, language-quality, security,
   accessibility, recovery, and operations evidence pass their owning gates.
2. M16 prepares separate security-acceptance and go-live decisions but accepts
   neither automatically.
3. Responsible humans approve the exact property, language, provider, and
   inventory scope.
4. M17 progresses one paid property from staff test calls to shadow/after-hours
   handling and supervised guest calls, with immediate pause and manual
   fallback.

## 7.2 Guest booking journey

1. Guest calls hotel.
2. Telephony provider connects audio to StayZa.
3. AI greets briefly.
4. AI detects or confirms language.
5. AI identifies intent.
6. AI asks for check-in, checkout, and guest count.
7. Backend checks policy and availability.
8. AI offers a maximum of two relevant room options.
9. Guest selects.
10. Backend creates a temporary hold.
11. AI asks permission to continue on WhatsApp.
12. StayZa sends pre-filled booking card.
13. Guest verifies dates, room, final price, and important policy.
14. Guest enters or confirms primary guest name.
15. Guest taps Confirm & Pay.
16. Gateway completes payment.
17. Signed webhook reaches StayZa.
18. Backend idempotently confirms reservation.
19. Room map updates.
20. Guest receives confirmation.
21. Hotel staff receives notification.
22. Owner analytics update.

## 7.3 Full voice booking journey

Use only if guest cannot or does not want to use WhatsApp.

1. AI collects required fields.
2. AI confirms critical fields.
3. Backend creates hold.
4. AI sends payment link through SMS or WhatsApp if available.
5. Booking remains payment pending.
6. Staff may assist.
7. Verified webhook confirms booking.

## 7.4 Human handoff journey

1. AI identifies a handoff trigger.
2. Backend creates `handoff_request`.
3. Hotel staff receives alert.
4. Telephony attempts transfer.
5. If connected, AI stops and billing switches appropriately.
6. If transfer fails, guest is offered:
   - Callback
   - WhatsApp continuation
   - Alternate staff number
7. Handoff outcome is recorded.

## 7.5 No availability journey

1. Backend returns no valid rooms.
2. AI states that no room is currently available for requested dates.
3. AI may offer:
   - Nearby dates
   - Another room type
   - Waitlist/callback
   - Future cross-property referral when enabled
4. AI never invents inventory.

## 7.6 Late arrival journey

1. Guest states late arrival or hotel reminder identifies risk.
2. AI retrieves published policy.
3. AI communicates grace period and required confirmation.
4. If approval is required, staff task is created.
5. AI does not guarantee extended room holding beyond configured policy.
6. All actions are logged.

## 7.7 Extension journey

1. Guest requests extension.
2. Backend checks:
   - Current reservation
   - Room availability
   - Next booking
   - Cleaning buffer
   - Rate
   - Policy
3. If valid and automatically permitted, AI can present price and create payment request.
4. If conflict or approval is required, staff handoff is created.
5. AI never promises an extension before validation.

---

---

# 17. GUEST BOOKING EXPERIENCE

## 17.1 Minimum required information

Normal booking:

- Check-in
- Checkout
- Adults
- Children where relevant
- Room selection
- Primary guest name
- Phone
- Payment

Avoid collecting:

- Full address
- Email spelling
- Multiple guest names
- ID number
- Corporate data

unless required at that stage.

## 17.2 WhatsApp booking card

Must show:

- Property
- Room type
- Room image
- Dates
- Guest count
- Night count
- Rate
- Tax
- Final amount
- Hold expiry
- Important policy warning
- Confirm & Pay
- Change Details
- Talk to Staff

## 17.3 One-screen confirmation

Pre-fill:

- Phone
- Dates
- Guests
- Room
- Price

Ask:

- Guest name
- Policy acceptance
- Payment action

## 17.4 Returning guests

Future or guarded feature:

- Recognize only after phone verification.
- Ask permission to use saved preferences.
- Never reveal sensitive prior stay information unexpectedly.
- Allow correction and deletion.
- Keep disabled until privacy flow is complete.

---

---

# 41. PILOT, GO-LIVE, AND CUSTOMER SUCCESS

## 41.1 Candidate and pilot boundaries

Before M02 acceptance, all candidate selection results remain unresolved.
Evidence tests whether a property has:

- A named operational champion
- Conventional and governable room inventory
- Meaningful phone/WhatsApp enquiry usage
- No new complex PMS/OTA integration required for pilotability
- Capacity to sign and test an inventory-authority arrangement

These are candidate evidence fields, not claims that a qualifying hotel or LOI
already exists.

## 41.2 Supervised mode

M17 begins only after M16 acceptance and both distinct human decisions. It is
one paid property, 14 days, and up to the currently documented 150 included
live AI minutes unless a separately approved offer changes the cap.

Progression:

- Staff test calls.
- Shadow/after-hours handling.
- Supervised guest calls after a recorded green review.
- Early calls reviewed at the frozen cadence.
- Automatic normal bookings only under inventory arrangements 1, 2, or 4 after
  all safety gates stay green; arrangement 3 always requires staff approval.

## 41.3 Success metrics

- Answer rate
- Critical field accuracy
- Booking completion
- WhatsApp completion
- Handoff success
- Voice rating
- Latency
- Hotel satisfaction
- Guest complaints
- Cost per minute
- Cost per booking
- Revenue/conversion indicators

## 41.4 Stop conditions

Pause property/language/provider when:

- Wrong confirmed booking
- Repeated policy hallucination
- Payment mismatch
- Unacceptable latency
- Voice complaints
- Transfer failure
- Security concern
- Provider outage without fallback
- Inventory overlap or stale inventory
- Unverified payment confirmation
- Tenant/security incident
- Exceeded budget, quota, or support capacity

Every stop condition preserves booking/payment truth and routes to staff,
callback, WhatsApp, or approved manual operation.

## 41.5 Training

Staff training covers:

- Dashboard
- Room states
- Booking
- Handoff
- Payment
- AI limits
- Manual fallback
- Support
- Emergency pause

---
