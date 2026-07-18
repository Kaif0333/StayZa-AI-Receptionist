# Milestone 22: Future-module portfolio gate

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M22 |
| Stage | F |
| Status | `planned` |
| Type | `future_module_portfolio_gate` |
| Critical path | `false` |
| Environment | `evidence_controlled_portfolio` |
| Provider mode | `real_scaled` |
| Spend class | `revenue_funded` |
| Funding gate | None |
| Owner | Product portfolio owner |
| Reviewers | Project owner; product/commercial reviewer; architecture/security reviewer; operations/customer-success reviewer; finance reviewer |

## Objective

Select and advance one future hospitality module at a time through discovery,
explicit scope, architecture/security review, a simulator slice, funding, a
paid supervised pilot, and controlled scale without weakening the accepted
core or opening an unfunded feature portfolio.

## Required dependencies

- `M21` — the twenty-hotel readiness gate is explicitly accepted and the core platform remains stable within its current cap.

## Optional dependencies

- None.

Minimal PMS/OTA work may move earlier only when required to preserve truthful inventory for the selected wedge; that exception does not authorize a broad integration marketplace.

## External and human gates

- None.

## Environment, provider, and spend boundary

Portfolio operation is revenue funded, but each new module begins again in
discovery and deterministic simulator mode. Real providers, infrastructure,
data, languages, properties, or spend remain off until that module's own dated
funding, commercial, legal, security, provider, quality, and human gates pass.
Only one future module may occupy the funded pilot/scale pipeline at a time
unless a later approved decision proves independent ownership and capacity.

## Scope

Advance the selected module through this complete ordered cycle:

1. Collect discovery, current-alternative, operational observation, buyer/champion, willingness-to-pay, retention/expansion, and disqualifier evidence.
2. Freeze explicit scope, non-goals, wedge, users, operational authority, interfaces, success/stop measures, data classes, and interaction with the accepted core.
3. Complete architecture, privacy, threat/abuse, tenancy, booking/payment/inventory authority, provider, cost, support, accessibility, retention, migration, and rollback review.
4. Build and evaluate one deterministic simulator-based vertical slice with synthetic/approved data, typed contracts, failing tests first, metering, failure injection, and no live authority.
5. Pass a module-specific eligible-funding gate covering setup plus the approved risk-adjusted operating forecast, owners, INR caps, expiry, quota alerts, and shutoff/fallback.
6. Run a paid supervised pilot with a frozen property/user/minute/time cap, human approvals, training, early review, complaints, contribution, support, and emergency pause.
7. Expand only through controlled scale decisions with frozen minimum samples and numeric safety, retention, contribution, onboarding, support, reliability, and capacity thresholds.

- Choose from evidence-backed future opportunities such as front-desk extensions, guest requests/housekeeping/maintenance/F&B/staff-task modules, or a narrowly necessary inventory integration; no list item is preselected.
- Preserve shared organization, property, room, guest, reservation, staff, event, permission, and notification contracts through structured APIs/events rather than free-form agent-to-agent authority.
- Record explicit continue, revise, pause, stop, or retire decisions at every cycle stage and release resources when a gate fails.
- Keep the accepted StayZa brand, semantic themes, accessible mobile-first behavior, low-digital-literacy design, deterministic truth, provider adapters, audit, idempotency, tenant isolation, and human exception control.

## Explicit non-goals

- Building multiple future modules simultaneously by default or treating the roadmap list as committed scope.
- Starting a real integration/provider route, collecting live data, or incurring recurring spend before the module-specific gate passes.
- Broad PMS/OTA/channel-manager marketplace work unless a narrowly scoped integration is required for truthful inventory in the selected wedge.
- Allowing an LLM, agent, n8n, UI, provider adapter, or another module to invent or control availability, price, tax, policy, payment, booking, refund, discount, inventory, permission, or exception truth.
- Reusing M16/M17/M18/M19–M21 evidence without revalidating the new module's changed exposure, users, data, authority, support, and costs.
- Exceeding the currently accepted hotel cap through a module pilot or public claim.

## Security, privacy, and tenant impact

- Threat-model each module's new data, identities, roles, providers, webhooks, tools, files, events, exports, automations, operational authority, cross-module references, and failure/abuse paths before implementation.
- Extend tenant/property scope, RLS where applicable, permissions, service audiences, idempotency, audit, encryption, redaction, retention/deletion, provider binding, and emergency pause to every new object/action.
- Keep simulator, funded staging, paid pilot, and scaled data/secret boundaries distinct and fail closed when evidence, funding, provider eligibility, review, support, or rollback becomes stale.
- Prevent free-form agent conversations from becoming operational integration; use versioned schemas, authenticated APIs/events, deterministic services, and reviewed human decisions.

## Required work method

- Create a separately approved milestone/design/implementation plan for the one selected module after discovery identifies a funded priority; this contract is not that plan.
- Write failing tests first for every new authority, tenant, permission, idempotency, booking/payment/inventory interaction, provider/tool boundary, security/privacy rule, failure path, and rollback.
- Use deterministic simulators until the module-specific funded real slice is approved; label planned evidence honestly and never select a provider through documentation alone.
- Run the module's focused and relevant full suites, migrations, lint, strict types, builds, security/privacy, accessibility, load/cost, recovery, and repository validation at each promotion stage.

## Quantitative exit gates

- `QG-M22-ONE-MODULE` — only one module is selected for the active portfolio cycle, with evidence-backed priority, owner, scope, non-goals, and stop decision.
- `QG-M22-SIMULATOR-FIRST` — the deterministic simulated vertical slice and its safety/failure evidence pass before any real provider or live-data activation.
- `QG-M22-FUNDED-PILOT` — module-specific eligible funding, provider/infrastructure eligibility, human approvals, caps, support, rollback, and paid supervised pilot evidence pass before controlled scale.
- `QG-M22-CONTROLLED-SCALE` — all required minimum sample and numeric safety, retention, contribution, onboarding, support, reliability, and capacity thresholds are frozen and current before each expansion.

## Required evidence

- `EVID-M22-FUTURE-MODULE-CYCLE` — planned: discovery/WTP, selected scope/non-goals, architecture/security, simulator slice, funding/provider gate, paid supervised pilot, frozen scale thresholds, stop/rollback, and portfolio decision evidence for one module.

## Rollback and disable path

Stop the active module at its current gate, disable its provider/routes/tools/
flags, return to simulators or staff manual operation, preserve core booking/
payment/inventory truth and evidence, revoke module-specific credentials and
spend, retire unsafe data/queues per policy, and select or revise a module only
through a new approved cycle.

## Ownership and acceptance

- Owner: Product portfolio owner.
- Reviewers: Project owner, product/commercial reviewer, architecture/security reviewer, operations/customer-success reviewer, and finance reviewer.
- Acceptance authority: Project owner / responsible human may authorize only the next evidence-controlled module cycle; this contract does not pre-approve a module, provider, pilot, or scale step.
- Next milestone boundary: Any selected module receives its own approved plan, gates, evidence, and rollback before implementation or activation.
