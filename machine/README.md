# Machine-Readable Specification Aids

The files in this directory help agents and future tooling locate structured decisions. They are derived aids, not an independent source of product truth.

## Authority

When a machine-readable file is incomplete or conflicts with the Master Bible, an accepted ADR, or an approved focused specification, apply the precedence in `docs/00-governance/SOURCE_OF_TRUTH.md`. Do not silently choose the easier machine value.

## Current coverage boundary

The JSON and YAML files are syntactically valid. The following files currently encode subsets of their narrative specifications and must not yet be treated as complete code-generation contracts:

- `notification-matrix.yaml` omits documented events, recipients, and delivery rules.
- `feature-flags.yaml` omits required wildcard flag families and some named flags.
- `state-machines.json` lists primary states but does not encode all approved transitions, guards, allocation behavior, or handoff rules.
- `design-tokens.json` contains core colors and theme surfaces but not the full semantic token system, responsive behavior, motion, typography, or accessibility requirements.

A milestone may expand one of these files only by tracing every structured value to the governing specification, adding schema validation and contract tests, and updating all derived documentation together.

Milestone 1 reconciled `api-error-catalog.yaml` with the human catalog and
runtime error registry. Each entry now includes its safe message and an explicit
`implemented` or `reserved` status; reserved future codes are not claimed as
reachable runtime behavior.

## Inventory manifest

`documentation-manifest.json` inventories every physically present repository file except itself. `known_missing_artifacts` retains recovery metadata for files referenced by the received v3.1 manifest but unavailable in the workspace.
