# Milestone 2 provider and commercial feasibility register

**Template state:** Blank register; provider and commercial feasibility
evidence is pending.

**M2 boundary:** Research only. No provider is selected, purchased, activated,
benchmarked, or approved for production by this register.

Use public official sources and the current no-recurring-spend constraint to
identify later dependencies, account barriers, and commercial risks. Provider
eligibility remains a later milestone decision and requires fresh
configuration-specific evidence.

This blank template contains no research facts. Separately reviewed official
public-source facts and deliberately synthetic, clearly labeled usage
assumptions belong in a designated source document outside this template
directory. Any completed copy that incorporates real candidate evidence,
private quotes or contracts, account-specific eligibility, negotiated terms,
or non-public commercial information is Confidential and belongs only in the
approved restricted evidence system.

**Repository boundary:** This tracked file is a blank instrument only. Never
complete it in this repository, any worktree, or any OneDrive-synced path. Every
real-candidate-derived record—including pseudonymized, de-identified,
sanitized, aggregated, banded, category-level, or opaque-reference/digest-only
material—is at least Confidential and must remain in the approved encrypted,
access-controlled, non-synced restricted evidence system. Only deliberately
synthetic examples that cannot identify a real person or property may appear in
Git, and they must be labeled `synthetic`.

Candidate-derived usage, cost, funding, quote, account, or commercial
assumptions remain restricted and must never be mixed into a
repository-maintained public-fact record.

## Register method

- Register version:
- Candidate wedge: approved generic hypothesis only; no candidate-property data
- Geography:
- Language pair:
- Checked-date window:
- Research owner:
- Independent reviewer:
- Spend authority: `none`
- Credential use: `prohibited`
- Provider-selection state: `not_selected`
- Evidence state: `planned`
- Revalidation trigger:

Provider names, model IDs, routes, quotas, prices, legal terms, regions, and
free tiers can change. Every recorded fact requires an official source and
checked date.

## Feasibility inventory

| Service category | Candidate provider/product | Exact public route/model/account class | Geography/language support | Streaming/realtime support | Public price and billing unit | Tax/currency | Free/credit eligibility | Card/payment prerequisite | Region/data terms | Quota/concurrency | Official source | Checked date | Feasibility state |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Telephony |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| STT |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| TTS |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| LLM |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| WhatsApp |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| Property payment |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| Email/SMS |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| Lead-data storage |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| Monitoring/alerting |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |
| Hosting/CDN |  |  |  |  |  |  |  |  |  |  |  |  | `unresearched` |

Allowed feasibility states are `unresearched`, `source_checked`,
`account_blocked`, `funding_blocked`, `terms_blocked`, `technically_unclear`,
and `later_evaluation_required`. None means selected or eligible.

## Candidate detail record

Create one section per candidate configuration.

### Identity and source

- Service category:
- Provider/product:
- Exact route/model/voice/API/account class:
- Official documentation:
- Official pricing/tariff:
- Official data/privacy terms:
- Official status/SLA source:
- Checked date:
- Evidence expiry:

### Technical feasibility

- Required protocol and media/data format:
- Streaming/realtime behavior:
- Region and endpoint:
- Language/accent/code-mix statement:
- Quota, concurrency, and rate limit:
- Timeout/retry/idempotency facts:
- Webhook/signature/replay facts:
- Sandbox/simulator availability:
- Known integration dependency:
- Unknowns requiring benchmark:

Do not infer quality, accent naturalness, latency, or recognition performance
from a support table. Those require the later
[`PROVIDER_BENCHMARK_TEMPLATE.md`](../../../10-templates/PROVIDER_BENCHMARK_TEMPLATE.md)
with frozen samples and native review.

### Privacy, legal, and security feasibility

- Data-processing locations:
- Retention:
- Training use/opt-out:
- Subprocessors:
- Recording/transcript handling:
- Deletion/export:
- Credential type and scope:
- Tenant/account isolation:
- Applicable contract/DPA:
- Legal or security blocker:
- Unknowns:

### Commercial feasibility

- Currency and tax:
- Billing unit:
- Fixed charge:
- Usage charge:
- Minimum commitment:
- Setup/deposit:
- Overage:
- Credit/free-tier amount and expiry:
- Eligibility:
- Card or paid account required:
- Invoice/prepaid options:
- Refund/cancellation terms:
- Estimated generic usage method: official public-source or explicitly labeled
  synthetic assumptions only in a separately designated source document; never
  in this tracked template
- Cost cap fit: `not_assessed`
- Cleared-funds dependency:
- Commercial blocker:

No reserve or subscription is authorized by completing this section.

### Failure and fallback

- Account/quota exhaustion behavior:
- Provider outage behavior:
- Manual/simulator fallback:
- Kill switch:
- Credential revocation:
- Data reconciliation:
- Spend shutoff:
- Revalidation trigger:

### Disposition

- Research state: `not_run`
- Technical state: `not_assessed`
- Privacy/legal state: `not_assessed`
- Commercial state: `not_assessed`
- Recommendation: `later_evaluation_required`
- Provider selected: `no`
- Provider activated: `no`
- Spend authorized: `no`

## Cross-provider commercial model

| Cost category | Unit | Generic assumption source | Low case | Expected case | High case | Currency/tax | Funding state | Limitation |
|---|---|---|---:|---:|---:|---|---|---|
| Telephony |  |  |  |  |  |  | `unfunded` |  |
| STT |  |  |  |  |  |  | `unfunded` |  |
| TTS |  |  |  |  |  |  | `unfunded` |  |
| LLM |  |  |  |  |  |  | `unfunded` |  |
| Messaging |  |  |  |  |  |  | `unfunded` |  |
| Payment/provider fee |  |  |  |  |  |  | `unfunded` |  |
| Hosting/storage |  |  |  |  |  |  | `unfunded` |  |
| Monitoring/support |  |  |  |  |  |  | `unfunded` |  |

Leave values blank until official source facts and an evidence-backed usage
method exist. Do not present a blank or estimated model as approved unit
economics. Keep this tracked template blank. Create any candidate-derived usage
or cost model initially and exclusively in the approved restricted non-synced
evidence system; never derive it in or later relocate it from a repository
copy.

## Register review

- [ ] Every fact has a direct official source and checked date
- [ ] Exact route/model/account class is recorded where applicable
- [ ] Currency, tax, unit, eligibility, expiry, and payment prerequisites are
      explicit
- [ ] Data location, retention, training use, deletion, and subprocessors are
      checked
- [ ] Quota, timeout, failure, fallback, and shutoff unknowns remain visible
- [ ] No credential, API key, account ID, quote, private contract, or personal
      data is present
- [ ] No provider quality, eligibility, selection, activation, or production
      claim is made
- [ ] No spend is inferred from research
- [ ] Revalidation triggers are defined

## Register disposition

- Register execution state: `not_run`
- Independent review state: `pending`
- Evidence state: `planned`
- Provider-selection state: `not_selected`
- Spend state: `not_authorized`
- Production activation state: `prohibited`
