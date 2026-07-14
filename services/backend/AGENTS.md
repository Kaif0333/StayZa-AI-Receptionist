# Backend Instructions

- Domain services own operational truth.
- Every tenant-owned query is scoped and authorized.
- Routes remain thin.
- Critical commands require idempotency, permission, audit, and transaction handling.
- Use PostgreSQL constraints for integrity.
- Provider adapters normalize external behavior.
- Never put business logic in Celery tasks or n8n.
- Use failing tests first for booking, payments, tenancy, roles, and usage.
