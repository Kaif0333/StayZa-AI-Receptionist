# Milestone 2 legacy branch reconciliation

**Review date:** 26 July 2026

**Current implementation branch:** `codex/milestone-02-public-marketing`
**Legacy branch reviewed:** `origin/milestone-02-intake-simulator` at
`6899f1d698730f5ea269a67e9df02107645d9b1d`
**Common base:** `c489e3df3518beafecbc7424de055b2b0b0a78c4`

## Scope and method

This was a read-only, feature-by-feature reconciliation of the legacy branch's
four unique commits against the active Milestone 2 contract, the approved
public-marketing implementation plan, the recovery-based implementation, and
the repository source-of-truth precedence. No legacy commit was merged,
cherry-picked, rebased, amended, or deleted during the review.

The old branch is useful as historical design input. It is not an acceptable
implementation source. Its public-route and simulator concepts have been
independently reimplemented on the current branch; its lead intake and public
claims do not satisfy the approved security, privacy, accessibility, pricing,
or truthfulness boundaries.

## Commit disposition

| Commit | Reviewed slice | Disposition | Evidence-based reason |
|---|---|---|---|
| `fd633480ba5aff71ed6212b555fc62cd8d9cefc1` | Public routes and navigation | Superseded; do not cherry-pick | The current branch independently implements the complete canonical route set, approved solution slugs, shared accessible shell, official asset path, semantic themes, SEO, responsive behavior, and claim-safe copy. |
| `fd633480ba5aff71ed6212b555fc62cd8d9cefc1` | Synthetic call simulator | Superseded; do not cherry-pick | The legacy simulator contains live-looking personal, payment, booking, provider, and inventory events; a fake public booking URL; emoji; uncontrolled motion; and insufficient event-level synthetic boundaries. The current deterministic simulator is the replacement. |
| `fd633480ba5aff71ed6212b555fc62cd8d9cefc1` | `LeadForm.tsx` | Rejected | The frontend and backend schemas are incompatible, and the form lacks the mandatory consent, abuse, idempotency, failure, privacy, accessibility, and release controls documented below. |
| `fd633480ba5aff71ed6212b555fc62cd8d9cefc1` | Documentation manifest changes | Rejected | The generated manifest represents the obsolete legacy tree. The manifest must be regenerated only from the final reviewed implementation tree. |
| `5ffa725c13b2cd8db78a3406afece3b38c0f8484` | Public-marketing Playwright tests | Superseded; do not cherry-pick | The four presence checks encode obsolete headings and pricing and do not cover the complete route set, false claims, unknown slugs, accessibility, reduced motion, overflow, consent, abuse, persistence, or failure paths. |
| `5ffa725c13b2cd8db78a3406afece3b38c0f8484` | Homepage workspace imports | Rejected | The added shared-package imports are unused. Shared packages must be exercised by real components rather than imported solely to satisfy a repository contract. |
| `cc6742e7b53894f621ce62e6ec22bea2d0e40981` | Database dependency alias | Concept only; do not cherry-pick | `DatabaseSessionDependency` corrects an earlier nonexistent import, but it does not create a transaction or make the endpoint durable or safe. A future intake must use a fresh, reviewed transaction and public-input boundary. |
| `cc6742e7b53894f621ce62e6ec22bea2d0e40981` | OpenAPI operation entries and generated contract | Rejected for the current tree | The intentionally absent lead endpoints must not be reintroduced through a generated artifact. The entries also omit the required idempotency and lead-control contract. |
| `cc6742e7b53894f621ce62e6ec22bea2d0e40981` | `business_leads` metadata assertion | Rejected | It is coupled to the premature table removed by the recovery candidate. |
| `6899f1d698730f5ea269a67e9df02107645d9b1d` | Ruff import formatting | Rejected | This is a formatting-only change to an obsolete unsafe router and has no independent value. |

**Net disposition:** none of the four unique commits contains a source patch
that should be ported. Useful concepts are already independently implemented.

## Unsafe legacy lead-intake findings

The legacy feature branch inherits the backend lead slice introduced at the
common-base commit `c489e3d`. That inherited slice was reviewed because the
legacy frontend depends on it. It must not be restored to the recovery-based
implementation in its current form.

### Broken request and persistence behavior

- The frontend sends `name` and `property_name`, while the backend requires
  `contact_name` and `hotel_name` and forbids extra fields.
- The frontend omits the backend-required `property_type` field.
- A normal legacy form submission therefore fails schema validation with an
  HTTP `422` response.
- The frontend silently substitutes room count `10` when parsing fails,
  changing submitted business information instead of asking for correction.
- `LeadService.create_lead()` calls `flush()` but does not open or commit a
  transaction. `DatabaseSessionDependency` yields and closes the session; it
  does not commit on behalf of the service. A response can therefore be
  produced without durable persistence.

### Consent, minimization, and prohibited data

- Consent is selected by default in the browser and the checkbox is not
  required by the form.
- The database column also defaults consent to `true`.
- No consent-notice version, explicit processing purpose, or purpose version is
  recorded.
- The API accepts unrestricted business `notes` and a `current_pms` field but
  lacks the approved state, approximate room band, current enquiry channel,
  preferred contact method, constrained business need, purpose, and submission
  metadata model.
