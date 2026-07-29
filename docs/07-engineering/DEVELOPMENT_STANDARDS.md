# Engineering Standards

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `55343afa2670a5706d87380d2b9f6d09003d3ffde6f4b09975f4149f21d88706`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define language/tooling, TDD, commits, review, and code-quality requirements.

---

# 38. ENGINEERING STANDARDS AND DEVELOPER WORKFLOW

## 38.1 Languages

- TypeScript strict mode
- Python type checking
- SQL migrations
- JSON schemas where appropriate

## 38.2 Tools

- pnpm
- uv for Python
- Ruff
- MyPy or Pyright
- ESLint
- Prettier
- pytest
- Vitest
- Playwright
- Alembic
- Docker

## 38.3 TDD rule

For every critical domain rule:

1. Write failing test.
2. Run and verify failure.
3. Implement minimal code.
4. Run and verify pass.
5. Refactor.
6. Run full relevant suite.
7. Commit.

## 38.4 Commit style

Examples:

- `feat(bookings): add transactional room holds`
- `fix(payments): make gateway webhook idempotent`
- `test(voice): add Hindi date confirmation cases`
- `docs(architecture): record n8n safety boundary`

## 38.5 Code review checklist

- Tenant filter
- Permission
- Idempotency
- Audit
- Error handling
- Tests
- PII logging
- Provider timeout
- Accessibility
- Mobile behavior
- Migration rollback
- Performance

---
