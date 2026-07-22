# GitHub repository security baseline

**State:** Code-enforced baseline complete; GitHub-hosted settings require
independent verification before `main` is called protected.

## Non-negotiable controls

- All product changes enter through a reviewed pull request from a named
  teammate branch.
- `main` rejects force pushes and deletion, requires the complete CI check set,
  requires an up-to-date branch, and requires at least one approval from a
  reviewer other than the author.
- Administrators do not bypass protections for ordinary delivery.
- Direct pushes to `main`, auto-merge, automatic dependency merging, and stale
  review retention are disabled.
- Every pull-request job is untrusted. It receives no production, provider,
  Airtable, chat, deployment, customer-data, or protected-environment secret.
- Actions are pinned to immutable commit SHAs and checkout credentials are not
  persisted.
- Production deployment, secret rotation, provider changes, and release gates
  retain their explicit responsible-human approvals.

## Current repository controls

The tracked CI workflow uses read-only contents permission, immutable action
SHAs, credential-free checkout, per-ref concurrency, repository validation,
tests, builds, browser acceptance, dependency scanning, history secret
scanning, and SBOM generation. The recovery candidate retires secret-bearing
contribution workflows because same-repository branch code could otherwise
execute before review with repository secrets.

Historical remote refs that still contain a retired secret-bearing workflow
are frozen: nobody pushes them until GitHub confirms the workflow is disabled
and its repository-secret inventory is reviewed. Deleting a workflow on a new
branch does not neutralize the copy evaluated by a later push to an old branch.
Needed dependency work is recreated or refreshed from the corrected base;
unmerged project history is preserved without force-push shortcuts.

## Required GitHub-hosted verification

Before calling `main` protected, record dated evidence from GitHub that the
rules above are active, that repository and environment secrets are reviewed,
that private vulnerability reporting and secret scanning settings are known,
and that required checks use their exact current names. Repository files alone
cannot prove these server-side settings.

If GitHub settings cannot yet be verified, keep delivery on a recovery branch,
do not distribute write access to additional teammates, and do not merge.
