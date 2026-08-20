# Information and Navigation Architecture

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define subdomains, application areas, routes, navigation, room workspace, and guest experience.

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
- Company
- Security
- Resources
- FAQ
- Legal pages
- Login
- Get Started

**No login is required** for public marketing, product education, pricing,
Synthetic demonstration, Demo/Founding Hotel applications, resources,
contact/help, privacy, or terms. **Login routes existing customers** to the
authenticated `app.stayza.ai` hotel-app boundary; it does not gate public
content or expose hotel operations on the public origin.

The minimum public route contract is:

| Public route | Purpose |
|---|---|
| `/` | Truthful product introduction and CTA |
| `/product` | Front Desk workflow and boundaries |
| `/solutions` and `/solutions/[property-type]` | Factual property-type examples |
| `/pricing` | Unchanged numeric commercial hypotheses; no activation promise |
| `/demo` | Consented business-contact demo application and Synthetic demonstration |
| `/founding-hotels` | Candidate-program application without implied acceptance |
| `/company` | Factual build principles, current pre-revenue position, and explicit non-claims |
| `/security` | Factual controls without unsupported certification claims |
| `/privacy` and `/terms` | Public legal information |
| `/contact` and `/help` | Public contact, assistance, and manual fallback |

Additional `/features`, `/how-it-works`, `/pilot`, `/resources`, `/faq`, and
`/get-started` routes may remain public. No marketing route requires an account.

The factual `/company` route collects no data and must not imply customers,
deployed hotel operations, certifications, funding, team scale, revenue,
provider activation, or production readiness. Its claims must be revalidated
as the product and company progress.

The public site must never expose internal operational endpoints, production
secrets, guest data, or hotel-operational data. Application intake is separately
scoped to consented business contacts and coarse qualification only; it cannot
accept inventory, rates, policies, bookings, payments, credentials, guest
records, or messages. If compliant capped durable storage fails, submission is
disabled and the public contact/manual fallback remains available.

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

Use synthetic data only and display the exact visible label **Synthetic
demonstration**. The experience cannot imply a live provider, live hotel
inventory, production readiness, customer deployment, or automatic activation.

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

Pricing and application CTAs lead to discovery/qualification. They do not
create an authenticated property, collect hotel-operational data, take an
unverified production payment, or promise self-service go-live.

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
