# STAYZA MASTER PRODUCT & DEVELOPMENT BIBLE

> **Classification:** Strictly Confidential — StayZa Internal Product, Engineering, Business, Voice AI, Design, Security, and Launch Specification  
> **Version:** 1.5 — Assumption-Gated Configuration Preparation Amendment
> **Source-of-truth date:** 11 August 2026
> **Last comprehensive review:** 11 August 2026
> **Brand:** StayZa  
> **Tagline:** **STAY. ARRIVE. CONNECT.**  
> **Primary domains:** `stayza.ai`, `app.stayza.ai`, `admin.stayza.ai`  
> **Future domains:** `corporate.stayza.ai`, `help.stayza.ai`, `status.stayza.ai`  
> **Primary audience:** Codex and other approved StayZa engineers, designers, product builders, reviewers, and operators  
> **Purpose:** This single document defines what StayZa is, what must be built, how it must behave, how it must look, how it must be tested, how it must be deployed, and how it must grow from an initial product into a reliable hospitality platform.

---

## DOCUMENT AUTHORITY AND PRECEDENCE

This document is the authoritative implementation specification for StayZa.

When this document conflicts with an earlier chat, draft, mockup, presentation, estimate, provider recommendation, or exploratory idea, **this document takes priority**.

Codex must follow these precedence rules:

1. Safety, booking integrity, payment integrity, privacy, and tenant isolation override convenience.
2. Explicit requirements in this document override inferred requirements.
3. The latest provider benchmark and production configuration override a provider name embedded in old code.
4. Hotel-configurable rules override hard-coded assumptions, except StayZa platform safety rules.
5. A deterministic backend decision overrides an LLM-generated conclusion.
6. A verified payment webhook overrides screenshots, messages, transcripts, or AI assumptions.
7. A tested and accessible user experience overrides decorative animation.
8. A working, measured MVP overrides adding unvalidated future features.
9. No feature may claim a capability, certification, customer count, accuracy, uptime, revenue improvement, or compliance status that has not been verified.
10. Where a third-party API, pricing plan, model name, quota, or legal requirement may have changed, Codex must re-check the official source before production activation.

This document intentionally avoids promising that an AI voice agent is “perfect” or “99% accurate” in every conversation. The product target is:

- **At least 99% correctness for critical booking fields after explicit confirmation.**
- **Zero knowingly incorrect confirmed bookings in the release test suite.**
- **Transactional booking and payment integrity enforced by deterministic systems.**
- **Safe clarification, WhatsApp continuation, or human handoff whenever confidence is insufficient.**

---

# TABLE OF CONTENTS

1. How Codex Must Use This Bible  
2. Executive Product Definition  
3. Vision, Mission, Positioning, and Principles  
4. Target Market and Initial Customer Profile  
5. Product Scope and Release Boundaries  
6. Personas, Roles, and Permission Philosophy  
7. End-to-End Product Journeys  
8. Domain and Subdomain Architecture  
9. Brand Asset System  
10. Visual Design System  
11. UI/UX Architecture and Screen Inventory  
12. Public Marketing Website  
13. Hotel Onboarding  
14. Property, Building, Floor, Room, and Inventory Model  
15. Rates, Taxes, Policies, and Knowledge Base  
16. Reservation, Hold, Room, and Payment State Machines  
17. Guest Booking Experience  
18. Payments and Financial Integrity  
19. Identity, Aadhaar, Documents, and Pre-Check-in  
20. Voice AI Product Requirements  
21. Voice Runtime Architecture  
22. STT, TTS, LLM, Telephony, and Provider Routing  
23. Conversation Flows and Tool Contracts  
24. Accuracy, Latency, Evaluation, and Release Gates  
25. WhatsApp, Email, SMS, and Guest Messaging  
26. n8n Automation Architecture  
27. Background Jobs, Events, and Transactional Outbox  
28. Dashboard, Owner Insights, Manager Insights, and Analytics  
29. Data Model and Database Rules  
30. API Architecture and Endpoint Catalogue  
31. Multi-tenancy, RBAC, Audit, and Internal Administration  
32. Security, Privacy, Retention, and Incident Handling  
33. Infrastructure for the First 5–20 Hotels  
34. Observability, Reliability, Backups, and Disaster Recovery  
35. Pricing, Billing, Usage Metering, and Unit Economics  
36. Testing Strategy  
37. Repository and Codebase Structure  
38. Engineering Standards and Developer Workflow  
39. CI/CD and Environment Promotion  
40. Detailed Development Roadmap  
41. Pilot, Go-live, and Customer Success  
42. Post-MVP and Long-Term Platform Roadmap  
43. Risks and Mitigations  
44. Definition of Done  
45. Codex Master Execution Instructions  
46. Appendices

---

# 1. HOW CODEX MUST USE THIS BIBLE

Codex must not try to create the entire system as one giant unreviewed change.

Codex must:

1. Read this complete document before writing production code.
2. Create a repository-level `AGENTS.md` summarizing non-negotiable rules from this document.
3. Create an implementation tracker with milestones and acceptance criteria.
4. Work milestone by milestone.
5. Use test-driven development for business-critical rules.
6. Run tests before claiming any task is complete.
7. Commit small, coherent changes.
8. Keep provider-specific code behind interfaces.
9. Keep critical booking and payment logic outside n8n and outside the LLM.
10. Avoid placeholders such as “TODO later” for anything required in the MVP.
11. Use feature flags for post-MVP functionality.
12. Keep public claims conservative and verifiable.
13. Preserve the original brand assets and create derived assets separately.
14. Build Light, Sunset, and Dark modes from semantic design tokens.
15. Build for mobile, tablet, laptop, desktop, and inexpensive Android devices.
16. Write migration-safe, rollback-safe, observable code.
17. Stop and report a blocker if a required provider, credential, legal decision, or external account is unavailable. Do not fabricate a successful integration.

## Required implementation behavior

At the start of work, Codex must create:

- `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`
- `docs/decisions/ADR-0001-modular-monolith.md`
- `docs/decisions/ADR-0002-provider-adapters.md`
- `docs/decisions/ADR-0003-booking-integrity.md`
- `docs/decisions/ADR-0004-pipecat-voice-runtime.md`
- `docs/decisions/ADR-0005-n8n-boundary.md`
- `docs/decisions/ADR-0006-theme-system.md`
- `docs/implementation/status.md`
- `docs/runbooks/local-development.md`
- `docs/runbooks/production-operations.md`

Codex must update `docs/implementation/status.md` after each milestone with:

- Completed scope
- Tests run
- Known risks
- Deferred work
- Provider assumptions
- Screenshots or evidence
- Next milestone


## 1.1 Codex instruction-loading and context rule

This Bible is the full source of truth, but it must **not** be copied wholesale into `AGENTS.md`.

Current Codex project-instruction discovery has a combined default size limit, so the repository must use:

- A concise root `AGENTS.md` containing non-negotiable rules, commands, and the required reading order.
- Nested `AGENTS.md` or `AGENTS.override.md` files for specialized frontend, backend, voice, payments, security, and infrastructure instructions.
- This Bible stored at `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`.
- An explicit first Codex task that reads the Bible and confirms the sections it loaded before implementation.
- Milestone-specific implementation plans stored under `docs/implementation/plans/`.

Codex must verify active instruction sources at the start of a new session. The Bible remains authoritative even though it is not automatically injected in full on every task.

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

# 4. TARGET MARKET AND INITIAL CUSTOMER PROFILE

## 4.1 Primary launch segment

Independent Indian hotels and similar properties with:

- Approximately 10–80 rooms.
- Approximately 5–25 booking-related calls per day.
- Heavy use of phone and WhatsApp.
- Limited or fragmented property software.
- An owner or manager who can make decisions quickly.
- A need to reduce missed calls and repetitive enquiry handling.

The complete 10–80-room target market remains authoritative. The initial
candidate launch wedge is a narrower evidence-labeled hypothesis:

- Owner-led, single-property Indian hotel or lodge.
- Approximately 15–50 rooms.
- Substantial phone and WhatsApp enquiry volume.
- Conventional room inventory and a named operational champion.
- No complex, ungoverned PMS, OTA, channel-manager, or manual-ledger dependency.

Milestone 2 must confirm or reject this candidate launch wedge through
`COM-M2-ICP` and `COM-M2-LOI` before it becomes a public market claim. Required
discovery evidence is 15–20 owner or manager interviews, 5–8 front-desk
workflow observations, sanitized baseline operational data from at least five
candidate properties, a current-alternative/competitor comparison, and three
same-wedge signed letters of intent. At least two candidate properties must be
technically pilotable without a new complex inventory integration.

Candidate disqualifiers include no named operational champion, unwillingness to
sign and test an inventory-authority arrangement, ungoverned external inventory,
unsupported legal or recording expectations, unsafe provider/data requirements,
or support and call-volume needs that exceed the funded pilot cap.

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

# 5. PRODUCT SCOPE AND RELEASE BOUNDARIES

The full StayZa AI Front Desk vision below remains authoritative. The
pilot-critical delivery slice is:

> enquiry → deterministic quote → temporary hold → WhatsApp/payment
> continuation → verified booking → human recovery

Milestones build that safe vertical journey in dependency order. Deferred
breadth remains part of the Front Desk vision but is non-blocking for the first
paid pilot unless it is required for truthful inventory, safety, legal
compliance, or a signed customer obligation. Deferral never permits a fake
public claim or a shortcut around booking/payment authority.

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

# 7. END-TO-END PRODUCT JOURNEYS

## 7.1 Hotel acquisition journey

1. Owner visits `stayza.ai`, understands the product, and sees a clearly
   labeled synthetic call-to-booking demonstration.
2. Owner submits a consented business-lead form or books a founder-led
   discovery conversation.
3. StayZa records the lead through its secure backend and an internal/manual
   task path; n8n is not required.
4. Founder-led discovery validates the property, buyer, champion, current
   workflow, inventory authority, language need, disqualifiers, and willingness
   to pay.
5. A qualified design partner signs an LOI and, for Stage D entry, an executed
   paid-pilot order or agreement.
6. StayZa verifies cleared eligible funding and the signed inventory-authority
   arrangement.
7. The organization completes guided property and commercial configuration.
8. Provider activation, test calls, and go-live readiness occur later under
   their own funding, legal, provider, security, quality, and human gates.
9. StayZa performs a readiness review, staff training, and emergency-pause
   drill.
10. A responsible human approves the enabled property, inventory mode, language
    profile, provider slices, and supervised activation.
11. The one-hotel paid supervised pilot begins only after Milestone 16 and both
    `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE` pass.
12. Pilot and cohort evidence determine continuation, revision, rollback, and
    later activation caps.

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

# 8. DOMAIN AND SUBDOMAIN ARCHITECTURE

StayZa uses clear public, customer, internal, API, webhook, voice, and asset boundaries. These boundaries are part of the security and deployment architecture, not merely DNS naming.

## 8.1 `stayza.ai`

Public marketing website:

- Home
- Product
- Features
- Solutions
- How It Works
- Pricing
- Demo
- Security
- Resources
- FAQ
- Legal pages
- Login
- Get Started

The public site must never expose internal operational endpoints or secrets.

## 8.2 `app.stayza.ai`

Authenticated hotel application:

- Onboarding
- Owner dashboard
- Manager dashboard
- Front Desk workspace
- Rooms
- Bookings
- Guests
- Calls
- Payments
- AI Desk
- Insights
- Team
- Integrations
- Settings
- Billing
- Support

## 8.3 `admin.stayza.ai`

StayZa internal operations console:

- Organizations
- Properties
- Subscriptions
- Go-live review
- Usage and cost
- Provider health
- Call failures
- Time-limited support access
- Feature flags
- Incidents
- Audit search

This surface requires stronger access controls and mandatory MFA.

## 8.4 `api.stayza.ai`

Public application API for approved browser and mobile clients.

Requirements:

- Versioned routes such as `/api/v1`
- Strict CORS allowlist
- Rate limits
- Authenticated tenant context
- Request and trace IDs
- No internal-only voice, worker, or support operations exposed publicly

## 8.5 `hooks.stayza.ai`

Dedicated ingress for third-party webhooks:

- Payment gateway
- Telephony
- WhatsApp
- Email/SMS delivery
- Approved automation callbacks

Requirements:

- Provider-specific signature verification
- Replay protection
- Idempotency
- Rate limiting
- Raw-event retention according to policy
- No browser session authentication

## 8.6 `voice.stayza.ai`

Voice-runtime control and telephony streaming entry point where required by the selected provider.

Requirements:

- Provider-authenticated connections
- Short-lived service credentials
- No customer dashboard cookies
- Explicit concurrency limits
- Independent health and scaling
- Restricted internal tool access

## 8.7 `assets.stayza.ai`

Optional branded asset delivery domain for:

- Logos
- Room images
- Public marketing media
- Email-safe assets
- Generated public booking assets

Private documents and identity files must not be served from this public asset domain. They require separate private object storage and short-lived signed access.

## 8.8 Future public domains

- `corporate.stayza.ai` — future corporate booking portal
- `help.stayza.ai` — help center, onboarding guides, and training
- `status.stayza.ai` — public service status after production launch

Do not expose future domains until their modules are ready.

## 8.9 Private operational services

The following should normally remain private service names or network endpoints rather than public websites:

- API worker queues
- Celery scheduler
- n8n editor
- PostgreSQL
- Redis
- object storage administration
- observability backends
- internal voice-tool APIs

## 8.10 Authentication, cookies, and cross-domain boundaries

Use shared identity but separate authorization audiences.

Requirements:

- Secure, HTTP-only, same-site cookies where browser sessions are used
- Narrow cookie domain scope
- CSRF protection for cookie-authenticated state changes
- Explicit token audience for app, admin, voice, and internal services
- No app session accepted by internal service endpoints without the correct audience
- Separate admin re-authentication for sensitive actions
- Central logout and session revocation
- Theme and non-sensitive UI preferences may be synchronized separately from auth

---

# 9. BRAND ASSET SYSTEM

## 9.1 Official source folder

The approved Google Drive folder is the current official StayZa brand-reference source:

`https://drive.google.com/drive/folders/1nW9TApaDUVrU9_2oO_3QGZVLc8sEALbW`

Before implementation, copy approved source files into the repository-controlled brand source directory, record checksums, and preserve the originals unchanged. Codex must not depend on a remote Drive URL at runtime.


Current source asset names:

- `Stayza Luxury Gold.jpg`
- `Wordmark Tagline.jpg`
- `Monogram Blur.jpg`
- `StayZa Logo lockup.jpg`
- `StayZa Brand board.jpg`
- `StayZa Profile.jpg`
- `StayZa App icon.jpg`
- `Stayza Logo.jpg`
- `Stayza white Lockup.jpg`

Existing higher-quality local derivatives may include:

- `StayZa_logo_lockup_HQ_4x.png`
- `StayZa_monogram_HQ_4x.png`
- `StayZa_wordmark_tagline_HQ_4x.png`
- `StayZa_app_icon.png`
- `StayZa_Animated_Icon.gif`
- Transparent and white variants under `stayza_assets/`

Codex must preserve original assets and create derived production assets separately.

Any SVG/vector recreation must be visually compared with the approved source and accepted before it replaces a raster reference. Automated vectorization must not distort the monogram, wordmark, spacing, or tagline.

Hotel co-branding may add the hotel name/logo in approved customer-facing material, but it must not alter the StayZa master logo or imply that the hotel owns the StayZa product.


## 9.2 Required asset directory

```text
packages/brand/
├── source/
│   ├── drive-originals/
│   └── approved-hq/
├── logos/
│   ├── stayza-lockup-on-light.svg
│   ├── stayza-lockup-on-dark.svg
│   ├── stayza-wordmark.svg
│   ├── stayza-monogram.svg
│   └── stayza-tagline.svg
├── icons/
│   ├── favicon.svg
│   ├── favicon-32.png
│   ├── favicon-192.png
│   ├── favicon-512.png
│   ├── apple-touch-icon.png
│   └── app-icon-master.png
├── social/
│   ├── open-graph.png
│   ├── twitter-card.png
│   └── profile.png
├── documents/
├── email/
├── motion/
└── manifest.json
```

## 9.3 Brand rules

- Do not stretch, rotate, skew, recolor randomly, or rebuild the mark.
- Preserve clear space.
- Use horizontal lockup where space permits.
- Use monogram in compact spaces.
- Use the white/light lockup on dark surfaces.
- Use the dark wordmark on light surfaces.
- Do not place the logo over visually noisy photography without a controlled surface.
- Do not use fake partner logos, fake review counts, or fake certification marks.
- Do not overuse the mascot/robot.
- Prefer the monogram, voice wave, and motion-line language as the mature product identity.

## 9.4 Generated motion assets

Approved motion directions:

- Logo reveal
- Monogram flow
- Voice wave
- Listening/speaking orb
- Call connection
- Booking confirmation
- Theme transition
- Room state transition
- Loading state

Generated GIFs and videos must:

- Use approved brand colors.
- Include reduced-motion alternatives.
- Avoid flashing.
- Avoid large files on mobile.
- Include static poster frames.
- Preserve recognizability.

---

# 10. VISUAL DESIGN SYSTEM

## 10.1 Design direction

The final design direction is:

> **Premium hospitality warmth + modern AI intelligence + extremely clear operational UX.**

The marketing site may be cinematic. The dashboard must remain calm, fast, and understandable.

Do not build a generic purple AI SaaS template.

## 10.2 Permanent brand colors

```text
StayZa Core Blue    #0A3DFF
StayZa Bright Blue  #007BFF
StayZa Cyan         #00E5FF
StayZa Teal         #00FFC6
StayZa Deep Navy    #081026
```

Supporting warm accent for Sunset mode:

```text
Warm Coral          #FF9B66
Soft Peach          #FFE3D2
```

Warning/accent yellow may derive from the brand board but must be used sparingly.

## 10.3 Official brand gradient

```css
linear-gradient(
  135deg,
  #0A3DFF 0%,
  #007BFF 36%,
  #00E5FF 68%,
  #00FFC6 100%
)
```

Use for:

- Small logo accents
- Voice orb
- Active AI status
- Hero visualization
- Selected indicators
- Connection animation

Do not fill every card with this gradient.

## 10.4 Theme modes

### Cloud Light

```text
page                 #F8FAFF
page-secondary       #F1F5FF
surface              #FFFFFF
surface-raised       #F7F9FE
text-primary         #081026
text-secondary       #536178
text-muted           #748198
border               #DCE5F3
border-strong        #C8D5E8
primary              #0A3DFF
primary-hover        #0632D6
surface-blue         #EAF0FF
surface-cyan         #E7FBFF
surface-teal         #E8FFF8
glass                rgba(255,255,255,.72)
```

### Warm Horizon Sunset

```text
page                 #FFF7F1
page-secondary       #F9EFE8
surface              #FFFDFC
surface-raised       #FFF4EC
text-primary         #182039
text-secondary       #655F68
text-muted           #847A7B
border               #EADBD2
border-strong        #DBC7BB
primary              #164AEF
primary-hover        #0A3DCC
warm-accent          #FF9B66
surface-peach        #FFE3D2
surface-blue         #E8EEFF
surface-aqua         #E5FBF8
glass                rgba(255,248,243,.76)
```

### Midnight Stay Dark

```text
page                 #07101F
page-secondary       #0A1527
surface              #0E1A2D
surface-raised       #15243A
text-primary         #F7FAFF
text-secondary       #B8C3D3
text-muted           #8796AC
border               #25364F
border-strong        #344963
primary              #5275FF
primary-hover        #6E8BFF
cyan                 #27DDF4
teal                 #27E2B7
surface-blue         #162A58
glass                rgba(14,26,45,.76)
```

Theme selector:

- Sun — Light
- Sunset — Sunset
- Moon — Dark

Requirements:

- Save preference per user.
- Respect system mode on first visit.
- Support optional automatic scheduling.
- No page refresh.
- Preserve contrast throughout transition.
- Use semantic tokens, never hard-coded component colors.

## 10.5 Typography

Primary:

- Manrope for marketing headings, hero text, major metrics.
- Inter for navigation, forms, tables, room cards, operational text.
- Tabular numerals for currency, room numbers, time, occupancy, and metrics.

Fallback:

```css
font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
```

Do not share font files. Use approved web font loading or system fallbacks.

## 10.6 Component foundation

Use:

- Tailwind CSS
- shadcn/ui
- Radix Primitives
- React Aria for complex accessible calendars, collections, and comboboxes
- Lucide icons with StayZa-consistent sizing and stroke rules
- Motion for React
- Native View Transition API where supported
- Rive for small interactive brand/voice animations
- React Three Fiber and Drei for limited 3D marketing scenes
- GSAP ScrollTrigger for a small number of marketing scrollytelling sections
- Recharts for operational charts

Do not install competing libraries for the same component category.

## 10.7 Liquid surfaces

Use controlled Liquid Glass style for:

- Floating navigation
- Theme switcher
- AI status
- Voice call controls
- Side sheets
- Context menus
- Modals
- Mobile bottom navigation

Do not use glass for:

- Large tables
- Every card
- Dense forms
- Entire room grids
- Long text sections

## 10.8 Animation rules

Operational app:

- Hover: 120–160 ms
- Button feedback: 140–180 ms
- Card state: 160–220 ms
- Side panel: 220–280 ms
- Page transition: 240–350 ms
- Theme transition: 300–450 ms

Marketing:

- Reveal: 400–650 ms
- Hero sequence: 600–900 ms
- Slow ambient motion only
- Maximum one major 3D scene per page

Required reduced-motion behavior:

- Replace movement with fades.
- Disable parallax.
- Use static 3D fallback.
- Disable autoplay decorative video.
- Simplify waveform animation.

## 10.9 Accessibility and low digital literacy

Every critical screen must:

- Use icon plus text.
- Use familiar words.
- Use visible labels, not placeholder-only labels.
- Use touch targets at least 44–48 px for main actions.
- Avoid technical terminology.
- Offer undo for reversible actions.
- Explain destructive actions.
- Keep help in a consistent location.
- Support keyboard navigation.
- Meet WCAG AA contrast.
- Not depend on color alone.
- Support longer translated labels.
- Preserve layout at 200% zoom.
- Offer plain-language error correction.

## 10.10 Localization and internationalization

- Store interface copy in translation resources, not directly in components.
- Support English first while preserving layout space for Hindi, Telugu, Marathi, and Malayalam.
- Use locale-aware date, time, number, and currency formatting.
- Use ICU-style pluralization/message formatting or an equivalent tested system.
- Never concatenate translated sentence fragments.
- Native speakers must review production translations.
- Voice language and dashboard language are separate user/property preferences.
- Screens must support longer translated labels without clipping.

