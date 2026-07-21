# CR-0001: Revenue-gated roadmap and launch sequencing

## Status

Implemented

## Problem

The accepted Master Bible and current derivative roadmap describe a largely
serial Milestone 2 through Milestone 16 delivery sequence. That sequence does
not make every commercial, funding, provider, inventory-authority, security,
and responsible-human dependency independently reviewable or
machine-blocking. It also carries a larger first-pilot compute expectation and
an earlier n8n topology than the approved revenue-gated design can support
without speculative founder spend.

The approved design preserves StayZa's product vision and safety boundaries but
proposes a dependency-driven Milestone 2 through Milestone 22 sequence. A formal
change request was required before that design could alter the Master Bible,
roadmap, focused specifications, milestone contracts, or machine-readable
governance. This record and ADR-0012 were accepted atomically on 16 July 2026;
propagation remains a separate, reviewable implementation step.

## Current requirement

The current authoritative baseline:

- preserves accepted Milestone 0 and implemented Milestone 1 history;
- leaves Milestone 1 awaiting responsible-human accessibility review and
  explicit acceptance;
- blocks Milestone 2 product work until Milestone 1 is accepted;
- uses the existing Milestone 2 through Milestone 16 serial roadmap;
- expects at least two API/web instances for the initial supported deployment
  where the current Bible requires them;
- prescribes a pre-pilot n8n main/worker Redis-queue topology while ADR-0005
  keeps n8n non-authoritative and license-controlled;
- requires controlled imports and release security evidence but does not yet
  expose the hardened roadmap's named quality gates and stable blocking evidence
  IDs as roadmap dependencies; and
- keeps current public numeric pricing hypothetical and subject to its separate
  approval gate.

This was the authoritative baseline before the atomic acceptance recorded
below. Acceptance authorizes only the coherent documentation propagation
defined by this record; it does not rewrite Milestone 0 history, accept
Milestone 1, start Milestone 2 product work, or activate production.

## Proposed change

Subject always to higher safety, legal, privacy, tenant-isolation, booking-
integrity, and payment-integrity authority, normatively adopt the approved
16 July 2026 revenue-gated roadmap design:

- Path:
  `docs/superpowers/specs/2026-07-16-stayza-revenue-gated-roadmap-design.md`
- Approved design digest:
  `sha256:49650fe3885f9413a8a5bd3cb60700fd48fe9373092e6a238242c230a5dd9cf4`

The digest is the actual SHA-256 of the approved design file in this acceptance
record. The decisions, supersessions, and new thresholds below are stated
explicitly so atomic approval is reviewable without relying on implication.

### Historical and roadmap boundary

- Preserve the accepted Milestone 0 contract, plan, evidence, commits, and
  acceptance history unchanged.
- Preserve the implemented Milestone 1 contract, plan, evidence, and commits.
  Do not accept Milestone 1 through this change request. Milestone 1 remains
  `awaiting_human_acceptance`, and Milestone 2 product work must not start.
- Replace the M2–M16 serial plan with M2–M22 dependency gates after the
  authoritative documentation change is separately implemented and validated.

### Milestone 2 discovery and entry gates

- Block Milestone 2 entry on `HUM-M1-ACCESSIBILITY`, which requires completed
  keyboard, 200% zoom, and screen-reader evidence plus explicit Milestone 1
  acceptance.
- Treat the 15–50-room, single-property hotel or lodge candidate wedge only as
  a hypothesis until `COM-M2-ICP` and `COM-M2-LOI` pass.
- `COM-M2-ICP` must record the selected geography, language pair, buyer,
  champion, disqualifiers, current-alternative/competitor comparison, and
  baseline method.
- `COM-M2-LOI` must prove three signed letters of intent from the selected
  same wedge, including at least two properties pilotable without a new complex
  inventory integration.
- `COM-M2-ICP` and `COM-M2-LOI` both block Milestone 2 acceptance. Because
  Milestone 3 depends on accepted Milestone 2, `COM-M2-LOI` also blocks
  Milestone 3 entry.
- Adopt these Milestone 2 samples exactly:
  - 15–20 owner/manager interviews;
  - 5–8 front-desk observations;
  - sanitized baseline data from at least five candidate properties;
  - three same-wedge signed LOIs; and
  - at least two properties pilotable without a new complex inventory
    integration.

