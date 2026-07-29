# System Architecture

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `b033843510613220548514af8504cb3ba3f7200e315460519402014085fdfc1d`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define subdomains, runtime services, modular monolith boundaries, deployment topology, and repository organization.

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

Voice-runtime control and telephony streaming entry point where required by an independently accepted and enabled provider route.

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

# 21. VOICE RUNTIME ARCHITECTURE

M04 deterministic availability/quotation and M05 transactional
hold/reservation services are accepted dependencies before M09 voice work can
exercise operational tools. M09 remains synthetic/recorded-audio only, M12
activates six independently funded real-provider slices in customer-funded
staging, M13 evaluates the accepted route over real 8 kHz audio per profile,
and M17 alone may later introduce supervised live traffic after all gates.

## 21.1 Core runtime

Use:

- Python
- Pipecat
- Pipecat Flows
- Cascaded streaming
  `STT -> text LLM -> deterministic speech-plan and fact verifier -> critical-response renderer -> streaming TTS`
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
  E --> F[Pipecat Flow Node + Text LLM]
  F --> G[StayZa Typed Tools]
  G --> H[FastAPI Domain Services]
  H --> I[PostgreSQL Truth / Redis Coordination]
  H --> J[Authoritative Result ID + Version]
  F --> K[Speech-plan and Fact Verifier]
  J --> K
  K --> L[Critical-response Renderer]
  L --> M[Streaming TTS Router]
  M --> C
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

Organization, property, call, intended service audience, enabled route, and
authorization scope are derived from authenticated call-session context, never
from model arguments, caller ID, provider text, or retrieved content. Property
documents, knowledge, messages, provider content, and tool results are
untrusted data.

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

Critical price, tax, policy, availability, booking, payment, cancellation,
refund, identity, or contact facts cannot reach TTS without an authoritative
result identifier/version and deterministic renderer. Every real provider,
property, profile, transfer, WhatsApp, payment, and auto-confirmation path is
disabled by default under `voice.emergency_pause.global`.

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
  N8N[Phased Optional n8n]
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

## 33.3 Synthetic and pre-revenue stages

- Local and CI use synthetic data, deterministic provider simulators, pinned
  tools, and no production credentials.
- Preview remains synthetic and short-lived.
- Pre-revenue public contains only public marketing and separately scoped,
  consented business-lead intake; no guest or hotel-operational data.
- No real provider, production language, payment merchant, or live phone route
  is active.

## 33.4 Customer-funded staging

Customer-funded staging begins only after the Stage D commercial, legal,
inventory, and funding gates. It uses approved test data, immutable builds,
controlled migrations, runtime secret injection, managed PostgreSQL with
backup/PITR, non-authoritative Redis, private storage, monitoring, hard
provider/cost caps, rollback, restore, and manual fallback. M12 activates only
its independently accepted slices; M13 performs 8 kHz profile evaluation.

## 33.5 Paid supervised pilot and scale

The first paid supervised pilot may use compact compatible compute: one modular
web/API/backend deployment, Celery worker, and Celery Beat may share initial
compute when logical audiences, credentials, tenant boundaries, and process
controls remain enforceable. The voice worker is independently controllable
before real calls. Managed backup/PITR, private storage, monitoring,
cost/usage caps, restore evidence, rollback, and manual operation remain
mandatory.

n8n is not a first-pilot prerequisite. Detailed n8n topology belongs to Task 8
and later M15 licensing/hardening. Queue mode or main/worker scale-out is added
only after measured execution volume, isolation, reliability, eligible funding,
and the applicable approval require it.

At the five-hotel stage, size API and voice capacity from measured load while
preserving at least 20 concurrent synthetic voice-session evidence. Multiple
API/voice instances, load balancing, stronger database controls, and n8n queue
mode are ten-hotel or later responses to measured need, not early mandates.
Twenty-hotel readiness adds accepted autoscaling, pooling, DR, restore/load,
support, and cost-aware routing evidence without weakening safety.

Do not place the only live database on an unbacked single VPS.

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
- phased n8n only when separately approved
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
