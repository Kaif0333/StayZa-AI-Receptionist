# StayZa Revenue-Gated Product Delivery Roadmap Design

- **Date:** 16 July 2026
- **Status:** Approved by the project owner on 16 July 2026
- **Scope:** Milestone 2 through first 20-hotel validation and future-module selection
- **Preserved baseline:** Accepted Milestone 0 and implemented Milestone 1
- **Authoritative-change status:** This design is not itself a source-of-truth override. The Master Bible, ADRs, focused specifications, milestone contracts, and machine-readable catalogs change only through the implementation plan that follows written-spec approval.

**Approval evidence:** The project owner explicitly replied, “I approve the written specification,” in the repository collaboration thread on 16 July 2026. This approval authorizes the detailed documentation implementation plan described in Section 14; all separate governance and production approval gates remain intact.

## 1. Decision summary

StayZa remains an India-first multilingual AI Front Desk whose operational truth comes from deterministic backend services, PostgreSQL constraints, verified provider events, and human control of exceptions.

The proposed direction is to replace the remaining serial feature roadmap with a dependency-driven, evidence-controlled, revenue-gated delivery roadmap. The complete product vision is preserved, but capabilities are activated only when their prerequisites, quality evidence, customer demand, and funding exist.

The launch model is founder-led and sales-assisted:

1. Build and validate locally with synthetic data and provider simulators.
2. Use a lean public website to demonstrate StayZa and qualify founding hotels.
3. Obtain signed design-partner commitments before broad product expansion.
4. Collect a pilot payment or deposit before enabling billable real guest traffic.
5. Use collected revenue to fund production-grade infrastructure and providers.
6. Start with one supervised hotel and a narrow language and inventory scope.
7. Expand only after safety, quality, economics, retention, support, and capacity gates pass.

There is no promise of literal defect-free software. “Production-grade” means that failures are prevented where possible, detected quickly, contained safely, recoverable, auditable, and never converted into invented availability, price, policy, payment, or booking state.

## 2. Constraints that govern the design

### 2.1 Funding

- Founder-funded recurring external spend is ₹0 during local and synthetic development by default.
- The existing ₹2,000–₹3,000 reserve is not used for speculative subscriptions or uncapped provider trials.
- Lack of a founder credit or debit card is an explicit provider-selection constraint.
- Startup credits and free tiers may support synthetic evaluation but are not assumed to be production-safe, permanent, or available.
- A provider that requires an unavailable payment method remains behind a simulator until a paid hotel or business payment facility makes activation possible.
- No live guest traffic starts until eligible funding covers setup charges plus at least 125% of the P90 30-day incremental-cost forecast. Eligible funding is cleared, spendable cash net of GST liability, collection fees, expected credits or refunds, and refundable obligations. The forecast includes providers, infrastructure, messaging, storage, native review and test callers, required legal or commercial work, and incremental support.
- Every paid activation has an owner, INR cap, expiry date, quota alert, and shutoff or fallback rule.

### 2.2 Product safety

- The LLM communicates but does not own inventory, pricing, tax, policy, payment, booking, cancellation, or refund truth.
- PostgreSQL protects allocations and reservations.
- Verified provider events and reconciliation protect payment truth.
- Human staff control exceptions, overrides, refunds, disputes, and unsafe uncertainty.
- n8n never controls critical business truth.
- Every critical side effect is authorized, scoped, idempotent, audited, and recoverable.

### 2.3 Initial launch scope

The candidate launch wedge is owner-led, single-property Indian hotels or lodges with approximately 15–50 rooms, substantial phone and WhatsApp usage, conventional room inventory, a named operational champion, and no complex ungoverned PMS or OTA dependency. Milestone 2 must confirm or reject this wedge with evidence before it becomes a public market claim.

The initial paid voice release is limited to:

- Indian English.
- Hindi and approved Hinglish behavior.
- One primary production provider route selected by benchmark.
- Human transfer, callback, and WhatsApp fallback.
- A narrow enquiry-to-booking journey.

Telugu, Marathi, and Malayalam remain part of the product vision but are separately demand-, dataset-, native-review-, quality-, and revenue-gated.

### 2.4 Inventory authority

StayZa cannot truthfully promise live availability when another PMS, OTA, channel manager, or manual ledger can create unseen bookings.

A pilot property is eligible only when one of these arrangements is signed and tested:

1. StayZa is the booking inventory authority for the scoped rooms and channels.
2. The hotel assigns an exclusive StayZa allotment that external channels cannot consume.
3. Every booking remains supervised until staff reconcile external inventory before confirmation.
4. A required external inventory integration is implemented and validated before activation.

