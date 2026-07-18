# Provider Benchmark Template

A benchmark compares an exact candidate configuration inside an approved scope.
It does not select a provider, establish eligibility, authorize spend, or permit
production use.

## Candidate identity

- Provider:
- Service instance: telephony-transfer / streaming-stt / exact-id-llm /
  streaming-tts / whatsapp / property-payment
- Exact model / route / voice / API version / account class:
- Region and data-processing locations:
- Checked date and source versions:
- Benchmark owner:
- Independent reviewer:
- Approver:

## Boundary

- Environment: simulator / sandbox / approved real slice
- Data class and fixture provenance / consent:
- Language / accent / code-mixing / telephone route:
- Tenant / property scope:
- Credentials and secret boundary:
- Spend cap and observed Spend:
- Quota, concurrency, timeout, retry, and rate limit:
- Retention, training use, subprocessors, recording, and deletion:
- Contract, pricing/tariff, currency, tax, and settlement boundary:

## Measurement contract

- Gate ID:
- Evidence ID:
- Comparator:
- Threshold:
- Threshold source:
- Minimum sample and strata:
- Frozen dataset / scenario / workload:
- Baseline / comparator candidate:
- Timing boundaries and percentile method:
- Exclusions and deduplication:

## Results

| Dimension | Numerator / denominator | Result | Threshold | Deviation | Artifact / source |
|---|---|---|---|---|---|
| Accuracy / correctness |  |  |  |  |  |
| Safety / unauthorized truth |  |  |  |  |  |
| Latency / interruption |  |  |  |  |  |
| Reliability / failure recovery |  |  |  |  |  |
| Native / staff review |  |  |  |  |  |
| Cost / usage reconciliation |  |  |  |  |  |
| Privacy / security / legal |  |  |  |  |  |

## Failure and rollback

- Timeout, quota, malformed, replay, duplicate, partial, outage, and degraded cases:
- Tenant/property/account binding failures:
- Safe fallback or staffed path:
- Kill switch / disable flag:
- Credential revocation / rotation:
- Rollback consequence and reconciliation:
- Residual risks, owner, controls, and expiry:

## Disposition

- Report execution state: `not-run` / `blocked` / `failed` / `passed`
- Evidence state: `verified` / `pending-human` / `planned` / `stale` / `rejected`
- Eligibility decision ID:
- Recommendation limited to tested scope:
- Reviewer and date:
- Approver and date:
- Expiry / revalidation trigger:
- Blocked milestone / activation scope:

`pending-human` maps to machine value `pending_human`. `not-run` and `blocked`
are report execution states and must not be indexed as evidence states. Results
cannot be generalized across model IDs, routes, voices, accounts, regions,
languages, versions, providers, or untested production conditions.
