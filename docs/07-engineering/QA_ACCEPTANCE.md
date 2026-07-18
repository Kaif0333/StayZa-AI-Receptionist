# QA acceptance

Each milestone maps acceptance criteria to deterministic tests, negative paths, evidence IDs, and rollback. Coverage is proportional to the exposure introduced, then revalidated at M16.

Required applicability review covers Security, Privacy, Tenant isolation, Metering, Observability, Accessibility, Rollback/disable, and Evidence. `Not applicable` needs a written rationale, owner, reviewer, and revalidation trigger. `Not run`, missing, stale, or unavailable required coverage blocks acceptance.

The test pyramid includes unit/domain, repository and schema, integration/database/RLS, provider simulator, API/webhook, browser/accessibility, import sandbox/malware, prompt/tool, load/chaos, backup/restore, DAST/API security, and manual human review where automation cannot establish the decision. Fixtures are synthetic, consented/licensed, manifest-bound, tenant-scoped, and redacted.

Acceptance reports identify exact revision, environment, data class, provider mode, spend class, commands, samples and threshold authority, result, deviations, evidence paths/hashes, verifier, date/expiry, rollback result, and unresolved human/external gates. A passing focused test never substitutes for the relevant full suite or independent security/go-live decision.
