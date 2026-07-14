# StayZa Development Roadmap

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define the ordered delivery from repository foundation through pilot, rollout, and future modules.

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
