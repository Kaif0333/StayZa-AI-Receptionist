# MVP Scope and Release Boundaries

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Freeze what is in the Front Desk MVP and what is deliberately deferred.

---

# 5. PRODUCT SCOPE AND RELEASE BOUNDARIES

## 5.0 Revenue-gated interpretation

The sections below preserve the complete StayZa Front Desk product vision for
independent properties with **10–80 rooms**. They are not a promise that every
capability ships before discovery, funding, safety, provider, and human gates
pass.

The first **candidate launch wedge** is an owner-led, single-property hotel or
lodge with **15–50 rooms**, meaningful phone/WhatsApp usage, conventional
inventory, and a property-side champion. It remains an unvalidated hypothesis.
The M02 evidence and decision fields below are **explicitly unresolved** until
responsible-human decisions exist:

| Decision field | Required later evidence | Current state |
|---|---|---|
| Geographic focus | Same-wedge discovery and serviceability evidence | Explicitly unresolved |
| Language pair | Demand plus quality/provider feasibility evidence | Explicitly unresolved |
| Economic buyer | Interview and willingness-to-pay evidence | Explicitly unresolved |
| Operational champion | Named authorized property-side person | Explicitly unresolved |
| Current alternatives and competitors | Current-alternative and competitor comparison | Explicitly unresolved |
| Disqualifiers | Complex-PMS/OTA, inventory, legal, provider, support, and operational evidence | Explicitly unresolved |
| Baseline method | Sanitized baseline collection from at least five candidates | Explicitly unresolved |
| Pilotability | Technical review requiring no new complex inventory integration | Explicitly unresolved |

The M02 evidence—15–20 interviews, 5–8 observations, at least five baseline
properties, three same-wedge LOIs, and at least two pilotable properties—remains
unverified. Milestone 2 remains unaccepted.

M02 covers no-login public discovery, a labeled synthetic demonstration, and a
safe application. M03 covers deterministic configuration only. M10 establishes
usage, plan, and platform-billing foundations with simulators. M16 independently
reviews readiness. M17 begins one human-approved, paid, supervised property
only after both M16 decisions are current. Draft configuration may be guided or
self-service; production activation is never automatic.

Durable public intake is limited to consented business-contact lead data plus
coarse room-count/call-volume qualification and must never collect guest or
hotel-operational data, inventory, rates, policies, bookings, payments,
credentials, guest records, or messages. It requires minimization, encryption,
access control, abuse controls, retention/deletion, export/backup, monitoring,
a hard spend cap, and a manual fallback through a manual/internal task path.
n8n is not required. If compliant storage cannot operate inside the cap, M02
cannot be accepted.

## 5.1 Front Desk MVP — included

The following is the full vision, delivered only through its owning milestones.

### Public website

- No-login marketing and application routes
- Home
- Product
- Features
- Solutions by property type
- How It Works
- Pricing
- Demo request
- Pilot explanation
- Security overview
- Resources
- FAQ
- Login
- Get Started

### Account and billing

These authenticated and billing capabilities follow their named roadmap gates;
the public marketing experience does not require account creation.

- Organization registration
- User authentication
- Email or phone verification
- Plan selection
- Pilot checkout
- Subscription checkout
- GST-aware invoice data
- Usage balance
- Upgrade and top-up flow
- Failed-payment handling
- Billing portal

### Hotel onboarding

Configuration and live-provider activation are separate. Items such as
telephony, WhatsApp, payments, test calls, and go-live approval are later-gated
activation work, not M03 acceptance criteria.

- Property basics
- Buildings
- Floors
- Rooms
- Room types
- Amenities
- Rates
- Taxes
- Meal plans
- Hotel policies
- Accepted IDs
- AI tone and behavior
- Language activation
- Staff
- Permissions
- Telephony
- WhatsApp
- Payment gateway
- Test calls
- Readiness checklist
- StayZa go-live approval

### Core operations

- Visual room map
- Room list
- Calendar
- Occupancy timeline
- Availability service
- Temporary holds
- Reservations
- Manual bookings
- Guest records
- Check-in
- Checkout
- Room movement
- Room blocking
- Maintenance/out-of-service status
- Payment links
- Payment webhook processing
- Booking confirmation
- Existing booking lookup
- Human handoff
- Notifications
- Call summaries and transcripts
- Owner insights
- Manager insights
- Usage tracking
- Audit logs
- Internal StayZa admin

### AI Front Desk

- Incoming phone calls
- Language detection from enabled languages
- General hotel enquiries
- Availability enquiries
- Room recommendation
- Booking intent capture
- WhatsApp handoff
- Human transfer
- Existing reservation enquiries
- Late-arrival information
- Extension-request intake
- Cancellation-information intake
- Staff escalation
- Call outcome classification

### Messaging

- WhatsApp booking card
- Payment link
- Booking confirmation
- Arrival reminder
- Checkout reminder
- Review request
- Payment reminder
- Staff handoff alert
- Owner daily summary
- Usage alerts

## 5.2 Production-hardening additions

These may be implemented before or immediately after the first pilot:

- Document attachment for staff review
- OCR-assisted field extraction
- Aadhaar-number masking
- Advanced provider fallback
- Call-quality scoring
- Redaction of transcript data
- Automated policy regression tests
- Advanced retention controls
- More robust backup and restore testing

## 5.3 Post-MVP Front Desk features

- Full digital pre-check-in
- Aadhaar Secure QR workflows after compliance review
- Advanced guest memory
- Group booking workflow
- Advanced late-arrival automation
- Advanced stay-extension intelligence
- PMS integrations
- OTA integrations
- Multi-property central command
- Custom enterprise reports
- SSO

## 5.4 Future specialized products

These are separate modules built on shared entities and events:

- Guest Services AI
- Housekeeping AI
- Maintenance AI
- Food & Beverage AI
- Corporate Booking Portal
- Cross-property referral network
- Consumer marketplace

These future modules must not expand the Front Desk MVP scope.

---