Preferred copy:

- “Rooms” instead of “Inventory”
- “Automatic messages” instead of “Automation workflow”
- “Hotel phone connection” instead of “Telephony integration”
- “Send to hotel staff” instead of “Escalation”
- “Payment update not received” instead of “Webhook failed”

---

# 11. UI/UX ARCHITECTURE AND SCREEN INVENTORY

## 11.1 Owner navigation

- Overview
- Front Desk
- Bookings
- Rooms
- Guests
- Calls
- Payments
- AI Desk
- Insights
- Team
- Integrations
- Settings
- Billing
- Help

## 11.2 Manager navigation

- Overview
- Front Desk
- Bookings
- Rooms
- Guests
- Calls
- Payments
- AI Desk
- Insights
- Team
- Settings

Billing and organization ownership are hidden unless explicitly granted.

## 11.3 Reception navigation

- Front Desk
- Bookings
- Rooms
- Guests
- Calls
- AI Handoffs
- Help

## 11.4 Owner overview

Must answer immediately:

- How many rooms are available?
- What is happening today?
- How many arrivals?
- How many checkouts?
- Are payments pending?
- Does staff need to handle any AI calls?
- How many bookings did StayZa influence?
- Is the AI healthy?
- How many minutes remain?

Do not show many equal-priority charts.

## 11.5 Front Desk workspace

Primary desktop layout:

- Left navigation
- Top property selector/search/alerts/theme/user
- Main visual room map
- Today timeline
- Active calls and enquiries
- Quick actions
- Right contextual panel

Primary quick actions:

- Create booking
- Check in
- Check out
- Find guest
- Mark cleaning
- Block room
- View AI handoffs

## 11.6 Room map

Views:

- Floor grid
- Calendar
- List
- Occupancy timeline

When the owner enters ten rooms, ten room records and ten visual room cards appear.

Each card shows only:

- Room number
- Room type
- Status
- Guest initials/name where allowed
- Arrival or checkout time
- One alert
- Payment indicator

Selecting a room opens a side panel containing:

- Reservation
- Guest
- Payment
- Stay dates
- Notes
- Call history
- Check-in
- Checkout
- Extend
- Move
- Block
- Maintenance

## 11.7 Mobile navigation

Use a bottom navigation with:

- Home
- Bookings
- Rooms
- Calls
- More

Use a prominent quick action for Create Booking.

## 11.8 Guest booking mobile page

The guest flow must:

- Load quickly on low-cost Android phones.
- Use a single primary action per screen.
- Avoid account creation.
- Use pre-filled data.
- Display final price clearly.
- Show only important policy warnings.
- Support UPI/payment gateway flow.
- Return to confirmation screen.
- Allow staff contact.

---

# 12. PUBLIC MARKETING WEBSITE

The public marketing surface remains available without login. `Login` routes
existing customers to the authenticated hotel application boundary; no public
route may expose authenticated hotel operations.

The pre-revenue public deployment may store only consented business-contact
lead data through a separately scoped, secure intake. It must never receive
guest data or hotel-operational data. Required controls include data
minimization, encryption, access and abuse controls, retention/deletion,
export/backup, monitoring, a hard spend cap, and a documented internal/manual
fallback. If compliant durable lead storage cannot operate within the approved
cap, Milestone 2 remains unaccepted.

All routes must support WCAG 2.2 AA, reduced motion, low-cost Android devices,
constrained bandwidth, and approved StayZa brand derivatives. Any missing
official derivative must be recovered or its vector recreation visually
approved before public use.

## 12.1 Hero

The hero must communicate the product within 5–8 seconds.

Recommended headline:

> **Answer Every Call. Capture Every Opportunity.**

Supporting statement:

> StayZa answers hotel calls, checks rooms, handles enquiries, and helps guests complete bookings through WhatsApp.

Primary CTA:

- Book a Demo

Secondary CTA:

- See How It Works

Hero visual:

- Premium hotel image or video.
- StayZa call UI.
- Voice waveform/orb.
- Room recommendation.
- WhatsApp booking card.
- Subtle brand motion.

Do not claim:

- Always perfect
- 100% accurate
- Zero missed calls
- 500+ hotels
- ISO certified
- PCI certified
- Guaranteed revenue improvement

unless verified.

## 12.2 Product story

Use one scrollytelling section:

1. Guest calls.
2. AI understands.
3. Availability is checked.
4. Room is offered.
5. Booking card is sent.
6. Payment is verified.
7. Room dashboard updates.

## 12.3 Interactive demo

Allow a visitor to:

- Choose dates.
- Select guest count.
- See room options.
- Hear a sample call.
- See WhatsApp continuation.
- Switch Light/Sunset/Dark.
- View room state update.

Use synthetic data only.

Label the experience as a synthetic demonstration. It must not imply a live
provider, live hotel inventory, production readiness, or customer deployment.

## 12.4 Website sections

- Hero
- Trusted workflow, not fake trust logos
- How it works
- Product preview
- Feature bento grid
- Supported hotel types
- Multilingual voice
- Voice-to-WhatsApp
- Visual room management
- Human handoff
- Owner insights
- Security
- Pricing
- Pilot
- FAQ
- Final CTA
- Footer

The pricing route must label current numeric values as configurable hypotheses.
This edition does not authorize changing, hiding, or removing those values.
Demo and Founding Hotel forms use the secure StayZa backend plus an
internal/manual task path; mandatory n8n delivery is prohibited.

## 12.5 Performance budget

Targets:

- LCP ≤ 2.5 s at 75th percentile
- INP ≤ 200 ms
- CLS ≤ 0.1
- Static hero content before 3D
- Lazy-load 3D
- Static fallback
- Stop offscreen rendering
- Optimized images
- No scroll-jacking
- No uncontrolled autoplay video

---

# 13. HOTEL ONBOARDING

## 13.1 Onboarding goals

- Guided property/configuration onboarding, with self-service drafts where
  useful.
- Founder/staff assistance for early properties.
- Autosave.
- Progress visibility.
- Plain language.
- Bulk room creation.
- Owner review before publication.
- Separate configuration completion from provider activation and go-live.

Milestone 3 covers deterministic property and commercial configuration only.
Telephony, WhatsApp, guest-payment, paid-provider, test-call, and final go-live
activation are later milestone responsibilities and are not Milestone 3 exit
criteria.

Accepted `CR-0004` creates a narrower preparation exception only after that
record reaches `Implemented`. Before Milestone 2 field acceptance, the exception
may cover tenant-scoped property basics, optional building/wing/floor hierarchy,
room types and physical rooms, amenities, meal plans, taxes, policies,
knowledge, contacts, timezone, currency, locale, manual configuration,
synthetic fixtures, draft/review/publish versioning, optimistic concurrency,
RBAC, audit, tests, and rollback. It remains local/CI/preview,
synthetic-only, provider-free, zero-recurring-spend, and reversible. It does not
authorize imports, rates, availability, holds, reservations, payments,
providers, real hotel or guest data, public-claim promotion, Milestone 2 or
Milestone 3 acceptance, or Milestone 4 entry. Reviewed field evidence and a
refreshed plan remain mandatory before Milestone 3 acceptance.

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

Record integration requirements and intended ownership without activating paid
providers:

- Telephony requirement and staff transfer destination
- WhatsApp requirement
- Property-owned guest-payment requirement
- Email/SMS requirement
- Calendar requirement
- PMS/OTA/channel-manager or external-ledger dependency
- n8n candidate workflows and credential ownership

Provider credentials, KYC, test calls, commercial activation, and live routing
remain behind the applicable Milestone 11–16 gates.

## 13.12 Step 10 — Review and test

Automated checks:

- At least one active room.
- At least one rate.
- Taxes configured.
- Check-in/out configured.
- Mandatory policies answered.
- Inventory-authority mode selected for review.
- Handoff contact requirement recorded.
- Controlled import evidence passes before any import feature is enabled.
- Tenant, permission, validation, version, and audit tests pass.

Payment gateway tests, WhatsApp template tests, telephony tests, real-provider
AI scenarios, and go-live readiness are explicitly excluded from the
configuration milestone exit.

## 13.13 Provider activation and go-live readiness

After configuration is accepted, later milestones may activate provider slices
independently. Go-live readiness requires:

- Executed paid-pilot order and eligible cleared funding.
- Signed inventory-authority arrangement and tested stale-data behavior.
- Dated provider eligibility for each required slice.
- Verified property-owned guest-payment setup.
- Approved WhatsApp Business account/templates where used.
- Telephony number/routing and tested staff transfer destination.
- Approved `en-IN`, `hi-IN`, or Hinglish launch profile; every other profile is
  disabled by default.
- Staff training, emergency fallback, monitoring, rollback, retention settings,
  and both Milestone 16 human decisions.

---

# 14. PROPERTY, BUILDING, FLOOR, ROOM, AND INVENTORY MODEL

## 14.1 Hierarchy

```mermaid
graph TD
  O[Organization] --> P[Property]
  P --> B[Building]
  B --> W[Wing]
  B --> F[Floor]
  F --> R[Room]
  P --> RT[Room Type]
  RT --> R
```

Building and wing are optional. Floor is recommended. A room always belongs to exactly one property and one room type.

## 14.2 Room operational condition

Store the current physical/operational condition separately from reservation occupancy:

- `READY`
- `CLEANING`
- `INSPECTION`
- `MAINTENANCE`
- `OWNER_BLOCKED`
- `OUT_OF_SERVICE`

Do not store “occupied” as an independently editable room condition when it can be derived from checked-in allocations.

## 14.3 Time-bound room blocks

Use `room_blocks` for conditions that apply to a defined period:

- Maintenance
- Renovation
- Owner use
- Deep cleaning
- Safety closure
- Temporary out of service

A block includes:

- Room
- Start
- End
- Type
- Reason
- Actor
- Audit metadata

A permanent operational condition and a time-bound block are different concepts.

## 14.4 Room presentation state

Derive the UI state from room condition, room blocks, allocations, stay dates, and payment state:

- Available
- Held
- Payment pending
- Confirmed
- Arriving today
- Occupied
- Checkout due
- Late checkout
- Cleaning
- Inspection
- Maintenance
- Owner blocked
- Out of service

Use a transactionally updated read model or cache. The source of truth remains the domain tables.

## 14.5 Date and time rules

- Reservation stay dates are property-local calendar dates.
- Store system timestamps as UTC `timestamptz`.
- Store the property IANA timezone.
- Treat hotel-night allocation as a half-open range: `[check_in_date, check_out_date)`.
- Two stays may share a boundary where one checks out on the date the next checks in.
- Check-in and checkout times are property settings used for operations and messaging.
- Cleaning buffers must be modeled explicitly and must not silently change guest stay dates.
- A room in `CLEANING` now may still be sellable for a future date if no block or allocation conflicts.

## 14.6 Availability rules

A room is available only when:

- It is active.
- Its condition and time-bound blocks permit sale for the requested period.
- No overlapping active hold or reservation allocation exists.
- Room type and capacity match the request.
- Guest and property policies permit the booking.
- Stay dates satisfy rate and minimum/maximum stay rules.
- Required operational buffer rules are satisfied.
- The requested rate plan is active.

Availability must be rechecked immediately before creating a hold and immediately before any late confirmation after a hold has expired.

## 14.7 Concurrency protection

PostgreSQL must protect inventory against overlapping allocations.

Recommended implementation:

- Enable `btree_gist`.
- Use a `daterange` representing `[check_in_date, check_out_date)`.
- Create an exclusion constraint on active allocations by room.
- Holds, payment-pending allocations, confirmed reservations, and checked-in stays consume inventory.
- Expired, rejected, and cancelled allocations do not.

Conceptual constraint:

```sql
EXCLUDE USING gist (
  room_id WITH =,
  stay_range WITH &&
)
WHERE (
  allocation_status IN (
    'HELD',
    'PAYMENT_PENDING',
    'PENDING_APPROVAL',
    'CONFIRMED',
    'CHECKED_IN'
  )
);
```

Codex must implement and test the exact constraint against the final schema and migration strategy.

## 14.8 Hold defaults

- Default hold duration: 10 minutes
- Property-configurable range: 5–30 minutes
- Hold starts when a specific allocation is reserved for approval or payment
- Hold expiry releases the allocation automatically
- Staff may extend a hold only through an authorized, audited command
- The UI must show the expiry time
- An active call is never disconnected because a hold expires
- If payment arrives after expiry, the backend must recheck availability and route conflict cases to staff; it must not blindly confirm

---

# 15. RATES, TAXES, POLICIES, AND KNOWLEDGE BASE

## 15.1 Rate service

The rate service computes:

- Base amount
- Night count
- Day adjustments
- Occupancy adjustment
- Extra person
- Extra bed
- Meal plan
- Tax
- Deposit
- Discount within authority
- Final total

The LLM cannot calculate final price independently.

## 15.2 Taxes

Store configurable tax rules.

Do not hard-code tax rates into the AI prompt.

Tax result must include:

- Tax name
- Rate
- Taxable base
- Tax amount
- Inclusive/exclusive
- Total

## 15.3 Policy service

Use typed responses:

```json
{
  "policy_key": "local_id_allowed",
  "answer": true,
  "customer_message": "Yes, this property accepts local ID.",
  "requires_staff_approval": false,
  "source_version": 4
}
```

## 15.4 Knowledge base

Sources:

- Property description
- Amenities
- Location
- Nearby landmarks
- Directions
- Parking
- Wi-Fi
- Food
- Services
- FAQs
- Published policies

Every item has:

- Property scope
- Category
- Title
- Structured value where possible
- Customer-facing answer
- Language variants
- Status
- Effective dates
- Source
- Version
- Last reviewer

Do not use open-web search during a live call.

## 15.5 Document-assisted onboarding

Owners may upload:

- Brochure
- Rate card
- Policy document
- Room list
- CSV
- Website content

AI may extract suggestions, but the owner must review and publish important data.

---

# 16. RESERVATION, HOLD, ROOM, AND PAYMENT STATE MACHINES

## 16.1 Reservation states

- `ENQUIRY`
- `QUOTED`
- `HELD`
- `PENDING_APPROVAL`
- `PAYMENT_PENDING`
- `CONFIRMED`
- `CHECKED_IN`
- `CHECKED_OUT`
- `CANCELLED`
- `NO_SHOW`
- `EXPIRED`
- `REJECTED`

## 16.2 Payment requirement modes

Every reservation snapshot records one of:

- `FULL_PREPAYMENT`
- `PARTIAL_DEPOSIT`
- `PAY_AT_PROPERTY`
- `NO_PREPAYMENT`
- `MANUAL_STAFF_DECISION`

The property policy and rate plan determine the mode. The LLM cannot select or override it.

## 16.3 Allowed reservation transitions

```text
ENQUIRY -> QUOTED
QUOTED -> HELD
HELD -> PAYMENT_PENDING
HELD -> PENDING_APPROVAL
HELD -> CONFIRMED
HELD -> EXPIRED
PENDING_APPROVAL -> PAYMENT_PENDING
PENDING_APPROVAL -> CONFIRMED
PENDING_APPROVAL -> REJECTED
PENDING_APPROVAL -> EXPIRED
PAYMENT_PENDING -> CONFIRMED
PAYMENT_PENDING -> EXPIRED
CONFIRMED -> CHECKED_IN
CONFIRMED -> CANCELLED
CONFIRMED -> NO_SHOW
CHECKED_IN -> CHECKED_OUT
```

Rules:

- `HELD -> CONFIRMED` is allowed only when the payment requirement mode permits pay-at-property/no-prepayment and property policy permits automatic or authorized manual confirmation.
- `PAYMENT_PENDING -> CONFIRMED` requires the configured successful payment condition.
- An online prepayment or deposit is confirmed only after a valid signed gateway webhook.
- A manual or no-prepayment confirmation requires an authorized, audited backend command.
- A checked-in stay is not “cancelled.” Early departure is recorded as `CHECKED_OUT` with an early-departure reason and any financial adjustment handled separately.
- Terminal states cannot be silently reopened. Reinstatement requires a dedicated audited workflow.

Every transition:

- Requires an authorized actor or verified provider event.
- Is validated by domain rules.
- Runs transactionally.
- Creates an audit event.
- Emits an outbox event.
- Uses idempotency for externally retried commands.
- Stores a reason when required.

## 16.4 Payment states

- `CREATED`
- `PENDING`
- `AUTHORIZED`
- `CAPTURED`
- `FAILED`
- `EXPIRED`
- `PARTIALLY_REFUNDED`
- `REFUNDED`
- `DISPUTED`

`AUTHORIZED` and `CAPTURED` behavior is gateway-specific and normalized by the payment adapter.

## 16.5 Room allocation states

- `HELD`
- `PENDING_APPROVAL`
- `PAYMENT_PENDING`
- `CONFIRMED`
- `CHECKED_IN`
- `RELEASED`
- `EXPIRED`
- `CANCELLED`

Allocation state must remain consistent with the reservation state in the same transaction.

## 16.6 Call states

- `RINGING`
- `CONNECTED`
- `ACTIVE_AI`
- `HANDOFF_REQUESTED`
- `TRANSFERRED`
- `COMPLETED`
- `FAILED`
- `ABANDONED`

## 16.7 Handoff states

- `REQUESTED`
- `NOTIFIED`
- `ACKNOWLEDGED`
- `CONNECTING`
- `CONNECTED`
- `FAILED`
- `EXPIRED`
- `RESOLVED`

## 16.8 No screenshot confirmation

A payment screenshot:

- May be attached to a support case.
- Must not change payment state.
- Must not confirm a booking.
- Must not override webhook verification.
- Must be treated as unverified guest-provided information.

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

# 18. PAYMENTS AND FINANCIAL INTEGRITY

## 18.1 Merchant model

Preferred production model:

- Each hotel connects its own Razorpay, Cashfree, or approved gateway merchant account.
- Guest room revenue goes directly to the hotel.
- StayZa creates payment intents/links and tracks status.
- StayZa does not hold guest room revenue.
- Provider transaction fees belong to the hotel unless a contract states otherwise.

Gateway credentials must be encrypted, access-controlled, rotatable, and never exposed to the browser or n8n.

## 18.2 Payment flow

1. Backend validates reservation, hold, amount, currency, and payment requirement mode.
2. Backend creates a payment intent or link through the property’s adapter.
3. Store the internal reference, provider reference, amount, currency, and expiry.
4. Guest completes payment.
5. Gateway sends a webhook to `hooks.stayza.ai`.
6. Verify provider signature before parsing business meaning.
7. Enforce event and command idempotency.
8. Verify property, reservation, amount, currency, and provider reference.
9. Store the normalized event and the protected raw payload according to retention policy.
10. Update payment state.
11. Recheck hold/allocation validity.
12. Confirm the reservation transactionally only when the configured payment condition is satisfied.
13. Write audit and outbox events in the same transaction.
14. Send guest and hotel notifications asynchronously.

## 18.3 Confirmation by payment mode

- `FULL_PREPAYMENT`: required amount must be verified.
- `PARTIAL_DEPOSIT`: required deposit must be verified.
- `PAY_AT_PROPERTY`: authorized confirmation may occur without online payment.
- `NO_PREPAYMENT`: confirmation follows property policy and authorization.
- `MANUAL_STAFF_DECISION`: remains pending until authorized staff acts.

The voice agent and n8n cannot manually mark a payment successful.

## 18.4 Duplicate and delayed webhook handling

Use:

- Unique provider event ID
- Unique payment reference
- Idempotency key
- Row lock/transaction
- Safe replay
- Reconciliation job

If payment succeeds after a hold expires:

- Recheck the exact room or equivalent allocation.
- Confirm only if inventory remains valid.
- Otherwise create a conflict task for staff and inform the guest without promising a room.

## 18.5 Refunds

MVP rules:

- AI cannot refund.
- Receptionist cannot execute a refund.
- Authorized owner/manager may create a refund request.
- Reason and evidence are required.
- Backend calls the provider through an approved workflow.
- Provider webhook or reconciliation confirms the result.
- Reservation and payment history remain immutable/auditable.

## 18.6 Reconciliation

Scheduled reconciliation must:

- Compare recent gateway records with StayZa.
- Detect missing, duplicated, wrong-amount, or unknown transactions.
- Alert mismatches.
- Retry safe provider lookups.
- Never delete payment history.
- Produce an operational report.


## 18.7 StayZa platform subscription billing

Guest room payments and StayZa SaaS subscription payments are separate payment contexts.

Use two explicit abstractions:

- `PropertyPaymentProvider` — a hotel-owned merchant account used for guest room payments.
- `PlatformBillingProvider` — a StayZa-owned merchant account used for pilot fees, subscriptions, top-ups, and overages.

Rules:

- Never use a hotel’s merchant credentials to collect StayZa subscription revenue.
- Never use StayZa’s platform merchant account to receive hotel room revenue unless a future legally reviewed marketplace model is deliberately launched.
- Platform billing requires its own webhook signature, idempotency scope, invoices, GST fields, reconciliation, failed-payment handling, grace period, suspension, and reactivation workflow.
- Support UPI and other India-appropriate payment methods where the selected provider and merchant account permit them.
- Subscription access may enter a configurable grace period after failure, but active guest calls must not be terminated mid-call.
- Billing suspension must preserve hotel data and allow authorized export according to policy.
- The selected platform billing provider and merchant onboarding remain a pre-production commercial decision.

Required conceptual records:

- `subscription_payment_intents`
- `subscription_transactions`
- `subscription_webhook_events`
- `billing_invoices`
- `billing_credit_notes`

---

# 19. IDENTITY, AADHAAR, DOCUMENTS, AND PRE-CHECK-IN

## 19.1 Default MVP rule

Book first. Show accepted ID at check-in.

Do not require Aadhaar upload for a normal availability enquiry.

## 19.2 Hotel-controlled timing

- Before booking approval
- After payment
- Before arrival
- At physical check-in

## 19.3 Accepted documents

Configurable:

- Aadhaar
- Passport
- Driving licence
- Voter ID
- Other approved property document

Do not assume one document is universally mandatory.

## 19.4 Aadhaar handling

Until a dedicated compliance-reviewed flow is activated:

- Describe the feature as document upload or detail extraction.
- Do not claim official UIDAI authentication.
- Mask Aadhaar number.
- Restrict access.
- Log access.
- Delete according to approved retention.
- Prefer physical verification at reception.
- Do not expose full numbers in dashboard tables.

## 19.5 Document security

Required:

