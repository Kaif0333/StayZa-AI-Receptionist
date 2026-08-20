# Milestone 2: Founding-hotel discovery and lean public experience

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.
> **Important:** Milestone 1 and `HUM-M1-ACCESSIBILITY` were accepted on
> 29 July 2026. Milestone 2 remains planned and unaccepted until every
> Milestone 2-specific gate in this contract is satisfied.
> **Accepted amendment:** The `/company` route and its explicit factual
> editorial scope were accepted in `CR-0002` on 29 July 2026. The route is
> active scope; CR-0002 remains `Accepted`, not `Implemented`, until its final
> synchronized diff is separately accepted.
> **Implemented sequencing amendment:** `CR-0004` was implemented on
> 13 August 2026 after separate acceptance of its validated synchronized
> propagation. It permits only the bounded synthetic M03 preparation lane
> described in that record through 11 November 2026 or an earlier trigger;
> every M02 gate remains open.

| Field | Value |
|---|---|
| Stable ID | M02 |
| Stage | B |
| Status | `planned` |
| Type | `commercial_discovery_and_public_experience` |
| Critical path | `true` |
| Environment | `pre_revenue_public` |
| Provider mode | `simulator` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Product and commercial owner |
| Reviewers | Project owner; security reviewer; accessibility reviewer; brand reviewer |

## Objective

Validate or reject the candidate founding-hotel wedge and publish a lean,
truthful, accessible public experience that explains StayZa, qualifies
business leads, and demonstrates the synthetic call-to-booking journey without
implying live providers, production readiness, or customer deployment.

## Required dependencies

- `M01` — Milestone 1 implementation and evidence must remain intact and receive explicit responsible-human acceptance before product work begins.

## Optional dependencies

- None.

## External and human gates

- `HUM-M1-ACCESSIBILITY` — keyboard, 200% zoom, screen-reader, and explicit Milestone 1 acceptance are current.
- `COM-M2-ICP` — the candidate wedge, geography, language pair, buyer, champion, disqualifiers, alternatives, and baseline method are evidence-backed.
- `COM-M2-LOI` — three same-wedge signed letters of intent exist, including at least two technically pilotable properties.

## Environment, provider, and spend boundary

The public surface may run in a pre-revenue public environment with a
separately scoped secure business-lead intake. It uses an internal/manual task
path and deterministic synthetic demonstration; n8n and real guest providers
are not dependencies. Incremental recurring spend defaults to zero. Any capped
exception requires prior approval, a named owner, an INR cap, expiry, monitoring,
and a shutoff/manual-fallback rule. The environment must never receive guest
data, hotel-operational data, provider credentials, production secrets, or
live inventory.

## Scope

- The `/company` route and its explicit factual editorial scope are active under accepted `CR-0002`; the page must be revalidated as actual product capabilities, customers, funding, certifications, team facts, deployment status, or other public claims change.
- Public route/page set: `/`, `/product`, `/features`, `/solutions`, `/solutions/[property-type]`, `/how-it-works`, `/pricing`, `/demo`, `/company`, `/founding-hotels`, `/pilot`, `/security`, `/resources`, `/faq`, `/contact`, `/help`, `/privacy`, `/terms`, and `/get-started`.
- The complete public marketing surface requires no login, including product education, pricing hypotheses, synthetic demonstration, Founding Hotel/pilot applications, resources, help, contact, and legal pages.
- Login only routes existing customers to the authenticated hotel application; it does not gate public marketing content or expose authenticated hotel operations.
- Publish `/company` as a factual account of the product's build principles, current pre-revenue position, and non-claims. It must not imply a customer base, deployed hotel operations, certifications, funding, team scale, or production readiness.
- Provide a clearly labeled synthetic demonstration of the call-to-booking, WhatsApp, payment-verification, and room-state story using synthetic data only.
- Provide Demo and Founding Hotel application forms with server-side validation, spam and abuse controls, consent, deduplication, confirmation, and an internal/manual task path.
- Keep every existing numeric plan and Founding Hotel value visible only as an unchanged configurable launch hypothesis; do not imply self-service production activation.
- Limit durable intake to consented business-contact fields and require encryption, access controls, abuse controls, data minimization, retention and deletion, export and backup, monitoring, a hard spend cap, and documented manual fallback.
- Block acceptance if compliant durable lead storage cannot operate within the approved cap.
- Implement consent-aware analytics, SEO essentials, accessibility, reduced motion, low-bandwidth behavior, and low-cost Android performance.
- Use official StayZa brand assets and the Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark semantic themes.
- Recover any missing approved derivative or obtain responsible-human visual approval for a vector recreation before using it publicly.
- Treat generated editorial hotel imagery as illustrative media only. Preserve prompt, generator, source-path, optimization, dimensions, and content-hash provenance; do not present a depicted person or property as a customer, employee, partner, or live StayZa deployment.
- Complete 15–20 owner or manager interviews and 5–8 front-desk workflow observations.
- Collect sanitized baseline operational data from at least five candidate properties.
- Document the current-alternative and competitor comparison plus the baseline method.
- Record the selected geography, language pair, buyer, operational champion, and disqualifiers.
- Obtain three signed same-wedge letters of intent, including at least two technically pilotable properties that need no new complex inventory integration.
- Maintain a provider and commercial feasibility register without selecting or activating a provider.
- Cover negative paths for form floods, duplicate submissions, storage unavailability, cap exhaustion, denied consent, invalid data, degraded analytics, missing assets, slow networks, and manual lead recovery.

