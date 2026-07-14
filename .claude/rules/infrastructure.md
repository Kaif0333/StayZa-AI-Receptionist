---
paths:
  - "infra/**/*"
  - ".github/workflows/**/*.{yml,yaml}"
  - "compose.yaml"
  - "docker-compose.yml"
---

# Infrastructure Rules

- Infrastructure as code.
- Separate staging and production.
- No secrets in files or CI logs.
- Production database requires PITR and restore testing.
- Deployments require health checks, rollback, observability, and human approval.
