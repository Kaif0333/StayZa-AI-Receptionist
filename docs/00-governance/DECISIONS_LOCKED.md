# Locked Decisions

The following decisions must not be revisited during ordinary implementation:

- Product: India-first AI hospitality platform
- First product: StayZa AI Front Desk
- Initial scale: 5–20 hotels and at least 20 tested concurrent voice sessions
- Guest flow: short voice call followed by minimal-step WhatsApp booking
- Human fallback: mandatory
- Critical authority: deterministic backend and PostgreSQL
- Online payment truth: signed provider event/reconciliation
- Architecture: modular monolith first
- Backend: Python and FastAPI
- Frontend: Next.js, React, TypeScript
- Database: PostgreSQL
- Async: Redis, Celery, Celery Beat, transactional outbox
- Voice: Pipecat and Pipecat Flows with replaceable STT/LLM/TTS providers
- Automation: self-hosted n8n only within documented safety/license boundaries
- Themes: Cloud Light, Warm Horizon Sunset, Midnight Stay Dark
- Branding: supplied StayZa assets are official source
- Paid plans include all core Front Desk features
- Production activation is customer-funded when founder funding is unavailable
- Revenue-gated environment and provider promotion follows ADR-0012
- Delivery follows the accepted M0–M22 dependency and external-gate model
- Implemented CR-0004 creates only its bounded synthetic M03 preparation lane
  through 11 November 2026 or an earlier revalidation trigger; it does not
  accept M02/M03 or create an M04 path
- Provider slices remain simulated until their own funding, eligibility,
  security, quality, and rollback evidence passes
- Compact first-pilot compute is permitted only with logical boundaries,
  managed backup/PITR, private storage, monitoring, rollback, and independently
  controllable voice operation
- No fake claims
- Future operational agents remain separate modules on shared platform entities/events

Changes require an approved ADR or change request.

The following remain deliberately undecided and are not locked by ADR-0012 or
CR-0001:

- Production provider selection or replacement
- Public pricing changes
- Production language activation
- Production deployment or secret rotation
