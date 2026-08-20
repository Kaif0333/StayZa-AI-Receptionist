# StayZa Specifications

This file is the entry point for implementation specifications.

## Authority

Repository precedence (highest to lowest):

1. Safety, legal, privacy, tenant isolation, booking integrity, and payment integrity rules
2. `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md` — product and engineering source of truth
3. Accepted ADRs in `docs/11-adrs/` (includes ADR-0012 `Accepted`)
4. Approved supplements (`docs/00-governance/APPROVED_SUPPLEMENTS.md`)
5. Accepted change requests (use the authoritative register at `docs/00-governance/change-requests/README.md` for CR-0001 through CR-0004 and each implementation state)
6. Active milestone implementation plan
7. Focused specification documents
8. Implemented tests and code
9. Mockups and exploratory notes

No source at a lower priority may silently override a higher-priority source.
No derivative index, machine catalog, or evidence document may be elevated above
its governing human-authority specification.

The Master Bible wins in every conflict. Approved supplements may elaborate
areas the Bible intentionally leaves high-level, especially future modules and
repository-specific execution.

## Roadmap redesign

The revenue-gated M0–M22 roadmap is accepted under CR-0001 / ADR-0012. Key
artifacts:

- Roadmap: `docs/08-roadmap/ROADMAP.md`
- Machine contract: `machine/roadmap.json`
- CR: `docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md`
- ADR: `docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md`
- Evidence: `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md`
  (candidate, pending responsible-human acceptance)


## Core product specifications

- Product requirements: `docs/01-product/PRODUCT_REQUIREMENTS.md`
- PRD: `docs/01-product/PRD.md`
- SRS: `docs/01-product/SRS.md`
- MVP scope: `docs/01-product/MVP_SCOPE.md`
- User stories: `docs/01-product/USER_STORIES_AND_ACCEPTANCE_CRITERIA.md`
- Requirements traceability: `docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md`
- Hotel configuration: `docs/01-product/HOTEL_CONFIGURATION_CATALOG.md`
- Notifications: `docs/01-product/NOTIFICATION_MATRIX.md`

## Design specifications

- UI/UX: `docs/02-design/UI_UX_SPEC.md`
- Component inventory: `docs/02-design/COMPONENT_INVENTORY.md`
- Forms and validation: `docs/02-design/FORM_VALIDATION_CATALOG.md`
- Content design: `docs/02-design/CONTENT_DESIGN_AND_COPY.md`
- Accessibility/localization: `docs/02-design/ACCESSIBILITY_AND_LOCALIZATION.md`

## Architecture specifications

- System: `docs/03-architecture/SYSTEM_ARCHITECTURE.md`
- Domain: `docs/03-architecture/DOMAIN_MODEL.md`
- Data dictionary: `docs/03-architecture/DATA_DICTIONARY.md`
- API: `docs/03-architecture/API_SPEC.md`
- Webhooks: `docs/03-architecture/WEBHOOK_CONTRACTS.md`
- API errors: `docs/03-architecture/API_ERROR_CATALOG.md`
- Events/analytics: `docs/03-architecture/ANALYTICS_EVENT_TAXONOMY.md`
- Feature flags: `docs/03-architecture/FEATURE_FLAG_STRATEGY.md`
- Integration contracts: `docs/03-architecture/INTEGRATION_CONTRACTS.md`

## Voice specifications

- Voice product: `docs/04-voice-ai/VOICE_AI_SPEC.md`
- Runtime: `docs/04-voice-ai/VOICE_RUNTIME_ARCHITECTURE.md`
- Flow catalog: `docs/04-voice-ai/VOICE_FLOW_CATALOG.md`
- Prompt registry: `docs/04-voice-ai/PROMPT_REGISTRY.md`
- Evaluation: `docs/04-voice-ai/VOICE_EVALUATION_PLAN.md`
- Call quality: `docs/04-voice-ai/CALL_QUALITY_MONITORING.md`

## Production specifications

- Secure SDLC: `docs/06-security/SECURE_SDLC.md`
- Dependency/version policy: `docs/07-engineering/DEPENDENCY_AND_VERSION_POLICY.md`
- Performance budget: `docs/07-engineering/PERFORMANCE_BUDGET.md`
- Load/chaos testing: `docs/07-engineering/LOAD_AND_CHAOS_TEST_PLAN.md`
- Operations manual: `docs/07-engineering/OPERATIONS_MANUAL.md`
- Production readiness: `docs/08-roadmap/PRODUCTION_READINESS_REVIEW.md`

## Future product specifications

See `docs/12-future/README.md`.


## Additional production policies

- API compatibility: `docs/03-architecture/API_VERSIONING_AND_COMPATIBILITY.md`
- Database query/indexing: `docs/03-architecture/DATABASE_INDEXING_AND_QUERY_POLICY.md`
- Queue retry/dead letter: `docs/05-automation-messaging/QUEUE_RETRY_AND_DLQ_POLICY.md`
- Data export/deletion: `docs/06-security/DATA_EXPORT_AND_DELETION_RUNBOOK.md`
- SLO/SLA: `docs/07-engineering/SLO_AND_SLA_POLICY.md`
- FinOps: `docs/07-engineering/FINOPS_AND_COST_CONTROLS.md`
- SEO/content: `docs/02-design/SEO_AND_CONTENT_STRATEGY.md`
