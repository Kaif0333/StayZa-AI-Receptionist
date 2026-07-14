# Infrastructure Instructions

- Infrastructure as code.
- Separate local, staging, and production.
- Production PostgreSQL has automated backups and PITR.
- Production secrets come from a secret manager, never prompts or repository.
- Use non-root containers, health/readiness checks, resource limits, graceful shutdown, immutable tags.
- Verify restore, rollback, monitoring, and 20-session capacity.
- Production deployment requires human approval.
