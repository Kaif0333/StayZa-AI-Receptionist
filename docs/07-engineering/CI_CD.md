# CI/CD and Environment Promotion

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define environments, checks, immutable builds, migration jobs, smoke tests, feature flags, and rollback.

---

# 39. CI/CD AND ENVIRONMENT PROMOTION

## 39.1 Environments

- Local
- Test
- Staging
- Production

Never test new provider configuration directly in production.

## 39.2 CI checks

- Format
- Lint
- Type check
- Unit tests
- Integration tests
- Migration check
- Frontend tests
- Accessibility smoke
- Build
- Container scan
- Dependency scan
- Secret scan

## 39.3 Deployment

- Build immutable images.
- Apply migrations as controlled job.
- Deploy API/web/worker.
- Run smoke tests.
- Promote voice provider config.
- Monitor.
- Roll back if needed.

## 39.4 Feature flags

Use flags for:

- Language
- Provider
- Document upload
- Pre-check-in
- Group booking
- Advanced analytics
- New voice
- New flow
- New UI

---