The arrangement, reconciliation interval, responsible person, stale-inventory behavior, and emergency stop rule are recorded per property.

Automatic reservation confirmation is permitted only under arrangements 1, 2, or 4 after property-specific tests pass. Arrangement 3 always remains `PENDING_APPROVAL` until named staff complete and audit external-inventory reconciliation; generic pilot performance cannot remove this restriction.

## 3. Alternatives considered

### 3.1 Patch the existing Milestone 2–16 sequence

This minimizes documentation changes but retains hidden dependencies, oversized milestones, late validation, and ambiguous gates. It is rejected.

### 3.2 Ultra-lean manual concierge product

This could reach a paid trial faster by replacing much of the platform with manual founder operations. It is useful as a sales tactic but is rejected as the primary roadmap because it delays the deterministic product core and can hide non-repeatable support costs.

### 3.3 Revenue-gated dependency roadmap

This preserves the architecture and final vision while building one safe vertical journey, validating demand early, and postponing billable integrations until funded. It is selected.

## 4. Revised stage and milestone structure

### Stage A — Close and preserve the foundation

#### Milestone 0 — Repository, source of truth, and local platform

Preserve the accepted contract, implementation plan, commits, evidence, and acceptance record unchanged.

#### Milestone 1 — Authentication, tenancy, and RBAC

Preserve the implemented code, implementation plan, commits, and evidence. Before Milestone 2 begins:

- Complete and record the responsible-human keyboard, 200% zoom, and screen-reader review.
- Accept or reject Milestone 1 explicitly.
- Resolve the stacked-branch integration baseline without rewriting accepted history.
- Keep merge timing under the project owner’s existing branch policy.

### Stage B — Pre-revenue demand validation and transactional truth

#### Milestone 2 — Founding-hotel discovery and lean public experience

Build:

- Lean public marketing routes needed to explain the product, safety model, pilot, and next action.
- A public `stayza.ai` experience that requires no login to understand the product or apply; its Login action routes existing customers to the authenticated hotel application boundary.
- A synthetic call-to-booking demonstration with clear demo labeling.
- Demo and Founding Hotel application forms.
- A pricing route that labels current plan values as hypotheses until commercial approval and does not imply automatic production activation.
- Internal lead capture through the StayZa backend and a manual/internal task path; n8n is not required here.
- A separately scoped pre-revenue lead-intake deployment that stores only consented business-contact lead data, never guest or hotel-operational data. It requires encryption, abuse controls, data minimization, retention/deletion, export/backup, monitoring, a hard spend cap, and a documented manual fallback. If compliant durable lead storage cannot operate within the approved cap, Milestone 2 remains unaccepted.
- Consent-aware minimal analytics, SEO essentials, accessibility, and low-bandwidth performance.
- Official brand assets and Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark semantic themes without unsupported visual or business claims.
- Recovery of any required missing brand derivative or responsible-human visual approval of its vector recreation before that derivative is used publicly.
- Customer-discovery evidence and a provider/commercial feasibility register.

Required commercial evidence:

- 15–20 owner or manager interviews.
- 5–8 front-desk workflow observations.
- Sanitized baseline operational data from at least five candidate properties.
- A documented current-alternative and competitor comparison.
- One selected launch wedge, geographic focus, language pair, buyer, champion, and disqualifier list.
- Three signed letters of intent from the selected wedge before broad Milestone 3–7 expansion.
- At least two technically pilotable properties without a new complex PMS or OTA integration.

The website is a credibility and qualification surface. Registration and draft onboarding may be self-service, but early production activation remains human-approved.

The existing configured public plan and Founding Hotel values remain visible only as explicitly labeled hypotheses. This redesign does not authorize changing, hiding, or removing their numeric values; any public pricing change retains its separate approval gate.

#### Milestone 3 — Property and commercial configuration

Build the deterministic configuration foundation:

- Organizations and properties connected to the Milestone 1 security model.
- Buildings, floors, room types, rooms, amenities, meal plans, taxes, policies, knowledge, and property-local time configuration.
- Bulk room generation and controlled import for guided onboarding.
- Autosave, validation, versions, audit, and tenant isolation.

Provider credentials, test calls, WhatsApp activation, payment activation, and final go-live readiness are not Milestone 3 exit criteria.

#### Milestone 4 — Availability and quotation truth

Build:

