# Milestone 2 lead and public-analytics security report

**Evidence date:** 29 July 2026
**Overall state:** technical candidate implemented and tested; disabled by
default; operational/legal/production acceptance remains open.

## Business lead boundary

The demo and Founding Hotel surfaces can expose a narrow business-only form only
when public intake and operational readiness are both enabled with complete
configuration.

Implemented controls:

- strict server-authoritative fields, enums, lengths, normalization, control
  character rejection, and an 8 KiB request limit;
- explicit purpose consent and a honeypot;
- host, origin, CORS, credentialed CSRF, content-type, and method enforcement;
- Redis IP/contact rate limits, hard monthly cap, and fail-closed dependency
  behavior;
- client idempotency plus normalized purpose-bound HMAC deduplication;
- AES-GCM payload encryption with versioned key IDs and associated data;
- separate HMAC lookup/contact keys and no plaintext contact columns;
- PostgreSQL tables protected by the non-bypass least-privilege runtime role;
- generic `202` and failure responses that do not disclose stored state;
- redacted logs and no form contents in analytics or browser storage;
- admin-only bounded export, cryptographic deletion, and retention purge; and
- no n8n, email, chat, telephony, payment, or third-party tracker dependency.

Deletion erases ciphertext, nonce, lookup/contact hashes, consent metadata, and
submissions. Production key ownership, rotation, backup/restore, monitoring,
incident response, deletion ownership, and operating service level are
environmental gates and are not inferred from code.

## Consent-aware first-party analytics

Analytics is optional and disabled by default. After explicit consent, the
browser sends only an approved event name and approved route. The backend stores
only a daily aggregate count keyed by date, event, and route.

The schema has no visitor ID, IP, user agent, referrer, query, form content, or
session identifier. IP material is used only transiently as an HMAC Redis
rate-limit key. Consent uses one first-party SameSite=Lax cookie; form contents
never enter that cookie or local/session storage.

Analytics has its own 1 KiB body limit, host/origin/CSRF validation, rate limit,
monthly cap, retention purge, and independent disable switch.

## Dependency and repository security

The exact candidate dependency graph was re-audited on 26 July 2026 after the
npm advisory service published new findings:

- Next.js and `eslint-config-next` were upgraded from `16.2.10` to the patched
  exact release `16.2.12`;
- `brace-expansion` and `tar` are pinned to patched releases `5.0.8` and
  `7.5.22`;
- two reviewable pnpm patches adapt legacy minimatch 3/9 import shapes to the
  secure brace-expansion 5 named API, without restoring an affected
  brace-expansion version;
- the JavaScript audit gate now queries the authoritative npm bulk advisory
  endpoint directly, validates its response, safely handles the endpoint's
  currently unlabelled gzip body, and fails closed on malformed or unavailable
  evidence; and
- current-tree and full-history secret scans pass, as does the Python advisory
  scan. The unpublished local `stayza-backend` package is correctly excluded
  from PyPI lookup rather than represented as an external audited package.

The final installed graph contains one secure brace-expansion resolution and
one secure tar resolution. The live npm audit covered 674 package names and 717
locked versions with no known advisories. Reproducible CycloneDX generation
records 578 JavaScript components and 100 Python components.

## Verification

| Check | Result |
|---|---:|
| Marketing lead/analytics component tests | PASS - focused coverage within the current-tree 17-file / 108-test marketing suite |
| Backend lead/analytics unit tests | PASS within the current `pnpm test` selected Python suite - 362 passed, 53 deselected |
| Live lead migration/service integration | PASS on current tree within the 53/53 integration suite |
| Live analytics integration | PASS on current tree within the 53/53 integration suite |
| Enabled browser conversion profile | Previously recorded baseline - PASS 2/2 |
| Migration lifecycle | PASS - 2/2 |
| OpenAPI/client drift | PASS |
| Normal public profile | PASS — forms/analytics fail closed |
| Current/history secret scan | PASS |
| Live JavaScript advisory audit | PASS — 674 names / 717 locked versions / 0 findings |
| Live Python advisory audit | PASS — 0 known external-package findings |
| CycloneDX SBOMs | PASS — 578 JavaScript / 100 Python components |

The enabled browser profile proves that analytics emits nothing before consent,
stores only the explicit preference cookie, posts one allowed aggregate event,
and that a synthetic business lead reaches the real encrypted intake path with
HTTP 202 and cleared form data.

That profile requires the explicit local browser API boundary
`NEXT_PUBLIC_STAYZA_API_URL=http://localhost:8000`. An initial invocation that
omitted this required variable failed closed; the corrected invocation passed
2/2. This is configuration evidence, not permission to infer a production API
origin.

Retention windows and monthly-cap values used by local and automated tests are
test fixtures only. They do not define production privacy policy, spend
authority, operational service levels, or approved limits.

## Open acceptance boundary

`QG-M02-LEAD-CONTROL` is not accepted until a responsible owner approves and
proves privacy/legal wording, production keys, monitoring/alerts, backup and
restore, deletion/export procedures, spend-cap ownership, incident handling,
contact response, and production hosting controls. The correct default remains
disabled.
