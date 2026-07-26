# Milestone 2 rollback and disable report

**Evidence date:** 26 July 2026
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
| Hero/media/fonts | Revert the source reference, asset/provenance, and font dependency together; rebuild. | No official logo or customer data changes. |
| Whole candidate | Forward-revert coherent Milestone 2 commits or promote the validated recovery parent. | Migrations remain forward-history artifacts unless a reviewed local-only downgrade is explicitly required. |

The default-disabled lead and analytics paths are browser- and unit-tested.
Production runtime flags, previous-artifact promotion, cache invalidation, DNS,
CDN, and hosting rollback are not yet present.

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
