## Requirement and scope

- Milestone / requirement:
- Source-of-truth or approved plan:
- Files changed:
- Explicit non-goals:

## Verification and evidence

- [ ] Failing test or contract was captured first where applicable.
- [ ] Focused tests:
- [ ] Relevant full-suite, lint, format, type, build, and security checks:
- [ ] Evidence IDs and paths (or written `not applicable` rationale):
- [ ] UI screenshots / accessibility evidence (or written `not applicable` rationale):

## Safety review

- Security and privacy impact:
- Tenant/property boundary and cross-tenant denial evidence:
- Data class, retention, and redaction impact:
- Provider, secret, dependency, and supply-chain impact:
- Metering, quota, and cost impact:

## Release control

- Migration and rollback/disable path:
- Feature flag or emergency-pause behavior:
- Known limitations and time-bounded risk exceptions:
- Human/external decisions still required:

Every pull request, including a same-repository teammate branch, is untrusted until required checks and reviews pass. Do not add production secrets, real guest data, provider exports, or trusted promotion artifacts to a pull request.
