# StayZa Repository Instructions for Codex and Agentic Engineers

## Source of truth

Read in this order:

1. `docs/00-governance/SOURCE_OF_TRUTH.md`
2. `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`
3. Active milestone contract and implementation plan
4. Relevant focused specifications
5. Any closer `AGENTS.md` or `AGENTS.override.md`

The Master Bible overrides older chats, drafts, mockups, and exploratory provider recommendations.

## Non-negotiable rules

- AI communicates; deterministic backend services validate; PostgreSQL protects inventory; verified provider events protect online payments; humans control exceptions.
- The LLM must never invent availability, price, tax, policy, payment state, booking state, discount authority, cancellation, or refund result.
- n8n must never control availability, booking confirmation, payment verification, refunds, room overlap, permissions, or live-call decisions.
- Do not place hotel-owned third-party credentials in self-hosted n8n without an approved licensing path.
- Payment screenshots never confirm online payments.
- Every critical booking field must be explicitly confirmed.
- Uncertainty must lead to clarification, WhatsApp continuation, callback, or human handoff.
- Enforce tenant isolation, RBAC, audit, idempotency, encryption, retention, and provider timeouts.
- Preserve official StayZa brand assets. Approve vector recreations visually.
- Implement Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark through semantic tokens.
- Build mobile-first guest flows and simple interfaces for users with low digital literacy.
- Do not publish fake customer counts, certifications, accuracy, uptime, security, or revenue claims.
- Do not depend on production secrets being available to a cloud agent during normal execution.

## Architecture

- Next.js, React, TypeScript
- Tailwind, shadcn/ui, Radix; React Aria where advanced accessibility is needed
- FastAPI modular monolith
- PostgreSQL and Alembic
- Redis, Celery, Celery Beat
- Transactional outbox
- Pipecat and Pipecat Flows
- Self-hosted n8n for approved internal automation
- Provider adapters for telephony, STT, TTS, LLM, WhatsApp, payments, email, SMS, and storage
- SSE for ordinary dashboard updates; WebSockets only when genuinely required

## Execution method

- Work one approved milestone at a time.
- Narrow exception: only after `CR-0004` reaches `Implemented`, the exact
  assumption-gated Milestone 3 preparation lane in that record may run while
  Milestone 2 remains active. The exception is synthetic-only,
  local/CI/preview, provider-free, zero-recurring-spend, reversible, and cannot
  accept M02 or M03, begin M04, enable imports or transactional state, use real
  hotel/guest/candidate data, or promote public claims.
- Inspect the repository before creating the exact implementation plan.
- Use failing tests first for booking, payments, tenancy, permissions, usage, and voice tools.
- Keep business logic out of routes, React components, n8n, and provider adapters.
- Pin dependencies and model IDs.
- Use simulators if external credentials are unavailable.
- Run focused tests, relevant full suites, lint, type checks, and security checks.
- Record evidence before claiming completion.
- Update `docs/implementation/status.md`.
- Commit small coherent changes.

## Approval required before

- Production deployment
- Provider replacement
- Critical state-machine change
- Public pricing change
- Official logo replacement
- Enabling a new production language
- Retention, recording, Aadhaar, or identity-policy change
- Production secret rotation
