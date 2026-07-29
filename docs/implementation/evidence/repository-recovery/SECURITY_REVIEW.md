# Repository recovery security review

**Review date:** 22 July 2026
**Scope:** recovery diff, CI trust boundary, automation error handling, tracked
secrets, dependency checks, and repository security contracts
**Method:** targeted standard security review with independent reviewer; this
is not represented as an exhaustive penetration test or a deep security scan

## Result

Two release-blocking CI trust-boundary findings and one sensitive-error
handling finding were identified and corrected in the recovery candidate.
No production deployment, provider change, or secret rotation was performed.
One commit-level GitGuardian alert and the server-side containment of stale
workflow refs remain release-blocking until verified.

## Findings and disposition

| ID | Severity | Finding | Disposition |
|---|---:|---|---|
| REC-SEC-001 | High | The contribution tracker ran branch-controlled repository code on broad push and same-repository pull-request events while exposing Airtable and Google Chat secrets. | The recovery candidate deletes both GitHub-hosted contribution workflows. Local deterministic exporters and tests remain. Stale-ref containment is tracked separately in REC-SEC-010. |
| REC-SEC-002 | High | The branch-selectable history-backfill workflow could execute selected branch code with repository secrets. | The recovery candidate deletes the workflow. Any future collector must execute trusted default-branch code behind a reviewed environment. Stale-ref containment is tracked separately in REC-SEC-010. |
| REC-SEC-003 | High confidentiality | Network exceptions included raw request URLs and response bodies, allowing webhook tokens or provider data to reach logs, Airtable health rows, Google Chat, or follow-up notifications. The Google Workspace Apps Script had the same response-body propagation risk. | Python request errors now use safe endpoint labels. The Apps Script permits only its approved Google/Airtable/Chat endpoint prefixes and reports status-only failures. Sensitive configured values and webhook/query material are redacted again at chat, reporting, and health-record boundaries. All automation tests are part of the root test suite. |
| REC-SEC-004 | Unknown/external | GitHub branch rules, secret inventory, protected environments, secret-scanning settings, and historical Actions exposure are server-side state. | Release blocker until dated GitHub evidence is recorded. Do not call `main` protected. |
| REC-SEC-005 | High | `concurrently` resolved `shell-quote 1.8.4`, affected by GHSA-395f-4hp3-45gv. | Workspace override pins the current compatible patched release `1.10.0`; lockfile and frozen install verified. |
| REC-SEC-006 | High | The SBOM toolchain resolved `fast-uri 3.1.3`, affected by GHSA-v2hh-gcrm-f6hx. | Workspace override pins `3.1.4`; lockfile and frozen install verified. |
| REC-SEC-007 | High | Next.js image processing resolved `sharp 0.34.5`, below the advisory's `0.35.0` patched boundary for inherited libvips findings. | Workspace override pins `sharp 0.35.3`/libvips `1.3.2`; Node 24 satisfies the package's Node 20.9+ engine. Forced production builds passed and all three production `/_next/image` endpoints transformed the temporary JPEG to WebP successfully. |
| REC-SEC-008 | Informational false positive | GitGuardian's 15 July "Authentication Tuple" incident points to `services/backend/src/stayza/api/openapi_contract.py` line 52 in commit `e78012b`. That line is a Python tuple containing two public API error-code identifiers; it contains no username, password, token, endpoint, or provider credential. | No credential exists to rotate or purge. Commit `8bafd38` renamed the misleading internal tuple and is already in `main`; mark the GitGuardian incident false positive with this evidence. |
| REC-SEC-009 | Unknown; provisional synthetic-fixture match | GitGuardian's 21 July high-entropy alert names commit `16d32e1` but the email omits the occurrence path/fingerprint. Repository forensics found deliberately synthetic values in `tests/repository/test_secret_scanner_contract.py`, where they test that the local scanner detects and redacts suspected secrets, but commit-level correlation cannot exclude a different occurrence. | The known fixture is non-functional and is now assembled from short fragments at runtime. Keep the incident release-blocking until the private GitGuardian dashboard confirms its exact path/fingerprint. If it names the test fixture, record a false-positive disposition; otherwise reopen credential triage immediately. |
| REC-SEC-010 | High; external containment pending | The retired tracker remains present on 17 real remote heads and the backfill workflow on 16. A push evaluates the workflow at the pushed ref, so deleting the files only in the recovery candidate does not make those stale refs safe to update. | Freeze pushes to `main`, both automation refs, the roadmap-redesign ref, Milestone 2, Milestone 3, and all 11 Dependabot refs until GitHub confirms the workflows are disabled and their Airtable/Chat secret inventory is reviewed. Then refresh or retire refs through reviewed forward changes; do not rewrite unmerged history. |

