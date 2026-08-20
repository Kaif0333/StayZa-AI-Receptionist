# Machine-readable specification aids

The files in this directory are validated derivatives that help repository
tools and agents locate structured product, roadmap, security, and operational
contracts. They are not an independent source of product truth and cannot
silently override the Master Bible.

## Authority and conflict handling

Apply the precedence in
`docs/00-governance/SOURCE_OF_TRUTH.md`: the current Master Bible, accepted
milestone contracts, and applicable approved focused specifications remain the
authority. If a machine value is incomplete, stale, or conflicting, stop the
affected action, report the mismatch, and correct the derivative and its human
mirror together. Never choose a machine value merely because it is easier to
execute.

## Versioned roadmap catalogs

The Task 12 roadmap catalog family remains at schema version `2.0.0`; its
current synchronized decision snapshot is dated `2026-08-13`:

- `roadmap.json`, validated by `roadmap.schema.json`;
- `quality-gates.json`, validated by `quality-gates.schema.json`;
- `human-decisions.json`, validated by `human-decisions.schema.json`; and
- `evidence-index.json`, validated by `evidence-index.schema.json`.

The auxiliary Task 12 documents `requirements-traceability.json`,
`provider-matrix.json`, `feature-flags.yaml`, and `state-machines.json` also
declare document version `2.0.0`. Their focused repository tests enforce the
preserved requirement IDs and text, provider candidate-only boundary,
fail-closed flags, exact state arrays, guards, and cross-catalog references.
`requirements-traceability.json` advances to 13 August 2026 to record the
implemented `CR-0004` decision and planned preparation-evidence linkage. Unrelated
provider, feature-flag, and state-machine research/check dates remain preserved
and are not silently advanced by that decision-record update.
Other JSON/YAML files retain their existing focused coverage and should not be
treated as complete code-generation contracts unless their governing task says
otherwise.

## Evidence and decision semantics

Evidence states are exactly:

- `verified`: the current artifact, path, digest, scope, and review support the
  claim recorded in the index;
- `pending_human`: machine-verifiable work exists but the named human review or
  acceptance remains outstanding;
- `planned`: the evidence is required but has not yet been produced and
  accepted;
- `stale`: a once-usable record no longer satisfies currentness or
  revalidation; and
- `rejected`: the evidence was reviewed and not accepted.

`not-run` and `blocked` are report-execution states, not evidence states.
Missing, unavailable, unfunded, stale, rejected, or expired required evidence
fails its gate. A human decision remains unresolved until its responsible
approver accepts the complete current evidence within the exact scope; no child
provider decision inherits acceptance from its parent or sibling.

## Stable identifiers and currentness

`M00` through `M22`, `REQ-001` through `REQ-021`, `QG-*`, `EVID-*`, and the
published human/external decision IDs are stable public repository identifiers.
Do not renumber, reuse, silently delete, or invent replacements. Additive IDs
require an accepted authority change and synchronized human/machine updates.
Dates record actual candidate, check, review, or expiry dates; they must not be
backdated to a design or plan date.

Provider entries are research inputs only: every row is `candidate` and
`not_selected`. Unsupported commercial, model, account, quota, region, privacy,
support, payment-method, or exit facts remain
`unknown_pending_revalidation`. An official-source check does not establish
quality, eligibility, funding, privacy acceptance, or production selection.

Activation flags are server-enforced and disabled by default. Missing, invalid,
or stale property, language, provider, transfer, continuation, or automatic-
confirmation state evaluates disabled. `voice.emergency_pause.global` is the
sole negative-polarity containment flag: its stored healthy default is `false`,
but a missing, invalid, or stale evaluation is treated as pause active.

## Maintenance and validation

The M02-M22 roadmap records are curated from the strict milestone Markdown
contracts through `scripts/roadmap_contract.py`; no generated record may be
edited independently of its human contract. Evidence paths and SHA-256 values
must describe tracked files that exist. Planned future evidence uses a null path
and null digest. Provider facts require a new dated official-source check before
their value changes.

Run from the repository root:

```powershell
$env:Path = "$((Resolve-Path .tools/uv).Path);$env:Path"
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_machine_contract tests.repository.test_roadmap_milestone_contract tests.repository.test_roadmap_document_contract -v
.\.tools\uv\uv.exe run python scripts/validate-repository.py
corepack pnpm validate:repository
```

Refresh and verify the repository inventory only when the owning task includes
the manifest:

```powershell
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
```

Do not use a manifest refresh to conceal an unreviewed file or authority
change. Record focused test output and evidence before claiming milestone,
provider, language, payment, booking, security, or production completion.
