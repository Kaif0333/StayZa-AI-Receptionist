# Subdomain and Network Architecture

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define public, authenticated, webhook, voice, asset, and private-service boundaries.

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