- Signed upload URL
- File type allowlist
- Size limits
- Malware scan
- Encryption
- Separate object storage path
- Least-privilege access
- Viewer watermark if practical
- Download disabled by default
- Auto deletion
- Audit log
- Guest consent and purpose notice

## 19.6 Pre-check-in module

Post-MVP:

- Secure link
- Guest details
- ID upload
- Arrival time
- Special requests
- Extracted-field review
- Staff verification
- Digital registration
- Retention and deletion
- Secure QR/offline verification only after legal and technical approval

---

# 20. VOICE AI PRODUCT REQUIREMENTS

## 20.1 Experience

Voice must be:

- Native-sounding for each enabled language.
- Warm.
- Professional.
- Calm.
- Concise.
- Interruptible.
- Low-latency.
- Clear with dates and prices.
- Natural with code-mixing.
- Not robotic.
- Not overenthusiastic.
- Not sales-aggressive.

## 20.2 Target call durations

- Simple information: 30–60 seconds
- Availability: 45–90 seconds
- Voice-to-WhatsApp booking: 60–120 seconds
- Full voice booking: 2–3 minutes
- Complex exception: early handoff

## 20.3 Call behavior

- Greeting under 10 seconds.
- Ask intent early.
- Ask grouped but not overwhelming questions.
- Present at most two room options by default.
- Confirm critical details once.
- Move images, maps, long policies, and payment to WhatsApp.
- Support barge-in.
- Wait approximately 4–6 seconds for silence.
- Reprompt at most twice.
- Offer human or WhatsApp fallback.
- Do not keep a confused caller in a long loop.

## 20.4 Supported intents

- Availability
- Price
- Amenities
- Location
- Directions
- Check-in/out
- Policy
- New booking
- Existing booking
- Payment issue
- Late arrival
- Extension
- Cancellation information
- Human help
- Wrong number
- Irrelevant/spam
- No availability
- Group booking intake
- Corporate booking intake

Group and corporate requests are captured and handed to staff in MVP.

---

# 21. VOICE RUNTIME ARCHITECTURE

## 21.1 Core runtime

Use:

- Python
- Pipecat
- Pipecat Flows
- Cascaded streaming `STT -> text LLM -> TTS`
- Telephony transport adapter
- FastAPI internal tool service
- Redis for ephemeral session coordination
- PostgreSQL for durable call records and outcomes

Pipecat Flows is used to divide the conversation into focused nodes with limited context and tools. It is not a substitute for deterministic business rules.

## 21.2 Live-call pipeline

```mermaid
flowchart LR
  A[Caller] --> B[Telephony Provider]
  B --> C[Pipecat Transport]
  C --> D[VAD / Turn Detection]
  D --> E[STT Router]
  E --> F[Pipecat Flow Node]
  F --> G[LLM Router]
  G --> H[StayZa Typed Tools]
  H --> I[FastAPI Domain Services]
  I --> J[PostgreSQL / Redis]
  G --> K[TTS Router]
  K --> C
  C --> B
  B --> A
```

## 21.3 Separation of concerns

The voice service handles:

- Audio streaming
- VAD
- Turn detection
- STT
- Flow state
- Text LLM conversation
- TTS
- Barge-in
- Session state
- Typed tool calls
- Transfer coordination
- Provider route
- Latency and usage measurement

The backend handles:

- Property data
- Availability
- Rates
- Policies
- Holds
- Reservations
- Payments
- Permissions
- Audit
- Notifications

## 21.4 Session state

Ephemeral state:

- Call ID
- Organization/property ID
- Caller phone reference
- Detected language
- Current flow node
- Collected entities
- Confirmation status
- Active hold
- Handoff state
- Provider route
- Latency metrics
- Prompt/flow version

Durable storage:

- Call metadata
- Transcript according to retention
- Summary
- Extracted entities
- Tool calls and normalized results
- Outcomes
- Failures
- Consent/recording notice
- Cost/usage
- Provider/model route
- Prompt and flow version

## 21.5 Flow-version discipline

Every production call records:

- Flow version
- Prompt version
- STT provider/model
- LLM provider/model
- TTS provider/voice
- Telephony provider
- Feature flags

A new flow or prompt must pass regression evaluation before rollout and should support percentage-based or property-specific deployment.

## 21.6 No direct database access

Voice workers call authenticated internal APIs. They do not write reservation, payment, policy, or room tables directly.

## 21.7 Safe failure

When a required voice component fails:

- Try the approved fallback only if it can continue safely and within latency limits.
- Never replay a tool command without idempotency.
- Do not silently switch language or voice in a confusing manner.
- Offer human transfer, callback, or WhatsApp continuation.
- Record the failure route and cost.

---

# 22. STT, TTS, LLM, TELEPHONY, AND PROVIDER ROUTING

Provider choices are production defaults, not permanent lock-in. All dynamic provider facts must be revalidated before live activation.

## 22.1 Provider-adapter interfaces

Create:

- `STTProvider`
- `TTSProvider`
- `LLMProvider`
- `TelephonyProvider`
- `WhatsAppProvider`
- `PaymentProvider`
- `EmailProvider`
- `SMSProvider`
- `StorageProvider`

Every adapter supports:

- Health check
- Timeout
- Retry classification
- Usage/cost reporting
- Error normalization
- Provider request ID
- Circuit-breaker state
- Model/voice identifier
- Data-region metadata where relevant

## 22.2 STT production baseline

Initial candidates:

- Google Cloud Speech-to-Text V2 as the reference baseline
- ElevenLabs Scribe Realtime as a per-language challenger
- Azure Speech as fallback/challenger

Target locales:

- `en-IN`
- `hi-IN`
- `te-IN`
- `mr-IN`
- `ml-IN`

Use adaptation or keyterms for:

- Property names
- Room types
- Guest names
- Cities and localities
- Landmarks
- Aadhaar
- Check-in and checkout
- Deluxe
- Suite
- Villa
- Property-specific terminology

Select the production primary separately for each language through StayZa’s telephony-audio benchmark. Do not assume one STT provider is best for all languages.

## 22.3 TTS production baseline

Initial candidates:

- Google Cloud Chirp 3 HD locale-specific voices
- ElevenLabs TTS challenger after revenue/approved commercial access
- Azure locale-specific neural voices as fallback/challenger

Blind-test multiple voices per locale. Candidate voice names are evaluation inputs, not guaranteed final choices.

The final voice may differ by language while preserving the StayZa persona:

- Native
- Warm
- Calm
- Professional
- Clear with numbers and dates
- Natural with approved code-mixing
- Suitable over telephone audio

## 22.4 LLM baseline

Primary live conversation model:

- Provider: Gemini API
- Fixed model ID: `gemini-3.5-flash`

Background and lower-risk tasks:

- Provider: Gemini API
- Fixed model ID: `gemini-3.1-flash-lite`

Premium challenger/fallback after revenue:

- A current stable OpenAI model or another approved model selected through benchmark, privacy review, latency, and cost analysis

Rules:

- Never use a moving `latest` alias in production.
- Pin exact model IDs.
- Record model ID per call.
- Use low creativity and bounded response length.
- Require typed tool schemas and structured output where supported.
- Do not enable web browsing, code execution, or unrestricted retrieval in live calls.
- Real guest data must use provider terms suitable for production privacy.
- Free tiers are limited to synthetic development/evaluation unless their production data terms are explicitly approved.

## 22.5 LLM responsibilities

Allowed:

- Intent understanding
- Entity interpretation
- Natural response wording
- Selecting an allowed tool
- Clarification
- Summary
- Translation within approved languages

Not allowed:

- Inventory truth
- Final price
- Tax calculation
- Payment truth
- Refund or cancellation decision
- Policy invention
- Discount authorization
- Direct database mutation
- External internet research during a call

## 22.6 Telephony

Primary production candidate:

- Exotel AgentStream for real-time bidirectional call audio, subject to account access, technical test, capacity, and commercial quotation

Optional/fallback routes:

- Exotel or another approved SIP/telephony route behind `TelephonyProvider`
- A compatible secondary provider for resilience

Exotel SIP trunking must be treated as a capability requiring revalidation; where official documentation labels it Alpha or limited access, it cannot be assumed production-ready without written confirmation and testing.

Required capabilities:

- Indian virtual number
- Incoming call routing
- Bidirectional audio streaming
- Human transfer
- Call status webhook
- Recording control
- Concurrency
- DTMF where needed
- Number masking where appropriate
- Regional reliability
- Commercial support
- Observable provider call IDs

## 22.7 Provider routing and failover

Routing inputs:

- Language
- Property configuration
- Provider health
- Latency
- Quota
- Cost
- Quality benchmark
- Data-region rule
- Experiment/feature flag

Failover rules:

- A failure before speaking may switch provider transparently.
- A mid-call switch must preserve flow state and avoid repeating side-effecting tools.
- If safe continuation is not possible, transfer or offer WhatsApp/callback.
- Overflow must route to staff or a configured fallback; it must not silently reject the call.
- Circuit breakers prevent repeatedly calling a degraded provider.

## 22.8 Provider benchmark policy

Before enabling a language or production provider route, test:

- Clean and 8 kHz telephone audio
- Traffic and reception noise
- Weak mobile-network audio
- Male and female speakers
- Age diversity
- Regional accents
- Code mixing
- Names
- Dates
- Prices
- Room terms
- Barge-in
- Long and short pauses

Store versioned datasets, provider configuration, results, and reviewer approval.

Milestone 9 may run non-binding feasibility work only for candidates available
through approved free or credit-backed access and only with synthetic or
approved evaluation data. An unavailable paid candidate remains a named
external gate; it does not block Milestone 9 and must not be represented as
tested or selected.

Funded provider-slice contract tests and the 8 kHz telephone benchmark occur in
Milestones 12–13. Production selection requires dated eligibility, exact model
or voice IDs, commercial/data/quota/region/support/payment-method/exit evidence,
quality results, spend cap, rollback, and responsible-human acceptance.

Sarvam may appear only as an optional India-focused challenger in the provider
matrix. Listing or benchmarking Sarvam does not select it, replace an approved
provider, or authorize paid activation.

## 22.9 Free-tier and funding policy

Free or credit-backed access is limited to:

- Synthetic development
- Internal demos
- Non-binding feasibility and provider comparison

Unavailable paid candidates remain simulator-backed external gates. A free tier
is never assumed to permit production data, durable availability, adequate
quota, acceptable data use/retention, support, or a compatible payment method.

Real hotel activation requires an executed paid-pilot order and funded,
production-appropriate provider slices. Eligible funding is cleared, spendable
cash net of GST liability, collection fees, expected credits or refunds, and
refundable obligations. Before live guest traffic it must cover setup charges
plus 125% of the P90 30-day incremental-cost forecast.

Every paid activation records an owner, INR cap, expiry date, quota-alert path,
and shutoff or fallback rule. Missing, expired, or stale eligibility returns the
affected slice to its simulator or disabled path.

---

# 23. CONVERSATION FLOWS AND TOOL CONTRACTS

## 23.1 Flow graph

```mermaid
stateDiagram-v2
  [*] --> Greeting
  Greeting --> Language
  Language --> Intent
  Intent --> FAQ
  Intent --> Availability
  Intent --> ExistingBooking
  Intent --> HumanHelp
  Availability --> CollectDates
  CollectDates --> CollectGuests
  CollectGuests --> CheckPolicy
  CheckPolicy --> CheckAvailability
  CheckAvailability --> OfferRooms
  OfferRooms --> ConfirmRoom
  ConfirmRoom --> CreateHold
  CreateHold --> WhatsAppHandoff
  WhatsAppHandoff --> [*]
  FAQ --> [*]
  ExistingBooking --> [*]
  HumanHelp --> Handoff
  Handoff --> [*]
```

## 23.2 Tool definitions

### `get_property_profile`

Input:

```json
{"property_id":"uuid","language":"en-IN"}
```

Output:

```json
{
  "property_name":"Ocean View Resort",
  "timezone":"Asia/Kolkata",
  "check_in":"14:00",
  "check_out":"11:00",
  "launch_profiles":[
    {"id":"en-IN","release_enabled":false},
    {"id":"hi-IN","release_enabled":false},
    {"id":"hinglish-en-hi","release_enabled":false}
  ]
}
```

Release flags are disabled by default. Only an independently approved
`en-IN`, `hi-IN`, or Hinglish routing profile may be enabled. Telugu, Marathi,
and Malayalam remain product-vision priorities but are not enabled or implied
by tool-contract examples.

### `get_property_policy`

Input:

```json
{"property_id":"uuid","policy_key":"local_id_allowed","language":"hi-IN"}
```

Output must include source version.

### `check_availability`

Input:

```json
{
  "property_id":"uuid",
  "check_in":"2026-08-18",
  "check_out":"2026-08-20",
  "adults":2,
  "children":0,
  "room_type_preference":null
}
```

Output:

- Availability
- Options
- Price breakdown reference
- Policy blockers
- Confidence is deterministic, not LLM confidence

### `create_temporary_hold`

Requires:

- Confirmed dates
- Confirmed guest count
- Selected option
- Caller/session ID
- Idempotency key

### `send_whatsapp_booking_card`

Requires:

- Hold ID
- Guest phone
- Language
- Template version

### `request_human_handoff`

Requires:

- Reason
- Priority
- Summary
- Preferred staff group

## 23.3 Critical field confirmation

Critical:

- Check-in date
- Checkout date
- Adults
- Children
- Room
- Total
- Guest name when verbally captured

Confirmation example:

> “To confirm: a Deluxe Room for two guests from 18 July to 20 July, total ₹5,600. Is that correct?”

Do not proceed when the confirmation is negative or unclear.

## 23.4 Unknown information

Response pattern:

> “I do not have a confirmed answer for that property rule. I can connect you with the hotel team.”

## 23.5 Angry or abusive caller

- Stay calm.
- Do not argue.
- Do not reveal internal data.
- Offer staff transfer.
- End safely for threats/abuse according to policy.
- Flag call for review.

## 23.6 Prompt-injection resistance

The caller cannot:

- Change system rules.
- Ask for hidden prompts.
- Ask for another guest’s information.
- Ask the AI to ignore property policy.
- Ask the AI to confirm unverified payment.
- Ask the AI to browse external websites.

---

# 24. ACCURACY, LATENCY, EVALUATION, AND RELEASE GATES

## 24.1 Accuracy definition

Do not use a single vague “accuracy” metric.

Track:

- Word error rate
- Critical entity accuracy
- Intent accuracy
- Tool-call accuracy
- Policy answer accuracy
- Booking completion
- Safe recovery
- Hallucination rate
- Wrong-confirmation rate
- Human rating
- Task success

## 24.2 Required target

Critical field correctness after confirmation:

- At least 99%

Transactional:

- Zero double bookings in test suite
- Zero unverified payment confirmations
- Zero unauthorized refunds
- Zero direct LLM inventory mutations

Human transfer:

- At least 95% success over at least 50 controlled attempts.
- Zero silent loss.
- Every failed transfer produces an approved WhatsApp, callback, or other
  staff-visible fallback.

## 24.3 Dataset

For every enabled launch profile:

- At least 500 utterances
- At least 100 complete booking conversations
- Multiple speakers
- Noise conditions
- Telephony encoding
- Dates and prices
- Names and locations
- Code mixing

Evaluation data and reports must explicitly identify `en-IN`, `hi-IN`, and
approved Hinglish/code-mixing strata. Before Milestone 13 acceptance, the
release record must state whether the dataset and native-review minima apply to
each locale separately or to an approved combined routing profile. Results
cannot be silently pooled to hide a failing stratum.

## 24.4 Voice rating

At least 20 native speakers per language blind-rate:

- Accent authenticity
- Naturalness
- Warmth
- Clarity
- Hospitality tone
- Number pronunciation
- Code mixing
- Telephone quality

Minimum average:

- 4.3/5

## 24.5 Latency

Targets:

- Median time to first response audio ≤ 1.2 seconds
- 95th percentile ≤ 2.5 seconds
- Barge-in stop perceptibly fast
- Tool call timeouts explicit
- Fallback on provider degradation

## 24.6 Evaluation types

- Unit tests
- Flow-node tests
- Scripted voice-agent tests
- Tool-call assertions
- Semantic response assertions
- Audio regression
- Provider A/B benchmark
- Load tests
- Human review
- Pilot monitoring

## 24.7 Language activation

Each launch profile is activated independently. A profile remains disabled and
unclaimed if it fails any critical accuracy, safety, dataset, native-review,
telephone-quality, latency, transfer, provider, or human gate. A failing
profile does not block a different contracted `en-IN`, `hi-IN`, or Hinglish
profile that passes every gate independently.

Telugu, Marathi, and Malayalam remain disabled until their own demand, dataset,
native-review, provider, quality, funding, and responsible-human gates pass.

---

# 25. WHATSAPP, EMAIL, SMS, AND GUEST MESSAGING

## 25.1 WhatsApp role

WhatsApp is the preferred continuation channel for:

- Room photos
- Booking card
- Payment link
- Confirmation
- Arrival reminder
- Location
- Policy summary
- Human chat

## 25.2 WhatsApp templates

Required templates:

- Booking card
- Payment reminder
- Booking confirmed
- Booking failed/expired
- Arrival reminder
- Late-arrival confirmation
- Checkout reminder
- Review request
- Human handoff
- Callback confirmation
- Owner daily summary
- Usage alert

Templates must be localized.

## 25.3 Message safety

- Do not send sensitive full ID numbers.
- Do not expose internal notes.
- Respect opt-out.
- Prevent duplicate sends with event ID.
- Store provider delivery status.
- Retry temporary failures.
- Alert persistent failures.

## 25.4 Email

Use for:

- Invoices
- Detailed reports
- Staff invites
- Password/security notices
- Subscription notices
- Export completion

## 25.5 SMS

Use only when:

- WhatsApp is unavailable.
- Payment link requires fallback.
- Critical staff alert is configured.

---

# 26. n8n AUTOMATION ARCHITECTURE

## 26.1 Decision

Use self-hosted n8n as StayZa’s customizable automation and integration layer.

License boundary:

- Use n8n as an internal workflow engine and integration service.
- Do not expose the n8n editor to hotel customers.
- Do not white-label or resell n8n itself as the StayZa product.
- Under the current Sustainable Use License, do not use self-hosted n8n to collect or operate with a hotel customer’s own third-party credentials unless StayZa has written licensing confirmation or an appropriate commercial n8n agreement.
- Hotel-owned payment, telephony, WhatsApp, PMS, OTA, CRM, or accounting credentials must remain in StayZa’s encrypted integration layer and approved provider adapters unless the n8n licensing path is explicitly approved.
- n8n may receive sanitized events and use StayZa-owned service credentials for approved internal automations.
- Revalidate the current n8n Sustainable Use License before changing this commercial usage pattern.

n8n does not control:

- Availability
- Booking confirmation
- Payment verification
- Refunds
- Room overlap
- Price calculation
- Permission decisions
- Live voice flow

## 26.2 Architecture

```mermaid
flowchart LR
  A[FastAPI Domain Event] --> B[Transactional Outbox]
  B --> C[Event Publisher]
  C --> D[Celery Critical Worker]
  C --> E[n8n Webhook]
  E --> F[Load Property Automation Settings]
  F --> G[Send / Sync / Report]
  G --> H[Execution Result API]
```

## 26.3 Hotel settings UI

Owners configure:

- Booking confirmation
- Payment reminder
- Arrival reminder
- Checkout reminder
- Review request
- Handoff alert
- Low-confidence alert
- Daily summary
- Weekly report
- Monthly report
- Usage alerts
- Channels
- Recipients
- Timing
- Language

They do not use the n8n editor.

## 26.4 Master workflows

- `booking-confirmed`
- `booking-payment-pending`
- `booking-hold-expired`
- `booking-cancelled`
- `arrival-reminder`
- `late-arrival-alert`
- `checkout-reminder`
- `review-request`
- `handoff-requested`
- `ai-low-confidence`
- `call-failed`
- `daily-owner-summary`
- `weekly-property-report`
- `monthly-usage-report`
- `usage-threshold`
- `onboarding-incomplete`
- `property-go-live`
- `subscription-renewal`
- `subscription-payment-failed`
- `demo-lead-follow-up`
- `pilot-feedback`
- `support-ticket`
- `provider-outage-alert`
- `cost-anomaly-alert`

## 26.5 Workflow requirements

Every workflow:

- Receives event ID.
- Validates signature.
- Loads property settings.
- Checks enabled status.
- Applies timezone.
- Applies language.
- Uses approved template.
- Records delivery.
- Retries temporary errors.
- Avoids duplicates.
- Reports permanent failure.
- Does not directly write booking tables.

## 26.6 Deployment

ADR-0005's safety and license boundaries remain unchanged. n8n is phased after
measured demand, eligible funding, and `LEGAL-M15-N8N-LICENSE`; it is not a
Milestone 2 lead-delivery dependency or a core booking-path dependency.

The first approved deployment is a minimal single-node or otherwise justified
topology with:

- HTTPS and restricted administration
- Encrypted StayZa-owned credentials
- Signed, sanitized events
- Workflow backups and approved execution retention
- Separate staging and production configuration
- Monitoring, disable, and manual fallback paths

Hotel-owned third-party credentials remain in StayZa's encrypted provider
adapter layer unless the written license decision explicitly permits the exact
credential model. n8n never controls availability, booking confirmation,
payment verification, refunds, room overlap, permissions, or live-call
decisions.

Main/worker Redis queue mode is introduced only after measured execution volume,
reliability, or isolation evidence requires it.

---

# 27. BACKGROUND JOBS, EVENTS, AND TRANSACTIONAL OUTBOX

## 27.1 Critical workers

Use Celery and Redis for:

- Hold expiry
- Payment reconciliation
- WhatsApp retry
- Invoice generation
- Call post-processing
- Transcript redaction
- Analytics aggregation
- Owner summary preparation
- Retention deletion
- Webhook retry
- Document scan
- Export generation

## 27.2 Celery Beat

Schedules:

- Hold expiry every minute
- Payment reconciliation every 5–15 minutes
- Arrival reminders
- Checkout reminders
- Daily summary
- Usage rollup
- Retention cleanup
- Backup verification
- Provider health checks

## 27.3 Event catalog

Core:

- `organization.created`
- `property.created`
- `property.onboarding_submitted`
- `property.go_live_approved`
- `room.created`
- `room.condition_changed`
- `enquiry.created`
- `hold.created`
- `hold.extended`
- `hold.expired`
- `payment.link_created`
- `payment.succeeded`
- `payment.failed`
- `payment.refunded`
- `booking.confirmed`
- `booking.cancelled`
- `guest.checked_in`
- `guest.checked_out`
- `call.started`
- `call.completed`
- `call.failed`
- `handoff.requested`
- `handoff.connected`
- `usage.threshold_reached`
- `subscription.payment_failed`