## CI controls in the candidate

- Secret-bearing contribution workflows are absent from the candidate tree.
- Remaining action references are immutable 40-character commit SHAs.
- Every checkout step uses `persist-credentials: false`.
- Pull-request jobs receive no product/provider/deployment secrets.
- Tests reject reintroduction of the retired workflows, mutable actions,
  credential-persisting checkout, unsafe target URLs, and raw secret-bearing
  failure messages.
- Repository validation, tracked-history secret scanning, dependency checks,
  and SBOM generation remain release gates.

On 22 July 2026, live npm and Python advisory checks against the corrected
lockfiles reported no known resolved external-package vulnerabilities. The
unpublished local `stayza-backend 0.0.0` project is expectedly not present on
PyPI and is reviewed as repository source rather than treated as an audited
third-party package. CycloneDX generation produced 577 JavaScript and 100
Python components from a clean, pinned Python environment outside OneDrive.

### Override review

The overrides have one purpose and owner: the repository/security owner pins
patched transitives until their direct parents adopt safe ranges. Provenance,
integrity, maintenance, engine compatibility, and license metadata were
resolved from the official npm registry and committed lockfile. `shell-quote`
is MIT, `fast-uri` is BSD-3-Clause, and `sharp` is Apache-2.0; its prebuilt
platform package also reports LGPL-3.0-or-later for libvips. These packages
receive build metadata or public image bytes, not independent credentials or
guest/hotel data. The rollback is to upgrade the parent to a reviewed release
that resolves an equal-or-newer patched version, then remove the override only
after frozen install, application builds, image rendering, audit, license, and
SBOM gates pass. Production redistribution and notices remain a later legal
release gate.

Next.js 16.2.10 declares Sharp through optional range `^0.34.5`, while the
security override resolves `0.35.3`. The clean-tree compatibility exception was
therefore tested through real production `next start` instances, not inferred
from package import alone. Marketing, hotel, and admin each returned 200 for
their root and `/_next/image`, producing `image/webp` output. The exact results
are recorded in `TEST_REPORT.md`; this exception must be revalidated whenever
Next.js, Sharp, Node, the lockfile, or image configuration changes.

## GitHub failure reconciliation

The latest `main` workflow, [GitHub Actions run
29826249591](https://github.com/Kaif0333/StayZa-AI-Receptionist/actions/runs/29826249591)
at commit `c489e3d`, failed all four jobs. The job evidence is accounted for in
this recovery candidate:

- quality failed on nine Ruff findings in the internal automation files; the
  files are now formatted/linted and the network boundary is hardened;
- integration failed because the premature Milestone 2 lead router imported a
  database symbol that does not exist; the unauthorized slice is removed from
  the recovery tree and remains preserved on its feature branch;
- security failed on the high-severity `shell-quote 1.8.4` advisory; the live
  recovery audit additionally found and corrected `fast-uri` and `sharp`;
- repository integrity failed because the documentation manifest was stale;
  the manifest is regenerated only after the recovery sources are stable.

Passing local work is not represented as a replacement for an exact-head
GitHub run. The recovery pull request must pass the hosted checks before merge.

## External actions still required

Open the private GitGuardian incident for commit `16d32e1` and record its exact
occurrence path/fingerprint. The recovery branch and pull request must not be
treated as release-ready until that check confirms the provisional synthetic
fixture match or a different occurrence is remediated.

Review the historical workflow runs to determine whether either retired
workflow executed untrusted branch-controlled code while its secrets were
available. If exposure is confirmed or cannot be bounded, rotate the Airtable
token and Google Chat webhook. Repository policy requires an explicit
production-secret-rotation approval before that mutation; this review does not
grant it.

Until GitHub-side workflow disablement and secret review are proven, do not
push the affected stale refs listed in the branch audit. Publishing this exact
recovery head is a distinct forward-correction path because its tree deletes
the workflows; verify the resulting GitHub run list before opening or merging
the pull request. No repository-only test can prove the server-side state.

Registry-backed advisory status becomes stale when the lockfile or advisory
databases change and must be rerun. GitHub-hosted security settings remain
`not verified`. A clean source scan, advisory response, or lockfile alone is
not proof that the product is free from vulnerabilities.

## Residual boundary

This correction closes the known paths in the candidate tree; it does not
neutralize the stale remote refs until GitHub-side containment is proven. It
does not promise that the platform cannot be hacked, replace later threat
modeling and penetration testing, or authorize hotel/guest production data.
Production security remains gated by the milestone threat models, tenant/RBAC
evidence, provider reviews, protected deployment environments, monitoring,
backup and restore proof, incident response rehearsal, and responsible-human
approvals.
