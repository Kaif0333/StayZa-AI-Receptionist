# End-to-End User Journeys

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define hotel acquisition, guest booking, handoff, pilot, and go-live journeys.

---

# 7. END-TO-END PRODUCT JOURNEYS

## 7.1 Hotel acquisition journey

1. Owner visits `stayza.ai`.
2. Owner understands the product within 5–8 seconds.
3. Owner watches or interacts with the call-to-booking demonstration.
4. Owner reviews features, pricing, security, and pilot.
5. Owner books a demo or starts the paid pilot.
6. Lead is created.
7. n8n sends follow-up and creates an internal sales task.
8. Owner pays the pilot or first month.
9. Organization account is created.
10. Owner enters onboarding.
11. StayZa validates readiness.
12. Test calls are completed.
13. Hotel is approved for supervised go-live.
14. Hotel receives staff training.
15. Live calls begin.
16. Pilot metrics are reviewed.
17. Hotel converts to standard plan.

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

## 41.1 Pilot criteria

Choose properties with:

- Clear owner contact
- Accurate room/rate data
- Staff willingness
- Moderate call volume
- Stable phone/WhatsApp
- No highly complex PMS dependency

## 41.2 Supervised mode

Initially:

- AI answers.
- Staff receives summaries.
- High-risk actions require approval.
- Failures reviewed daily.
- Normal verified bookings may automate after passing.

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
