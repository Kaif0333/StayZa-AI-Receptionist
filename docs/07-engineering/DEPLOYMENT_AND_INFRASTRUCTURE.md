# Deployment and infrastructure

**Current approved Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`

> **Current state:** No customer-funded staging, pilot, or production deployment has yet been completed or evidenced by this document.

## Audience and network boundaries

Retain distinct marketing, guest, hotel workspace, API/webhook, internal administration, and automation audiences through logical subdomain, ingress, session-cookie, CORS/CSRF, authorization, and rate-limit boundaries. Public assets never share authorization with private object storage. Provider webhooks enter dedicated authenticated, replay-protected endpoints and cannot call internal URLs.

| Logical host | Audience and cookie/service boundary |
|---|---|
| `stayza.ai` | Public marketing and separately scoped lead intake; no hotel/admin session authority |
| `app.stayza.ai` | Authenticated hotel workspace with host-scoped secure cookies and CSRF protection |
| `admin.stayza.ai` | Internal administration with separate audience, stronger reauthentication, and no casual guest browsing |
| `api.stayza.ai` | Explicit app/admin/service token audiences; backend authorization remains authoritative |
| `hooks.stayza.ai` | Provider-only ingress; no browser session cookies, redirects, or implicit tenant selection |
| `voice.stayza.ai` | Narrow voice-worker/service audience with independently revocable identity and control |
| `assets.stayza.ai` | Public approved media only; never private imports, recordings, exports, or tenant objects |

Internal n8n editors, databases, Redis, queues, storage administration, monitoring, and secret systems have no public logical host. CORS and cookies are allowlisted per audience; a parent-domain cookie, wildcard origin, or shared credential must not collapse these boundaries.

## Compact first-pilot topology

Eligible funding may support static/low-cost marketing and compact first-pilot compute for Next.js and the FastAPI modular monolith; scale-out is evidence-driven, not mandatory before the first pilot. The live-data baseline requires:

- managed PostgreSQL with automated backup, point-in-time recovery, scoped non-bypass application roles, controlled migrations, and measured restore;
- private object storage with organization/property prefixes, signed short-lived access, malware quarantine, lifecycle controls, and denial tests;
- non-authoritative Redis for cache, rate limit, locks, and queue transport; PostgreSQL remains authoritative for inventory, booking, payment, audit, outbox, and inbox state;
- Celery worker and Beat as separate processes, initially colocated on compatible compute only where resource isolation, restart, monitoring, and independent control remain safe;
- an independently controllable voice worker before live calls, with its own capacity, provider routing, emergency pause, graceful drain, and no authority to confirm unverified facts;
- monitoring, quota/cost alerts, human/WhatsApp fallback, controlled rollback, and tested manual operation.

n8n is not a first-pilot prerequisite. If later admitted at M15, it is isolated and cannot control availability, confirmation, payment truth, refunds, overlap, permissions, or live-call decisions.

## Activation and migration

Before live data, verify eligible funding, data/legal decisions, property scope, provider eligibility, secret source, backup/PITR, restore evidence, encryption/signing-key recovery, voice isolation, support coverage, cost caps, observability, incident and rollback drills, and both M16 human decisions. Migrations run as a controlled one-shot job, are backward-compatible across the deployment window, and have tested downgrade or forward-repair behavior.

Managed PostgreSQL uses two independently injected connections. Runtime API and
worker processes use only the pooled `stayza_app` credential; the controlled
migration job uses only a direct schema-owner credential and `NullPool`. Both
connections require hostname-verifying TLS and an integrity-controlled CA root.
The runtime starts only after querying PostgreSQL itself to prove
`session_user = current_user = stayza_app`, `NOSUPERUSER NOCREATEDB
NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS`, no inbound/outbound role
membership, no database-object ownership in any catalog class, no effective
database/schema `CREATE` or database `TEMPORARY`, no grant option, and no object
access outside the exact public-schema manifest of 23 named relations and 12
named function signatures. Direct sequence/type/column grants, extra relation
or function privileges, and effective or `PUBLIC` access through accessible
non-system schemas all fail closed. The pre-migration bootstrap removes role
memberships and known destructive grants and revokes database `TEMPORARY` from
`PUBLIC` in the dedicated database; provider-service compatibility must be
proved in synthetic staging. Startup still rejects unknown ACL catalog entries
or drift. Provider routing usernames and repository integrations are not proof
of that role boundary.

Deployments use immutable artifacts, checksum plus signature or attestation, exact configuration revision, least-privilege identities, health/readiness checks, and staged smoke tests. Active calls are drained rather than cut. Failed verification pauses promotion and restores the last known-safe revision or manual/supervised mode.

## Capacity progression

Measured CPU, memory, database connections/locks, Redis pressure, queue lag, storage throughput, provider quota/latency, and voice session utilization drive expansion. Capacity work begins before sustained forecast exceeds 60% of tested safe capacity. At least 20 concurrent synthetic voice sessions remain an M16 gate; it is not proof of live capacity by itself.