- Room conditions and blocks.
- Rate plans and date rules.
- Tax and policy evaluation.
- Availability search.
- Deterministic quote calculation and versioning.
- Inventory-authority and stale-data behavior.

Exit requires capacity, policy, rate, tax, unavailable-room, condition, timezone, stale-inventory, and cross-tenant tests.

#### Milestone 5 — Holds, reservations, outbox, and workers

Build:

- Enquiries, quotes, holds, expiry, approval, reservations, manual confirmation, cancellation intake, no-show, check-in, checkout, room movement, and audited repair commands.
- PostgreSQL exclusion and concurrency protection.
- Idempotent commands and transactional outbox.
- Celery worker and scheduler entry points using the shared backend domain package.

Exit requires last-room concurrency, overlap prevention, expiry, idempotency, state-transition denial, outbox recovery, degraded operation, and tenant-isolation evidence.

### Stage C — Integrated synthetic digital journey

#### Milestone 6 — Guided onboarding and essential hotel workspace

Build a thin usable hotel operation slice:

- Guided configuration progress and readiness states.
- Today/front-desk overview.
- One primary room status view selected through usability evidence.
- Bookings, guests, holds, pending approvals, handoffs, payments, and urgent mobile actions.
- Essential internal admin review and change-request workflow.
- SSE only where measured user value requires it.

Calendar, list, timeline, and advanced visualization variants are added only when usability evidence demonstrates a distinct need. The three semantic themes and WCAG 2.2 AA target remain mandatory.

#### Milestone 7 — Guest payment and mobile booking

Build:

- `PropertyPaymentProvider` and deterministic simulator.
- Payment intent/link, signed webhook contract, idempotency, amount/currency/property validation, reconciliation, expiry, conflict handling, invoice records, and refund-request workflow.
- Mobile-first booking review, policy acceptance, guest name, change-details, staff-help, payment pending, payment failure, resume, duplicate-tap, slow-network, and no-WhatsApp paths.

Guest room revenue continues to use property-owned merchant accounts. Payment screenshots never confirm payment.

#### Milestone 8 — Messaging and WhatsApp continuation

Build:

- `WhatsAppProvider`, email, and SMS interfaces with deterministic simulators.
- Template catalog, localization, consent, opt-out, delivery status, retry, duplicate prevention, and retention controls.
- Booking card, payment continuation, confirmation, callback, human handoff, and critical fallback messages.

Commercial WhatsApp verification and template approval begin as an external workstream but do not create recurring spend before the funding gate.

#### Milestone 9 — Synthetic voice foundation and evaluation system

Build:

- Pipecat and Pipecat Flows runtime boundaries.
- Telephony transport, STT, TTS, and LLM interfaces.
- Typed and authenticated internal tools.
- Session state, VAD, interruption, clarification, maximum-attempt behavior, fallback, and call evidence.
- Versioned synthetic and recorded-audio evaluation harness.
- English and Hindi/Hinglish evaluation datasets and native-review workflow.
- Configurable synthetic provider tariffs, quota exhaustion, timeouts, latency, partial failure, and circuit-state scenarios.

Milestone 9 completes simulator contract tests and may record non-binding feasibility results only for candidates available through approved free or credit-backed access. Unavailable paid candidates remain explicit external gates and do not block Milestone 9. The production provider matrix may include Sarvam as an India-focused challenger; adding a benchmark candidate does not select or replace a production provider. Funded 8 kHz route benchmarking, provider selection, and activation occur in Milestones 12–13.

#### Milestone 10 — Usage, cost, plans, and platform-billing foundation

Build:

- Immutable usage records for telephony, STT, LLM, TTS, messaging, storage, retries, and infrastructure allocation.
- Per-property and per-provider cost attribution.
- Quotas, 70/85/100 percent alerts, active-call protection, and next-session enforcement.
- Plan and commercial-offer configuration.
- `PlatformBillingProvider` simulator and records separate from guest payments.
- Contribution calculation and provider-invoice reconciliation contracts.

This milestone aggregates instrumentation already introduced with each adapter; it does not postpone basic metering until after paid use.

### Stage D — Customer-funded staging and real provider validation

Stage D begins only when all of the following are true:

- At least one paid pilot order or agreement is executed and funds have cleared.
- The pilot fee may initially be collected through an approved StayZa-owned bank-transfer, UPI, invoice, or payment-link process with verified settlement, GST treatment, reconciliation, refund or credit terms, and audit evidence. Hotel merchant credentials never collect StayZa fees. Automated recurring platform billing is not a prerequisite for proving cleared funds.
- Two additional qualified design-partner candidates remain available.
- The inventory-authority arrangement is signed.
- Dated provider eligibility, pricing, quota, data-use, retention, regional, support, and exit information is recorded.
- Eligible funding meets the setup-plus-125%-of-P90 rule in Section 2.1.
- The pilot has a hard minute cap and no uncapped founder liability.
- Legal and responsible-human review covers privacy, recording, terms, invoicing/GST, support hours, cancellation, and refund handling.

