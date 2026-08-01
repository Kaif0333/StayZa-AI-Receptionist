# Milestone 2 rollback and disable report

**Evidence date:** 1 August 2026
**Overall state:** source and local disable paths are bounded and tested; the
current pre-revenue Vercel marketing deployment has an explicit removal and
replacement path.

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
| Premium interaction layer | Forward-revert the kinetic heading, signal rail, authority-story components, native CSS spatial-depth attributes/keyframes, shared motion-controller changes, premium CSS, and their focused/browser tests as one unit. | Native scrolling and the merged static public content remain; no provider, database, payment, booking, or customer state requires reconciliation. |
| Hero/media/design tokens | Forward-revert the v5 hero, supporting homepage media, six page-specific v2 editorial sources, responsive art direction/quality configuration, route product frames, `vision-board.css`, `motion.css`, semantic token source, regenerated UI tokens, and their source references/provenance as one reviewed unit; rebuild. | No official logo or customer data changes. |
| Whole candidate | Forward-revert coherent Milestone 2 commits or promote the validated recovery parent. | Migrations remain forward-history artifacts unless a reviewed local-only downgrade is explicitly required. |

The default-disabled lead and analytics paths are browser- and unit-tested.
The public showcase was deployed from exact commit
`e119012842c837607757a3da9769f010861d8f23` as Vercel deployment
`dpl_5XM9rfzL6w6b3jYZJwebv5v1pmu8`, with stable alias
`https://marketing-web-ten-orpin.vercel.app`. No custom production domain,
hotel-operational backend, live lead intake, provider credential, or guest data
is attached.

For hosting rollback, remove the stable alias or Vercel deployment, or promote
the last reviewed marketing deployment. Then verify the public origin returns
the intended version and that no stale alias remains. This hosting action is
independent of database migrations because the deployed marketing build uses
no live hotel-operational data path.

The coherent visual rollback unit is:

- `apps/marketing-web/src/components/public-site/kinetic-heading.tsx`;
- `apps/marketing-web/src/components/home/signal-marquee.tsx`;
- `apps/marketing-web/src/components/home/authority-scroll-story.tsx`;
- `apps/marketing-web/src/components/public-site/authority-narrative.tsx`;
- `apps/marketing-web/src/components/public-site/motion-controller.tsx`;
- their component and Playwright regression tests;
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

Before enabling any live intake or operational backend, execute and record the
full hosting rollback, previous-artifact promotion, cache invalidation,
environment removal, migration compatibility, encrypted-data
preservation/deletion, alerting, incident owner, and recovery-time expectation.

This report does not close Milestone 2 acceptance, human accessibility, legal,
contact ownership, lead operations, field performance, discovery, LOI,
GitHub-security, or hotel-product production gates.
