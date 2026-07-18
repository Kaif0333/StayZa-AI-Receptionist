# Product Charter

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`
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

The complete product vision remains independent Indian hotels and similar
properties with approximately **10–80 rooms**. Nothing in the discovery
program narrows or replaces that long-term market vision.

The first **candidate launch wedge** is an owner-led, single-property hotel or
lodge with approximately **15–50 rooms**, substantial phone/WhatsApp enquiry
usage, conventional room inventory, and the ability to name an operational
champion. This is an unvalidated discovery hypothesis and **not a validated public market claim**.

Candidate characteristics to test, rather than claim as facts, are:

- Approximately 15–50 rooms inside the broader 10–80-room vision.
- Meaningful phone and WhatsApp enquiry volume.
- Conventional inventory that can use a signed inventory-authority
  arrangement without a new complex integration.
- A responsible person who can participate in discovery and operations.
- No unresolved complex PMS, OTA, channel-manager, or manual-ledger dependency
  that prevents truthful inventory.

### M02 evidence and decision fields

The following fields are **explicitly unresolved** until M02 evidence is
complete and the responsible human records the `COM-M2-ICP` and `COM-M2-LOI`
decisions. A field label is a contract for later evidence, not a selected
value.

| Decision field | Required evidence | Current state |
|---|---|---|
| Geographic focus | Interview, observation, baseline, serviceability, and commercial evidence for a geographic focus within India | Explicitly unresolved |
| Language pair | Same-wedge demand plus later quality/provider feasibility for a language pair | Explicitly unresolved |
| Economic buyer | Interview and willingness-to-pay evidence identifying the buyer | Explicitly unresolved |
| Operational champion | A named property-side person with authority and time to operate the pilot | Explicitly unresolved |
| Current alternatives and competitors | A current-alternative and competitor comparison grounded in candidate workflows | Explicitly unresolved |
| Disqualifiers | Evidence-backed complex-PMS/OTA, inventory, legal, support, provider, and operating disqualifiers | Explicitly unresolved |
| Baseline method | Sanitized operational definitions and collection method from at least five candidate properties | Explicitly unresolved |
| Pilotability | Technical review showing whether a property is pilotable without a new complex inventory integration | Explicitly unresolved |

Required discovery evidence remains unverified: 15–20 owner/manager
interviews, 5–8 front-desk observations, sanitized baselines from at least five
candidate properties, three same-wedge signed LOIs, and at least two technically
pilotable properties. Milestone 2 remains unaccepted until that evidence and
both commercial decisions are accepted.

### Safe public lead intake

M02 durable intake is limited to **consented business-contact lead data** and
qualification fields. Coarse room-count and call-volume estimates may be used;
the intake must never collect guest or hotel-operational data, including room
inventory, rates, policies, bookings, payments, credentials, guest records, or
messages. Delivery uses a StayZa backend and a manual/internal task path; n8n
is not required.

Required controls are data minimization, encryption, least-privilege access,
abuse controls, retention/deletion, export/backup, monitoring, a hard spend
cap, and a documented manual fallback. If compliant durable storage cannot
operate inside the approved hard cap, Milestone 2 remains unaccepted.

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

The following are product-vision evaluation priorities, not the selected M02
language pair and not production activation:

1. Indian English
2. Hindi and Hinglish
3. Telugu
4. Marathi
5. Malayalam

A language must not be enabled for production until it passes StayZa’s voice-quality and critical-field test gates.

---