#### Milestone 11 — Staging, deployment, reliability, and cost controls

Build a production-like staging environment before real integrations:

- Immutable container builds and controlled migrations.
- Runtime secret injection and separation of local, test, staging, and production credentials.
- Managed PostgreSQL with automated backup and point-in-time recovery for live data.
- Redis for non-authoritative coordination.
- Private object storage.
- Structured logs, metrics, traces, alerts, quotas, and cost budgets.
- Tested rollback, restore, degraded operation, incident, and credential-compromise procedures.
- Static or low-cost marketing deployment and compact co-deployment of web/backend processes where security boundaries remain intact.
- Independently scalable voice workers when real concurrency begins.

The logical `stayza.ai`, `app.stayza.ai`, `admin.stayza.ai`, `api.stayza.ai`, `hooks.stayza.ai`, and `voice.stayza.ai` boundaries remain intact even when early compute is shared.

#### Milestone 12 — One real provider vertical slice

Integrate one funded, approved route for:

- Indian telephony and human transfer.
- Streaming STT.
- Text LLM with exact model ID.
- Streaming TTS.
- WhatsApp continuation.
- Property guest payment.

Execute and accept these as independent adapter slices. Each slice has its own eligibility, credentials or KYC, data terms, quota, spend cap, contract tests, rollback, and evidence. Pilot readiness additionally requires verified property-owned merchant setup, WhatsApp business and template approval, telephony number and routing, and a tested staff transfer destination.

Every adapter records provider IDs, model or voice IDs, latency, usage, normalized errors, data-region metadata, and circuit state. Mid-call failures preserve idempotency and route to transfer, callback, or messaging rather than guessing.

A secondary paid provider is not a launch requirement unless the primary route fails the reliability gate or a signed customer obligation funds it.

#### Milestone 13 — Pilot-language telephone-quality release

Run the final release evaluation through the real selected telephony route using 8 kHz audio, noise, accents, code mixing, dates, prices, names, interruption, weak networks, and transfer behavior. Define `en-IN`, `hi-IN`, and approved Hinglish/code-mixing strata explicitly, including whether the dataset and reviewer minima apply per locale or per combined routing profile.

Milestone 13 may exit with one or more approved launch profiles when each enabled profile passes every gate and meets the contracted pilot need. A failing profile remains disabled and unclaimed; it does not block a different contracted profile that passes independently. Telugu, Marathi, and Malayalam remain disabled.

#### Milestone 14 — Insights, billing UI, and operational administration

Build:

- Call, booking, conversion, quality, cost, and provider-health insights.
- Usage balance, thresholds, invoices, pilot/plan state, and configuration-driven commercial offers.
- StayZa internal operations for go-live review, feature flags, provider health, failures, incidents, support access, audit search, and cost review.

Automated recurring subscription checkout, top-ups, and complex self-service upgrades are enabled only after pricing and onboarding repeatability have been validated.

#### Milestone 15 — Minimal safe n8n automation

Retain n8n as an internal automation engine while keeping it off the critical path:

- Confirm the commercial license path in writing for the exact use.
- Deploy a minimal single-node or otherwise justified topology before queue mode.
- Use signed sanitized events and approved StayZa-owned credentials.
- Keep hotel-owned provider credentials in StayZa’s encrypted adapter layer unless written licensing permits otherwise.
- Automate only proven communication and internal-operation workflows.
- Keep booking, availability, payment, refund, permission, and live-call decisions outside n8n.

Queue mode is introduced only when measured execution volume, reliability, or isolation requires it.

### Stage E — Production assurance and controlled hotel rollout

#### Milestone 16 — Integrated production-readiness review

This is an independent assurance gate, not the first time security or reliability is considered.

Required evidence includes:

- Complete threat and abuse-case review.
- Tenant and authorization review.
- Dependency, secret, SAST, container, and IaC scanning where applicable.
- Webhook, SSRF, replay, prompt-leakage, quota-abuse, insider, supply-chain, n8n-tampering, telemetry, and backup-compromise tests.
- Migration rehearsal, restore evidence, RPO and RTO measurement.
- Load test for at least 20 concurrent synthetic voice sessions.
- Accessibility review and low-cost Android/slow-network validation.
- Legal/privacy/provider decisions and signed human-decision register.
- Rollback, emergency pause, manual operation, support, and incident drills.

