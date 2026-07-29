# Milestone 2 rollback and disable report

**Evidence date:** 29 July 2026
**Overall state:** source and local disable paths are bounded and tested;
production rollback is not applicable or approved because no deployment exists.

## Change boundary

The stacked Milestone 2 candidate adds the public route system, deterministic
demo, campaign media, self-hosted fonts, secure business-lead service,
aggregate first-party analytics, migrations `0006` and `0007`, generated API
contracts, tests, and evidence. It does not add a live voice, messaging,
payment, inventory, booking, or hotel-provider connection.

Rollback must target Milestone 2 commits only. Repository recovery, Milestone 0,
Milestone 1, and teammate work must not be reset or rewritten.

## Disable paths

| Surface | Safe path | State effect |
|---|---|---|
| Business lead intake | Set `PUBLIC_LEAD_INTAKE_ENABLED=false`, `PUBLIC_LEAD_OPERATIONAL_READY=false`, and `NEXT_PUBLIC_STAYZA_LEAD_INTAKE_ENABLED=false`; rebuild the web app. | New forms and writes fail closed. Existing encrypted records remain governed by export/deletion/retention policy. |
| Public analytics | Set `PUBLIC_ANALYTICS_ENABLED=false`, `PUBLIC_ANALYTICS_OPERATIONAL_READY=false`, and `NEXT_PUBLIC_STAYZA_ANALYTICS_ENABLED=false`; rebuild. | New consent UI/events stop. Existing aggregate rows remain until approved purge/retention. |
| Synthetic demo | Remove its navigation/route in a focused forward revert or replace it with a factual unavailable notice. | Browser-only state disappears; no provider/server state needs reconciliation. |
| Hero/media/design tokens | Forward-revert the v5 hero, supporting homepage media, six page-specific v2 editorial sources, responsive art direction/quality configuration, route product frames, `vision-board.css`, `motion.css`, semantic token source, regenerated UI tokens, and their source references/provenance as one reviewed unit; rebuild. | No official logo or customer data changes. |
| Whole candidate | Forward-revert coherent Milestone 2 commits or promote the validated recovery parent. | Migrations remain forward-history artifacts unless a reviewed local-only downgrade is explicitly required. |

The default-disabled lead and analytics paths are browser- and unit-tested.
Production runtime flags, previous-artifact promotion, cache invalidation, DNS,
CDN, and hosting rollback are not yet present.

The coherent visual rollback unit is:

- `apps/marketing-web/public/images/marketing/stayza-resort-assistant-hero-v5.png`;
- `apps/marketing-web/public/images/marketing/stayza-assistant-listening-v1-320.webp`;
- `apps/marketing-web/public/images/marketing/stayza-voice-waveform-v1.webp`;
- `apps/marketing-web/public/images/marketing/voice/india-first-front-desk-listening-v1.webp`;
- `apps/marketing-web/public/images/marketing/human-control/hotel-team-handoff-v1.webp`;
- `apps/marketing-web/public/images/marketing/property-contexts/india-hospitality-property-rail-v1.webp`;
- `apps/marketing-web/public/images/marketing/product/stayza-synthetic-operations-workspace-v2.png`;
- `apps/marketing-web/public/images/marketing/solutions/india-hospitality-contexts-desktop-v2.png`;
- `apps/marketing-web/public/images/marketing/solutions/india-hospitality-contexts-mobile-v2.png`;
- `apps/marketing-web/public/images/marketing/pricing/verified-commercial-review-v2.png`;
- `apps/marketing-web/public/images/marketing/resources/hotel-operations-learning-v2.png`;
- `apps/marketing-web/public/images/marketing/company/india-hotel-field-discovery-v2.png`;
- `apps/marketing-web/src/components/public-site/page-shell.tsx`;
- `apps/marketing-web/src/components/public-site/route-hero-visual.tsx`;
- `apps/marketing-web/next.config.ts`;
- `apps/marketing-web/src/app/vision-board.css`;
- `apps/marketing-web/src/app/motion.css`;
- `machine/design-tokens.json`; and
- regenerated `packages/ui/src/styles/tokens.css`.

The components, tests, metadata, evidence, and image-provenance records that
reference those files must move with the same forward revert. Do not delete or
rewrite shared history to perform this rollback.

## Stop/review triggers

Stop promotion or disable the affected surface for a security/privacy control
failure, missing owner, cap/retention failure, misleading product claim,
brand/rights rejection, serious accessibility regression, performance-budget
miss, dependency/secret/header regression, corrupted lead data, or
security/legal/release-owner rejection.

Before deployment, execute and record the actual hosting rollback, previous
artifact promotion, cache invalidation, environment removal, migration
compatibility, encrypted-data preservation/deletion, alerting, incident owner,
and recovery-time expectation.

This report does not close Milestone 1 acceptance, human accessibility, legal,
contact ownership, lead operations, field performance, discovery, LOI,
GitHub-security, or production-approval gates.
