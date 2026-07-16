# Milestone 4: Availability and quotation truth

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M04 |
| Stage | B |
| Status | `planned` |
| Type | `transactional_truth` |
| Critical path | `true` |
| Environment | `local_ci` |
| Provider mode | `none` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Booking-domain engineering owner |
| Reviewers | Project owner; product reviewer; security reviewer; database reviewer |

## Objective

Create the deterministic inventory, availability, rate, tax, policy, and
versioned quotation authority required before any hold, reservation, payment,
messaging, or voice journey can present operational facts.

## Required dependencies

- `M03` — Milestone 3 property and commercial configuration is explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work runs in local and CI environments using deterministic database and domain
fixtures. It has no external provider dependency and no recurring provider
spend. All data is synthetic or approved test data. This milestone defines
inventory-authority records but does not sign a hotel arrangement or activate
live inventory.

## Scope

- Model room operational conditions separately from occupancy and add time-bound blocks for maintenance, owner use, cleaning, safety, and out-of-service periods.
- Implement rate plans, date rules, day-of-week and occupancy adjustments, extra-person/bed rules, meal plans, deposits, minimum/maximum stay, and effective dates.
- Evaluate taxes and structured property policies deterministically from versioned configuration.
- Implement availability search for property-local half-open stay dates, room capacity, conditions, blocks, allocations, rates, policies, and operational buffers.
- Implement deterministic quote calculation with money in minor units, currency, night count, line items, tax breakdown, policy warnings, source versions, expiry/staleness markers, and a stable quote reference.
- Define the per-property inventory-authority mode, reconciliation interval, responsible person, stale-data behavior, and emergency-stop rule.
- Refuse or downgrade availability/quotation when required configuration is missing, conflicting, stale, out of effective date, or outside the signed authority boundary.
- Ensure the LLM, UI, n8n, and provider adapters can consume results but cannot calculate or override availability, final price, tax, or policy truth.
- Cover capacity, policy blockers, rate windows, taxes, unavailable rooms, room conditions, blocks, timezone/date boundaries, stale inventory, invalid versions, missing authority, and cross-tenant access.

## Explicit non-goals

- Creating holds, reservations, allocation state transitions, payment intents, or booking confirmations.
- Signing or activating a real hotel inventory-authority arrangement.
- Real PMS, OTA, channel-manager, telephony, messaging, or payment integration.
- Allowing the LLM, frontend, n8n, or provider adapters to determine inventory, price, tax, or policy.
- Treating cached/read-model state as the transactional source of truth.

## Security, privacy, and tenant impact

- Scope every room, block, rate, tax, policy, knowledge, authority, availability, and quote operation to the authenticated organization/property.
- Enforce permissions, RLS where applicable, foreign-key tenant consistency, immutable audit, request/trace IDs, and redacted operational logs.
- Reject cross-property IDs, stale versions, negative money, invalid date ranges, and unauthorized policy/rate changes.
- Cache only derived non-authoritative results with tenant-safe keys, bounded TTL, and explicit invalidation/staleness behavior.
- Expose no other tenant's inventory existence through timing, identifiers, errors, or counts.

## Required work method

- Create the exact M04 implementation plan after inspecting M03 accepted schemas, tenancy controls, migrations, and configuration evidence.
- Write failing domain, repository, API, and concurrency-adjacent tests before implementation.
- Keep rate, tax, policy, availability, and quotation rules in deterministic application/domain services with database constraints supporting invariants.
- Version all inputs that affect a quote and make stale-data behavior explicit.
- Run focused and relevant full suites, migrations, lint, strict types, tenant/security tests, performance checks, and repository validation before acceptance.

## Quantitative exit gates

- `QG-M04-AVAILABILITY-TRUTH` — all capacity, unavailable-room, condition, block, buffer, stay-range, and inventory-authority scenarios pass.
- `QG-M04-QUOTE-TRUTH` — all rate, tax, policy, money, version, expiry, and stale-data scenarios produce deterministic expected results.
- `QG-M04-TIMEZONE-TENANCY` — all property-local date/timezone boundaries and cross-tenant denial scenarios pass.

## Required evidence

- `EVID-M04-AVAILABILITY-QUOTATION` — planned: domain, database, API, version, money, rate, tax, policy, capacity, block, and unavailable-room evidence.
- `EVID-M04-INVENTORY-AUTHORITY` — planned: authority modes, reconciliation, responsible-person, stale-data, emergency-stop, and negative-path evidence.
- `EVID-M04-TENANT-TIMEZONE` — planned: RLS/permission, cross-tenant denial, property-local date, boundary, and leakage-review evidence.

## Rollback and disable path

Disable affected sale/quote paths and return an explicit unavailable,
stale-data, or staff-review result when inventory authority, configuration,
tenant scope, or calculation evidence is unsafe; invalidate derived caches,
preserve the last accepted configuration and immutable audit trail, and revert
the affected implementation without fabricating availability or price.

## Ownership and acceptance

- Owner: Booking-domain engineering owner.
- Reviewers: Project owner, product reviewer, security reviewer, and database reviewer.
- Acceptance authority: Project owner / responsible human after all quantitative gates and required evidence are current.
- Next milestone boundary: Milestone 5 remains blocked until Milestone 4 is explicitly accepted.