#### Milestone 17 — One-hotel paid supervised pilot

Run one paid property for 14 days with up to the currently documented 150 included live AI minutes unless a separately approved commercial offer changes that cap.

Start with staff test calls, then shadow or after-hours handling, then supervised guest calls. Automatic normal bookings are enabled only after safety gates remain green and only for inventory-authority arrangements 1, 2, or 4. Arrangement 3 remains staff-approved for every confirmation. Review every early call and retain an immediate property, language, provider, and global pause path.

#### Milestone 18 — Two-to-three-hotel commercial validation

Expand within the same validated wedge. Accumulate 500–1,000 funded live minutes across the validation cohort through included minutes, paid overage, or revenue-funded evaluation capacity. No unfunded production usage is assumed.

Required outcome evidence:

- Safety and voice gates remain satisfied.
- Per-property contribution under the canonical revenue-minus-telephony/STT/LLM/TTS/messaging/infrastructure/payment-collection/support formula is non-negative at the approved expected-usage percentile.
- At least two properties renew, enter a second paid cycle, or sign an equivalent continuation order.
- Staff satisfaction averages at least 4/5 and all material complaints have dispositions.
- Onboarding steps, support time, failure categories, booking attribution, and provider costs are measured.
- Pricing, provider route, inventory model, and support offer receive an explicit go, revise, or stop decision.

#### Milestone 19 — Five-hotel readiness gate

Milestone 19 authorizes expansion from at most three to at most five active hotels. No fourth or fifth hotel activates before this gate is accepted. Require:

- Two consecutive weeks within approved safety, latency, reliability, support, and cost budgets.
- No unresolved critical security, booking, payment, or tenant issue.
- Forecast voice utilization below 60 percent after onboarding the next property.
- Documented support coverage and provider fallback decision.
- Positive projected cohort contribution.

#### Milestone 20 — Ten-hotel readiness gate

Milestone 20 authorizes expansion from five to at most ten active hotels. No hotel above the current cap activates before this gate is accepted. Add only when measured need justifies it:

- Multiple API and voice instances.
- Stronger database performance and recovery controls.
- Formal SLO reporting, incident ownership, customer-success process, and capacity forecast.
- A second provider route where error-budget, contractual, or revenue evidence requires it.

#### Milestone 21 — Twenty-hotel readiness gate

Milestone 21 authorizes expansion from ten to at most twenty active hotels. No hotel above the current cap activates before this gate is accepted. Require:

- Autoscaling and connection-pooling evidence.
- Stronger disaster recovery and regular restore/load tests.
- Cost-aware routing that never weakens quality or safety gates.
- Formal status communication and customer-success capacity.
- Stable retention, contribution, onboarding, support, and reliability evidence.

Before each rollout gate, freeze the minimum sample and numeric safety, retention, contribution, onboarding-time, support-load, reliability, and capacity thresholds used for that decision.

### Stage F — Full product vision

#### Milestone 22 — Future-module portfolio gate

Select one future module at a time using paid customer evidence. Each module repeats:

1. Discovery and willingness-to-pay evidence.
2. Explicit scope and non-goals.
3. Architecture and security review.
4. Simulator-based vertical slice.
5. Funded provider or infrastructure gate.
6. Paid supervised pilot.
7. Evidence-controlled scale.

PMS/OTA integration may move earlier than other future modules when required to maintain truthful inventory for the selected customer wedge. It does not become a broad integration marketplace without separate approval.

## 5. Dependency model

The machine-readable roadmap will encode real dependencies instead of only “previous milestone accepted.” The critical dependency shape is:

```text
M0 accepted
  -> M1 implemented -> M1 human acceptance/integration gate
       -> M2 discovery and demand gate
       -> M3 property configuration
            -> M4 availability and quotation
                 -> M5 holds and reservations
                      -> M6 hotel workspace
                      -> M7 guest payment and mobile booking
                           -> M8 messaging continuation
M4 + M5 + M8 -> M9 synthetic voice and evaluation
M7 + M8 + M9 -> M10 usage, cost, and platform billing
Stage D commercial, legal, provider, and cleared-funds gate + M5-M10 -> M11 staging and reliability
M7-M11 -> M12 real provider vertical slice
M12 -> M13 telephone-quality language release
M6 + M10 + M13 -> M14 insights and billing UI
M5 + M8 + M11 -> M15 safe automation
M11-M15 -> M16 production readiness
M16 -> M17 -> M18 -> M19 -> M20 -> M21 -> M22
```

