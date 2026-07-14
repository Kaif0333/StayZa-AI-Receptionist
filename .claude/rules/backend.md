---
paths:
  - "services/backend/**/*.py"
---

# Backend Rules

- Routes remain thin.
- Tenant scope and permission checks are mandatory.
- Domain/application services own business behavior.
- Side-effecting commands require idempotency, audit, and transactions where applicable.
- Provider-specific behavior stays behind adapters.