### Customer-funded staging and provider gates

- Before Milestone 11, require `COM-D-FUNDS`,
  `LEGAL-D-ACTIVATION`, two additional qualified design-partner candidates, and
  a signed inventory-authority arrangement.
- Require `PROVIDER-D-ELIGIBILITY` independently for every applicable
  Milestone 12 provider slice. Each slice remains simulated until its own dated
  eligibility, commercial, data, quota, region, support, payment-method, and
  exit evidence passes.
- Require `HUM-M16-GO-LIVE` before Milestone 17, without treating it as a
  substitute for the distinct security acceptance gate defined below.

### Inventory authority

Adopt all four permitted inventory-authority arrangements:

1. StayZa is the booking inventory authority for the scoped rooms and channels.
2. The hotel assigns an exclusive StayZa allotment that external channels
   cannot consume.
3. Every booking remains supervised until staff reconcile external inventory
   before confirmation.
4. A required external inventory integration is implemented and validated
   before activation.

Automatic normal booking is permitted only under arrangements 1, 2, or 4 after
all applicable safety and property-specific gates pass. Arrangement 3 always
requires named staff approval and audited reconciliation; generic pilot
performance cannot remove that requirement.

### First-pilot topology and n8n sequencing

- Permit one compact API/web deployment for the first paid pilot only when
  measured capacity, rollback, monitoring, and manual fallback pass. This
  explicitly supersedes the old two API/web instances expectation for that
  stage, while retaining required logical domain, audience, cookie, webhook,
  voice, database, backup, storage, and rollback boundaries.
- Phase n8n deployment until after eligible funding and license-and-demand
  evidence exist. Formalize `LEGAL-M15-N8N-LICENSE` for the exact intended
  commercial-use model.
- Explicitly supersede the old mandatory pre-pilot n8n main/worker Redis-queue
  topology. This timing change does not weaken or supersede ADR-0005: n8n
  remains internal, non-authoritative, and outside availability, booking,
  payment, refund, permission, room-overlap, and live-call decisions.

### Funding and StayZa pilot-fee collection

- Define eligible funding as cleared, spendable cash net of GST liability,
  collection fees, expected credits or refunds, and refundable obligations.
- No live guest traffic, billable or otherwise, begins before the
  eligible-funding rule passes: eligible funding must cover setup plus 125% of
  the P90 30-day incremental-cost forecast. The forecast includes providers,
  infrastructure, messaging, storage, native review and test callers, required
  legal or commercial work, and incremental support.
- Permit cardless StayZa pilot-fee collection only through an approved bank
  transfer, UPI, invoice, or payment link with verified settlement, GST
  treatment, reconciliation, refund or credit terms, and audit evidence. Hotel
  merchant credentials never collect StayZa fees.
- Every paid activation must name its owner, INR cap, expiry date, quota-alert
  path, and shutoff or fallback rule before spend is enabled.

### Transfer, pilot, validation, and rollout thresholds

- Adopt human-transfer success ≥95% over ≥50 controlled attempts, with zero
  silent loss and an approved fallback for every failed transfer.
- Adopt Milestone 17 as one paid property for 14 days and up to the currently
  documented 150 included live AI minutes unless separately approved
  commercial terms change that cap.
- Adopt Milestone 18 as two-to-three same-wedge hotels and 500–1,000 funded live
  minutes. Require at least two renewals/second paid cycles/equivalent
  continuation orders and average staff satisfaction ≥4/5 with every material
  complaint dispositioned.
- Adopt M19/M20/M21 caps of at most five, ten, and twenty active hotels.
- For Milestone 19, additionally require two consecutive green weeks, no
  unresolved critical issue, forecast utilization below 60% after the next
  property, documented support and fallback evidence, and positive projected
  cohort contribution.
- Before every Milestone 19, 20, or 21 expansion decision, freeze the minimum
  sample and numeric safety, retention, contribution, onboarding, support,
  reliability, and capacity thresholds. No property may activate above the
  current accepted cap.

### Controlled-import malware safety gate

