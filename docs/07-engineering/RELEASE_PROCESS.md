# Release process

## Prepare

1. Confirm the milestone/dependencies, approved environment/provider/spend boundary, human/external gates, data class, owner, and rollback.
2. Treat every pull request—including untrusted fork and same-repository teammate branch—as untrusted. Require protected-surface review and least-privilege GITHUB_TOKEN checks; external GitHub enforcement needs separate evidence.
3. Install from pinned lockfiles; verify runtimes/model IDs, container base digests, and Actions by immutable commit or digest.
4. Run applicable tests and SAST, secret current/baseline/history, dependency/license, DAST/API-security, container, IaC, tenant, import, webhook, prompt/tool, load, restore, and accessibility checks.

## Build and attest

Build in a trusted clean environment from the reviewed revision. Produce provenance, an SBOM linked to the exact release artifact, artifact checksum, and signature or attestation. Verify all of them before promotion; never promote executable artifacts or trusted caches produced by untrusted PR code.

Critical/high findings block release unless the responsible human records a time-bounded risk exception with owner, expiry, compensating controls, evidence, and rollback. Missing required tooling or evidence blocks; no numeric vulnerability remediation SLA is invented.

## Promote and recover

Apply controlled compatible migrations, deploy immutable configuration/artifact, run synthetic smoke and denial tests, monitor, and obtain the required acceptance. Drain active voice sessions before rollback. On failure, pause new work, restore the last known-safe artifact/configuration, reconcile authoritative PostgreSQL/provider state, and use supervised/manual fallback.

At M16 record `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, `EVID-M16-DAST-API-SECURITY`, `EVID-M16-CI-TRUST-BOUNDARY`, and `EVID-M16-RISK-ACCEPTANCE`. Route `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE` as distinct decisions; neither substitutes for the other.

No customer-funded staging, pilot, or production release is claimed until its external environment and evidence exist.