Commercial, legal, provider, native-review, and responsible-human decisions are first-class dependencies with owners, due dates, evidence references, expiry/revalidation dates, and rollback consequences.

Stable external-gate IDs make these dependencies machine-resolvable:

- `HUM-M1-ACCESSIBILITY` — completed keyboard, 200% zoom, and screen-reader evidence plus explicit Milestone 1 acceptance; blocks Milestone 2 entry.
- `COM-M2-ICP` — required discovery sample, selected wedge, language focus, buyer, champion, baseline method, and disqualifiers; blocks Milestone 2 acceptance.
- `COM-M2-LOI` — three same-wedge letters of intent, including at least two properties that are pilotable without a new complex inventory integration; blocks Milestone 2 acceptance and therefore Milestone 3 entry.
- `COM-D-FUNDS` — executed pilot order and eligible cleared funding under Section 2.1; blocks Milestone 11 entry.
- `LEGAL-D-ACTIVATION` — recording, privacy, terms, invoicing/GST, refund, support, and data-processing decisions; blocks Milestone 11 entry and expires on any relevant policy or vendor change.
- `PROVIDER-D-ELIGIBILITY` — dated eligibility, commercial quote, data terms, quota, region, support, payment-method, and exit evidence for each required provider slice; blocks its Milestone 12 slice.
- `HUM-M16-GO-LIVE` — frozen quantitative pilot targets, final human-decision register, and explicit production-readiness acceptance; blocks Milestone 17.

## 6. Cross-cutting definition of done

Every implementation milestone from Milestone 2 onward must include, where applicable:

- Domain/API/UI slice rather than disconnected backend or visual-only work.
- Tenant isolation, permission, audit, idempotency, migration, and concurrency tests.
- Accessibility, mobile, slow-network, loading, empty, denied, degraded, and recovery states.
- Provider timeout, retry classification, quota, usage, cost, privacy, and simulator behavior.
- Structured logs, metrics, traces, alert impact, and redaction review.
- Threat-model delta and dependency/license review.
- Focused tests, relevant full suites, lint, formatting, strict types, builds, security scans, and repository validation.
- Rollback or disable path, known limitations, evidence identifiers, and responsible-human approval.
- No completion claim while a required manual, legal, provider, commercial, native-language, or production gate is incomplete.

## 7. Quantitative safety and release gates

### 7.1 Inherited authoritative gates

The following requirements already exist in the approved source of truth and become machine-readable blocking gates:

- Critical booking-field correctness after confirmation: at least 99 percent.
- Incorrect confirmed bookings in the release suite: zero.
- Confirmed allocation overlap: zero.
- Payment confirmation without verified provider state: zero.
- Unauthorized refund or direct LLM inventory mutation: zero.
- Per enabled language: at least 500 utterances and 100 complete booking conversations.
- Native voice review: at least 20 reviewers per enabled language and average at least 4.3/5.
- Response-audio start: median at most 1.2 seconds and p95 at most 2.5 seconds.
- At least 20 concurrent synthetic voice sessions before production readiness.
- Core transactional API internal objective: 99.9 percent monthly.
- Hotel dashboard and voice-answering-path internal objectives: 99.5 percent monthly.
- Transactional RPO: at most 15 minutes; major-failure RTO: at most 4 hours.
- Capacity expansion before forecast sustained voice utilization exceeds 60 percent.
- Usage alerts at 70, 85, and 100 percent.

### 7.2 Proposed additional gates

The following new thresholds require the roadmap change request and explicit owner approval before becoming authoritative:

- Human transfer test success of at least 95 percent over at least 50 controlled attempts, with zero silent loss; every failed transfer produces an approved fallback.
- The setup-plus-125%-of-P90 funding rule in Section 2.1.
- The Milestone 2 interview, observation, baseline-property, and letter-of-intent sample sizes.
- The Milestone 18 renewal/continuation and staff-satisfaction thresholds.
- The staged hotel activation caps and gate-freezing rule in Milestones 19–21.

Every other new numeric commercial or delivery threshold in this design is also proposed rather than inherited until the approved change record identifies it explicitly.

Business funnel thresholds that lack baseline evidence are not guessed. Milestone 2 defines metric contracts: numerator, denominator, source, baseline method, minimum sample, owner, and decision action. Milestones 9–13 populate synthetic and provider baselines. Milestone 16 freezes numeric pilot targets, warning and fail thresholds, and stop actions before Milestone 17. An unset required Milestone 16 threshold blocks go-live.