Preserve and make machine-blocking the existing secure-SDLC requirement that
controlled imports remain disabled until reviewed type and size controls,
private quarantine, malware controls, archive and path controls,
formula-injection controls, tenant binding, audit evidence, and safe-deletion
evidence pass.

Adopt `QG-M03-IMPORT-MALWARE-SAFETY` with comparator `all`,
required-evidence semantics, and `EVID-M03-IMPORT-MALWARE-SAFETY`. Milestone 16
must revalidate the control before paid production. This decision freezes no
new numeric upload limit.

### Release and supply-chain assurance gate

Preserve and make machine-blocking the existing release-security requirement
for dependency, secret, SAST, DAST, API, container, and IaC checks as
applicable; CI trust boundaries; SBOM and provenance; artifact checksum,
signature, and attestation verification; webhook, SSRF, and replay defenses;
prompt and tool leakage controls; n8n hardening; telemetry; backup;
incident/key-rotation readiness; and time-bounded residual-risk evidence.

Adopt `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` with comparator `all` and its
named Milestone 16 evidence set. Unavailable required coverage blocks
activation rather than creating a false pass.

### Stable blocking evidence and ownership

Adopt these stable blocking evidence IDs and exact milestone ownership:

| Evidence ID | Owning milestone or slice |
|---|---|
| `EVID-M03-IMPORT-MALWARE-SAFETY` | Milestone 3 |
| `EVID-M07-WEBHOOK-SECURITY-SIMULATOR` | Milestone 7 |
| `EVID-M09-PROMPT-TOOL-REGRESSION` | Milestone 9 |
| `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` | Applicable Milestone 12 slice |
| `EVID-M12-LLM-PROVIDER-ACTIVATION` | Applicable Milestone 12 slice |
| `EVID-M15-N8N-HARDENING` | Milestone 15 |
| `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | Milestone 16 |
| `EVID-M16-DAST-API-SECURITY` | Milestone 16 |
| `EVID-M16-CI-TRUST-BOUNDARY` | Milestone 16 |
| `EVID-M16-UPLOAD-MALWARE-REVALIDATION` | Milestone 16 |
| `EVID-M16-RISK-ACCEPTANCE` | Milestone 16 |

Each evidence record remains `planned` until its named milestone or provider
slice produces reviewable repository evidence. Missing, rejected, expired, or
stale blocking evidence keeps the related feature, provider slice, n8n
deployment, or Milestone 17 activation disabled.

### Independent Milestone 16 security acceptance

Adopt `HUM-M16-SECURITY-ACCEPTANCE` as a distinct Milestone 17 entry gate,
separate from `HUM-M16-GO-LIVE`. It requires an independent security reviewer;
evidence-linked residual-risk and compensating-control decisions; a named
owner; an expiry or revalidation rule; and a rollback or disable consequence.
Milestone 17 remains blocked unless both decisions are current and accepted.

### Authority, pricing, and operational limits

- Keep current public numeric pricing hypothetical and unchanged. This change
  request does not authorize changing, hiding, or removing those values.
- Record no data migration, production deployment, provider activation,
  production secret change, live guest traffic, production-language
  activation, or product-code change.
- Do not update the Master Bible, roadmap, milestone contracts, focused
  specifications, or machine-readable governance until CR-0001 and ADR-0012
  are explicitly accepted together.

## Reason

The proposed dependency model validates demand, inventory authority, safety,
funding, provider eligibility, support capacity, and contribution before StayZa
incurs billable production obligations. It preserves deterministic booking and
payment truth, prevents unfunded provider activation, makes unavailable
security evidence a hard block, and creates explicit stop points before each
customer and scale transition.

## Alternatives

### Keep the unchanged Milestone 2 through Milestone 16 serial roadmap

Rejected because it retains hidden dependencies, oversized milestones, late
commercial validation, and ambiguous production-entry gates.

### Use an ultra-lean manual concierge as the product

Rejected as the primary roadmap because it can conceal non-repeatable support
cost and delays the deterministic inventory, payment, tenancy, and audit core.
Manual fallback remains mandatory, but it does not replace the product.

### Activate free-tier providers before customer funding

Rejected because a free or credit-backed tier is not assumed to be eligible for
real guest or hotel-operational data, commercially durable, quota-sufficient,
or available without an unsupported payment method.

### Adopt the dependency roadmap without formal governance

Rejected because the approved design is not itself a source-of-truth override,
and partial or implied adoption would create conflicting human and machine
contracts.

## Product impact

When propagated as one coherent documentation change:

- the complete StayZa product vision remains intact;
- Milestone 2 begins with discovery and a lean public experience only after
  Milestone 1 acceptance;
- paid-provider and live-guest capabilities activate slice by slice only after
  their commercial, legal, inventory, security, quality, and funding gates;
- the first paid pilot remains supervised, bounded, and reversible; and
- expansion beyond one, three, five, ten, and twenty active hotels remains
  evidence-controlled.

No product code, provider, infrastructure, data, or production behavior changes
merely because this governance decision is accepted.

## Architecture impact

When propagated, the roadmap permits a compact first-pilot compute
topology while retaining logical trust boundaries, a separately controllable
voice worker, managed PostgreSQL backup/PITR, private storage, monitoring, and
rollback. n8n delivery becomes demand- and license-gated without changing its
non-authoritative ADR-0005 boundary. Provider adapters and simulators remain
mandatory, and no provider is selected by this change request.

## Security/privacy impact

The accepted change:

- prohibits real guest or hotel-operational data in pre-revenue public
  environments;
- retains lead minimization, explicit consent, retention/deletion, encryption,
  abuse controls, monitoring, export/backup, and hard-spend-cap requirements
  for business-contact lead intake;
- preserves tenant isolation, RBAC, audit, idempotency, secrets separation,
  provider data-term review, backup/PITR, cost-abuse controls, kill switches,
  and human fallback;
- makes import malware safety and release supply-chain assurance named blocking
  gates with required evidence rather than best-effort checks; and
- requires independent, evidence-linked security acceptance before Milestone 17
  in addition to ordinary go-live acceptance.

The accepted change weakens no existing safety, privacy, booking, payment,
tenant, n8n, or provider-credential control.

## Data migration

None. This accepted decision changes documentation authority only through its
coherent propagation and authorizes no database, guest-data, hotel-data,
production, or provider migration.

## Rollback

During the authoritative rewrite, rollback means
reverting CR-0001, ADR-0012, the Master Bible, every affected derived document,
milestone contract, and machine-readable file together; restoring the prior
Master Bible hash declarations and documentation manifest; and preserving all
Milestone 0 and Milestone 1 history and evidence. Partial retention of
conflicting human or machine roadmap records is prohibited.

## Tests

- The repository governance contract must verify the approved design, actual
  design digest review, atomic accepted status, explicit topology
  supersessions, funding threshold, security gates, stable evidence IDs, and
  the presence of ADR-0012 in accepted decisions.
- Documentation manifest refresh and repository validation must pass without
  absorbing files outside the declared coherent change scope.
- Later authoritative work must add complete document, milestone, schema,
  dependency-graph, evidence, hash, link, secret, and repository validation
  before product implementation can resume.

## Approval

- Reviewer: Project owner / responsible human
- Decision date: 16 July 2026
- Exact decision wording: “i accept everything and you have all my permissions so fastly complete this along simultaneously arrange files in structured way. complete this fastly and correctly in a single go. so, that we can actually start building the product ( coding ).”

- Coupled record:
  `docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md`
- Decision context: This message directly followed the controller's statement
  that it would be treated as atomic acceptance of CR-0001 and ADR-0012.
- Exact approval scope: Accept CR-0001 and ADR-0012 together so their decisions
  may be propagated coherently through the documentation authority chain.
- Explicit exclusions: This acceptance does not accept Milestone 1, start
  Milestone 2 product implementation, deploy production, select or replace a
  provider, change public pricing, enable a production language, change
  retention/recording/identity policy, rotate production secrets, or satisfy
  Task 13 synchronized-candidate acceptance or Task 14 final acceptance.
- Implementation state: `Accepted`, not `Implemented`; final synchronized-diff
  acceptance in Task 14 remains required before CR-0001 may become
  `Implemented`.

Decision: Accepted atomically with ADR-0012 on 16 July 2026
