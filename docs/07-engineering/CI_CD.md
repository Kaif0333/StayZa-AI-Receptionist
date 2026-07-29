# CI/CD and environment promotion

**Current approved Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`

> **Authority:** ADR-0012 and the active milestone contracts. Repository configuration does not prove external branch rules, protected environments, or private-reporting settings.

## Trust boundary

CI requires that every pull request is untrusted, including an untrusted fork and a same-repository teammate branch. PR jobs receive no production secrets, deployment credentials, protected OIDC audience, customer data, or trusted cache namespace. They never use `pull_request_target` to execute PR-controlled code. Checkout credentials are not persisted, `GITHUB_TOKEN` is least-privilege, actions are pinned by immutable commit or digest, and concurrency is per pull request or ref.

Untrusted artifacts, test reports, SBOMs, generated code, caches, and container layers are evidence candidates only. A trusted promotion job must independently rebuild or verify source revision, provenance, artifact checksum, signature or attestation, and policy results. It must not consume executable PR artifacts or seed a trusted cache from them. Cache keys bind the lockfile/toolchain/revision and content is verified; ambiguous restores are cache poisoning and fail closed.

## Required checks

Apply as the surface exists:

- repository contracts, formatting, lint, type checks, unit/integration/end-to-end tests, migrations, accessibility, and build;
- current-tree, baseline, and history secret scanning without printing values;
- dependency vulnerability, provenance, license, and maintenance review;
- SAST, DAST, API-security, container, and IaC scanning;
- tenant cross-denial, webhook/replay/SSRF, import sandbox, prompt/tool, quota, backup/restore, load, and rollback evidence;
- CycloneDX SBOM bound to the exact release artifact.

Unavailable required coverage blocks activation. A tool being planned is not evidence that it ran. Critical/high findings block release unless the responsible human records a time-bounded risk exception with owner, expiry, compensating controls, evidence, and rollback; no numeric vulnerability remediation target is invented here.

## Workflow rules

- Lockfiles, tool versions, model IDs, container bases, and third-party actions are pinned.
- Repository workflows must not give repository-level secrets to code checked
  out from teammate branches. Internal contribution exporters remain local and
  secretless in GitHub Actions until a separately protected trust boundary is
  configured and verified.
- Only the history job fetches full history; ordinary PR jobs remain shallow and credential-free.
- Logs and artifacts are redacted, named with run/revision identity, retained minimally, and never treated as proof of trusted provenance by themselves.
- Changes to workflows, security policy, migration surfaces, machine contracts, or release controls require CODEOWNERS review where external rules enforce it.
- Dependabot opens reviewable updates; updates are never auto-merged and follow the same untrusted-PR checks.

## Promotion assurance

Promotion requires a controlled migration, immutable artifact, checksum, signature or attestation, verification before promotion, smoke test, monitoring window, and tested rollback. The M16 dossier produces `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, `EVID-M16-DAST-API-SECURITY`, `EVID-M16-CI-TRUST-BOUNDARY`, and `EVID-M16-RISK-ACCEPTANCE` and routes `HUM-M16-SECURITY-ACCEPTANCE` separately from `HUM-M16-GO-LIVE`.

GitHub ruleset enforcement, required reviews, protected environments, and private vulnerability-reporting enablement are external evidence. Do not claim them from files alone.
