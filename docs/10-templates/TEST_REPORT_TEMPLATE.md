# Test Report Template

This template separates what was executed from what qualifies as indexed
evidence. A blank or partially completed report is not a gate result.

## Identity and scope

- Test report ID:
- Milestone / task:
- Product commit and dirty-state check:
- Build / configuration / manifest:
- Date and observation window:
- Owner:
- Independent reviewer:
- Approver:
- Scope and explicit exclusions:

## Execution boundary

- Environment:
- Hardware / topology:
- Data class and fixture provenance:
- Provider and exact route / model / simulator:
- Spend cap and observed Spend:
- Credentials / secret source:
- Network / telephony / client boundary:

## Measurement contract

- Gate ID:
- Evidence ID:
- Comparator:
- Threshold:
- Threshold source:
- Numerator and denominator:
- Minimum sample and strata:
- Frozen dataset / scenario / workload version:
- Allowed exclusions and deduplication:
- Baseline and percentile method:

## Commands and results

| Command | Started / finished | Exit | Result summary | Artifact / log digest |
|---|---|---:|---|---|
|  |  |  |  |  |

- Report execution state: `not-run` / `blocked` / `failed` / `passed`
- Expected preimplementation failure and observed reason:
- Postimplementation result:
- Relevant full-suite result:
- Tests omitted and reason:

## Findings

- Failures and affected users/tenants/properties:
- Security, privacy, RBAC, audit, idempotency, and data findings:
- Reliability, performance, capacity, provider, and cost findings:
- Accessibility and client findings:
- Deviation from the approved plan or frozen method:
- Residual risk, owner, expiry, and compensating control:
- Rollback / disable consequence:

## Evidence disposition

- Evidence state: `verified` / `pending-human` / `planned` / `stale` / `rejected`
- Evidence-index location:
- Reviewer disposition and date:
- Approver disposition and date:
- Expiry / revalidation trigger:
- Blocked milestones / activation scope:

`pending-human` maps to machine value `pending_human`. `not-run` and `blocked`
are report execution states and must not be indexed as evidence states. A passed
command remains a report result until it satisfies the complete evidence
contract and review.