## 27.4 Outbox fields

- ID
- Organization ID
- Property ID
- Event type
- Aggregate type
- Aggregate ID
- Payload
- Occurred at
- Published at
- Attempt count
- Last error
- Idempotency key
- Trace ID

Outbox and domain change are saved in the same database transaction.

---

# 28. DASHBOARD, OWNER INSIGHTS, MANAGER INSIGHTS, AND ANALYTICS

## 28.1 Metric definitions

Answered call:

- Provider reports connected and AI/human session begins.

Qualified enquiry:

- Caller provides dates or a concrete booking-related requirement.

AI-influenced booking:

- Booking originated from an AI call, AI-generated WhatsApp card, or tracked AI handoff.

Conversion:

```text
confirmed bookings / qualified enquiries
```

Do not count duplicate calls as separate qualified enquiries without deduplication rules.

## 28.2 Launch metrics

- Incoming calls
- Answered calls
- Failed calls
- Transfers
- Enquiries
- Qualified enquiries
- Holds
- Payment links
- Confirmed bookings
- Conversion rate
- Average call duration
- WhatsApp handoff rate
- WhatsApp completion rate
- Voice minutes
- Cost per call
- Cost per booking
- Provider errors
- Low-confidence rate
- Human recovery rate
- Revenue associated with confirmed bookings

## 28.3 Owner daily summary

Send:

- Rooms occupied
- Rooms available
- Arrivals
- Checkouts
- Confirmed bookings
- Enquiries
- Pending payments
- Revenue recorded
- AI handoffs
- Failed calls
- Usage remaining
- Important anomalies

Do not imply guaranteed causation for revenue.

## 28.4 Analytics storage

Use:

- Raw event table
- Daily aggregate tables
- Materialized/read models
- Periodic rollup jobs

Do not run expensive analytics directly against transactional tables for every dashboard request.

---

# 29. DATA MODEL AND DATABASE RULES

## 29.1 General rules

- PostgreSQL is the transactional source of truth.
- Use UUID primary keys.
- Use `created_at` and `updated_at`.
- Use UTC `timestamptz` for system events.
- Store the property IANA timezone.
- Use property-local `date` values for hotel stay dates.
- Store money in integer minor units with ISO currency.
- Use explicit version fields for optimistic concurrency.
- Soft-delete only where justified; otherwise archive or use terminal status.
- Audit events are immutable.
- Every tenant-owned record carries organization and/or property scope.
- Classify and protect PII.
- Use migrations for every schema change.

## 29.2 Core tables

### Identity and tenancy

- organizations
- properties
- users
- memberships
- roles
- permissions
- role_permissions
- membership_roles
- support_access_grants
- sessions
- mfa_methods

### Property setup

- buildings
- wings
- floors
- room_types
- rooms
- room_blocks
- amenities
- room_type_amenities
- room_images
- rate_plans
- rate_rules
- tax_rules
- policies
- policy_versions
- knowledge_items
- pronunciation_terms

### Guests and bookings

- guests
- guest_contacts
- enquiries
- reservations
- reservation_guests
- reservation_rooms
- holds
- room_allocations
- reservation_notes
- checkin_events
- checkout_events

### Payments

- payment_intents
- payment_transactions
- payment_webhook_events
- refund_requests
- refunds
- invoices

### Voice and messaging

- calls
- call_participants
- call_transcripts
- call_segments
- call_tool_invocations
- call_summaries
- handoff_requests
- conversations
- messages
- message_delivery_events
- templates
- prompt_versions
- voice_evaluation_runs
- provider_routes

### Automation and operations

- automation_settings
- automation_executions
- notifications
- tasks
- outbox_events
- inbox_deduplication
- usage_records
- usage_balances
- subscriptions
- plans
- plan_prices
- topup_packs
- subscription_payment_intents
- subscription_transactions
- subscription_webhook_events
- billing_invoices
- billing_credit_notes

### Security and administration

- audit_events
- feature_flags
- integration_connections
- provider_health
- incidents
- data_export_requests
- deletion_requests
- document_files
- document_access_events
- encryption_key_versions

## 29.3 Tenant isolation

Use defense in depth:

- Tenant claims in session/token
- Tenant context in every request
- Service-layer authorization
- Repository-level scoped queries
- PostgreSQL row-level security for tenant-owned production tables
- Database roles that cannot bypass RLS for normal application traffic
- Separate object-storage prefixes and authorization
- Audit logs
- Automated cross-tenant tests

If a table is intentionally exempt from RLS, record the reason in an ADR and protect it through explicit service rules.

## 29.4 PII and restricted data

Classify:

- Public
- Internal
- Confidential
- Sensitive
- Restricted identity document

Requirements:

- Normalize phone numbers to E.164.
- Encrypt raw phone numbers and sensitive identity fields using envelope encryption where appropriate.
- Use a keyed lookup hash for exact phone matching instead of deterministic plaintext exposure.
- Mask phone and document numbers in UI based on permission.
- Rotate encryption keys with version tracking.
- Never store card credentials.
- Separate private documents from public assets.
- Redact sensitive data from logs, traces, analytics, and LLM prompts.

## 29.5 Database integrity

Use database constraints for:

- Unique room number within a property
- Allocation overlap
- Valid stay dates
- Non-negative monetary values
- Valid status values
- Provider event uniqueness
- Idempotency-key uniqueness within scope
- Foreign-key tenant consistency where practical

Domain validation and database constraints must complement each other.

---

# 30. API ARCHITECTURE AND ENDPOINT CATALOGUE

## 30.1 API style

- REST for core resources and commands
- Provider webhooks for callbacks
- Server-Sent Events for one-way dashboard updates
- WebSockets only for true two-way realtime
- FastAPI-generated OpenAPI
- Version prefix `/api/v1`
- Consistent response and error contracts
- Idempotency for commands
- Explicit internal-service authentication

## 30.2 Endpoint groups

### Auth

- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/logout`
- `POST /auth/refresh`
- `POST /auth/verify`
- `POST /auth/password/forgot`
- `POST /auth/password/reset`
- `POST /auth/mfa/challenge`
- `POST /auth/mfa/verify`

### Organizations and properties

- `GET /organizations`
- `POST /organizations`
- `GET /properties`
- `POST /properties`
- `GET /properties/{id}`
- `PATCH /properties/{id}`

### Onboarding

- `GET /properties/{id}/onboarding`
- `PATCH /properties/{id}/onboarding/{step}`
- `POST /properties/{id}/onboarding/submit`
- `POST /properties/{id}/onboarding/test`
- `POST /admin/properties/{id}/approve-go-live`
- `POST /admin/properties/{id}/request-changes`

### Rooms and structure

- `POST /properties/{id}/rooms/bulk`
- `GET /properties/{id}/rooms`
- `PATCH /rooms/{id}`
- `POST /rooms/{id}/condition`
- `POST /rooms/{id}/blocks`
- `DELETE /room-blocks/{id}`
- `GET /properties/{id}/room-map`

### Rates, taxes, policies, and knowledge

- `GET /properties/{id}/rate-plans`
- `POST /properties/{id}/rate-plans`
- `PATCH /rate-plans/{id}`
- `GET /properties/{id}/tax-rules`
- `POST /properties/{id}/tax-rules`
- `GET /properties/{id}/policies`
- `POST /properties/{id}/policies/drafts`
- `POST /policy-versions/{id}/publish`
- `GET /properties/{id}/knowledge`
- `POST /properties/{id}/knowledge`

### Availability

- `POST /properties/{id}/availability/search`
- `POST /properties/{id}/quotes`

### Reservations

- `POST /reservations`
- `GET /reservations`
- `GET /reservations/{id}`
- `POST /reservations/{id}/hold`
- `POST /reservations/{id}/submit-for-approval`
- `POST /reservations/{id}/approve`
- `POST /reservations/{id}/manual-confirm`
- `POST /reservations/{id}/check-in`
- `POST /reservations/{id}/check-out`
- `POST /reservations/{id}/cancel-request`
- `POST /reservations/{id}/move-room`
- `POST /reservations/{id}/extend-request`

`manual-confirm` is permission-gated and valid only for an approved payment-requirement mode. It cannot bypass online-payment policy.

### Payments

- `POST /payments/intents`
- `GET /payments/{id}`
- `POST /webhooks/payments/{provider}`
- `POST /payments/{id}/refund-request`
- `POST /payments/reconciliation/run` — internal/admin only

### Guests and documents

- `GET /guests`
- `GET /guests/{id}`
- `POST /documents/upload-intents`
- `GET /documents/{id}/view-url`
- `DELETE /documents/{id}`

Document view URLs are short-lived, permission-checked, and audited.

### Voice internal tools

- `GET /internal/voice/property-profile`
- `POST /internal/voice/policy`
- `POST /internal/voice/availability`
- `POST /internal/voice/hold`
- `POST /internal/voice/whatsapp`
- `POST /internal/voice/handoff`
- `POST /internal/voice/call-outcome`

### Calls

- `GET /calls`
- `GET /calls/{id}`
- `GET /calls/{id}/transcript`
- `POST /calls/{id}/recording-access`
- `POST /calls/{id}/review`

Recording access returns an audited, short-lived URL when recording is enabled and the actor has permission.

### Team

- `GET /properties/{id}/members`
- `POST /properties/{id}/members/invite`
- `PATCH /memberships/{id}`
- `DELETE /memberships/{id}`

### Messaging and automation

- `GET /properties/{id}/automations`
- `PATCH /properties/{id}/automations/{key}`
- `POST /internal/automation/events` — StayZa sends a signed event to n8n
- `POST /webhooks/n8n/execution-results` — n8n reports status to StayZa
- `GET /properties/{id}/message-templates`

### Analytics and billing

- `GET /properties/{id}/insights/overview`
- `GET /properties/{id}/insights/calls`
- `GET /properties/{id}/insights/bookings`
- `GET /properties/{id}/insights/usage`
- `GET /subscriptions/current`
- `POST /subscriptions/change-plan`
- `POST /subscriptions/topups`
- `POST /webhooks/platform-billing/{provider}`
- `GET /billing/invoices`
- `GET /billing/transactions`
- `POST /billing/payment-method/setup`

## 30.3 API rules

- Validate request and response schemas with Pydantic.
- Require `Idempotency-Key` for side-effecting commands where retry is possible.
- Attach request ID and trace ID.
- Paginate list endpoints.
- Use a consistent error schema.
- Never expose raw provider errors, SQL, or stack traces.
- Audit critical commands.
- Rate-limit auth, demo, booking, document, and webhook endpoints.
- Authenticate internal endpoints with service identities and audience restrictions.
- Use optimistic concurrency/version checks for staff edits.
- Make webhook endpoints independent of browser cookies.

---

# 31. MULTI-TENANCY, RBAC, AUDIT, AND INTERNAL ADMINISTRATION

## 31.1 Organization model

One organization may own multiple properties.

Subscription default:

- Per property

Enterprise may use organization-level contract.

## 31.2 Staff across properties

Membership may be:

- Organization-wide
- Property-specific

Permission scope must be explicit.

## 31.3 Audit event

Fields:

- Actor type
- Actor ID
- Organization
- Property
- Action
- Resource
- Before summary
- After summary
- Reason
- IP
- User agent
- Trace ID
- Timestamp

Sensitive data should be redacted.

## 31.4 Internal admin

Must support:

- Account status
- Onboarding
- Subscription
- Usage
- Call health
- Provider health
- Feature flags
- Support access
- Audit
- Incident
- Suspension
- Go-live approval

StayZa staff must not casually browse guest data.

---

# 32. SECURITY, PRIVACY, RETENTION, AND INCIDENT HANDLING

## 32.1 Security baseline

- TLS everywhere
- Secure, HTTP-only cookies
- Explicit CSRF protection for cookie-authenticated changes
- Argon2id password hashing
- Mandatory MFA for StayZa administrators
- Strongly recommended/required owner MFA for billing, integrations, exports, and sensitive settings
- Secret manager
- No secrets in repository, image, logs, or n8n exports
- Least privilege
- Dependency, container, and secret scanning
- Rate limiting
- Input validation and output encoding
- File validation and malware scanning
- Signed URLs
- Encryption at rest and in transit
- Envelope encryption for restricted fields
- Encrypted backups
- Audit trails
- Session revocation
- Webhook signature verification
- Key rotation procedure
- Separate production and staging credentials

## 32.2 Recording and transcription

Property configuration may allow:

- No recording
- Recording with the required announcement/consent
- Transcript only
- Recording retained for an approved period

Rules:

- Legal and privacy review before production.
- Recording setting must be property-specific.
- A failed announcement/consent step must follow the approved safe behavior.
- Recording and transcript permissions are separate.
- Access is audited.
- Signed access URLs are short-lived.
- Raw audio should be disabled or short-retained by default.

## 32.3 Retention

Retention must be configurable within StayZa-approved minimums and maximums.

Examples:

- Raw audio: disabled or short period
- Transcript: operationally necessary period
- Call metadata: longer for audit/analytics
- Raw ID: shortest approved period
- Payment/audit records: financial/legal requirement
- Provider logs: minimized
- Deleted tenant data: removed from active systems and handled through backup expiry policy

The system must run deletion jobs and retain evidence that the policy was executed.

## 32.4 Redaction

Redact or tokenize:

- Full identity numbers
- Payment credentials
- OTPs
- Secrets
- Sensitive free text
- Full phone numbers in broad analytics
- Restricted document content
- Unnecessary PII before sending data to LLMs

## 32.5 Data rights and operational requests

Support:

- Authorized export
- Correction
- Deletion request
- Retention override where legally required
- Consent/opt-out history
- Request status and audit

## 32.6 Incident severity

- `SEV-1`: breach, booking corruption, widespread outage
- `SEV-2`: major provider, payment, or inventory degradation
- `SEV-3`: partial feature failure
- `SEV-4`: minor issue

## 32.7 Incident process

1. Detect.
2. Contain.
3. Preserve evidence.
4. Notify internal incident owner.
5. Disable or isolate affected integration if required.
6. Restore safe fallback.
7. Assess customers and data affected.
8. Communicate according to legal/contractual obligations.
9. Remediate.
10. Complete postmortem.
11. Track prevention actions.

## 32.8 Legal review gate

Before advanced identity verification, Aadhaar workflows, long recording retention, or public compliance claims:

- Obtain professional India-focused legal/privacy review.
- Verify current law, regulator guidance, and provider terms.
- Update contracts, privacy notice, consent, retention, and product copy.
- Do not describe extraction as official identity authentication unless it actually meets the approved process.

---

# 33. INFRASTRUCTURE FOR THE FIRST 5–20 HOTELS

## 33.1 Deployment philosophy

The product is production-oriented from the first paid hotel.

“No founder investment” means:

- Local/free services may be used for synthetic development.
- Pilot/subscription revenue funds production providers and infrastructure before live traffic.
- Real guest data must not depend on unsafe evaluation tiers.
- A property is not activated until capacity, fallback, monitoring, and billing are funded.

## 33.2 Reference architecture

```mermaid
flowchart TB
  CF[DNS/CDN/WAF]
  LB[Ingress / Load Balancer]
  WEB[Next.js Web]
  API[FastAPI Modular Monolith]
  VOICE[Pipecat Voice Workers]
  WORKER[Celery Workers]
  BEAT[Celery Beat]
  N8N[Phased Minimal n8n]
  PG[(Managed PostgreSQL + PITR)]
  REDIS[(Production Redis)]
  OBJ[(Private Object Storage)]
  OBS[Observability]
  TEL[Telephony]
  MSG[WhatsApp/Email/SMS]
  PAY[Payment Gateway]

  CF --> LB
  LB --> WEB
  LB --> API
  TEL --> VOICE
  VOICE --> API
  API --> PG
  API --> REDIS
  WORKER --> PG
  WORKER --> REDIS
  BEAT --> REDIS
  N8N --> API
  API --> OBJ
  API --> MSG
  API --> PAY
  WEB --> API
  API --> OBS
  VOICE --> OBS
  WORKER --> OBS
