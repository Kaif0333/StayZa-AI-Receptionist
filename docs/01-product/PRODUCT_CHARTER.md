# Product Charter

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define the product identity, principles, target market, launch scale, and language priorities.

---

# 2. EXECUTIVE PRODUCT DEFINITION

StayZa is an India-first hospitality software platform whose first product is a multilingual AI Front Desk.

StayZa helps hotels, villas, lodges, hostels, PGs, service apartments, and similar properties:

- Answer incoming calls.
- Understand guest intent.
- Answer property-specific questions.
- Check live room availability.
- Suggest suitable rooms.
- Capture booking details.
- Create temporary room holds.
- Continue the booking through WhatsApp.
- Send payment links.
- Confirm bookings only after verified payment.
- Notify hotel staff.
- Transfer difficult calls to a human.
- Maintain a visual room dashboard.
- Produce owner and manager insights.
- Automate reminders and follow-ups.
- Record auditable outcomes.

StayZa does **not** attempt to replace every human receptionist function.

Human staff remain responsible for:

- Physical ID verification where required.
- Key handover.
- Cash handling.
- Refund approval.
- Paid-booking cancellation approval.
- Safety, emergencies, disputes, and security.
- Unusual negotiations.
- Exceptional discounts.
- Policy exceptions.
- Physical room inspection.
- Complex group or corporate arrangements until specialized modules are released.

The foundational rule is:

> **AI communicates. Deterministic services validate. PostgreSQL protects inventory. Verified webhooks protect payments. Humans control exceptions.**

---

---

# 3. VISION, MISSION, POSITIONING, AND PRINCIPLES

## 3.1 Vision

Make high-quality, intelligent hospitality operations accessible to every hotel, not only large hotel chains.

## 3.2 Mission

Help hotels answer more enquiries, capture more direct bookings, reduce repetitive front-desk work, and provide guests with a fast, simple, multilingual booking experience.

## 3.3 Positioning

StayZa is not a generic chatbot.

StayZa is:

- A hospitality-specific AI Front Desk.
- A visual hotel operations workspace.
- A voice-to-WhatsApp booking system.
- A configurable hotel policy engine.
- A booking, payment, notification, and automation platform.
- A foundation for future specialized hospitality agents.

## 3.4 Brand essence

StayZa blends hospitality with intelligent technology to make every stay effortless, personal, and connected.

## 3.5 Non-negotiable product principles

### Customer effort must be minimal

The guest should not complete a long call followed by a long form.

The preferred path is:

1. Short call.
2. Availability check.
3. One or two room options.
4. WhatsApp booking card.
5. Review.
6. Confirm and pay.
7. Booking confirmation.

### No hallucinated operational facts

The AI must never invent:

- Availability
- Price
- Tax
- Payment status
- Hotel policy
- Discount authority
- Booking status
- Cancellation result
- Refund result

### The lower plan must remain useful

All paid plans include the core Front Desk features. Plans differ by usage, scale, concurrency, support, retention, staff count, and integrations—not by removing essential functionality.

### The dashboard must serve non-technical users

Use:

- Familiar words
- Large controls
- Visible labels
- Icon plus text
- Short forms
- Clear success and error states
- Consistent navigation
- Simple booking actions

Avoid:

- Technical developer terms
- Icon-only navigation
- Dense unexplained analytics
- Deep menu nesting
- Tiny text
- Decorative complexity

### Every critical operation must have a human fallback

If the AI is uncertain, the system must:

- Ask a focused clarification.
- Move the guest to WhatsApp.
- Capture a callback request.
- Transfer to hotel staff.
- Create a staff task.

It must not guess.

---

---

# 4. TARGET MARKET AND INITIAL CUSTOMER PROFILE

## 4.1 Primary launch segment

Independent Indian hotels and similar properties with:

- Approximately 10–80 rooms.
- Approximately 5–25 booking-related calls per day.
- Heavy use of phone and WhatsApp.
- Limited or fragmented property software.
- An owner or manager who can make decisions quickly.
- A need to reduce missed calls and repetitive enquiry handling.

## 4.2 Supported property types

The product data model must support:

- Hotel
- Lodge
- Villa
- Homestay
- Hostel
- PG
- Resort
- Service apartment
- Guesthouse
- Boutique property
- Small multi-property group

## 4.3 Initial production capacity

The system must be designed and load-tested for:

- 5–20 active hotel properties.
- At least 20 concurrent voice sessions at the infrastructure level.
- Thousands of room records.
- Thousands of guest and booking records.
- At least 10,000 monthly connected voice minutes without architectural redesign.
- Real-time dashboard updates.
- Independent data isolation per organization and property.

## 4.4 Geographic and language priorities

Initial language priority:

1. Indian English
2. Hindi and Hinglish
3. Telugu
4. Marathi
5. Malayalam

A language must not be enabled for production until it passes StayZa’s voice-quality and critical-field test gates.

---
