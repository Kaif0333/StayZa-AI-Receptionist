# Data Migration and Backfill Policy

## Schema migration

- Forward-compatible application rollout where practical
- Additive before destructive
- Index concurrently where supported
- Avoid long table locks
- Validate on production-like volume
- Rollback or roll-forward plan

## Backfill

- Idempotent
- Batched
- Resumable
- Observable
- Tenant-scoped
- Does not bypass audit/security
- Verifies counts and invariants

## Destructive change

Requires:

- Backup
- Explicit approval
- Retention/legal review
- Export path if needed
- Dry run
- Post-migration validation
