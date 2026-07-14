# Code Style

## Python

- Typed functions and domain value objects
- Ruff formatting/lint
- MyPy or Pyright
- FastAPI routes remain thin
- SQLAlchemy repositories remain tenant-scoped
- No giant utility modules
- Explicit domain errors

## TypeScript

- Strict mode
- Typed API client
- No `any` without documented reason
- Accessible components
- Server/client boundaries explicit
- Business truth not duplicated in frontend

## SQL

- Migrations only
- Constraints for integrity
- Reversible where possible
- Explain data backfills
- No destructive production migration without approved runbook
