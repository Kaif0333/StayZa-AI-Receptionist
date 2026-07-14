# Repository Structure

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define the monorepo, modular backend, voice service, frontend apps, automation, infrastructure, tests, and docs.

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
