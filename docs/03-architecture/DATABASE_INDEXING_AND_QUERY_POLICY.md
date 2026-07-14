# Database Indexing and Query Policy

## Principles

- Transactional integrity first.
- Index actual access patterns.
- Every tenant-scoped query begins with tenant/property scope.
- Avoid unbounded list endpoints.
- Use explain plans for critical/slow queries.
- Do not hide N+1 queries behind ORM abstractions.

## Required index classes

- Tenant/property foreign keys
- Reservation reference
- Guest phone lookup hash
- Room number within property
- Allocation range/exclusion support
- Payment provider event/reference
- Call provider ID/start time
- Outbox unpublished/occurred time
- Usage property/day
- Audit actor/resource/time

## Query budgets

Critical dashboard and availability queries receive explicit p95 targets and production-like tests.

## Migrations

Create large indexes concurrently where supported. Monitor locks and rollback risk.

## Search

Use PostgreSQL search initially for guests, bookings, rooms, and calls. Add an external search engine only after measured need and an ADR.
