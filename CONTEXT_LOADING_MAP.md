# Context Loading Map

The complete pack should not be loaded into every AI session.

## Always load

- Root `AGENTS.md` or `CLAUDE.md`
- `START_HERE.md`
- `SOURCE_OF_TRUTH.md`
- `EXECUTION_BASELINE.md`
- Active milestone contract
- Active repository-specific implementation plan
- Current status

## Load by task

### Product/requirements

- PRD
- SRS
- User stories
- Traceability
- Relevant future-module spec

### Frontend/UI

- UI/UX spec
- Information architecture
- Component inventory
- Forms/copy/accessibility
- Brand files and manifest
- API/error contracts for the affected screens

### Backend/domain

- Domain model
- Database schema/data dictionary
- State machines
- API/events
- Multi-tenancy/RBAC
- Relevant ADR

### Booking/payment

Also load:

- Booking/payment override instructions
- Webhook contracts
- Error catalog
- Concurrency/idempotency tests
- Security data classification

### Voice

- Voice runtime
- Provider strategy
- Flow catalog
- Tool contracts
- Prompt registry
- Language rollout
- Evaluation gates

### n8n/messaging

- n8n specification
- Credential/license policy
- Workflow catalog
- Queue retry/DLQ
- Notification matrix

### Infrastructure/release

- Deployment
- CI/CD
- Observability
- Backup/DR
- SLO/SLA
- Load/chaos
- Production-readiness review

## Do not load by default

- Unrelated future-module specifications
- Historical superseded notes
- All 17 milestone contracts
- Every ADR
- Every template
- Full provider reference material

Focused context improves adherence and reduces contradictory interpretation.