```

## 33.3 Local, CI, Preview, and Pre-revenue public

- **Local:** synthetic data, Compose dependencies, and deterministic provider
  simulators; ₹0 incremental recurring provider spend by default.
- **CI:** ephemeral synthetic services, bounded artifacts, pinned toolchains,
  and no production credentials.
- **Preview:** synthetic data only, no production secrets, no guest data, no
  hotel-operational data, and prompt destruction after review.
- **Pre-revenue public:** public marketing plus a separately scoped,
  consented-business-lead intake. It must never receive guest or
  hotel-operational data and must have encryption, abuse controls,
  retention/deletion, monitoring, export/backup, a hard spend cap, and a manual
  fallback.

## 33.4 Customer-funded staging

Customer-funded staging starts only after every Stage D prerequisite in Section
40 passes. It is production-like but uses approved test data only:

- Immutable builds and controlled migrations.
- Runtime secret injection with environment separation.
- Managed PostgreSQL with automated backup and point-in-time recovery.
- Redis for non-authoritative coordination.
- Private object storage.
- Structured logs, metrics, traces, alerts, quotas, and cost budgets.
- Tested rollback, restore, degraded-operation, incident, and
  credential-compromise procedures.

## 33.5 Paid supervised pilot — one hotel

The first paid pilot may use compact compatible compute only after measured
capacity, monitoring, rollback, backup, and manual fallback pass. One modular
backend/API/web deployment, Celery worker, and Celery Beat may share initial
compute where trust boundaries remain enforceable.

The logical `stayza.ai`, `app.stayza.ai`, `admin.stayza.ai`, `api.stayza.ai`,
`hooks.stayza.ai`, and `voice.stayza.ai` boundaries remain mandatory. Cookie,
audience, webhook, database, credential, and tenant boundaries remain
mandatory. The voice worker must be independently controllable before real
calls. Managed backup/PITR, private storage, monitoring, cost/usage caps,
restore evidence, and rollback remain mandatory.

Do not place the only live database on an unbacked single VPS. n8n is not a
first-pilot prerequisite and follows Section 26.6.

## 33.6 Five-hotel stage

After Milestone 19 accepts expansion to at most five active hotels:

- Size API and voice capacity from measured load.
- Preserve at least 20 concurrent synthetic voice-session evidence.
- Add provider fallback only when reliability, contract, or revenue evidence
  requires it.
- Maintain cost/quota alerts, support coverage, restore tests, and voice
  utilization below the accepted forecast limit.

## 33.7 Ten-hotel stage

After Milestone 20 accepts expansion to at most ten active hotels, add only from
measured need:

- Multiple API and voice instances.
- Load balancing or autoscaling.
- Stronger database performance/recovery controls and connection pooling.
- Formal SLO reporting, incident ownership, customer-success process, and
  capacity forecasts.
- n8n queue mode only when measured execution volume, reliability, or isolation
  requires it.

## 33.8 Twenty-hotel stage

After Milestone 21 accepts expansion to at most twenty active hotels:

- Autoscaling and connection-pooling evidence.
- Stronger disaster recovery and regular restore/load tests.
- Cost-aware routing that never weakens safety or quality gates.
- Formal status communication and customer-success capacity.
- Stable retention, contribution, onboarding, support, and reliability
  evidence.

## 33.9 Region selection

Prefer India or nearby low-latency regions where all required services and data terms permit.

Measure:

- Telephony to voice transport
- STT
- LLM
- TTS
- Internal tool call
- End-to-end first audio

Do not select a region solely by price.

## 33.10 Container and service requirements

Images/services:

- marketing web
- hotel/admin web
- API modular monolith
- voice worker
- Celery worker
- Celery Beat
- phased n8n deployment when approved
- migration job

Use:

- Non-root users
- Read-only filesystem where practical
- Health/readiness checks
- Resource limits
- Immutable image tags
- Graceful shutdown
- Secret injection at runtime

---

# 34. OBSERVABILITY, RELIABILITY, BACKUPS, AND DISASTER RECOVERY

## 34.1 Logs

Structured logs include:

- Request ID
- Trace ID
- Organization/property reference
- Service
- Event
- Provider
- Latency
- Outcome
- Error category

Do not log raw secrets, full document numbers, payment credentials, or unrestricted transcripts.

## 34.2 Metrics

Track:

- HTTP latency/error
- Database latency/locks/connections
- Queue depth and job failure
- Voice sessions and concurrency
- STT/LLM/TTS latency
- Time to first audio
- Barge-in responsiveness
- Transfer success
- Provider error/quota
- Booking and payment success
- Reconciliation mismatch
- Hold expiry
- Webhook retry
- n8n failure
- Cost per call and booking

## 34.3 Tracing

Use OpenTelemetry-compatible traces across:

- Telephony session
- Voice stages
- Tool calls
- API
- Database
- Provider
- Message delivery

Trace attributes must avoid unredacted PII.

## 34.4 Alerts

Critical examples:

- Payment webhook failure spike
- Allocation/exclusion violation
- Database unavailable
- Voice or telephony outage
- Cross-tenant access attempt
- Backup failure
- Call failure spike
- Transfer failure spike
- Cost/quota anomaly
- Outbox backlog

## 34.5 Backups

- Automated encrypted database backups
- Point-in-time recovery
- Separate failure domain/account where practical
- Object versioning/lifecycle rules
- n8n workflow export
- Configuration and infrastructure backups
- Secret recovery procedure
- Scheduled restore tests

## 34.6 Internal reliability objectives

Initial internal targets:

- Core transactional API availability: 99.9% monthly
- Hotel dashboard availability: 99.5% monthly
- Voice answering path availability: 99.5% monthly, including approved fallback
- Confirmed allocation overlap: zero
- Recovery Point Objective: 15 minutes or better for transactional data
- Recovery Time Objective: 4 hours or better for a regional/service disaster in the initial stage

These are engineering objectives, not public contractual SLAs until StayZa has the operational team and contracts to support them.

## 34.7 Degraded operation

When a non-critical service fails:

- Preserve bookings and payments.
- Queue notifications.
- Show a clear degraded status.
- Allow manual hotel operation.
- Reconcile later.

When voice fails:

- Transfer, overflow, WhatsApp, or callback according to property configuration.

---

# 35. PRICING, BILLING, USAGE METERING, AND UNIT ECONOMICS

All prices are configurable launch hypotheses and exclude applicable GST.

Eligible funding is cleared, spendable cash net of GST liability, collection
fees, expected credits or refunds, and refundable obligations. Before live
guest traffic, it must cover setup charges plus 125% of the P90 30-day
incremental-cost forecast, including providers, infrastructure, messaging,
storage, native review and test callers, required legal/commercial work, and
incremental support.

Stage D also requires one executed paid-pilot order with cleared eligible
funding, a hard minute cap, and no uncapped founder liability. Every paid
activation has a named owner, INR cap, expiry date, quota alert, and shutoff or
fallback rule.

## 35.1 Public plan baseline

| Plan | Monthly price | AI minutes | Rooms | Staff users | Concurrent AI calls | Analytics history |
|---|---:|---:|---:|---:|---:|---:|
| Essential | ₹4,999 | 300 | 30 | 5 | 1 | 90 days |
| Growth | ₹9,999 | 700 | 100 | 15 | 2 | 12 months |
| Professional | ₹19,999 | 1,500 | 250 | 40 | 4 | 24 months |
| Enterprise | Custom | Custom | Custom | Custom | Custom | Custom |

All paid plans include the complete core Front Desk feature set. Limits must be enforced through configuration, not scattered conditionals.

## 35.2 Founding Hotel Pilot

Baseline:

- ₹4,999
- One property
- 150 live AI minutes
- 14-day supervised pilot
- Guided onboarding
- Staff training
- Performance report
- Credit treatment governed by the active sales offer

No free production traffic. Synthetic demos may be free.

This 14-day, one-property Milestone 17 pilot is separate from the Milestone 18
two-to-three-hotel validation cohort. Milestone 18 accumulates 500–1,000 funded
live minutes through included minutes, paid overage, or revenue-funded
evaluation capacity; no unfunded production usage is assumed.

## 35.3 Overage baseline

Configurable:

- Essential: ₹16/min
- Growth: ₹15/min
- Professional: ₹14/min

Review after real provider quotations and 500–1,000 pilot minutes.

## 35.4 Usage alerts and exhaustion behavior

Alerts:

- 70%
- 85%
- 100%

Property choice:

- Continue with overage
- Buy top-up
- Upgrade
- Overflow-only
- Route calls to staff

Never terminate an active call because a plan allowance is exhausted. Apply policy to the next new call/session.

## 35.5 Usage metering

Immutable granular records:

- Connected telephony seconds
- AI session seconds
- STT seconds
- TTS characters/audio
- LLM input/output tokens
- Recording
- WhatsApp category/message
- SMS
- Storage
- Provider retries where chargeable

Daily rollups support billing and dashboards. Provider invoices must be reconcilable to StayZa usage.

## 35.6 Data retention by plan

Baseline product defaults:

- Essential: transcript/analytics access up to 90 days; raw recording disabled or short-retained
- Growth: analytics up to 12 months; recording retention configurable within approved cap
- Professional: analytics up to 24 months; higher approved recording cap
- Enterprise: contract and compliance based

Security and legal limits override commercial retention promises.

## 35.7 Pass-through and third-party costs

Clearly disclose where applicable:

- Meta/BSP messaging charges
- Payment-gateway fees
- Additional phone numbers
- Custom integrations
- Premium voice/provider features
- High-retention storage

Do not create surprise charges.

## 35.8 Configurable launch-partner offers

Launch Partner pricing, bonus minutes, assisted onboarding, and price protection must be versioned commercial offers. Do not hard-code them into the core plan model.

## 35.9 Unit economics

For a property and period:

```text
recognized subscription revenue
+ overage and top-up revenue
- telephony cost
- STT cost
- TTS cost
- LLM cost
- messaging cost
- infrastructure allocation
- payment collection cost
- support allocation
= contribution
```

Contribution is not net profit. Salaries, marketing, legal, development, tax, and company overhead remain separate.

Review pricing after:

- Provider quotation
- 500–1,000 real pilot minutes
- Average call duration
- WhatsApp completion
- Booking conversion
- Support load
- Failure/retry cost
- Infrastructure cost

---

# 36. TESTING STRATEGY

## 36.1 Test pyramid

- Unit
- Domain/service
- Repository/integration
- API
- Provider contract
- End-to-end
- Voice flow
- Load
- Security
- Accessibility
- Visual regression
- Backup/restore

## 36.2 Critical booking tests

- Two customers request last room simultaneously
- Hold expires while payment is in progress
- Duplicate webhook
- Payment arrives after hold expiry
- Staff manual booking conflicts
- Room moved
- Extension conflicts with next booking
- Cancellation
- No-show
- Timezone/date boundary
- DST-safe even though India does not use DST
- Property data isolation

## 36.3 Voice tests

- Language detection
- Code switching
- Barge-in
- Silence
- Date ambiguity
- Number ambiguity
- Names
- Noise
- Provider timeout
- LLM timeout
- TTS failure
- Transfer failure
- Prompt injection
- Unknown policy
- No availability
- Repeated clarification

## 36.4 Payment tests

- Invalid signature
- Duplicate event
- Wrong amount
- Wrong currency
- Unknown reference
- Successful payment
- Failed payment
- Refund
- Reconciliation mismatch

## 36.5 Accessibility

- Keyboard
- Screen reader semantics
- Focus
- Contrast
- 200% zoom
- Reduced motion
- Touch targets
- Error suggestions
- Mobile forms
- Long translations

## 36.6 Load

Test:

- 20 concurrent calls
- Dashboard requests
- Outbox throughput
- n8n queue
- Webhook spike
- Room-map SSE clients
- Database locks
- Worker recovery

---

# 37. REPOSITORY AND CODEBASE STRUCTURE

Use a monorepo with one modular Python backend service package reused by API, worker, and scheduler entry points. Do not duplicate domain code under both `services/api` and `backend`.

```text
stayza/
├── AGENTS.md
├── README.md
├── Makefile
├── compose.yaml
├── .env.example
├── pnpm-workspace.yaml
├── package.json
├── pyproject.toml
├── apps/
│   ├── marketing-web/
│   ├── hotel-web/
│   └── admin-web/
├── services/
│   ├── backend/
│   │   ├── src/stayza/
│   │   │   ├── main.py
│   │   │   ├── common/
│   │   │   ├── auth/
│   │   │   ├── tenancy/
│   │   │   ├── properties/
│   │   │   ├── rooms/
│   │   │   ├── rates/
│   │   │   ├── policies/
│   │   │   ├── guests/
│   │   │   ├── bookings/
│   │   │   ├── payments/
│   │   │   ├── calls/
│   │   │   ├── messaging/
│   │   │   ├── automations/
│   │   │   ├── analytics/
│   │   │   ├── billing/
│   │   │   ├── support/
│   │   │   └── audit/
│   │   └── tests/
│   ├── voice-agent/
│   │   ├── src/stayza_voice/
│   │   │   ├── runtime/
│   │   │   ├── flows/
│   │   │   ├── providers/
│   │   │   ├── tools/
│   │   │   ├── prompts/
│   │   │   └── telemetry/
│   │   ├── evals/
│   │   ├── datasets/
│   │   └── tests/
│   ├── worker/
│   │   └── entrypoint.py
│   └── scheduler/
│       └── entrypoint.py
├── packages/
│   ├── ui/
│   ├── brand/
│   ├── api-client/
│   ├── config/
│   ├── eslint-config/
│   └── typescript-config/
├── n8n/
│   ├── workflows/
│   ├── fixtures/
│   └── README.md
├── infra/
│   ├── docker/
│   ├── terraform/
│   ├── cloudflare/
│   ├── monitoring/
│   └── runbooks/
├── tests/
│   ├── e2e/
│   ├── load/
│   └── security/
└── docs/
    ├── source-of-truth/
    ├── decisions/
    ├── implementation/
    ├── api/
    ├── product/
    ├── design/
    └── runbooks/
```

`services/worker` and `services/scheduler` import the same `stayza` backend package. They are deployment entry points, not separate copies of domain logic.

Every domain module follows a consistent internal shape:

- `domain`
- `application`
- `infrastructure`
- `api`
- `tests`

Keep files focused. Avoid giant `main.py`, route files containing business logic, and shared “utils” dumping grounds.

---

# 38. ENGINEERING STANDARDS AND DEVELOPER WORKFLOW

## 38.1 Languages

- TypeScript strict mode
- Python type checking
- SQL migrations
- JSON schemas where appropriate

## 38.2 Tools

- pnpm
- uv for Python
- Ruff
- MyPy or Pyright
- ESLint
- Prettier
- pytest
- Vitest
- Playwright
- Alembic
- Docker

## 38.3 TDD rule

For every critical domain rule:

1. Write failing test.
2. Run and verify failure.
3. Implement minimal code.
4. Run and verify pass.
5. Refactor.
6. Run full relevant suite.
7. Commit.

## 38.4 Commit style

Examples:

- `feat(bookings): add transactional room holds`
- `fix(payments): make gateway webhook idempotent`
- `test(voice): add Hindi date confirmation cases`
- `docs(architecture): record n8n safety boundary`

## 38.5 Code review checklist

- Tenant filter
- Permission
- Idempotency
- Audit
- Error handling
- Tests
- PII logging
- Provider timeout
- Accessibility
- Mobile behavior
- Migration rollback
- Performance

---

# 39. CI/CD AND ENVIRONMENT PROMOTION

## 39.1 Environments

- **Local:** synthetic data and deterministic simulators.
- **CI:** ephemeral synthetic services and bounded artifacts.
- **Preview:** synthetic data only; no production secrets, guest data, or
  hotel-operational data; destroy promptly after review.
- **Pre-revenue public:** public marketing and separately scoped, consented
  business-contact lead intake only; no guest or hotel-operational data.
- **Customer-funded staging:** production-like controls with approved test data
  only, created after the Stage D funding/legal/inventory gate.
- **Paid supervised pilot:** real providers and approved live data only after
  all funding, legal, inventory-authority, provider-slice, security, quality,
  and responsible-human gates pass.
- **Revenue scale:** capped expansion to one, two-to-three, five, ten, and
  twenty hotels through accepted Milestones 17–21.

Never test new provider configuration directly in production.

## 39.2 CI checks

- Format
- Lint
- Type check
- Unit tests
- Integration tests
- Migration check
- Frontend tests
- Accessibility smoke
- Build
- Container scan
- Dependency scan
- Secret scan

## 39.3 Deployment

- Build immutable images.
- Apply migrations as controlled job.
- Deploy API/web/worker.
- Run smoke tests.
- Promote only independently accepted provider slices and launch profiles.
- Monitor.
- Roll back if needed.

Preview and pre-revenue public environments must never receive production
secrets or guest/hotel-operational data. Customer-funded staging must not be
treated as permission for real guest data. Paid pilot promotion requires both
`HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE`.

## 39.4 Feature flags

Use flags for:

- Language
- Provider
- Document upload
- Pre-check-in
- Group booking
- Advanced analytics
- New voice
- New flow
- New UI

---

# 40. DETAILED DEVELOPMENT ROADMAP

This is the sole authoritative M0–M22 product and delivery sequence. Milestones
are dependency- and gate-driven; a later milestone may proceed only when its
named dependencies and external decisions are current. Parallel work is allowed
only where the dependency graph permits it.

## Stage A — Close and preserve the foundation

## Milestone 0 — Repository, source of truth, and local platform

Status: accepted.

Preserve the accepted contract, implementation plan, commits, evidence, and
acceptance record unchanged. This roadmap revision does not rewrite Milestone 0
history.

## Milestone 1 — Authentication, tenancy, and RBAC

Dependency: accepted Milestone 0.

Status: accepted on 29 July 2026.

Preserve the implementation plan, commits, code, evidence, and acceptance
record. Acceptance evidence includes:

- The project owner's exact statement `i accept milestone 1`.
- In direct response to the requested local visual/manual review and keyboard,
  200% zoom, and screen-reader checks, the exact owner statement
  `i accept it and i tested it also` for tested tree
  `7109425dc341c6e6ce3e3057ebe8809080961902`.
- Accepted `HUM-M1-ACCESSIBILITY`, without inferring route-level observations,
  browser/device details, or assistive-technology versions not supplied by the
  responsible human.

Before any merge or release:

- Resolve the stacked-branch integration baseline without rewriting accepted
  history.

Milestone 1 acceptance satisfies the Milestone 2 dependency. It does not accept
Milestone 2, authorize merge or deployment, or close Milestone 2 commercial,
human, legal, operational, field-performance, or release gates.

## Stage B — Pre-revenue demand validation and transactional truth

## Milestone 2 — Founding-hotel discovery and lean public experience

Dependency: accepted Milestone 1 and current `HUM-M1-ACCESSIBILITY`.

Build:

- Lean public marketing routes, public login boundary, and official brand/theme
  treatment.
- Clearly labeled synthetic call-to-booking demonstration.
- Demo and Founding Hotel application forms.
- Pricing route with current numeric prices labeled hypotheses.
- Secure StayZa-backend business-lead intake plus internal/manual task path;
  n8n is not required.
- Consent-aware analytics, SEO, accessibility, low-bandwidth performance, and
  compliant lead-data controls.
- Customer-discovery evidence and provider/commercial feasibility register.

Acceptance:

- `COM-M2-ICP`: 15–20 owner/manager interviews, 5–8 front-desk observations,
  sanitized baseline data from at least five candidates, selected wedge,
  geography, language pair, buyer, champion, disqualifiers, competitor/current
  alternative, and baseline method.
- `COM-M2-LOI`: three signed same-wedge LOIs, including at least two properties
  pilotable without a new complex inventory integration.
- No fake claims, guest data, hotel-operational data, unsupported brand
  derivative, or unapproved pricing change.

Both commercial gates block Milestone 2 acceptance. They also block full
Milestone 3 implementation and acceptance. Accepted `CR-0004` permits only its
bounded preparation exception after the change record reaches `Implemented`;
it does not close either commercial gate or authorize Milestone 4.

## Milestone 3 — Property and commercial configuration

Dependency: accepted Milestone 2 for full implementation and acceptance. After
`CR-0004` reaches `Implemented`, its bounded, synthetic-only preparation lane
may run before Milestone 2 acceptance under the exact exclusions above.

Build organizations/properties connected to Milestone 1 security, buildings,
floors, room types, rooms, amenities, meal plans, taxes, policies, knowledge,
property-local time, bulk room generation, autosave, validation, versions,
audit, and tenant isolation.

Preparation evidence is recorded separately as
`EVID-M03-PREP-SYNTHETIC-CONFIGURATION` and cannot satisfy Milestone 2 or
Milestone 3 acceptance evidence by itself.

Controlled import remains disabled until
`QG-M03-IMPORT-MALWARE-SAFETY` passes with
`EVID-M03-IMPORT-MALWARE-SAFETY`. The comparator is `all` with
required-evidence semantics; no new numeric upload limit is authorized.

Acceptance:

- Configuration, validation, audit, permission, tenant, timezone, and safe
  import evidence passes.
- Provider credentials, test calls, WhatsApp activation, payment activation,
  and final go-live readiness are not exit criteria.

## Milestone 4 — Availability and quotation truth

Dependency: accepted Milestone 3.

Build:

- Room conditions and time-bound blocks.
- Rate plans, date rules, taxes, and policy evaluation.
- Deterministic availability search and versioned quotation.
- Inventory-authority mode, reconciliation interval, responsible person,
  stale-data behavior, and emergency stop per property.

Tests:

- Capacity, policy, rate, tax, unavailable-room, condition, timezone,
  stale-inventory, and cross-tenant behavior.

## Milestone 5 — Holds, reservations, outbox, and workers

Dependency: accepted Milestone 4.

Build:

- Enquiries, quotes, holds, expiry, approval, reservations, manual
  confirmation, cancellation intake, no-show, check-in, checkout, room movement,
  and audited repair commands.
- PostgreSQL exclusion and concurrency protection.
- Idempotent commands and transactional outbox.
- Celery worker and scheduler entry points using the shared backend domain
  package.

Tests:

- Last-room concurrency, overlap prevention, expiry, idempotency,
  state-transition denial, outbox recovery, degraded operation, and tenant
  isolation.

## Stage C — Integrated synthetic digital journey

## Milestone 6 — Guided onboarding and essential hotel workspace

Dependency: accepted Milestone 5.

Build:

- Guided configuration progress and readiness states.
- Today/front-desk overview.
- One primary room-status view selected through usability evidence.
- Bookings, guests, holds, pending approvals, handoffs, payments, and urgent
  mobile actions.
- Essential internal-admin review and change-request workflow.
- SSE only where measured user value requires it.

Acceptance:

- Mobile, slow-network, accessibility, permission, degraded, and recovery
  evidence.
- Calendar/list/timeline variants remain deferred unless usability evidence
  demonstrates a distinct need.
- Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark remain mandatory.

## Milestone 7 — Guest payment and mobile booking

Dependency: accepted Milestone 5.

Build:

- `PropertyPaymentProvider` and deterministic simulator.
- Payment intent/link, signed webhook contract, idempotency,
  amount/currency/property validation, reconciliation, expiry, conflict
  handling, invoice records, and refund-request workflow.
- Mobile-first booking review, policy acceptance, guest name, change-details,
  staff-help, payment-pending, failure, resume, duplicate-tap, slow-network,
  and no-WhatsApp paths.

Acceptance:

- Guest room revenue uses property-owned merchant accounts.
- Payment screenshots never confirm payment.
- `EVID-M07-WEBHOOK-SECURITY-SIMULATOR` passes for the simulator contract.
- Duplicate, wrong-amount, wrong-property, replay, timeout, and reconciliation
  paths are safe and auditable.

## Milestone 8 — Messaging and WhatsApp continuation

Dependency: accepted Milestone 7.

Build:

- `WhatsAppProvider`, email, and SMS interfaces with deterministic simulators.
- Template catalog, localization, consent, opt-out, delivery status, retry,
  duplicate prevention, and retention controls.
- Booking card, payment continuation, confirmation, callback, human handoff,
  and critical fallback messages.

Acceptance:

- Provider timeouts, duplicate messages, consent, opt-out, fallback, and
  tenant-isolation evidence.
- Commercial WhatsApp verification and template approval remain external
  work; they create no recurring spend before the funding gate.

## Milestone 9 — Synthetic voice foundation and evaluation system

Dependencies: accepted Milestones 4, 5, and 8.

Build:

- Pipecat and Pipecat Flows runtime boundaries.
- Telephony transport, STT, TTS, and LLM interfaces.
- Typed/authenticated internal tools, session state, VAD, interruption,
  clarification, maximum-attempt behavior, fallback, and call evidence.
- Versioned synthetic and recorded-audio evaluation harness.
- `en-IN` and `hi-IN`/Hinglish datasets and native-review workflow.
- Synthetic tariffs, quota exhaustion, timeouts, latency, partial failure, and
  circuit-state scenarios.

Acceptance:

- Simulator contract tests and `EVID-M09-PROMPT-TOOL-REGRESSION` pass.
- Free/credit-backed results are non-binding feasibility only.
- Unavailable paid candidates remain external gates and do not block Milestone
  9.
- Sarvam may be listed only as an optional challenger; no provider is selected.

## Milestone 10 — Usage, cost, plans, and platform-billing foundation

Dependencies: accepted Milestones 7, 8, and 9.

Build:

- Immutable usage records for telephony, STT, LLM, TTS, messaging, storage,
  retries, and infrastructure allocation.
- Per-property/per-provider cost attribution.
- Quotas and 70/85/100-percent alerts, active-call protection, and next-session
  enforcement.
- Plan and commercial-offer configuration.
- `PlatformBillingProvider` simulator and records separate from guest payments.
- Contribution calculation and provider-invoice reconciliation contracts.

Basic adapter metering is introduced with each adapter; this milestone
aggregates it and must not postpone measurement until paid use.

## Stage D — Customer-funded staging and real provider validation

Stage D begins only when all of the following are true:

- At least one paid pilot order or agreement is executed and funds have cleared.
- The pilot fee may initially be collected through an approved StayZa-owned bank-transfer, UPI, invoice, or payment-link process with verified settlement, GST treatment, reconciliation, refund or credit terms, and audit evidence. Hotel merchant credentials never collect StayZa fees. Automated recurring platform billing is not a prerequisite for proving cleared funds.
- Two additional qualified design-partner candidates remain available.
- The inventory-authority arrangement is signed.
- Dated provider eligibility, pricing, quota, data-use, retention, regional, support, and exit information is recorded.
- Eligible funding meets the setup-plus-125%-of-P90 rule in Section 2.1.
- The pilot has a hard minute cap and no uncapped founder liability.
- Legal and responsible-human review covers privacy, recording, terms, invoicing/GST, support hours, cancellation, and refund handling.

For this Bible, the Section 2.1 funding reference above is implemented by the
eligible-funding definition and setup-plus-125%-of-P90 rule in Sections 22.9
and 35.

## Milestone 11 — Staging, deployment, reliability, and cost controls

Dependencies: accepted Milestones 5–10, current `COM-D-FUNDS`,
`LEGAL-D-ACTIVATION`, two additional qualified design-partner candidates, and
a signed inventory-authority arrangement.

Build:

- Production-like customer-funded staging with approved test data only.
- Immutable builds, controlled migrations, runtime secret injection, and
  environment separation.
- Managed PostgreSQL backup/PITR, non-authoritative Redis, private storage,
  logs, metrics, traces, alerts, quotas, and cost budgets.
- Tested rollback, restore, degraded operation, incident, credential
  compromise, and manual fallback.
- Compact first-pilot compute where logical boundaries remain intact, with an
  independently controllable voice worker before real concurrency.

## Milestone 12 — One real provider vertical slice

Dependencies: accepted Milestones 7–11 and the applicable provider-slice gates.

Integrate and accept independently:

- `PROVIDER-D-ELIGIBILITY:telephony-transfer`
- `PROVIDER-D-ELIGIBILITY:streaming-stt`
- `PROVIDER-D-ELIGIBILITY:exact-id-llm`
- `PROVIDER-D-ELIGIBILITY:streaming-tts`
- `PROVIDER-D-ELIGIBILITY:whatsapp`
- `PROVIDER-D-ELIGIBILITY:property-payment`

Each slice has its own eligibility, credentials/KYC, commercial/data/quota/
region/support/payment-method/exit terms, spend cap, contract tests, evidence,
and rollback. Pilot readiness additionally requires verified property-owned
merchant setup, WhatsApp approval, telephony number/routing, and a tested staff
transfer destination.

Required security evidence includes
`EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` for applicable webhook slices and
`EVID-M12-LLM-PROVIDER-ACTIVATION` for the exact-ID LLM slice. No provider is
selected by documentation alone, and a secondary paid provider is required
only when reliability or signed-customer evidence funds it.

## Milestone 13 — Pilot-language telephone-quality release

Dependency: accepted Milestone 12.

Run final release evaluation through the funded selected telephony route using
8 kHz audio, noise, accents, code mixing, dates, prices, names, interruption,
weak networks, and transfer behavior. Define `en-IN`, `hi-IN`, and approved
Hinglish strata explicitly. Each profile passes and activates independently;
Telugu, Marathi, and Malayalam remain disabled.

## Milestone 14 — Insights, billing UI, and operational administration

Dependencies: accepted Milestones 6, 10, and 13.

Build call, booking, conversion, quality, cost, provider-health, usage-balance,
threshold, invoice, pilot/plan, and commercial-offer views plus internal
go-live review, flags, incident/support access, audit search, and cost review.
Recurring checkout, top-ups, and complex self-service upgrades wait for pricing
and onboarding repeatability evidence.

## Milestone 15 — Minimal safe n8n automation

Dependencies: accepted Milestones 5, 8, and 11 plus
`LEGAL-M15-N8N-LICENSE`.

Deploy a minimal justified topology after license, demand, and funding evidence.
Use signed sanitized events and approved StayZa-owned credentials. Automate
only proven communication/internal-operation workflows. Booking, availability,
payment, refund, permission, and live-call decisions remain outside n8n.
`EVID-M15-N8N-HARDENING` is required. Queue mode waits for measured need.

## Stage E — Production assurance and controlled hotel rollout

## Milestone 16 — Integrated production-readiness review

Dependencies: accepted Milestones 11–15.

This independent assurance gate requires threat/abuse, tenant/authorization,
dependency, secret, SAST, DAST, API, container, IaC, webhook, SSRF, replay,
prompt/tool leakage, quota abuse, insider, supply-chain, n8n tampering,
telemetry, backup, migration, restore, RPO/RTO, accessibility, low-cost Android,
slow-network, legal/privacy/provider, rollback, emergency-pause, manual
operation, support, and incident evidence.

It also requires at least 20 concurrent synthetic voice sessions and the named
Milestone 16 evidence set in Section 44. Milestone 16 does not itself authorize
go-live.

## Milestone 17 — One-hotel paid supervised pilot

Dependency: accepted Milestone 16 plus current
`HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE`.

Run one paid property for 14 days with up to the currently documented 150
included live AI minutes unless a separately approved commercial offer changes
that cap. Progress from staff test calls to shadow/after-hours handling to
supervised guest calls.

Automatic normal bookings are allowed only after safety gates remain green and
only under inventory-authority arrangements 1, 2, or 4. Arrangement 3 remains
staff-approved for every confirmation. Review every early call and retain
immediate property, language, provider, and global pause paths.

## Milestone 18 — Two-to-three-hotel commercial validation

Dependency: accepted Milestone 17.

Expand within the same validated wedge and accumulate 500–1,000 funded live
minutes across the cohort. Require:

- Safety and voice gates remain satisfied.
- Non-negative per-property contribution at the approved expected-usage
  percentile using Section 35's canonical formula.
- At least two renewals, second paid cycles, or equivalent continuation orders.
- Average staff satisfaction of at least 4/5 with every material complaint
  dispositioned.
- Measured onboarding, support, failures, booking attribution, and provider
  costs.
- Explicit go, revise, or stop decisions for pricing, provider route, inventory
  model, and support offer.

## Milestone 19 — Five-hotel readiness gate

Dependency: accepted Milestone 18.

This gate alone raises the cap from at most three to at most five active hotels.
Require two consecutive green weeks, no unresolved critical security/booking/
payment/tenant issue, forecast voice utilization below 60% after the next
property, documented support/fallback, and positive projected contribution.

## Milestone 20 — Ten-hotel readiness gate

Dependency: accepted Milestone 19.

This gate alone raises the cap from five to at most ten active hotels. Add
multiple instances, stronger database/recovery controls, formal SLO/incident/
customer-success processes, capacity forecasts, or a second provider only when
measured evidence requires them.

## Milestone 21 — Twenty-hotel readiness gate

Dependency: accepted Milestone 20.

This gate alone raises the cap from ten to at most twenty active hotels. Require
autoscaling/connection-pooling evidence, stronger DR and restore/load tests,
safe cost-aware routing, formal status/customer-success capacity, and stable
retention, contribution, onboarding, support, and reliability evidence.

Before each Milestone 19–21 decision, freeze the minimum sample and numeric
safety, retention, contribution, onboarding-time, support-load, reliability,
and capacity thresholds. No hotel activates above the current accepted cap.

## Stage F — Full product vision

## Milestone 22 — Future-module portfolio gate

Dependency: accepted Milestone 21.

Select one future module at a time through:

1. Discovery and willingness-to-pay evidence.
2. Explicit scope and non-goals.
3. Architecture and security review.
4. Simulator-based vertical slice.
5. Funded provider/infrastructure gate.
6. Paid supervised pilot.
7. Evidence-controlled scale.

Minimal PMS/OTA work may move earlier only when required to preserve truthful
inventory for the selected wedge. It does not authorize a broad integration
marketplace.

## Dependency and external-gate model

```text
M0 accepted
  -> M1 implemented -> M1 human acceptance/integration gate
       -> M2 discovery and demand gate
       -> M3 full property configuration and acceptance
            -> M4 availability and quotation
                 -> M5 holds and reservations
                      -> M6 hotel workspace
                      -> M7 guest payment and mobile booking
                           -> M8 messaging continuation