## 8. Cost and environment progression

| Environment | Data and provider policy | Spend policy |
|---|---|---|
| Local | Synthetic data, Compose dependencies, deterministic simulators | ₹0 incremental recurring spend |
| CI | Ephemeral synthetic services and bounded artifacts | Stay within included quota; cancel superseded runs |
| Preview | Synthetic data only, no production secrets, destroyed promptly | Free/credit-backed only; no unsafe commercial free tier |
| Pre-revenue public | Public marketing plus separately scoped business-lead intake; no guest or hotel-operational data | Target ₹0 incremental recurring software/provider spend; any capped exception requires owner approval |
| Staging | Production-like controls and approved test data | Created only after funding gate with hard budget |
| Paid pilot | Real providers, supervised operation, measured usage | Eligible funding covers setup plus 125% of the P90 30-day forecast |
| Revenue scale | Capacity, fallback, DR, support, and providers added by measured trigger | Recurring costs must preserve approved contribution target |

Stage B targets ₹0 incremental recurring software and provider spend. Existing domain and connectivity costs, plus approved capped discovery, compliance, or lead-intake exceptions, are tracked separately and require owner approval; “pre-revenue” never implies that customer discovery, data handling, review, or legal work has no cost.

The proposed first paid topology keeps logical boundaries while minimizing fixed cost:

- Static or low-cost marketing deployment.
- Hotel and admin interfaces co-deployed only where audience and cookie boundaries remain enforceable.
- One modular backend deployment initially, with controlled migration job.
- Celery worker and Beat as separate processes on initial compute where safe.
- Managed PostgreSQL with backup and PITR.
- Redis for ephemeral coordination, never inventory truth.
- Private object storage.
- Voice worker isolated when real calls begin.
- Minimal n8n only after license and workflow gates.

This topology deliberately changes the current Bible’s initial requirement for at least two API/web instances where supported and its prescribed pre-pilot n8n main/worker Redis-queue topology. It has no authority until the approved change request, ADR-0012, and Master Bible revision name and approve those exact supersessions.

## 9. Failure and recovery design

The product’s promise is safe recovery:

- Uncertain speech or intent leads to focused clarification, not a guess.
- Repeated uncertainty leads to WhatsApp, callback, or human transfer.
- Provider failure before speaking may use an approved route; mid-call failure preserves state and side-effect idempotency.
- Stale inventory blocks automatic confirmation.
- Payment webhook delay leaves the booking payment-pending and triggers reconciliation.
- Messaging failure queues or exposes a staff action without changing booking truth.
- n8n failure never blocks the core booking path.
- Dashboard or analytics failure preserves manual hotel operation.
- Budget or quota exhaustion affects the next session according to property policy and never cuts an active call.
- Security, tenant, payment, inventory, or repeated voice-safety incidents activate the relevant kill switch and escalation runbook.

## 10. Governance and documentation implementation

The authoritative rewrite must follow repository precedence and formal change control.

### 10.1 Preserve

- Accepted Milestone 0 contract, plan, evidence, and commits.
- Implemented Milestone 1 contract, plan, evidence, and commits.
- The Milestone 1 branch head; roadmap redesign is developed on a new stacked branch so its acceptance evidence is not rewritten.
- ADR-0001 modular monolith.
- ADR-0002 deterministic booking and payment authority.
- ADR-0003 provider adapters.
- ADR-0004 Pipecat and Pipecat Flows.
- ADR-0005 n8n safety boundary; its delivery timing is phased, not its safety role removed.
- ADR-0006 PostgreSQL tenancy and inventory integrity.
- ADR-0007 semantic interface modes.
- ADR-0008 voice-to-WhatsApp default.
- ADR-0009 customer-funded activation.
- ADR-0010 separate guest and platform payment contexts.
- ADR-0011 authentication/session/RLS boundaries.

### 10.2 Required approval and implementation order

