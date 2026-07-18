# Environment setup and promotion boundaries

> **Authority:** ADR-0012 and the StayZa Master Product and Development Bible. No deployed staging or production environment is claimed by this document.

## Seven-stage progression

| Stage | Purpose and data | Secrets and providers | Entry and exit boundary |
|---|---|---|---|
| Local | Developer tests with synthetic, seeded, or licensed fixture data only; no guest or hotel-operational data | Local-only credentials and provider simulators; no production secrets | M00/M01 commands and focused tests pass in a non-synced checkout |
| CI | Ephemeral validation of an untrusted revision with synthetic data | Read-only repository token, no production secrets, no live providers | Required checks pass; outputs remain untrusted evidence candidates |
| Preview | Ephemeral review of a specific revision; synthetic demonstration data only | No production credentials or provider exports; no connection to customer systems | Revision, owner, expiry, teardown, and access boundary are recorded |
| Pre-revenue public | Static/low-cost discovery and consented business-contact lead intake; no guest or hotel-operational data | No hotel provider credentials; hard abuse and spend controls | M02 gates and a funded exception, if any, are recorded |
| Customer-funded staging | Production-like rehearsal only after eligible funding and activation decisions | Separate least-privilege staging credentials and separately approved provider slices | M11/M12 evidence, backup/restore, monitoring, caps, and rollback are current |
| Paid supervised pilot | One paid property with approved live-data, provider, support, legal, and human gates | Property-scoped credentials, independent voice pause, and hard cost/quota controls | M13–M17 gates and both M16 human decisions are accepted and current |
| Revenue scale | Bounded expansion only after the preceding commercial/operational gate | Per-environment credentials, measured capacity, and reviewed provider routes | M18–M21 caps and revalidation evidence govern each expansion |

Progression is dependency- and evidence-driven, never automatic. CI and Preview are credential-free for production systems. Customer-funded staging is not production, and neither staging nor a paid supervised pilot currently exists merely because its criteria are documented.

## Data and workspace rules

- A OneDrive-synced repository or worktree is source-only. Do not run bootstrap, tests, builds, screenshots, recordings, exports, or provider tools there if they create ignored `.env`, `.runtime`, `artifacts`, `test-results`, caches, databases, logs, or other runtime material.
- Use a dedicated non-synced clone/worktree and keep runtime volumes outside any synchronized folder. Existing commands that write repository-local runtime state make a synced checkout non-compliant for execution until those paths are relocated.
- There must be no production secrets or real guest data, real hotel-operational data, provider exports, recordings, screenshots, or ignored `.env` files in a OneDrive-synced repository or worktree.
- Future live secrets enter only an authorized runtime or protected CI environment from an approved non-synced secret system. Never copy them into source, shell history, fixtures, logs, screenshots, support tickets, or evidence.
- Public lead intake is business-contact-only, consented, minimized, access-controlled, rate-limited, retained/deleted by policy, and never used to collect guest stays, room inventory, payment details, recordings, or operational exports.

## Local baseline

The repository pins its toolchain and exposes root commands through the declared package scripts. A compliant non-synced checkout uses local PostgreSQL, Redis, object-storage simulation, seeded demo properties, provider simulators, and health checks. Production credentials are never required for normal development. Destructive reset is explicit, bounded to the local runtime, and never targets an arbitrary or synced path.

## Promotion record

Every environment activation records the revision/artifact digest, data class, provider mode, activation owner, approver, funding decision, INR cap, expiry, quota alert, shutoff/fallback, evidence IDs, rollback/disable procedure, and teardown owner. Missing or stale fields fail closed.