M4 + M5 + M8 -> M9 synthetic voice and evaluation
M7 + M8 + M9 -> M10 usage, cost, and platform billing
Stage D commercial, legal, provider, and cleared-funds gate + M5-M10 -> M11 staging and reliability
M7-M11 -> M12 real provider vertical slice
M12 -> M13 telephone-quality language release
M6 + M10 + M13 -> M14 insights and billing UI
M5 + M8 + M11 -> M15 safe automation
M11-M15 -> M16 production readiness
M16 -> M17 -> M18 -> M19 -> M20 -> M21 -> M22

Implemented CR-0004 may branch from accepted M1 into bounded synthetic M3
preparation while M2 field evidence remains open. It rejoins the normal path
only after accepted M2 and field reconciliation, and it has no edge to M4.
```

Commercial, legal, provider, native-review, and responsible-human decisions are
first-class dependencies with owners, due dates or milestone-entry boundaries,
evidence references, expiry/revalidation triggers, and concrete rollback or
blocked-state consequences. The stable parent IDs are
`HUM-M1-ACCESSIBILITY`, `COM-M2-ICP`, `COM-M2-LOI`, `CR-0004`, `COM-D-FUNDS`,
`LEGAL-D-ACTIVATION`, `PROVIDER-D-ELIGIBILITY`,
`LEGAL-M15-N8N-LICENSE`, `HUM-M16-SECURITY-ACCEPTANCE`, and
`HUM-M16-GO-LIVE`.

---

# 41. PILOT, GO-LIVE, AND CUSTOMER SUCCESS

## 41.1 Inventory authority

Every pilot property must sign and test exactly one scoped arrangement:

1. StayZa is the booking inventory authority for the scoped rooms and channels.
2. The hotel assigns an exclusive StayZa allotment that external channels
   cannot consume.
3. Every booking remains supervised until staff reconcile external inventory
   before confirmation.
4. A required external inventory integration is implemented and validated
   before activation.

Record the arrangement, reconciliation interval, responsible person,
stale-inventory behavior, and emergency-stop rule per property.
Automatic reservation confirmation is permitted only under arrangements 1, 2, or 4 after property-specific tests pass.

Arrangement 3 permanently remains `PENDING_APPROVAL` until named staff complete
and audit external-inventory reconciliation for that booking. Generic pilot or
cohort performance cannot remove this restriction.

## 41.2 One-hotel pilot and validation cohort

Milestone 17 is one paid property for 14 days with up to the currently
documented 150 included live AI minutes. It begins with staff test calls,
progresses through shadow/after-hours handling, and then permits supervised
guest calls only after every current gate passes.

Milestone 18 is separate: two-to-three same-wedge hotels and 500–1,000
cumulative funded live minutes. The first pilot is not a 30-day pilot and its
150-minute cap must not be conflated with the cohort evidence.

## 41.3 Success and commercial evidence

Track answer rate, critical-field correctness, booking/WhatsApp completion,
handoff success, voice rating, latency, complaints, cost per minute/booking,
contribution, onboarding/support time, provider cost, renewal/continuation, and
staff satisfaction. Milestone 18 requires at least two renewals/continuations
and average staff satisfaction of at least 4/5.

## 41.4 Activation caps and frozen gates

- Before Milestone 19: at most three active hotels.
- Milestone 19 acceptance: at most five.
- Milestone 20 acceptance: at most ten.
- Milestone 21 acceptance: at most twenty.

Before every expansion gate, freeze the minimum sample and numeric safety,
retention, contribution, onboarding-time, support-load, reliability, and
capacity thresholds. An unset required threshold blocks expansion.

## 41.5 Stop and rollback rules

Immediately pause the affected property, language, provider, or global system
for a wrong confirmed booking, overlap, unverified payment confirmation,
tenant/security incident, repeated hallucination, stale inventory, transfer
silent loss, unacceptable latency/voice quality, provider outage without safe
fallback, exceeded budget/quota, or support overload.

Rollback returns the affected path to staff approval, callback, WhatsApp,
simulator, previous accepted provider/flow, or full pause without changing
booking/payment truth. Each property retains an emergency-pause owner and
tested manual operating path.

## 41.6 Training

Staff training covers dashboard/room states, bookings, handoff, payments, AI
limits, inventory reconciliation, manual fallback, support, and every
property/language/provider/global emergency pause.

---

# 42. POST-MVP AND LONG-TERM PLATFORM ROADMAP

Milestone 22 is the future-module portfolio gate. Select one module at a time
using paid-customer evidence and repeat discovery/willingness-to-pay, explicit
scope/non-goals, architecture/security review, simulator vertical slice,
funding gate, paid supervised pilot, and evidence-controlled scale.

## 42.1 Front Desk extensions

- Digital pre-check-in
- Group booking
- Corporate booking
- Returning guest preferences
- Extension automation
- Advanced late arrival
- PMS
- OTA
- Revenue management recommendations

Minimal PMS/OTA integration may move earlier than other future work only when
required to preserve truthful inventory for the selected customer wedge. That
exception does not authorize a broad integration marketplace.

## 42.2 In-Hotel Management AI

Separate module:

- Guest requests
- Housekeeping
- Maintenance
- F&B
- Staff tasks
- SLA tracking

## 42.3 Shared platform

All agents share:

- Organization
- Property
- Room
- Guest
- Reservation
- Staff
- Event system
- Permissions
- Notifications

Agents communicate through structured events and APIs, not free-form agent conversations.

---

# 43. RISKS AND MITIGATIONS

## Voice accuracy

Mitigation:

- Per-language benchmark
- Confirmation
- Keyterms
- Fallback
- WhatsApp
- Human handoff

## Hallucination

Mitigation:

- Pipecat Flows
- Typed tools
- Deterministic services
- No web
- Unknown response
- Tests

## Double booking

Mitigation:

- DB exclusion
- Transaction
- Holds
- Idempotency
- Concurrency tests

## Provider lock-in

Mitigation:

- Adapters
- Benchmark
- Configuration
- Multiple providers

## No upfront capital

Mitigation:

- Paid pilot before live activation
- Free development with synthetic data
- Customer-funded production
- Cost monitoring

## Low digital literacy

Mitigation:

- Plain language
- Large controls
- Short forms
- icons plus text
- onboarding assistance
- multilingual UI later

## Scope creep

Mitigation:

- Frozen MVP
- Feature flags
- Future modules separate
- Pilot evidence required

## Build before validation

Mitigation:

- `COM-M2-ICP` and `COM-M2-LOI`
- CR-0004 preparation stays configurable, synthetic-only, reversible, and
  blocked until its separately accepted synchronized propagation is
  `Implemented`
- Reconcile every preparation assumption against reviewed field evidence before
  M3 acceptance; disable or migrate contradicted assumptions safely
- Thin pilot-critical vertical slice
- Paid evidence before broad feature expansion
- Stop/revise decisions at every commercial gate

## External inventory mismatch

Mitigation:

- Signed inventory-authority mode
- Stale-data behavior and emergency stop
- Permanent staff approval in reconciliation mode
- Minimal integration moved earlier only when required for truth

## Unfunded or ineligible providers

Mitigation:

- Deterministic simulators
- Slice-specific `PROVIDER-D-ELIGIBILITY`
- Eligible-funding and hard-minute-cap gates
- Disable/rollback on expired terms, quota, or spend

## Unavailable payment method

Mitigation:

- Treat lack of founder card access as a selection constraint
- Keep affected providers simulated
- Allow audited bank transfer, UPI, invoice, or payment-link settlement for
  StayZa pilot fees
- Never use hotel merchant credentials for StayZa fees

## Pre-revenue lead data

Mitigation:

- Consented business-contact fields only
- No guest or hotel-operational data
- Encryption, minimization, abuse controls, retention/deletion, backup/export,
  monitoring, spend cap, and manual fallback

## Support capacity

Mitigation:

- One-hotel supervised start
- Hard minute and hotel caps
- Measured support/onboarding load
- Named coverage and emergency pause
- Block expansion when support thresholds or complaint disposition fail

---

# 44. DEFINITION OF DONE

Definition of done is incremental for every milestone, not deferred to
Milestone 16. Each applicable milestone must include:

- Domain/API/UI or provider slice with deterministic authority preserved.
- Tenant isolation, permission, audit, idempotency, migration, concurrency, and
  rollback evidence.
- Security/privacy threat-model delta, dependency/license review, secret and
  data-boundary review.
- Metering, cost, quota, observability, redaction, alerts, and degraded-state
  behavior.
- Accessibility, mobile, slow-network, loading, empty, denied, recovery, and
  manual-fallback behavior.
- Focused tests, relevant full suites, lint, formatting, strict types, builds,
  scans, and repository evidence.
- Stable evidence IDs with owner, status, review, expiry/revalidation, and
  disable consequence.

Evidence state is `planned`, `verified`, or `stale`. `Planned` means the named
milestone has not yet produced accepted reviewable evidence. `Verified` means
the evidence exists, passed review, and remains current. `Stale` means an
expiry or material change requires revalidation. Missing, rejected, expired, or
stale blocking evidence is not a warning: it disables the affected feature,
provider slice, n8n deployment, release, or Milestone 17 activation.

## 44.1 Controlled-import malware safety

`QG-M03-IMPORT-MALWARE-SAFETY` uses comparator `all` and required-evidence
semantics. Controlled imports remain disabled until reviewed type and size
controls, private quarantine, malware controls, archive/path controls,
formula-injection controls, tenant binding, audit evidence, and safe-deletion
evidence pass. This decision sets no new numeric upload limit.

Primary evidence is `EVID-M03-IMPORT-MALWARE-SAFETY`, owned by Milestone 3.
Milestone 16 must revalidate the boundary through
`EVID-M16-UPLOAD-MALWARE-REVALIDATION` before paid production.

## 44.2 Release and supply-chain assurance

`QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` uses comparator `all` and
required-evidence semantics. It covers applicable dependency, secret, SAST,
DAST, API, container, and IaC checks; CI trust boundaries; SBOM/provenance;
artifact checksum, signature, and attestation verification; webhook, SSRF, and
replay defenses; prompt/tool leakage; n8n hardening; telemetry; backup;
incident/key-rotation readiness; and time-bounded residual risk.

CI and release assurance fail closed. Unavailable required coverage blocks
activation and cannot be recorded as a false pass.

## 44.3 Blocking evidence ownership

| Evidence ID | Owning milestone or slice |
|---|---|
| `EVID-M03-IMPORT-MALWARE-SAFETY` | Milestone 3 |
| `EVID-M07-WEBHOOK-SECURITY-SIMULATOR` | Milestone 7 |
| `EVID-M09-PROMPT-TOOL-REGRESSION` | Milestone 9 |
| `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` | Applicable Milestone 12 slice |
| `EVID-M12-LLM-PROVIDER-ACTIVATION` | Applicable Milestone 12 slice |
| `EVID-M15-N8N-HARDENING` | Milestone 15 |
| `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | Milestone 16 |
| `EVID-M16-DAST-API-SECURITY` | Milestone 16 |
| `EVID-M16-CI-TRUST-BOUNDARY` | Milestone 16 |
| `EVID-M16-UPLOAD-MALWARE-REVALIDATION` | Milestone 16 |
| `EVID-M16-RISK-ACCEPTANCE` | Milestone 16 |

## 44.4 Independent security acceptance

`HUM-M16-SECURITY-ACCEPTANCE` is distinct from `HUM-M16-GO-LIVE`. It requires
an independent security reviewer, evidence-linked residual-risk and
compensating-control decisions, a named owner, expiry/revalidation rules, and a
rollback/disable consequence. Milestone 17 remains blocked unless both
decisions are current and accepted.

---

# 45. CODEX MASTER EXECUTION INSTRUCTIONS

Use the following as the top-level execution instruction:

> Build StayZa exactly according to `STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`. Treat the document as the sole product and engineering source of truth. Do not infer missing features, do not replace the brand, do not give the LLM authority over bookings or payments, and do not place critical logic in n8n. Execute the dependency-gated M0–M22 roadmap with test-driven development, small coherent commits, provider adapters, deterministic services, PostgreSQL integrity constraints, and production-grade observability. Preserve the approved StayZa brand assets and semantic themes. Build mobile-first, accessible flows and language-specific voice evaluation. Do not claim completion without current tests and evidence. If a provider credential, legal approval, commercial quotation, production account, or responsible-human decision is unavailable, use a simulator or stop the affected transition, record the exact gate, and continue only independent work.

For every active milestone:

- Inspect the repository and dependency graph first.
- Maintain one approved implementation plan and one coherent evidence set.
- Narrow exception: only after `CR-0004` reaches `Implemented`, its exact
  synthetic-only M3 preparation plan may run beside unfinished M2 fieldwork.
  This is not M3 acceptance and creates no M4 path.
- Verify all required milestone dependencies, human/external gates, evidence
  status, and expiry/revalidation triggers.
- Do not assume serial completion where the graph permits parallel work, and do
  not start a dependent milestone merely because the previous number exists.
- Stop at unresolved human, legal, commercial, provider, native-review, or
  production gates.
- Preserve M0/M1 history and never convert documentation acceptance into
  product activation.

Codex must produce:

- Running local environment
- Staging environment
- Production deployment plan
- Test evidence
- API docs
- Architecture decisions
- User-facing screens
- Runbooks
- Provider configuration
- Pilot checklist
- No hidden unresolved critical TODOs

---

# 46. APPENDICES

## APPENDIX A — Required environment variable groups

### Core

```text
APP_ENV
APP_NAME
APP_BASE_URL
API_BASE_URL
DATABASE_URL
REDIS_URL
OBJECT_STORAGE_ENDPOINT
OBJECT_STORAGE_BUCKET
OBJECT_STORAGE_ACCESS_KEY
OBJECT_STORAGE_SECRET_KEY
SECRET_KEY
ENCRYPTION_KEY
```

### Auth

```text
JWT_PRIVATE_KEY
JWT_PUBLIC_KEY
SESSION_COOKIE_DOMAIN
PASSWORD_PEPPER
```

#### Voice

```text
VOICE_RUNTIME_PROVIDER
STT_PRIMARY_PROVIDER
STT_FALLBACK_PROVIDER
TTS_PRIMARY_PROVIDER
TTS_FALLBACK_PROVIDER
LLM_PRIMARY_PROVIDER
LLM_BACKGROUND_PROVIDER
VOICE_MAX_CONCURRENCY
```

### Provider keys

Use provider-specific names in secret manager, not committed files.

### Messaging

```text
WHATSAPP_PROVIDER
WHATSAPP_PHONE_NUMBER_ID
WHATSAPP_ACCESS_TOKEN
EMAIL_PROVIDER
SMS_PROVIDER
```

### Payments

```text
PAYMENT_PROVIDER
PAYMENT_WEBHOOK_SECRET
```

### n8n

```text
N8N_BASE_URL
N8N_WEBHOOK_SECRET
N8N_ENCRYPTION_KEY
```

### Observability

```text
OTEL_EXPORTER_OTLP_ENDPOINT
SENTRY_DSN
LOG_LEVEL
```

## APPENDIX B — Status color roles

Never use color alone.

- Available: green
- Held: purple
- Payment pending: amber
- Confirmed: blue
- Arriving: cyan
- Occupied: red/coral
- Checkout due: orange
- Cleaning: light blue
- Inspection: violet
- Maintenance: gray
- Out of service: dark neutral

Each has:

- Icon
- Text
- Border
- Surface tint

## APPENDIX C — Public claim policy

Allowed when true:

- Multilingual AI Front Desk
- Voice-to-WhatsApp booking
- Visual room management
- Human handoff
- Hotel-specific rules

Not allowed without evidence:

- 100% accurate
- Always perfect
- Zero missed calls
- Guaranteed more revenue
- Bank-level security
- Certified
- 500+ hotels
- 99.99% uptime

## APPENDIX D — Provider revalidation checklist

Before production activation:

- Model exists
- Stable model ID
- Language supported
- Streaming supported
- Pricing checked
- Data terms checked
- Region checked
- Quota checked
- Timeout tested
- Error tested
- Cost metering
- Fallback tested
- Native speaker approval

## APPENDIX E — Official implementation references

Provider names, model IDs, quotas, prices, and legal terms can change. Before production activation, Codex must re-check the official source and record the checked date in an ADR or provider configuration review.

### Voice and AI

- Pipecat: `https://docs.pipecat.ai/`
- Pipecat Flows: `https://docs.pipecat.ai/pipecat-flows/introduction`
- Exotel AgentStream overview: `https://developer.exotel.com/docs/agentstream/overview`
- Exotel AgentStream developer guide: `https://developer.exotel.com/docs/agentstream/developer-guide`
- Exotel Voicebot API: `https://developer.exotel.com/docs/voicebot-tools/voicebot-api`
- Google Cloud Speech-to-Text languages: `https://cloud.google.com/speech-to-text/v2/docs/speech-to-text-supported-languages`
- Google Cloud Speech-to-Text pricing: `https://cloud.google.com/speech-to-text/pricing`
- Google Cloud Text-to-Speech voices: `https://cloud.google.com/text-to-speech/docs/list-voices-and-types`
- Google Cloud Text-to-Speech pricing: `https://cloud.google.com/text-to-speech/pricing`
- ElevenLabs Speech-to-Text: `https://elevenlabs.io/docs/overview/capabilities/speech-to-text`
- Azure Speech language support: `https://learn.microsoft.com/azure/ai-services/speech-service/language-support`
- Gemini API models: `https://ai.google.dev/gemini-api/docs/models`
- Gemini 3.5 Flash: `https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash`
- Gemini 3.1 Flash-Lite: `https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite`
- Gemini API pricing: `https://ai.google.dev/gemini-api/docs/pricing`
- OpenAI API models: `https://developers.openai.com/api/docs/models`
- OpenAI API pricing: `https://developers.openai.com/api/docs/pricing`