1. The owner reviews and explicitly approves this written specification.
2. Create a detailed file-level documentation implementation plan.
3. The owner separately reviews and explicitly approves that implementation plan.
4. Draft the roadmap change request and proposed ADR-0012 without modifying authoritative product truth.
5. The owner explicitly approves the change request and ADR-0012 as one atomic governance decision.
6. Only then update the Master Bible sections governing MVP boundaries, provider funding, initial topology, n8n topology, pricing/economics, roadmap, pilot, and scaling.
7. Recompute the Master Bible SHA-256 and update every focused document that declares the old hash.
8. Replace Milestone 2–16 contracts and add Milestone 17–22 contracts.
9. Align focused product, voice, automation, security, engineering, operations, pilot, and future-module documents.
10. Upgrade machine-readable roadmap, traceability, provider, flag, state, decision, quality-gate, and evidence artifacts.
11. Update status, changelog, documentation indexes, final human decisions, and the documentation manifest.
12. Run complete documentation validation and present the final diff for responsible-human acceptance before product implementation resumes.

The change request and ADR-0012 must explicitly name the supersession of the current two-instance initial web/API expectation and the current n8n main/worker Redis-queue pre-pilot topology. They must preserve n8n’s safety and licensing boundary while authorizing its phased deployment.

### 10.3 Machine-readable roadmap requirements

Each milestone record must include:

- Stable ID and title.
- Stage and status.
- Required and optional dependencies.
- Critical-path flag.
- Scope and explicit non-goals.
- Environment and provider mode.
- Spend class and funding gate.
- Security/privacy and tenant impact.
- Human/external decisions.
- Quantitative exit gates.
- Evidence identifiers.
- Rollback/disable path.
- Owner and reviewer roles.

JSON Schema validation must reject missing blocking fields, dependency cycles, references to unknown milestones, and completion without required evidence.

## 11. Expected file-impact boundary

The implementation plan will enumerate exact edits. The approved design expects changes in these groups:

- `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`
- Governance baseline, external gates, decision log, human-decision register, and a new change request.
- A new `docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md`.
- `docs/08-roadmap/ROADMAP.md`, Milestone 2–16 contracts, and new Milestone 17–22 contracts.
- Pilot, production-readiness, go-live, scaling, customer-success, and post-launch documents.
- Pricing/economics, goals/metrics, MVP scope, ICP/persona, and traceability documents.
- Language rollout, voice evaluation, voice cost/latency, provider, messaging, and n8n documents.
- Deployment, CI/CD, FinOps, definition-of-done, QA, observability, backup/DR, release, load, and support documents.
- `machine/roadmap.json`, `requirements-traceability.json`, `provider-matrix.json`, `feature-flags.yaml`, and `state-machines.json`.
- New roadmap schema, quality-gate, human-decision, and evidence-index machine artifacts.
- `docs/implementation/status.md`, indexes, changelog, and `machine/documentation-manifest.json`.

Product implementation does not resume until the redesigned documentation, machine artifacts, repository validation, and responsible-human review are complete.

## 12. Validation of the documentation change

The documentation implementation is accepted only when:

- The change request and ADR are internally consistent and approved.
- The Master Bible and all derived hash declarations agree.
- Roadmap prose, milestone contracts, focused specifications, and machine artifacts express the same sequence and gates.
- Every milestone dependency resolves and the graph is acyclic.
- M0/M1 history and evidence remain intact.
- Pricing remains explicitly hypothetical until the required commercial approval.
- Provider facts carry checked dates and activation-time revalidation requirements.
- JSON, YAML, JSON Schema, links, indexes, and the documentation manifest validate.
- No placeholder, contradictory duration, unfunded usage, fake claim, or unsupported completion statement remains.
- Repository formatting, linting where applicable, validation, secret scanning, and relevant documentation tests pass.
- The responsible human reviews the written diff before implementation proceeds.

## 13. Rollback

This design file does not override current product truth. Before the authoritative rewrite is merged, rollback is a normal revert of the coherent documentation commits.

If the redesigned roadmap is rejected after implementation begins:

- Revert the change request, ADR-0012, Master Bible, derived specifications, milestone contracts, and machine artifacts together.
- Restore the previous Master Bible hash declarations and documentation manifest.
- Preserve M0/M1 implementation history and evidence.
- Do not partially retain conflicting roadmap or machine records.

No database, production environment, provider account, or guest data migration is part of the roadmap-documentation rewrite.

## 14. Approval meaning

Approval of this written specification authorizes creation of the detailed file-level documentation implementation plan. It does not by itself authorize:

- Production deployment.
- Provider selection or replacement.
- A critical booking, payment, call, or other state-machine change.
- Public pricing changes.
- Official StayZa logo replacement.
- Live guest traffic.
- Production language activation.
- Recording, retention, Aadhaar, or identity-policy changes.
- Production secret rotation.

Every approval gate in the applicable `AGENTS.md` remains intact even when it is not repeated in this summary.

Those decisions retain their existing explicit approval gates.
