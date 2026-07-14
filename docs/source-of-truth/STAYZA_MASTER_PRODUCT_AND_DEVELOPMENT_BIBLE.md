# STAYZA MASTER PRODUCT & DEVELOPMENT BIBLE

> **Classification:** Strictly Confidential — StayZa Internal Product, Engineering, Business, Voice AI, Design, Security, and Launch Specification  
> **Version:** 1.3 — Final Codex Handoff and License Review Edition  
> **Source-of-truth date:** 14 July 2026  
> **Last comprehensive review:** 14 July 2026  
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

Before enabling a language, test:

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

## 22.9 Free-tier and funding policy

Free tiers are for:

- Synthetic development
- Internal demos
- Provider comparison

Real hotel activation requires funded, production-appropriate providers. Pilot or subscription revenue must be collected before enabling billable live traffic when founder funding is unavailable.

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
  "enabled_languages":["en-IN","hi-IN","te-IN"]
}
```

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

## 24.3 Dataset

Per language:

- At least 500 utterances
- At least 100 complete booking conversations
- Multiple speakers
- Noise conditions
- Telephony encoding
- Dates and prices
- Names and locations
- Code mixing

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

A language remains disabled if it fails any critical release gate.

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

Initial:

- n8n main
- n8n worker
- PostgreSQL
- Redis queue
- HTTPS
- Encrypted credentials
- Restricted admin access
- Workflow backups
- Execution retention policy
- Separate staging and production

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
  N8N[n8n Main + Workers]
  PG[(Managed PostgreSQL + PITR)]
  REDIS[(Production Redis)]
  OBJ[(Private/Public Object Storage)]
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

## 33.3 Stage A — 1–5 paid hotels

Minimum production baseline:

- At least two API/web instances where platform support permits
- Voice workers sized to tested concurrency
- Celery worker and scheduler
- n8n with PostgreSQL and encrypted credentials
- Managed PostgreSQL with automated backups and point-in-time recovery
- Production Redis or a carefully managed persistent equivalent
- Private object storage
- HTTPS, WAF/rate limits, monitoring, alerts
- Human/WhatsApp fallback
- Separate staging and production credentials
- Tested restore procedure

Do not place the only production database on an unbacked single VPS.

## 33.4 Stage B — 5–10 hotels

- Multiple API and voice workers
- Load balancer/autoscaling
- Managed PostgreSQL performance monitoring
- Redis high availability where justified
- n8n queue mode
- Separate task queues
- Provider fallback
- On-call process
- At least 20 tested concurrent voice sessions
- Cost and quota alerts
- Dedicated staging

## 33.5 Stage C — 10–20 hotels

- Autoscaling app and voice workers
- Read models/analytics rollups
- Stronger disaster recovery
- Cost-aware provider routing
- Formal support hours and incident ownership
- Status page
- SLO reporting
- Capacity forecasts
- Database connection pooling
- Regular load and restore tests

## 33.6 Region selection

Prefer India or nearby low-latency regions where all required services and data terms permit.

Measure:

- Telephony to voice transport
- STT
- LLM
- TTS
- Internal tool call
- End-to-end first audio

Do not select a region solely by price.

## 33.7 Container and service requirements

Images/services:

- marketing web
- hotel/admin web
- API modular monolith
- voice worker
- Celery worker
- Celery Beat
- n8n main/worker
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

- Local
- Test
- Staging
- Production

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
- Promote voice provider config.
- Monitor.
- Roll back if needed.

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

## Milestone 0 — Repository, source of truth, and local platform

Deliverables:

- Monorepo
- AGENTS.md
- Docs
- Docker Compose
- Local Postgres
- Local Redis
- Local object storage
- CI
- Health endpoints
- Brand asset import
- Theme tokens

Acceptance:

- One command starts local stack.
- CI passes.
- Three theme shells render.
- API and DB health visible.

## Milestone 1 — Authentication, tenancy, and RBAC

Build:

- Registration
- Login
- Refresh
- Password reset
- Organization
- Property
- Membership
- Roles
- Permissions
- Audit
- Support access foundation

Tests:

- Cross-tenant denial
- Permission denial
- Session expiration
- Owner access
- Support grant expiration

## Milestone 2 — Public website and lead/pilot flow

Build:

- Marketing pages
- Demo form
- Pricing
- Pilot
- Security
- FAQ
- Login/get started
- n8n lead workflow
- Analytics consent
- SEO
- Performance

Acceptance:

- Mobile performance budget.
- No fake claims.
- Brand assets.
- Theme modes.
- Demo lead reaches CRM/internal task.

## Milestone 3 — Hotel onboarding

Build all onboarding steps, autosave, bulk room generator, CSV import, validation, submission, review, test checklist.

Acceptance:

- Owner can create 10 rooms and immediately see 10 room cards.
- Required policies validated.
- Progress persists.
- StayZa admin can request changes.

## Milestone 4 — Rooms, rates, policies, and availability

Build:

- Room types
- Rooms
- Conditions
- Rate plans
- Taxes
- Policies
- Knowledge base
- Availability search
- Price quote
- Room map

Tests:

- Capacity
- policy blockers
- rate dates
- taxes
- unavailable room
- room condition
- tenant isolation

## Milestone 5 — Holds and reservations

Build:

- Enquiry
- Quote
- Hold
- Expiry
- Confirmation state machine
- Manual booking
- Check-in/out
- Move room
- No-show
- Cancellation request
- Audit
- Outbox

Tests:

- Last-room concurrency
- Expiry
- duplicate command
- state transition denial
- overlap constraint

## Milestone 6 — Payments

Build:

- Gateway adapter
- Test mode
- Payment link
- Webhook
- Signature
- Idempotency
- Confirmation
- Invoice
- Reconciliation
- Refund request

Acceptance:

- No booking confirmation from screenshot.
- Duplicate webhooks safe.
- Wrong amount rejected.
- Room state updates after verified payment.

## Milestone 7 — Hotel dashboard

Build:

- Owner overview
- Front Desk
- Room grid
- Calendar
- List
- Timeline
- Bookings
- Guests
- Payments
- Alerts
- Side panels
- Mobile navigation
- Light/Sunset/Dark
- SSE updates

Acceptance:

- Non-technical usability test.
- Mobile urgent actions.
- Real-time update.
- Accessible.

## Milestone 8 — Voice foundation

Build:

- Pipecat service
- Transport interface
- STT adapter
- TTS adapter
- LLM adapter
- Session state
- VAD
- Barge-in
- Flow nodes
- Internal tool auth
- Synthetic browser/audio test harness
- Call records

Acceptance:

- Synthetic call completes availability flow.
- Tool calls are typed.
- Unknown policy triggers handoff.
- Provider can be swapped by config.

## Milestone 9 — Language flows and evaluation

Build:

- English
- Hindi/Hinglish
- Telugu
- Marathi
- Malayalam
- Pronunciation dictionaries
- Benchmark datasets
- Native voice review system
- Automated flow evaluation
- Latency metrics

Enable only languages that pass.

## Milestone 10 — Telephony and human transfer

Build:

- Exotel/SIP adapter
- Incoming call
- Streaming
- Status webhook
- Transfer
- Recording setting
- Failure fallback
- Concurrency
- Cost metering

Acceptance:

- Real phone call.
- Transfer succeeds.
- Transfer failure falls back.
- Call never invents booking.

## Milestone 11 — WhatsApp and guest booking

Build:

- Template management
- Booking card
- Pre-filled page
- Payment handoff
- Confirmation
- Reminders
- Delivery status
- Opt-out
- Localization

Acceptance:

- Call to WhatsApp to verified booking.
- Low-end mobile usability.
- Duplicate messages prevented.

## Milestone 12 — n8n automation

Deploy:

- Main/worker
- Queue mode
- Workflow library
- Settings UI
- Event signature
- Execution result
- Failure alerts
- Backups

Acceptance:

- Hotel-specific timing.
- Workflow disabled respects setting.
- Booking tables inaccessible to n8n.
- Retry safe.

## Milestone 13 — Insights, billing, and usage

Build:

- Call metrics
- Booking metrics
- Usage
- Plan
- Balance
- Threshold
- Top-up
- Billing page
- Daily summary
- Cost dashboard

Acceptance:

- Usage traceable to provider events.
- Active call not cut off.
- Pricing is configuration-driven.

## Milestone 14 — Security and production hardening

- Threat model
- Security scan
- Tenant tests
- File scanning
- Secret manager
- Rate limiting
- Backup/restore
- Incident runbook
- Load testing
- 20 concurrent calls
- Accessibility audit
- Privacy review
- Data retention

## Milestone 15 — Pilot

- 1–3 paid design-partner hotels
- Supervised mode
- Staff training
- Daily review
- Failure review
- 500–1,000 minutes
- Cost analysis
- Conversion analysis
- Pricing review
- Voice provider review

## Milestone 16 — 5, 10, and 20 hotel rollout

At 5:

- Upgrade voice/infrastructure.
- Provider fallback.
- Formal support schedule.

At 10:

- Multi-instance.
- Stronger DB/DR.
- Case studies.

At 20:

- Cost routing.
- SLO tracking.
- Status page.
- Stronger customer success.
- Plan next module.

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

# 42. POST-MVP AND LONG-TERM PLATFORM ROADMAP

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

---

# 44. DEFINITION OF DONE

StayZa MVP is not done until:

- Marketing site works.
- Account and billing work.
- Onboarding works.
- Ten rooms generate ten visual cards.
- Rates/policies work.
- Availability is deterministic.
- Holds prevent conflicts.
- Payment webhook confirms booking.
- WhatsApp continuation works.
- Voice flow works in enabled languages.
- Human transfer works.
- Dashboard updates live.
- n8n automation is configurable.
- Usage is measured.
- Audit works.
- Tenant isolation is tested.
- Backups restore.
- 20-call load test passes.
- Critical fields meet target after confirmation.
- Native voice rating passes.
- Pilot succeeds.
- No unresolved critical security issue.
- No fake public claims.

---

# 45. CODEX MASTER EXECUTION INSTRUCTIONS

Use the following as the top-level execution instruction:

> Build StayZa exactly according to `STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`. Treat the document as the sole product and engineering source of truth. Do not infer missing features, do not replace the brand, do not give the LLM authority over bookings or payments, and do not place critical logic in n8n. Implement the platform milestone by milestone using test-driven development, small commits, provider adapters, deterministic domain services, PostgreSQL integrity constraints, and production-grade observability. Preserve the approved StayZa brand assets and implement Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark using semantic design tokens. Build for 5–20 hotels, at least 20 concurrent voice sessions, mobile-first guest booking, accessible hotel operations, and language-specific voice evaluation. Use Pipecat and Pipecat Flows for the cascaded voice runtime, with configurable STT, TTS, LLM, telephony, WhatsApp, payment, and storage providers. Use FastAPI, PostgreSQL, Redis, Celery, transactional outbox, self-hosted n8n, Next.js, React, TypeScript, Tailwind, shadcn/ui, Radix, React Aria, Motion, Rive, and selective React Three Fiber/GSAP. Do not claim completion without tests and evidence. If a provider credential, legal approval, commercial quotation, or production account is unavailable, implement and test the adapter with a simulator, clearly document the blocker, and continue with all independent work.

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
- Lead creation
- n8n event
- Confirmation page
- No duplicate flood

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
- [ ] Human fallback tested
- [ ] AI pause available
- [ ] Unknown policy behavior tested
- [ ] Cross-tenant tests pass
- [ ] Recording notice configured
- [ ] Retention configured

### Operations

- [ ] Backups active
- [ ] Restore tested
- [ ] Alerts active
- [ ] Support contact shared
- [ ] Staff trained
- [ ] Supervised mode enabled
- [ ] Cost limits configured
- [ ] Usage thresholds configured

### Voice

- [ ] Critical field accuracy target met
- [ ] Native rating met
- [ ] Latency target met
- [ ] Barge-in works
- [ ] Noisy-call tests pass
- [ ] Transfer works
- [ ] Fallback works

### Commercial

- [ ] Pilot/plan paid
- [ ] Terms accepted
- [ ] Invoice information
- [ ] Provider capacity funded
- [ ] Support hours agreed

---

## APPENDIX P — FIRST 30 DAYS OF PILOT OPERATIONS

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

---

## APPENDIX Q — GLOSSARY

- **Allocation:** A room reserved for a stay period by a hold or reservation.
- **Critical field:** A value whose error could create a wrong booking or price, such as dates, guest count, room, or total.
- **Deterministic service:** Backend logic that returns validated operational truth rather than a generative guess.
- **Handoff:** Transfer or escalation from AI to authorized hotel staff.
- **Hold:** A temporary inventory allocation with an expiry.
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

### S.1 Version 1.3 comprehensive review, Codex handoff, and license corrections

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

### S.2 Requirement-to-implementation mapping

| Requirement | Primary specification | Primary milestone |
|---|---|---|
| Multi-tenant accounts and RBAC | Sections 6, 29, 31, 32 | Milestone 1 |
| Marketing and pilot acquisition | Sections 7, 8, 12 | Milestone 2 |
| Hotel onboarding | Section 13 | Milestone 3 |
| Room grid and availability | Sections 11, 14, 15 | Milestone 4 |
| Holds and safe reservations | Sections 16, 29 | Milestone 5 |
| Verified payments | Section 18 | Milestone 6 |
| Owner/front-desk dashboard | Sections 10, 11, 28 | Milestone 7 |
| Voice runtime | Sections 20–24 | Milestones 8–10 |
| WhatsApp booking | Sections 17, 25 | Milestone 11 |
| n8n automation | Sections 26–27 | Milestone 12 |
| Billing and usage | Section 35 | Milestone 13 |
| Security and production hardening | Sections 32–34, 36 | Milestone 14 |
| Pilot and rollout | Sections 40–41 | Milestones 15–16 |

### S.3 Dynamic validation gates

The document is internally authoritative, but these external facts require a dated check before activation:

- Provider availability, prices, quotas, and data terms
- Telephony commercial provisioning and concurrency
- Exact STT/TTS quality for each Indian language
- Payment and WhatsApp provider rules
- Tax, recording, privacy, Aadhaar, and identity-document requirements
- Production legal agreements and public claims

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

The roadmap in Section 40 defines product milestones, but Codex must create a separate implementation plan for every milestone after inspecting the current repository.

Each plan must include:

- Exact files to create or modify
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

A single prompt must not attempt all milestones in one unreviewed pass.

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

### T.8 What Codex can and cannot complete

Codex can implement:

- Repository and environments
- Frontend, backend, voice, automation, tests, documentation, and IaC
- Provider adapters and simulators
- Staging deployment
- Production deployment after accounts and approvals exist
- Regression, security, and accessibility checks

Codex cannot guarantee:

- Provider account approval
- Commercial pricing
- Legal compliance without professional review
- Native voice quality without human testing
- Real production reliability without pilot evidence
- A complete production system from one unattended prompt

The correct delivery model is milestone-by-milestone implementation with review, testing, and controlled promotion.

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