- Free text is not checked for guest data, booking details, inventory, rates,
  policies, identity documents, payment information, URLs, credentials,
  secrets, or control characters.
- Several trimmed string fields can satisfy their length check with whitespace
  before being reduced to an empty string.
- `property_type` and `lead_source` are described as allowlists but are not
  implemented as bounded enumerations.

### Abuse, duplication, and public-boundary controls

- There is no bounded request-body control, honeypot, host/origin validation,
  IP rate limit, pseudonymous contact rate limit, or flood-control policy.
- Deduplication compares exact email and source values only. It has no
  normalized identifier, idempotency key, database uniqueness constraint, or
  concurrency-safe conflict path.
- Concurrent submissions can both pass the lookup and create duplicates.
- The OpenAPI entry marks the endpoints public but does not declare an
  idempotency-key requirement.

### Storage, access, lifecycle, and failure controls

- Lead fields are stored directly in the shared `public` database schema; no
  separately scoped pre-revenue lead-data boundary is demonstrated.
- The runtime role is granted table-wide `SELECT`, `INSERT`, and `UPDATE`
  privileges. Least-privilege lead access, audited read access, and an isolated
  operator path are not implemented.
- Field or storage encryption for the confidential lead data is not evidenced
  by this slice.
- Retention, scheduled deletion, subject deletion, export, backup, restore,
  monitoring, alerting, incident handling, and a hard spend cap are absent.
- No explicit storage-health gate, intake kill switch, cap-exhaustion behavior,
  or documented internal/manual recovery path is implemented.
- The UI uses a client-defined localhost API fallback instead of disabling
  submission when a reviewed public intake is unavailable.
- Backend error details can be shown directly to the visitor rather than a
  generic failure response.
- The response returns a lead identifier and business-contact fields instead
  of a minimal generic acknowledgement.

### Accessibility, testing, and public-claim defects

- Most legacy inputs have visible text but no programmatic label association.
- Submission and error states do not provide a complete accessible status or
  live-region contract.
- The legacy tests exercise only three Pydantic validation cases. They do not
  test the router, transaction durability, duplicate concurrency, request
  limits, abuse controls, denied consent at the HTTP boundary, storage outage,
  redacted logs, retention, deletion, export, backup, cap exhaustion, or manual
  recovery.
- Public copy includes unsupported or unauthorized claims such as a live
  Founding Hotel program, fixed and remaining spot counts, zero setup, lifetime
  discounts, provider and language capability, direct PMS/payment behavior,
  booking conversion, guaranteed inventory behavior, enterprise-grade
  security, immutable logs, and fixed response-time promises.
- Legacy pricing changes the authoritative numeric hypotheses instead of
  displaying Essential `₹4,999`, Growth `₹9,999`, Professional `₹19,999`, and
  Enterprise `Custom` unchanged and visibly non-binding.

## Replacement implementation

The active branch independently implements the secure replacement rather than
porting the unsafe legacy slice:

- the Demo and Founding Hotel surfaces render no form unless both frontend and
  backend operational-readiness switches are enabled;
- the browser requires affirmative purpose consent and never stores form
  contents;
- FastAPI enforces strict schemas, body limits, control-character rejection,
  honeypot, host/origin/CSRF validation, IP/contact limits, idempotency,
  deduplication, and a hard monthly cap;
- PostgreSQL stores AES-GCM ciphertext and purpose-bound keyed hashes under the
  non-bypass least-privilege runtime role;
- responses and logs remain generic and do not disclose stored lead state; and
- export, cryptographic deletion, and retention purge are admin-only.

The normal profile proves fail-closed behavior. A separate enabled browser
profile proves a synthetic business lead reaches the real encrypted path with
HTTP 202. Production still requires approved keys, monitoring, backup/restore,
deletion/export ownership, legal/privacy wording, contact operations, incident
handling, spend-cap ownership, and explicit deployment approval.

Optional public analytics is separately disabled by default and stores only
approved daily aggregate route/event counts after explicit consent. It stores
no visitor ID, IP, user agent, referrer, query, form content, or session
identifier.

## Legacy branch deletion prerequisites

`origin/milestone-02-intake-simulator` is a superseded branch and should not be
merged, rebased, updated, or cherry-picked. It becomes eligible for local and
remote deletion only after all of the following are recorded:

1. The replacement public-marketing implementation and its tests are committed
   and pushed on the current recovery-based branch.
2. This reconciliation evidence is included in that reviewed replacement.
3. The founder-provided vision board is confirmed at the governed reference
   path `docs/02-design/references/stayza-frontend-vision-board.png`; it must not
   depend on the legacy branch's placement under official brand originals.
4. GitHub confirms no open pull request, active teammate lease, review thread,
   or required downstream branch depends on the legacy head.
5. The recovery forward-correction remains the path used to remove the
   premature `c489e3d` runtime from the active baseline. Deleting the feature
   branch alone does not correct `main`, because `c489e3d` is already in its
   history.
6. The remote deletion is performed only after the retired secret-bearing
   contribution workflows and associated GitHub secret boundary are confirmed
   contained. The legacy ref still contains those retired workflow files and
   must not receive another ordinary update.

No remote archive tag should be created for the unsafe executable tree. The
commit hashes in this report provide the reconciliation trail. If a separate
forensic archive is required, it should be an offline, access-controlled,
secret-scanned bundle rather than another live GitHub ref.
