# Dependency and version policy

## Pinning and review

- Commit deterministic lockfiles and verify frozen installs.
- Pin runtimes, package managers, provider API versions, exact model IDs, container base images by digest, and third-party GitHub Actions by immutable commit or digest.
- A new or updated dependency needs purpose, owner, provenance, license compatibility, maintenance health, transitive-risk, data/telemetry, region, and rollback review.
- Prefer a maintained existing dependency or standard library over overlapping packages. Remove unused dependencies and unreachable provider SDKs.

Automated update pull requests are untrusted and are never auto-merged. A version bump must pass regression, security, license, SBOM, and artifact checks. A mutable tag, unreviewed binary download, install script, abandoned package, unexpected telemetry, or unverifiable provenance fails closed.

## Vulnerability remediation

Dependency and container findings are triaged by reachability, exploitability, exposure, and business impact. Unresolved critical/high findings block release unless a responsible human approves a time-bounded risk exception containing owner, expiry, compensating controls, evidence, and rollback. This revision intentionally defines no numeric remediation-day SLA; a future target requires approved authority and a machine gate.

## Release evidence

Generate an SBOM from the locked, built revision and bind it to the exact artifact checksum and provenance. Verify the artifact checksum and signature or attestation before promotion. Re-run dependency and license review at M16 and whenever a material dependency, runtime/model, base image, provider SDK, or build path changes.
