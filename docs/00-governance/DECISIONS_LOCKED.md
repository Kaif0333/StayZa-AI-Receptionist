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
- No fake claims
- Future operational agents remain separate modules on shared platform entities/events

Changes require an approved ADR or change request.
