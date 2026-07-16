# Decision Log

Approved architecture decisions are stored under `docs/11-adrs/`. Legacy paths named by the Master Bible resolve through compatibility pointers under `docs/decisions/`; those pointers do not create or renumber ADRs.

## Accepted decisions

| ADR | Decision |
|---|---|
| 0001 | Modular monolith first |
| 0002 | Deterministic booking and payment authority |
| 0003 | Provider adapter architecture |
| 0004 | Pipecat and Pipecat Flows |
| 0005 | n8n safety and license boundary |
| 0006 | PostgreSQL multi-tenancy and inventory integrity |
| 0007 | Three semantic interface modes |
| 0008 | Voice-to-WhatsApp default booking |
| 0009 | Customer-funded production activation |
| 0010 | Separate guest payments and platform billing |
| 0011 | Authentication session and RLS boundaries |

## Proposed decisions

Proposed decisions carry no architecture authority until their explicit
responsible-human approval rule is satisfied.

| ADR | Decision | Status |
|---|---|---|
| 0012 | Revenue-gated environment and provider promotion | Proposed; atomic with CR-0001 |

A new decision that changes architecture must use the ADR template and update this log.
