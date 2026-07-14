# Deployment and Infrastructure

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define production topology, first 5–20 hotel stages, regions, containers, and capacity.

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