## Explicit non-goals

- Accepting Milestone 1 through this contract.
- Receiving guest data, hotel-operational data, room inventory, rates, policies, identity documents, or provider credentials.
- Live calls, WhatsApp production traffic, payment activation, hotel onboarding, booking confirmation, or production deployment.
- Requiring n8n for lead delivery.
- Changing, hiding, or removing current numeric public pricing.
- Publishing fake customer counts, certifications, accuracy, uptime, security, revenue, or production-readiness claims.
- Replacing the official StayZa logo or using an unapproved vector recreation.

## Security, privacy, and tenant impact

- Isolate pre-revenue lead data from authenticated hotel, guest, booking, payment, admin, voice, and provider systems.
- Minimize collected fields, record purpose and consent, encrypt data, enforce least privilege, redact logs, rate-limit public endpoints, and prevent duplicate or abusive intake.
- Define and test retention, deletion, export, backup, monitoring, incident response, cap exhaustion, and manual recovery.
- Keep production secrets and customer credentials absent from preview and public builds.
- Treat business leads as confidential data; never reuse them as synthetic hotel or guest fixtures.
- Fail closed when durable storage, encryption, access control, deletion, monitoring, or the hard spend cap cannot be maintained.

## Required work method

- Inspect the accepted Milestone 1 evidence and confirm `HUM-M1-ACCESSIBILITY` before creating the implementation plan.
- Write a file-level implementation plan with routes, data fields, security boundary, accessibility checks, performance budgets, evidence, rollback, and commit boundaries.
- Use failing tests first for lead validation, abuse controls, consent, retention/deletion, no-guest-data enforcement, route boundaries, pricing labels, claims, and accessibility.
- Use synthetic data and deterministic simulators only.
- Run focused and relevant full suites, lint, strict types, builds, accessibility, performance, security, secret, and repository checks before requesting acceptance.

## Quantitative exit gates

- `QG-M02-DISCOVERY-SAMPLE` — all 15–20 interviews, 5–8 observations, and sanitized baselines from at least five candidate properties are complete and reviewable.
- `QG-M02-LOI-SAMPLE` — all three same-wedge signed letters of intent exist and at least two properties are technically pilotable without a new complex inventory integration.
- `QG-M02-WEB-PERFORMANCE` — public routes meet LCP at or below 2.5 seconds, INP at or below 200 milliseconds, and CLS at or below 0.1 at the approved measurement boundary.
- `QG-M02-ACCESSIBILITY` — required public and form routes meet the WCAG 2.2 AA target, keyboard operation, 200% zoom, reduced motion, long-label, and low-cost Android checks.
- `QG-M02-LEAD-CONTROL` — required encryption, abuse, minimization, retention/deletion, export/backup, monitoring, hard-cap, and manual-fallback controls all pass.

## Required evidence

- `EVID-M02-DISCOVERY` — planned: interview, observation, baseline, competitor/current-alternative, wedge, geography, language, buyer, champion, and disqualifier evidence.
- `EVID-M02-LOI` — planned: three signed same-wedge letters of intent and technical-pilotability review for at least two properties.
- `EVID-M02-PUBLIC-EXPERIENCE` — planned: route, factual Company page, image-led middle-content, illustrative-media provenance, synthetic-demo label, pricing-hypothesis, SEO, performance, low-bandwidth, mobile, and no-fake-claims evidence.
- `EVID-M02-LEAD-SECURITY` — planned: lead schema, consent, encryption, abuse, retention/deletion, backup/export, monitoring, cap, failure, and manual-recovery evidence.
- `EVID-M02-BRAND-ACCESSIBILITY` — planned: official asset/derivative approval, semantic-theme, WCAG 2.2 AA, reduced-motion, keyboard, zoom, and screen-reader evidence.

## Rollback and disable path

Disable lead submission and route visitors to the documented manual founder
contact path if durable intake, privacy controls, monitoring, or the spend cap
fails; disable the synthetic demo or affected asset independently if its claims,
performance, accessibility, or visual approval fails; preserve static factual
pages and unchanged hypothesis pricing; and revert the milestone change without
touching Milestone 0 or Milestone 1 history.

## Ownership and acceptance

- Owner: Product and commercial owner.
- Reviewers: Project owner, security reviewer, accessibility reviewer, and brand reviewer.
- Acceptance authority: Project owner / responsible human after all three external and human gates and all required evidence are current.
- Next milestone boundary: full Milestone 3 implementation and acceptance
  remain blocked until Milestone 2 is explicitly accepted. Once `CR-0004`
  reaches `Implemented`, only its bounded local/CI/preview, synthetic-only,
  provider-free preparation lane may run; it cannot accept M02 or M03, enable
  imports or transactional state, promote public claims, or begin M04.
