# Change Control

Change requests live under `docs/00-governance/change-requests/` and use stable
`CR-NNNN` identifiers.

## Status lifecycle

- `Proposed`: drafted for review; carries no new authority.
- `Accepted`: the responsible human approved the exact decision and scope.
- `Implemented`: every affected authority, derivative, test, index, hash, and
  machine record is synchronized, validated, and the final diff is separately
  accepted.
- `Rejected`: reviewed and not approved; carries no authority.
- `Superseded`: replaced by an identified later accepted record; historical
  evidence remains.

Decision acceptance and completed propagation are separate events. An accepted
record must not be labeled `Implemented` merely because document edits exist.

## Change categories

### Editorial

Clarifies wording without changing behavior. May update focused docs.

### Product behavior

Changes workflow, permissions, pricing, state, or scope. Requires:

- Stable change request
- Impact and supersession analysis
- Bible and derivative propagation
- Gate/evidence mapping
- Tests and changelog
- Final synchronized-diff acceptance

### Architecture

Changes boundaries, data model, providers, infrastructure, or security. Requires ADR.

When one decision changes both product authority and architecture, the CR and
ADR must be proposed, reviewed, and accepted atomically. Neither record may be
accepted or implemented independently.

### Emergency

Security or production incident. May be implemented immediately with retrospective ADR/change record.

## Required change-request fields

- Stable ID and status
- Affected authority
- Problem
- Current requirement
- Proposed change
- Reason
- Alternatives
- Product impact
- Architecture impact
- Security/privacy impact
- Explicit supersessions
- Gate and evidence IDs
- Expiry/revalidation
- Data migration
- Coherent rollback set
- Tests
- Exact approval scope, reviewer, date, wording, and exclusions

## Propagation and completion

After acceptance, update the Master Bible first and then every derivative,
machine-readable artifact, declared hash, index, and manifest in one coherent
change set. Preserve higher safety, legal, privacy, tenant-isolation, booking,
and payment authority. Before setting `Implemented`, present the complete
synchronized diff and validation evidence for a new responsible-human
acceptance. General permission or the original decision acceptance cannot be
reused for that final checkpoint.
