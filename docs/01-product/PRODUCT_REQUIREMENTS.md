# Product Requirements

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Specify the complete MVP scope, roles, journeys, onboarding, and guest booking experience.

---

# 5. PRODUCT SCOPE AND RELEASE BOUNDARIES

## 5.1 Front Desk MVP — included

### Public website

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

---

# 6. PERSONAS, ROLES, AND PERMISSION PHILOSOPHY

## 6.1 Primary personas

### Hotel owner

Needs:

- Revenue and booking visibility
- Property health
- AI performance
- Usage and cost
- Staff control
- Policy control
- Billing
- Daily summaries

### Hotel manager

Needs:

- Operational control
- Arrivals and checkouts
- Handoffs
- Rates and policies where authorized
- Staff coordination
- Reports
- Exceptions and approvals

### Receptionist

Needs:

- Room map
- Booking creation
- Guest lookup
- Check-in and checkout
- Payment status
- AI handoffs
- Calls
- Notes
- Quick room actions

### StayZa support

Needs:

- Property onboarding review
- Provider status
- Usage
- Call failures
- Temporary audited support access
- Feature flags
- Subscription status
- Diagnostics

### Guest

Needs:

- Fast answer
- Clear room choice
- Transparent price
- Minimal questions
- WhatsApp convenience
- Easy payment
- Confirmation
- Human help

## 6.2 MVP roles

- `ORG_OWNER`
- `PROPERTY_MANAGER`
- `FRONT_DESK_AGENT`
- `STAYZA_SUPPORT`
- `STAYZA_ADMIN`

Future roles:

- `HOUSEKEEPING_STAFF`
- `MAINTENANCE_STAFF`
- `FNB_STAFF`
- `CORPORATE_BOOKER`
- `CORPORATE_APPROVER`

## 6.3 Permission model

Use explicit permissions rather than role-name checks.

Example permissions:

- `property.view`
- `property.edit`
- `rooms.view`
- `rooms.manage`
- `rates.view`
- `rates.edit`
- `policies.view`
- `policies.edit`
- `bookings.view`
- `bookings.create`
- `bookings.modify`
- `bookings.cancel_unpaid`
- `bookings.request_paid_cancellation`
- `payments.view`
- `payments.create_link`
- `payments.refund_request`
- `guests.view`
- `guests.export`
- `calls.view`
- `calls.listen`
- `transcripts.view`
- `documents.view`
- `team.manage`
- `integrations.manage`
- `billing.manage`
- `ai.configure`
- `ai.pause`
- `reports.view`
- `reports.export`
- `support.grant_access`

The frontend may hide unavailable actions, but the backend must enforce every permission.

## 6.4 Support access

StayZa support access must be:

- Disabled by default.
- Granted by owner or authorized manager where possible.
- Time-limited.
- Reason-specific.
- Logged.
- Read-only unless a specific support action is approved.
- Revocable.
- Visible in the audit log.

---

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

# 13. HOTEL ONBOARDING

## 13.1 Onboarding goals

- Self-service where possible.
- Assisted when needed.
- Autosave.
- Progress visibility.
- Plain language.
- Bulk room creation.
- Owner review before publication.
- Test before go-live.

## 13.2 Onboarding states

- `NOT_STARTED`
- `IN_PROGRESS`
- `SUBMITTED`
- `NEEDS_CHANGES`
- `READY_FOR_TEST`
- `READY_FOR_REVIEW`
- `APPROVED`
- `LIVE`
- `PAUSED`

## 13.3 Step 1 — Organization

Fields:

- Legal/business name
- Display name
- Owner name
- Owner email
- Owner phone
- Billing address
- GSTIN if applicable
- Default currency
- Default timezone
- Preferred language
- Subscription plan

## 13.4 Step 2 — Property basics

Fields:

- Property name
- Property type
- Address
- Landmark
- City
- State
- PIN code
- Geo coordinates
- Phone numbers
- WhatsApp number
- Website
- Check-in time
- Checkout time
- Reception hours
- Timezone
- Contact people

## 13.5 Step 3 — Property structure

Support:

- Building
- Wing
- Floor
- Room

Bulk actions:

- Generate range 101–110
- Duplicate floor
- Copy room type
- CSV import
- Edit multiple rooms
- Mark rooms out of service

## 13.6 Step 4 — Room types and rooms

Room type:

- Name
- Description
- Capacity
- Bed configuration
- Amenities
- Size
- Images
- Smoking/non-smoking
- Extra bed capacity
- Base occupancy
- Maximum occupancy

Room:

- Room number
- Floor
- Wing
- Room type
- Active
- Accessibility features
- Notes
- Operational status

## 13.7 Step 5 — Rates and taxes

Rate plan:

- Name
- Room type
- Base price
- Currency
- Tax mode
- Meal plan
- Date range
- Day-of-week adjustments
- Extra adult
- Extra child
- Extra bed
- Deposit
- Minimum stay
- Maximum stay
- Cancellation rule
- Active dates

All money is stored in minor units.

## 13.8 Step 6 — Policies

Collect structured policy fields, not only free text.

Categories:

- Guest eligibility
- Local ID
- Couples
- Minimum age
- Children
- Visitors
- Pets
- Smoking
- Alcohol
- Noise
- Parking
- Early check-in
- Late checkout
- Late arrival
- No-show
- Extension
- Cancellation
- Refund
- Damage deposit
- Extra guests
- ID timing
- Accepted documents
- International guests

Every policy record includes:

- `policy_key`
- `value`
- `display_text`
- `ai_answer`
- `requires_approval`
- `escalation_target`
- `effective_from`
- `effective_to`
- `status`
- `version`

## 13.9 Step 7 — AI behavior

Fields:

- AI display name
- Disclosure line
- Tone
- Formality
- Speaking pace
- Enabled languages
- Primary language
- Human transfer rule
- Staff contacts
- After-hours route
- Maximum clarification attempts
- Maximum options presented
- WhatsApp handoff default
- Recording setting
- Transcript retention
- Greeting
- Pronunciation dictionary

StayZa safety rules cannot be disabled.

## 13.10 Step 8 — Staff

- Invite staff
- Assign role
- Assign property
- Set contact number
- Set handoff priority
- Set notification preferences
- Set shifts
- Enable/disable account

## 13.11 Step 9 — Integrations

- Telephony
- WhatsApp
- Payment gateway
- Email
- SMS
- Calendar
- PMS when available
- n8n-managed external tools

## 13.12 Step 10 — Review and test

Automated checks:

- At least one active room.
- At least one rate.
- Taxes configured.
- Check-in/out configured.
- Mandatory policies answered.
- Handoff contact available.
- Payment gateway test passed.
- WhatsApp template test passed.
- Telephony test passed.
- AI test scenarios passed.

## 13.13 Go-live

Go-live requires:

- Owner confirmation.
- StayZa review during early-stage rollout.
- Test calls.
- Staff training.
- Emergency fallback.
- Billing active.
- Data retention settings.
- Monitoring enabled.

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