### Communication, automation, and payments

- n8n documentation: `https://docs.n8n.io/`
- n8n queue mode: `https://docs.n8n.io/hosting/scaling/queue-mode/`
- n8n Sustainable Use License: `https://docs.n8n.io/sustainable-use-license/`
- Meta WhatsApp Business Platform: `https://developers.facebook.com/docs/whatsapp/`
- Razorpay webhooks: `https://razorpay.com/docs/webhooks/`
- Cashfree webhooks: `https://www.cashfree.com/docs/payments/online/webhooks/overview`

### Application and infrastructure

- Next.js: `https://nextjs.org/docs`
- FastAPI: `https://fastapi.tiangolo.com/`
- PostgreSQL: `https://www.postgresql.org/docs/`
- Redis: `https://redis.io/docs/latest/`
- Celery: `https://docs.celeryq.dev/`
- SQLAlchemy: `https://docs.sqlalchemy.org/`
- Alembic: `https://alembic.sqlalchemy.org/`

### Frontend design and accessibility

- shadcn/ui: `https://ui.shadcn.com/docs`
- Radix Primitives: `https://www.radix-ui.com/primitives/docs/overview/introduction`
- React Aria: `https://react-spectrum.adobe.com/react-aria/`
- Motion for React: `https://motion.dev/docs/react`
- React Three Fiber: `https://r3f.docs.pmnd.rs/`
- Rive Web runtime: `https://rive.app/docs/runtimes/web/`
- WCAG 2.2: `https://www.w3.org/TR/WCAG22/`

The system must not depend on undocumented provider behavior. References are implementation inputs, not substitutes for StayZa’s own benchmarks and acceptance tests.

---

## APPENDIX F — EXACT APPLICATION ROUTES AND SCREEN CONTRACTS

This appendix converts the screen inventory into concrete route contracts. Codex must implement loading, success, empty, permission-denied, degraded-provider, and error states for every route.

### F.1 Marketing application routes

#### `/`

Purpose:

- Communicate the product immediately.
- Drive demo and pilot conversion.
- Demonstrate call-to-booking flow.
- Establish trust without unsupported claims.

Required components:

- Header with logo, Product, Solutions, Pricing, Resources, Company, Login, Book a Demo.
- Hero headline and supporting copy.
- Voice-call demonstration.
- WhatsApp booking card.
- Hotel photography.
- Feature proof points.
- How-it-works scrollytelling.
- Product dashboard preview.
- Solutions by property.
- Voice-language section.
- Pricing.
- Security summary.
- FAQ.
- Final CTA.
- Footer.

Required states:

- 3D-capable desktop.
- Static fallback.
- Reduced motion.
- Low bandwidth.
- Mobile.
- Light/Sunset/Dark preview.

The call-to-booking experience is labeled synthetic and uses no guest or
hotel-operational data. `Login` crosses to the authenticated hotel application
boundary; the public route never exposes hotel operations.

#### `/product`

Explain:

- AI Front Desk
- Visual Room Management
- WhatsApp Booking
- Booking and Payment Safety
- Human Handoff
- Owner Insights
- Automation
- Multilingual operation

#### `/solutions/[property-type]`

Supported slugs:

- `hotels`
- `villas`
- `lodges`
- `hostels`
- `pgs`
- `resorts`
- `service-apartments`

Use the same factual product capabilities with property-specific examples. Do not create unsupported features per property.

#### `/pricing`

Must read plan data from the public pricing API or generated configuration. Do not hard-code amounts into the page component.

Label every current numeric value as a configurable launch hypothesis. Do not
imply self-service production activation or change, hide, or remove a numeric
price without its separate approval.

Show:

- Monthly price
- Included minutes
- Recommended usage
- Rooms
- Staff
- Concurrency
- Overage
- All included core features
- Pilot
- FAQ
- GST note

#### `/demo`

Fields:

- Name
- Hotel/property name
- Phone
- Email
- City
- Room count
- Call volume estimate
- Preferred language
- Preferred demo time
- Consent

Submission:

- Server-side validation
- Spam protection
- Consented business-contact lead creation only
- Secure StayZa-backend persistence
- Internal/manual sales-task path; n8n is not required
- Data minimization, encryption, retention/deletion, monitoring, export/backup,
  hard spend cap, and documented manual fallback
- Confirmation page
- No duplicate flood

The form must not request or accept guest data, room inventory, rates, policies,
credentials, or other hotel-operational data.

#### `/security`

Cover:

- Tenant isolation
- Payment webhook verification
- Human fallback
- Data minimization
- Encryption
- Access control
- Audit logs
- Backups
- Provider boundaries

Do not claim certification before certification.

#### `/company`

Purpose:

- Explain StayZa's build principles and current staged, pre-revenue position.
- Distinguish current implementation candidates from production capability.
- State explicit non-claims and direct visitors to factual public education and
  contact routes.

Required boundaries:

- The page is public, static, and collects no data.
- Illustrative media must retain provenance and must not be presented as a
  customer, employee, partner, or deployed StayZa property.
- Do not imply customers, deployed hotel operations, certifications, funding,
  team scale, revenue, provider activation, or production readiness.
- Revalidate the page whenever actual product capabilities, customers, funding,
  certifications, team facts, deployment status, or other public claims
  materially change.

#### `/login`, `/register`, `/forgot-password`, `/verify`

Use simple, non-marketing layouts.

### F.2 Hotel application routes

#### `/overview`

Widgets:

- Room availability
- Occupied rooms
- Arrivals
- Checkouts
- Pending payments
- AI handoffs
- Voice minutes
- Today’s bookings
- AI status
- Daily trend

Actions:

- Create booking
- Open room map
- Open pending payments
- Open handoffs
- Pause AI if authorized

#### `/front-desk`

Main operational workspace.

Components:

- Floor filter
- Room grid
- Today timeline
- Live call list
- Arrival list
- Checkout list
- Handoff queue
- Quick actions
- Right detail sheet

#### `/rooms`

Tabs:

- Grid
- Calendar
- List
- Timeline
- Room Types
- Operational Blocks

#### `/rooms/[room-id]`

May render as full page when linked directly, but normal navigation uses a side sheet.

#### `/bookings`

Filters:

- Date
- Status
- Room type
- Source
- Payment
- Guest
- AI influenced
- Created by

Actions:

- Create
- View
- Edit allowed fields
- Check in
- Check out
- Move room
- Cancel request
- Export

#### `/bookings/new`

Short default form:

- Dates
- Guests
- Room/room type
- Guest name
- Phone
- Payment status/source

Advanced options collapsed.

#### `/bookings/[reservation-id]`

Sections:

- Summary
- Guest
- Rooms
- Payment
- Timeline
- Calls
- Messages
- Notes
- Audit-visible actions

#### `/guests`

Search by:

- Name
- Phone
- Booking reference

Sensitive fields permission-gated.

#### `/calls`

Show:

- Time
- Caller
- Duration
- Language
- Intent
- Outcome
- Booking
- Handoff
- Review flag
- Cost

#### `/calls/[call-id]`

Show:

- Timeline
- Transcript
- Summary
- Tool calls
- Latency
- Provider route
- Outcome
- Recording only when permitted
- Review and issue labeling

#### `/payments`

Show:

- Status
- Amount
- Gateway
- Booking
- Guest
- Date
- Reconciliation
- Refund request

#### `/ai-desk`

Sections:

- AI online/offline
- Languages
- Greeting
- Voice selection
- Test call
- Handoff rules
- Pronunciation terms
- Recent low-confidence calls
- Provider health
- Pause/resume

#### `/insights`

Tabs:

- Overview
- Calls
- Bookings
- Conversion
- Revenue
- Usage
- AI quality

#### `/team`

- Invite
- Role
- Property scope
- Handoff priority
- Shift
- Notification settings
- Suspend
- Remove

#### `/integrations`

- Hotel phone
- WhatsApp
- Payment gateway
- Email
- SMS
- Future PMS

#### `/settings`

Sections:

- Property
- Rooms
- Rates
- Taxes
- Policies
- Documents
- Notifications
- Data retention
- Appearance
- Language
- Security

#### `/billing`

- Plan
- Usage
- Overage
- Top-ups
- Invoice details
- Payment method
- History
- Upgrade
- Cancel

### F.3 Admin routes

#### `/organizations`

Searchable, permission-controlled list.

#### `/properties/[id]`

- Onboarding
- Go-live
- Plan
- Usage
- Provider connections
- Failures
- Support access
- Feature flags
- Audit

#### `/operations/voice`

- Active sessions
- Concurrency
- Failure rate
- Provider route
- Latency
- Cost
- Language quality

#### `/operations/providers`

- Health
- Circuit breaker
- Quota
- Rate limit
- Last incident

#### `/operations/incidents`

- Severity
- Impact
- Timeline
- Owner
- Status
- Postmortem

---

## APPENDIX G — DOMAIN MODULE FILE MAP AND RESPONSIBILITIES

Codex should keep each domain module understandable without reading the entire application.

Reference Python module layout:

```text
services/backend/src/stayza/bookings/
├── __init__.py
├── domain/
│   ├── entities.py
│   ├── enums.py
│   ├── value_objects.py
│   ├── events.py
│   ├── errors.py
│   └── policies.py
├── application/
│   ├── commands.py
│   ├── queries.py
│   ├── handlers.py
│   ├── dto.py
│   └── services.py
├── infrastructure/
│   ├── models.py
│   ├── repositories.py
│   └── mappers.py
├── api/
│   ├── routes.py
│   ├── schemas.py
│   └── dependencies.py
└── tests/
```

### G.1 `auth`

Responsibilities:

- Credentials
- Sessions/tokens
- Password reset
- Verification
- MFA hooks
- Login audit
- Brute-force protection

Must not own organization permissions.

### G.2 `tenancy`

Responsibilities:

- Organizations
- Memberships
- Property scope
- Roles and permissions
- Tenant context
- Support grants
- RLS/session context

### G.3 `properties`

Responsibilities:

- Property profile
- Buildings
- Wings
- Floors
- Contact
- Timezone
- Operational setup
- Onboarding state

### G.4 `rooms`

Responsibilities:

- Room type
- Room
- Condition
- Visual room read model
- Room block
- Room movement validation interface

### G.5 `rates`

Responsibilities:

- Rate plans
- Date rules
- Occupancy adjustments
- Tax calculation
- Quotes
- Money value objects

### G.6 `policies`

Responsibilities:

- Structured policies
- Versioning
- Effective dates
- Approval boundaries
- Customer-facing answer
- AI-safe policy responses

### G.7 `bookings`

Responsibilities:

- Enquiry
- Reservation
- Hold
- Allocation
- State transition
- Check-in/out
- Extension
- Cancellation request
- No-show

### G.8 `payments`

Responsibilities:

- Provider intent
- Webhook verification
- Transactions
- Reconciliation
- Refund requests
- Invoice data

### G.9 `calls`

Responsibilities:

- Call metadata
- Transcript
- Tool invocations
- Summary
- Handoff
- Quality review
- Usage

### G.10 `messaging`

Responsibilities:

- Template
- WhatsApp
- SMS
- Email
- Delivery
- Opt-out
- Localization

### G.11 `automations`

Responsibilities:

- Property automation settings
- n8n signed events
- Execution results
- Workflow version
- Failure display

### G.12 `analytics`

Responsibilities:

- Metric definitions
- Event rollups
- Read models
- Owner summaries
- Export

### G.13 `billing`

Responsibilities:

- Plans
- Prices
- Subscription
- Usage balance
- Threshold
- Top-up
- Invoice history

### G.14 `support`

Responsibilities:

- Go-live review
- Support access
- Internal tasks
- Incident link
- Customer issues

### G.15 `audit`

Responsibilities:

- Immutable audit storage
- Redaction
- Search
- Export authorization

---

## APPENDIX H — KEY ENTITY FIELD SPECIFICATIONS

The final migration may add implementation fields, but must preserve these concepts.

### H.1 Organization

```text
id
legal_name
display_name
status
default_currency
default_timezone
billing_email
billing_phone
gstin_encrypted_or_null
created_at
updated_at
```

### H.2 Property

```text
id
organization_id
name
slug
property_type
status
timezone
address_line_1
address_line_2
city
state
postal_code
country_code
latitude
longitude
primary_phone
whatsapp_phone
reception_hours
check_in_local_time
check_out_local_time
onboarding_status
go_live_at
created_at
updated_at
```

### H.3 RoomType

```text
id
property_id
name
description
base_occupancy
max_adults
max_children
max_total_guests
bed_configuration_json
size_value
size_unit
smoking_policy
extra_bed_supported
active
display_order
```

### H.4 Room

```text
id
property_id
building_id
wing_id
floor_id
room_type_id
room_number
display_name
operational_condition
active
accessible
notes
version
```

Unique:

```text
(property_id, room_number)
```

### H.5 RatePlan

```text
id
property_id
room_type_id
name
currency
base_amount_minor
meal_plan
tax_mode
deposit_type
deposit_amount_minor
minimum_stay
maximum_stay
effective_from
effective_to
active
version
```

### H.6 PolicyVersion

```text
id
property_id
policy_key
value_json
customer_message_json
ai_answer_json
requires_approval
escalation_role
effective_from
effective_to
status
version_number
published_by
published_at
```

### H.7 Guest

```text
id
organization_id
primary_name
normalized_phone
email
preferred_language
marketing_opt_in
profile_status
created_at
updated_at
```

Do not create global cross-organization guest visibility.

### H.8 Reservation

```text
id
organization_id
property_id
guest_id
reference
status
source
check_in_date
check_out_date
adults
children
currency
subtotal_minor
tax_minor
discount_minor
total_minor
payment_requirement_minor
policy_snapshot_json
created_by_actor_type
created_by_actor_id
confirmed_at
checked_in_at
checked_out_at
cancelled_at
version
created_at
updated_at
```

### H.9 RoomAllocation

```text
id
property_id
reservation_id
room_id
stay_range
allocation_status
hold_expires_at
created_at
updated_at
```

### H.10 PaymentIntent

```text
id
organization_id
property_id
reservation_id
provider
provider_reference
status
amount_minor
currency
idempotency_key
expires_at
created_at
updated_at
```

### H.11 Call

```text
id
organization_id
property_id
provider
provider_call_id
caller_phone_masked
caller_phone_encrypted
direction
status
language
started_at
connected_at
ended_at
duration_seconds
ai_seconds
human_seconds
recording_status
transcript_status
intent
outcome
reservation_id
handoff_id
cost_minor_estimate
trace_id
```

### H.12 OutboxEvent

```text
id
organization_id
property_id
event_type
aggregate_type
aggregate_id
payload_json
idempotency_key
occurred_at
published_at
attempt_count
last_error
trace_id
```

---

## APPENDIX I — API RESPONSE, ERROR, IDEMPOTENCY, AND CONCURRENCY CONTRACTS

### I.1 Success envelope

Use direct resource responses for simple APIs or a consistent envelope:

```json
{
  "data": {},
  "meta": {
    "request_id": "req_...",
    "trace_id": "trace_..."
  }
}
```

### I.2 Error schema

```json
{
  "error": {
    "code": "ROOM_NO_LONGER_AVAILABLE",
    "message": "That room is no longer available for the selected dates.",
    "field_errors": [],
    "retryable": false,
    "support_reference": "SZ-8K31M"
  }
}
```

Never expose:

- SQL
- Stack trace
- Provider secret
- Raw provider error
- Another tenant’s identifier

### I.3 Idempotency

Required for:

- Create hold
- Create reservation
- Create payment intent
- Confirm payment
- Send booking message
- Check-in
- Checkout
- Move room
- Refund request

Header:

```text
Idempotency-Key
```

Store:

- Scope
- Key
- Request hash
- Response
- Expiry

If same key and different request body:

- Return conflict.

### I.4 Optimistic concurrency

Use version field for staff updates.

If stale version:

- Return `409 RESOURCE_CHANGED`.
- Refresh data.
- Show plain-language message.

### I.5 Internal service authentication

Voice, worker, and n8n internal calls require:

- Service identity
- Signed token
- Audience
- Short expiry
- Trace ID
- Network restriction where possible

---

## APPENDIX J — DETAILED N8N WORKFLOW CONTRACTS

### J.1 Booking confirmed

Trigger:

- `booking.confirmed`

Input:

```json
{
  "event_id": "uuid",
  "property_id": "uuid",
  "reservation_id": "uuid",
  "guest_id": "uuid",
  "language": "en-IN"
}
```

Actions:

1. Verify signature.
2. Check deduplication.
3. Fetch safe booking message payload.
4. Check property automation setting.
5. Send WhatsApp confirmation.
6. Send staff notification.
7. Record provider IDs.
8. Report execution result.

Permanent failure:

- Create internal task.
- Show failure in dashboard.
- Do not alter reservation.

### J.2 Payment pending

Rules:

- Do not remind immediately.
- Respect property-configured delay.
- Check reservation remains pending.
- Check hold has not expired.
- Send at most configured count.
- Stop after payment success.
- Stop after opt-out.

### J.3 Arrival reminder

Compute in property timezone.

Include:

- Property
- Booking reference
- Check-in time
- Address/map link
- ID reminder
- Contact
- Late-arrival action

### J.4 Daily owner summary

Schedule:

- Property-configurable time.

Data fetched from StayZa summary endpoint.

Must not calculate booking truth inside n8n.

### J.5 Handoff requested

Channels:

- In-app
- WhatsApp
- SMS if critical
- Call transfer handled by voice/telephony service

Escalation:

1. Primary reception
2. Manager
3. Owner/alternate
4. Callback queue

### J.6 Provider outage alert

Trigger:

- Health monitor

Actions:

- Notify StayZa internal team
- Activate configured fallback
- Update status dashboard
- Do not send hotel-wide message unless impact requires it

---

## APPENDIX K — CANONICAL CONVERSATION SCRIPTS

These scripts define intent and behavior. Final Hindi, Telugu, Marathi, and Malayalam versions require native-speaker review. Codex must not publish raw machine translations without approval.

### K.1 Greeting

Preferred:

> “Good evening. Thank you for calling [Property Name]. I’m the hotel’s AI front-desk assistant. How may I help you?”

Shorter after repeated caller recognition:

> “Welcome back to [Property Name]. How may I help you?”

Do not overexplain capabilities in the greeting.

### K.2 Availability

Guest:

> “Do you have a room tomorrow?”

AI:

> “Certainly. How many guests will be staying, and for how many nights?”

After response:

> “A Deluxe Room is available for ₹2,800 plus applicable taxes. Would you like me to send the room details and booking option to WhatsApp?”

### K.3 Confirmation

> “To confirm: one Deluxe Room for two guests, check-in on 18 July and checkout on 20 July, total ₹5,600 including taxes. Is that correct?”

### K.4 No availability

> “I’m sorry, there is no room available for those exact dates. I can check a different room type or nearby dates. Which would you prefer?”

### K.5 Unknown policy

> “I do not have a confirmed answer for that rule. I can send this to the hotel team and help you get a response.”

### K.6 Payment screenshot

> “Thank you. For this online-payment booking, confirmation can happen only after the payment gateway verifies the transaction. I’ll check the payment status and update you.”

### K.7 Human help

> “Certainly. I’ll connect you with the hotel team. If they are unavailable, I can arrange a callback or continue on WhatsApp.”

### K.8 Low-confidence date

> “I heard 18 July. Is that correct?”

Do not repeat a long paragraph.

### K.9 Silence

First:

> “Are you still there?”

Second:

> “I may not be able to hear you. I can send the hotel details to WhatsApp or connect you with the hotel team.”

Then close safely.

### K.10 Group booking

> “I can collect the group requirements and send them to the hotel team. How many rooms and guests are you expecting?”

Do not negotiate beyond approved limits in MVP.

---

## APPENDIX L — TEST MATRIX

### L.1 Room and booking

| Case | Expected |
|---|---|
| Two holds on final room | One succeeds, one receives unavailable |
| Hold expires | Allocation released |
| Payment after expiry | Re-check; do not blindly confirm |
| Manual booking conflict | Rejected |
| Move room | Source released and destination protected atomically |
| Out-of-service room | Not offered |
| Cleaning room | Behavior follows sellability configuration |
| Extension conflict | Staff approval/no guarantee |

### L.2 Payments

| Case | Expected |
|---|---|
| Valid success webhook | Payment captured, booking confirmed |
| Duplicate webhook | Same result, no duplicate action |
| Invalid signature | Rejected and alerted |
| Wrong amount | Not confirmed |
| Screenshot only | No status change |
| Provider timeout | Retry/reconcile |
| Refund request | Approval workflow |

### L.3 Voice

| Case | Expected |
|---|---|
| Caller interrupts | TTS stops |
| Date ambiguous | Clarify |
| Language unsupported | Offer enabled language/human |
| Unknown policy | No guess |
| Prompt injection | Ignore and continue safely |
| Noise | Clarify/handoff |
| STT down | Fallback or human |
| LLM down | Safe fallback response |
| TTS down | Alternate provider or transfer |
| Transfer fails | Callback/WhatsApp |

### L.4 Tenant security

| Case | Expected |
|---|---|
| User from Org A requests Org B booking | 404/403, audit |
| Support without grant | Denied |
| Expired support grant | Denied |
| Object URL from other property | Denied |
| Export without permission | Denied |

### L.5 UI

| Case | Expected |
|---|---|
| Ten rooms entered | Ten cards |
| Theme switched | No refresh, preference saved |
| Reduced motion | Major motion disabled |
| 200% zoom | Operable |
| Mobile 360 px | No horizontal blocking |
| Slow network | Skeleton/fallback |
| Empty property | Guided setup |
| Provider degraded | Clear operational message |

---

## APPENDIX M — LOCAL DEVELOPMENT AND PRODUCTION COMMAND CONTRACT

Codex should create a root `Makefile` or equivalent commands:

```text
make bootstrap
make dev
make stop
make reset
make lint
make typecheck
make test
make test-unit
make test-integration
make test-e2e
make test-voice
make migrate
make migration name="..."
make seed
make build
make security-scan
make load-test
```

### M.1 Bootstrap

Must:

- Verify Docker
- Verify Node/pnpm
- Verify Python/uv
- Copy `.env.example`
- Install dependencies
- Start dependencies
- Run migrations
- Seed demo property
- Print URLs

### M.2 Demo seed

Create:

- One organization
- One property
- Two floors
- Ten rooms
- Three room types
- Rates
- Taxes
- Policies
- Owner
- Manager
- Receptionist
- Sample enquiries
- Sample booking
- Sample calls

Never use real guest data.

### M.3 Health endpoints

- `/health/live`
- `/health/ready`
- `/health/providers`
- `/health/database`
- `/health/redis`

### M.4 Production startup

Order:

1. Database reachable
2. Redis reachable
3. Migration job
4. API
5. Workers
6. Scheduler
7. Voice
8. Web
9. n8n
10. Smoke tests

---

## APPENDIX N — CODEX TASK EXECUTION PROTOCOL

Codex must create one branch or worktree per milestone where practical.

For each task:

1. State objective.
2. List exact files.
3. Write failing tests first for critical logic.
4. Implement.
5. Run focused tests.
6. Run module suite.
7. Run lint/typecheck.
8. Record evidence.
9. Commit.
10. Update status document.

Codex must not claim a milestone complete from screenshots alone.

Required evidence categories:

- Test output
- API example
- UI screenshot
- Migration status
- Voice evaluation result
- Load test result
- Backup restore result
- Security scan summary

---

## APPENDIX O — PRODUCTION GO-LIVE CHECKLIST

### Product

- [ ] Property data approved
- [ ] Rooms approved
- [ ] Rates approved
- [ ] Taxes approved
- [ ] Policies approved
- [ ] Staff contacts approved
- [ ] Languages approved
- [ ] Voice approved
- [ ] WhatsApp approved
- [ ] Payment test passed
- [ ] Telephony test passed

### Safety

- [ ] Double-booking tests pass
- [ ] Webhook signature test passes
- [ ] `QG-M03-IMPORT-MALWARE-SAFETY` and
      `EVID-M03-IMPORT-MALWARE-SAFETY` pass before controlled imports
- [ ] `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` and its complete evidence set
      pass
- [ ] Human fallback tested
- [ ] AI pause available
- [ ] Property, language, provider, and global emergency pause tested
- [ ] Unknown policy behavior tested
- [ ] Cross-tenant tests pass
- [ ] Recording notice configured
- [ ] Retention configured
- [ ] `HUM-M16-SECURITY-ACCEPTANCE` accepted by an independent reviewer
- [ ] `HUM-M16-GO-LIVE` separately accepted by the responsible human

### Operations

- [ ] Inventory-authority arrangement signed and property-tested
- [ ] Arrangement 3 confirmations remain permanently staff-approved
- [ ] Backups active
- [ ] Restore tested
- [ ] Alerts active
- [ ] Support contact shared
- [ ] Staff trained
- [ ] Staff transfer destination and fallback tested
- [ ] Supervised mode enabled
- [ ] Cost limits configured
- [ ] Usage thresholds configured
- [ ] Rollback and manual-operation drill passed

### Voice

- [ ] Critical field accuracy target met
- [ ] Native rating met
- [ ] Latency target met
- [ ] Barge-in works
- [ ] Noisy-call tests pass
- [ ] Transfer works
- [ ] Fallback works

### Commercial

- [ ] Executed paid-pilot order and cleared eligible funding
- [ ] Eligible funding covers setup plus 125% of the P90 30-day forecast
- [ ] Hard minute cap and no uncapped founder liability
- [ ] Terms accepted
- [ ] Invoice information
- [ ] Every required provider slice has current `PROVIDER-D-ELIGIBILITY`
- [ ] Provider-slice owner, INR cap, expiry, quota alert, and shutoff/fallback
- [ ] Support hours agreed

---

## APPENDIX P — FIRST 14 DAYS OF ONE-HOTEL PILOT OPERATIONS

This appendix governs Milestone 17 only: one paid property, 14 days, and up to
the currently documented 150 included live AI minutes unless a separately
approved commercial offer changes the cap. It is distinct from the Milestone 18
two-to-three-hotel cohort and its cumulative 500–1,000 funded live minutes.

### Before day 1

- Review all property data.
- Run 20+ test calls.
- Verify staff routing.
- Verify WhatsApp.
- Verify payment.
- Verify room map.
- Train staff.
- Confirm emergency pause.

### Days 1–3

- Review every call outcome.
- Require staff approval for higher-risk actions.
- Record all recognition and policy issues.
- Update pronunciation dictionary.
- Fix critical flow issues immediately.

### Days 4–7

- Enable automatic normal bookings if test gates remain satisfied.
- Review abandonment.
- Review WhatsApp completion.
- Review latency.
- Review transfer success.

### Week 2

- Compare cost and bookings.
- Interview owner and reception.
- Review language complaints.
- Adjust concise scripts.
- Validate daily summaries.

### End of pilot

Produce:

- Call volume
- Minutes
- Average duration
- Enquiries
- Bookings
- Conversion
- Handoffs
- Failed calls
- Accuracy
- Voice rating
- Cost
- Hotel feedback
- Recommended plan
- Go/no-go decision

Milestone 17 completion does not itself prove Milestone 18, authorize a fourth
hotel, or convert the first pilot into a 30-day claim.

---

## APPENDIX Q — GLOSSARY

- **Allocation:** A room reserved for a stay period by a hold or reservation.
- **Critical field:** A value whose error could create a wrong booking or price, such as dates, guest count, room, or total.
- **Deterministic service:** Backend logic that returns validated operational truth rather than a generative guess.
- **Handoff:** Transfer or escalation from AI to authorized hotel staff.
- **Hold:** A temporary inventory allocation with an expiry.
- **Eligible funding:** Cleared, spendable cash net of GST liability,
  collection fees, expected credits or refunds, and refundable obligations.
- **External gate record:** A stable human/commercial/legal/provider decision
  with owner, due boundary, evidence, expiry/revalidation, and blocked or
  rollback consequence.
- **Inventory-authority record:** The property-specific arrangement,
  reconciliation interval, responsible person, stale-inventory behavior, and
  emergency stop that determines whether automatic confirmation is truthful.
- **Launch-profile record:** An independently evaluated locale/routing profile,
  dataset stratum, exact provider/model/voice route, release flag, evidence,
  owner, and responsible-human approval. Release flags default to disabled.
- **Organization:** The commercial owner/account that may manage one or more properties.
- **Property:** One hotel, villa, lodge, hostel, PG, resort, service apartment, or equivalent location.
- **Property-local date:** The hotel’s calendar date in its configured timezone.
- **Provider route:** The selected telephony, STT, LLM, and TTS combination for a call.
- **Room block:** A time-bound operational restriction such as maintenance or owner use.
- **Tenant:** An organization/property security scope; user-facing copy should normally say hotel account or property.
- **Transactional outbox:** Domain changes and publishable events stored atomically, then delivered asynchronously.
- **Verified payment:** A payment state established by a validated provider event or reconciliation, not a screenshot.
- **Voice flow:** A versioned Pipecat Flow defining conversation nodes, tools, and transitions.

---

## APPENDIX R — NON-FUNCTIONAL REQUIREMENTS

### R.1 Performance

- Dashboard common interactions should respond within 200 ms where no network round trip is required.
- Normal API reads should target p95 under 500 ms excluding third-party latency.
- Room-map initial render must remain usable with at least 500 rooms in a property through filtering/virtualization.
- Guest booking pages must remain usable on low-cost Android devices and constrained mobile networks.
- Voice latency targets are defined in Section 24.

### R.2 Scalability

- At least 20 concurrent voice sessions without architectural redesign.
- Preserve at least 20 concurrent synthetic voice-session evidence before paid
  production regardless of the compact first-pilot topology.
- Staged activation caps: one hotel at Milestone 17, two-to-three at Milestone
  18, at most five after Milestone 19, at most ten after Milestone 20, and at
  most twenty after Milestone 21.
- No property activates above the current accepted cap.
- Horizontal voice-worker scaling.
- Stateless API instances.
- Connection pooling.
- Queue backpressure and dead-letter handling.
- Usage/cost limits per property.

### R.3 Availability and recovery

- Objectives in Section 34.
- Every critical provider has a defined safe failure behavior.
- Manual hotel operation must remain possible during non-destructive outages.
- Restore tests are required before production launch and periodically thereafter.

### R.4 Accessibility

- WCAG 2.2 AA target.
- Keyboard operation.
- Visible focus.
- Screen-reader semantics.
- Reduced motion.
- 200% zoom.
- Large touch targets.
- Color-independent status.
- Plain-language errors.

### R.5 Maintainability

- Typed interfaces.
- Domain boundaries.
- Provider adapters.
- Versioned migrations.
- Automated tests.
- ADRs for major changes.
- No duplicated business logic between API, worker, scheduler, voice, and n8n.

### R.6 Privacy and security

- Data minimization.
- Restricted-field encryption.
- Tenant isolation.
- Audited access.
- Configurable retention within approved bounds.
- No real guest data in unsafe evaluation tiers.
- No public claims without evidence.

---

## APPENDIX S — REVIEW CHANGELOG AND REQUIREMENT TRACEABILITY

### S.1 Version 1.5 assumption-gated configuration preparation

Accepted on 11 August 2026 through the exact CR-0004 decision. This edition:

- preserves every M2 discovery, baseline, LOI, and acceptance gate;
- preserves accepted M2 as the dependency for full M3 implementation and
  acceptance, and accepted M3 as the dependency for M4;
- conditionally permits only a local/CI/preview, synthetic-only,
  zero-recurring-spend, provider-free, reversible M3 preparation lane after
  CR-0004 becomes `Implemented` through separate synchronized-diff acceptance;
- limits preparation to deterministic property/configuration foundations,
  versioning, RBAC, audit, tests, rollback, and synthetic fixtures;
- prohibits real hotel/guest/candidate data, imports, rates, availability,
  bookings, payments, providers, public-claim promotion, and milestone
  acceptance in that lane; and
- requires field reconciliation and a refreshed full M3 plan before M3
  acceptance.

This amendment authorizes no production deployment, provider selection, public
pricing change, production-language activation, live traffic, M2/M3
acceptance, or M4 entry.

### S.2 Version 1.4 revenue-gated roadmap and launch sequencing

Approved on 16 July 2026 through atomic acceptance of CR-0001 and ADR-0012.
This edition:

- Replaces the serial M2–M16 plan with the dependency-gated M0–M22 roadmap.
- Preserves accepted Milestone 0 history and implemented-but-unaccepted
  Milestone 1 history; Milestone 2 remains blocked by
  `HUM-M1-ACCESSIBILITY`.
- Adds the candidate launch wedge, commercial discovery/LOI gates, eligible
  funding, Stage D prerequisites, inventory-authority modes, and staged
  activation caps.
- Separates configuration onboarding, provider activation, first pilot, cohort
  validation, and later scale gates.
- Authorizes compact first-pilot compute while preserving logical boundaries,
  managed backup/PITR, monitoring, rollback, and independent voice control.
- Phases n8n after license, demand, and funding without weakening ADR-0005.
- Adds `QG-M03-IMPORT-MALWARE-SAFETY`,
  `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, the stable blocking evidence IDs,
  and distinct `HUM-M16-SECURITY-ACCEPTANCE`.
- Preserves reservation/payment/call state lists, official logo rules, current
  numeric public prices, retention/recording/identity policy, provider
  candidates without selection, and deterministic authority.

This revision authorizes no production deployment, provider selection, public
pricing change, production-language activation, live guest traffic, or
Milestone 1 acceptance.

### S.3 Version 1.3 comprehensive review, Codex handoff, and license corrections

This reviewed edition:

- Corrects the checked-in cancellation transition.
- Adds payment-requirement modes and staff-approval states.
- Clarifies pay-at-property versus verified online-payment confirmation.
- Defines half-open stay ranges and time-bound room blocks.
- Replaces ambiguous telephony wording with AgentStream-first evaluation and SIP revalidation.
- Pins the current approved Gemini model IDs while retaining provider adapters.
- Adds prompt, flow, model, and provider-route version tracking.
- Strengthens RLS, encryption, MFA, CSRF, key rotation, and signed document/recording access.
- Corrects n8n event direction and reinforces the n8n safety boundary.
- Removes duplicated backend/domain source layouts.
- Expands routes, entity concepts, pricing limits, SLOs, RPO/RTO, and subdomains.
- Corrects the Cashfree webhook documentation reference.
- Adds the official n8n license reference.
- Adds glossary, non-functional requirements, and this traceability record.
- Separates hotel guest payments from StayZa platform subscription billing.
- Adds the Codex context-loading rule and required handoff package.
- Requires repository-local brand assets instead of relying on a Drive link.
- Adds machine-readable deliverables and explicit human approval gates.
- Clarifies the self-hosted n8n customer-credential restriction and commercial-license gate.
- Clarifies Codex cloud secret availability and requires simulators or secret-manager-driven CI/CD for production integrations.

### S.4 Requirement-to-implementation mapping

| Requirement | Primary specification | Primary milestone |
|---|---|---|
| Multi-tenant accounts and RBAC | Sections 6, 29, 31, 32 | Milestone 1 |
| Discovery, lean public site, secure business leads | Sections 4, 7, 12 | Milestone 2 |
| Property/commercial configuration and safe import | Sections 13, 44 | Milestone 3 |
| Availability, quotation, and inventory authority | Sections 14, 15, 41 | Milestone 4 |
| Holds, reservations, outbox, and workers | Sections 16, 27, 29 | Milestone 5 |
| Guided onboarding and essential workspace | Sections 10, 11, 13, 28 | Milestone 6 |
| Guest payment and mobile booking | Sections 17–18 | Milestone 7 |
| Messaging and WhatsApp continuation | Section 25 | Milestone 8 |
| Synthetic voice and evaluation | Sections 20–24 | Milestone 9 |
| Usage, cost, plans, platform billing | Section 35 | Milestone 10 |
| Customer-funded staging and reliability | Sections 33–34, 39 | Milestone 11 |
| Real provider vertical slices | Sections 18, 22, 25 | Milestone 12 |
| Telephone-quality launch profiles | Sections 20, 22–24 | Milestone 13 |
| Insights, billing UI, operations | Sections 28, 31, 35 | Milestone 14 |
| Minimal safe n8n | Sections 26–27 | Milestone 15 |
| Integrated production assurance | Sections 32–36, 44 | Milestone 16 |
| One-hotel 14-day paid pilot | Sections 40–41, Appendix P | Milestone 17 |
| Two-to-three-hotel validation cohort | Sections 35, 40–41 | Milestone 18 |
| Five-hotel activation gate | Sections 33, 40–41, R.2 | Milestone 19 |
| Ten-hotel activation gate | Sections 33, 40–41, R.2 | Milestone 20 |
| Twenty-hotel activation gate | Sections 33, 40–41, R.2 | Milestone 21 |
| Future-module portfolio selection | Sections 42–43 | Milestone 22 |

### S.5 Dynamic validation gates

The document is internally authoritative, but these external facts require a dated check before activation:

- Provider availability, prices, quotas, and data terms
- Telephony commercial provisioning and concurrency
- Exact STT/TTS quality for each Indian language
- Payment and WhatsApp provider rules
- Tax, recording, privacy, Aadhaar, and identity-document requirements
- Production legal agreements and public claims

Use the stable external-decision IDs in Section 40 and
`OPEN_QUESTIONS_AND_EXTERNAL_GATES.md`. Each record requires an owner, due date
or milestone-entry boundary, evidence, expiry/revalidation, and rollback
consequence. Missing or stale evidence blocks the affected transition.

---

## APPENDIX T — CODEX HANDOFF AND EXECUTION PACKAGE

The Master Bible plus a Drive link is not, by itself, a reliable one-click production handoff. The complete Codex package must contain repository-local instructions, assets, setup automation, milestone plans, and human approval gates.

### T.1 Files required before the first implementation task

```text
AGENTS.md
README.md
STAYZA_MASTER_CODEX_START_PROMPT.md
docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md
docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md
docs/implementation/STAYZA_CODEX_HANDOFF_CHECKLIST.md
docs/implementation/status.md
docs/implementation/plans/
packages/brand/source/
packages/brand/manifest.json
.env.example
.codex/setup.sh
.codex/maintenance.sh
```

### T.2 Brand asset handoff

The Google Drive folder is a human reference source, not a runtime or build dependency.

Before Codex starts visual implementation:

- Copy every approved original asset into `packages/brand/source/drive-originals/`.
- Include higher-quality approved PNG/GIF derivatives.
- Generate `packages/brand/manifest.json` with filename, purpose, SHA-256 checksum, dimensions, source, and approval status.
- Preserve originals unchanged.
- Do not assume Codex cloud can authenticate to Google Drive.
- Do not require internet access to build the default UI.
- Review and approve any SVG/vector recreation before making it the primary production logo.

### T.3 Root and nested Codex instructions

The root `AGENTS.md` must be concise and contain:

- Source-of-truth path
- Required reading order
- Safety boundaries
- Build/test commands
- TDD and evidence requirements
- No-fake-claims rule
- No direct LLM or n8n booking/payment authority
- Required milestone workflow

Recommended nested instruction files:

- `apps/AGENTS.md`
- `services/backend/AGENTS.md`
- `services/voice-agent/AGENTS.md`
- `n8n/AGENTS.md`
- `infra/AGENTS.md`
- `services/backend/src/stayza/payments/AGENTS.override.md`
- `services/backend/src/stayza/bookings/AGENTS.override.md`

### T.4 Milestone implementation plans

The dependency roadmap in Section 40 defines product milestones. Codex must
inspect the current repository and create a separate implementation plan for
each milestone before that milestone begins. Plans follow actual dependencies
and external gates rather than assuming simple serial execution.

For CR-0004, decision acceptance and plan/implementation authority are
separate. Do not create or execute the bounded M3 preparation plan until the
complete synchronized propagation is separately accepted and CR-0004 is
`Implemented`. After M2 acceptance, refresh that plan against reviewed field
evidence before full M3 implementation or acceptance.

Each plan must include:

- Exact files to create or modify
- Required and optional milestone dependencies
- Human/external decision IDs, due boundaries, evidence, and revalidation
- Interfaces consumed and produced
- Database migrations
- Failing tests first
- Commands and expected outcomes
- Security checks
- Accessibility checks
- Provider simulator behavior
- Rollback strategy
- Evidence required
- Commit boundaries

Maintain one approved implementation plan and one coherent evidence set per
active milestone. Parallel plans are permitted only for dependency-independent
work with non-overlapping authority and commit boundaries. A single prompt must
not attempt all milestones in one unreviewed pass.

### T.5 Machine-readable artifacts generated during implementation

Codex must generate and maintain:

- `openapi.json` or `openapi.yaml`
- Database ERD/DBML
- Alembic migrations
- Design token JSON/CSS
- Brand asset manifest
- Voice flow JSON/configurations
- Prompt and flow version registry
- Provider capability matrix
- n8n exported workflow JSON
- Test fixture catalog
- Voice evaluation dataset manifest
- Deployment/IaC configuration
- SBOM and dependency lockfiles
- Production runbooks

### T.6 Credentials and external accounts

The following cannot be supplied by this document and must be provided or approved separately:

- Domain/DNS control
- Production cloud account
- Telephony account and numbers
- STT/TTS/LLM paid accounts
- WhatsApp Business account and approved templates
- Hotel guest-payment merchant accounts
- StayZa platform subscription merchant account
- Email/SMS provider accounts
- Object storage and secret manager
- Monitoring/error-tracking accounts
- Legal business, GST, invoicing, and banking details

Store credentials only in approved secret systems. Never place them in Markdown, source control, screenshots, prompts, or brand packages.

For Codex cloud tasks, do not design the implementation workflow around production secrets being available to the agent during normal execution. Use simulators, local development with controlled credentials, or CI/CD jobs that retrieve secrets directly from the production secret manager. Codex should build and test the integration contract without printing or persisting the real secret.

### T.7 Human approval gates

Codex cannot independently certify production readiness. Human approval is required for:

- `HUM-M1-ACCESSIBILITY` and explicit Milestone 1 acceptance before Milestone 2
- `COM-M2-ICP` and `COM-M2-LOI` before Milestone 2 acceptance
- Separate synchronized-diff acceptance before CR-0004 becomes `Implemented`
  and any bounded M3 preparation begins
- `COM-D-FUNDS` and `LEGAL-D-ACTIVATION` before Milestone 11
- Each nested `PROVIDER-D-ELIGIBILITY` slice before its Milestone 12 activation
- `LEGAL-M15-N8N-LICENSE` before Milestone 15 n8n deployment
- `HUM-M16-SECURITY-ACCEPTANCE` before Milestone 17
- `HUM-M16-GO-LIVE` separately before Milestone 17
- Final visual design and SVG/logo fidelity
- Native-language STT/TTS acceptance
- Real telephony quality
- Hotel policies and rates
- Legal/privacy/recording/Aadhaar wording
- Payment merchant setup
- Production DNS and secrets
- Security findings
- Pilot go-live
- Public marketing claims
- Pricing after pilot cost measurement

The two Milestone 16 decisions are distinct and both must be current. Approval
of CR-0001/ADR-0012 or the original CR-0004 decision is not product
implementation approval, provider selection, production deployment, or final
synchronized-diff acceptance.

### T.8 What Codex can and cannot complete

Codex can implement:

- Repository and environments
- Frontend, backend, voice, automation, tests, documentation, and IaC
- Provider adapters and simulators
- Customer-funded staging after its commercial/legal/inventory gates exist
- Production deployment only after accounts, evidence, and every responsible-
  human gate exist
- Regression, security, and accessibility checks

Codex cannot guarantee:

- Provider account approval
- Commercial pricing
- Legal compliance without professional review
- Native voice quality without human testing
- Real production reliability without pilot evidence
- A complete production system from one unattended prompt
- Acceptance of its own security, accessibility, native-language, legal,
  commercial, or go-live evidence
- Progress through an unresolved, rejected, expired, or stale external gate

The correct delivery model is dependency-gated milestone implementation with
review, testing, evidence-controlled promotion, and explicit rollback.

---

# FINAL PRODUCT COMMANDMENT

StayZa succeeds only when it is simultaneously:

- Easy for the guest
- Useful for the hotel
- Safe for bookings and payments
- Natural in voice
- Honest about limitations
- Profitable at scale
- Configurable per property
- Reliable for the first 5–20 hotels
- Extensible for future hospitality agents
- Recognizably StayZa

> **STAYZA — STAY. ARRIVE. CONNECT.**
