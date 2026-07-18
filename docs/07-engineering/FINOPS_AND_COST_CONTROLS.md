# FinOps and cost controls

## Pre-revenue boundary

Target ₹0 incremental recurring software/provider spend before revenue. Local and CI work uses simulators, licensed fixtures, existing committed tooling, and bounded free/local capacity. Any paid pre-revenue exception needs explicit owner approval, business reason, eligible funding source, INR cap, expiry date, quota alert, shutoff/fallback, evidence, and contribution impact.

Eligible funding means cleared cash available for the relevant slice after GST liability, collection/payment fees, expected credits or refunds, and refundable obligations. A pledge, invoice, free-trial headline, card-required quota, or uncollected LOI is not eligible funding.

## Activation forecast

The forecast enumerates provider calls and minutes, infrastructure, database/Redis, messaging, storage/egress, monitoring, native review and test callers, legal/commercial work, and incremental support. Activation requires setup cost plus 125% of the P90 30-day forecast to be covered by eligible funding, with the threshold source and assumptions recorded.

Each paid activation records:

- activation owner and approver;
- INR cap and contribution impact;
- expiry date and revalidation trigger;
- quota alert and measured usage source;
- shutoff/fallback and rollback path;
- environment, provider slice, property scope, and evidence IDs.

Missing, expired, or exceeded controls fail closed before new work is admitted. Provider/model/language/automation activation is separately switchable. Budget containment rejects new sessions or falls back safely; active calls are never cut. Active calls drain to an approved safe completion or staffed transfer while new cost-generating work is stopped.

## Review cadence

Review actual versus forecast by property, provider, capability, and environment. Investigate duplicate usage, webhook/replay amplification, prompt/tool loops, queue retry storms, abandoned storage, unexpected egress, support load, and contribution erosion. Never publish internal budgets or objectives as public pricing, revenue, or uptime claims.
