# CR-0003: Public-marketing candidate integration

## Stable ID and status

- ID: `CR-0003`
- Status: `Accepted`
- Affected authority: Milestone 2 implementation-plan merge boundary and
  Milestone 2 acceptance evidence
- Coupled ADR or CR: None

## Problem

The approved Milestone 2 implementation plan originally deferred every merge
to `main` until commercial discovery, human review, legal, operational,
field-performance, and release gates were complete. The project owner later
directed the already verified recovery and public-marketing pull requests to be
merged in order while hotel discovery continues.

Treating that instruction as Milestone 2 acceptance would fabricate missing
interviews, observations, baselines, letters of intent, and pilotability
evidence. Ignoring it would fail to execute the owner's explicit repository
integration decision.

## Current requirement

- Milestone 2 remains planned and unaccepted until all of its exit gates pass.
- Public lead intake, analytics, hotel operations, providers, payments,
  messaging, voice, and live guest traffic remain disabled unless their own
  gates pass.
- Pull requests must pass exact-head CI, browser, security, and secret checks.

## Proposed change

Authorize one ancestry-preserving integration sequence for the exact recovery
and public-marketing candidates:

1. merge PR `#17` into `main` with a merge commit;
2. retarget PR `#18` to `main`;
3. push the CR-0002 acceptance and evidence reconciliation so checks run
   against the new base;
4. merge PR `#18` only after its new exact head is clean, mergeable, and all
   required CI and GitGuardian checks pass.

This repository integration is not Milestone 2 acceptance, Milestone 3 entry,
or authorization for hotel production use.

## Explicit supersessions

For this exact candidate only, this accepted record supersedes the
implementation plan's blanket statement—and CR-0002's original proposal-time
pre-merge timing—that no Milestone 2 code may merge before every commercial,
brand, accessibility, and performance gate closes. Those gates continue to
block Milestone 2 acceptance, activation, hotel-product production use, and
public product release. This record does not supersede any safety, security,
privacy, legal, lead-data, provider, pricing, booking, payment, or operational
gate.

## Reason

Keeping reviewed, disabled-by-default public code on `main` allows the startup
to maintain one clean integration baseline while real hotel discovery
continues. Separating repository integration from milestone acceptance avoids
inventing commercial evidence or presenting the product as operationally
ready.

## Alternatives

### Keep both pull requests open until all Milestone 2 gates pass

Rejected for this exact candidate by the project owner's direct merge
instruction.

### Mark Milestone 2 accepted before merging

Rejected because the required discovery and commercial evidence does not yet
exist.

### Push directly to `main`

Rejected. The owner expressly required pull-request merges and fresh checks.

## Product impact

None. This decision changes repository integration state only. It enables no
feature, provider, lead collection, hotel operation, payment, booking, or live
traffic.

## Architecture impact

None. No service, database, API, deployment topology, provider, or trust
boundary changes.

## Security/privacy impact

The exact-head CI, GitGuardian, security/SBOM, browser, and repository checks
remain mandatory. Default-disabled public lead and analytics paths remain
disabled. No production secret, guest data, hotel-operational data, or provider
credential is authorized.

## Gate and evidence IDs

- Blocking integration evidence: exact-head GitHub CI and GitGuardian results
  for PR `#18`
- Milestone evidence state: unchanged
- Revalidation trigger: any new commit, changed PR base, failed check, material
  public claim, or changed runtime configuration

## Data migration

None.

## Coherent rollback set

Forward-revert the merged public-marketing commit set or disable the affected
public surface using the recorded Milestone 2 rollback paths. Do not rewrite
shared history or revert accepted Milestone 0 or Milestone 1 evidence.

## Tests

- Verify PR `#17` merged with its original ancestry.
- Verify PR `#18` targets `main`.
- Require all exact-head CI and GitGuardian checks to pass before merge.
- Verify the final `main` tree and public marketing deployment after merge.

## Approval

- Reviewer: Project owner / responsible human
- Calendar date: 29 July 2026
- Presented decision: `Merge PR #17 first. Retarget PR #18 to main, rerun all
  checks, then merge it through GitHub—not by directly pushing to main.`
- Exact decision wording: `do it.`
- Exact approval scope: The one-time ancestry-preserving integration sequence
  above.
- Explicit exclusions: Milestone 2 acceptance, Milestone 3 authorization,
  production hotel use, provider activation, live lead intake, public pricing
  change, voice, messaging, payment, booking, or inventory activation.
- Implementation state: `Accepted`, not `Implemented`

Decision: Accepted by the project owner on 29 July 2026
