# Master Bible ADR Compatibility Paths

The accepted ADR set is maintained under `docs/11-adrs/`. The Master Bible contains six earlier path/title references under `docs/decisions/`; the files in this directory resolve those references without copying, renumbering, or superseding an ADR.

| Legacy reference | Accepted ADR source |
|---|---|
| `ADR-0001-modular-monolith.md` | `../11-adrs/ADR-0001-modular-monolith-first.md` |
| `ADR-0002-provider-adapters.md` | `../11-adrs/ADR-0003-provider-adapter-architecture.md` |
| `ADR-0003-booking-integrity.md` | `../11-adrs/ADR-0002-deterministic-booking-and-payment-authority.md` and `../11-adrs/ADR-0006-postgresql-multi-tenancy-and-inventory-integrity.md` |
| `ADR-0004-pipecat-voice-runtime.md` | `../11-adrs/ADR-0004-pipecat-and-pipecat-flows.md` |
| `ADR-0005-n8n-boundary.md` | `../11-adrs/ADR-0005-n8n-safety-and-license-boundary.md` |
| `ADR-0006-theme-system.md` | `../11-adrs/ADR-0007-three-semantic-interface-modes.md` |

When adding a decision, follow `docs/11-adrs/README.md` and assign the next accepted ADR number there.
