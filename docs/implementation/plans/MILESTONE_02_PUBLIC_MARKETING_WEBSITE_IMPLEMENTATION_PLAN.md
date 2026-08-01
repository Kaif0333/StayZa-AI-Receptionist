# Milestone 2 public marketing website implementation plan

**Plan date:** 22 July 2026
**Plan update:** 1 August 2026

**Historical delivery branch:** `codex/milestone-02-public-marketing`
**Premium interaction follow-up:** `codex/premium-marketing-motion-polish`
**Milestone contract:** `docs/08-roadmap/milestones/MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md`
**Visual reference:** `docs/02-design/references/stayza-frontend-vision-board.png`

## 30 July premium interaction addendum

PR `#18` merged the public-marketing baseline into `main` at `b2931df`.
The follow-up branch strengthens the experiential layer without changing the
approved information architecture, claims, provider boundaries, account
journeys, or Milestone 2 gates.

The selected architecture uses semantic word reveals, a kinetic operating
signal rail, native sticky authority stories, CSS scroll-driven enhancement
where supported, shallow pointer depth on decorative layers, and magnetic
feedback limited to primary calls to action. A shared controller provides
`full`, `lite`, and `reduced` profiles and pauses optional ambient work when a
surface is offscreen or the document is hidden.

Native browser scrolling and static server-rendered content remain the
baseline. Scroll-jacking, cursor replacement, spatial audio, WebGPU/Three.js,
global smooth-scroll interception, and a combined animation-library stack are
deliberately excluded because they add interaction risk, bundle cost, and
competing scroll ownership without improving the current product story.

## 1 August progressive spatial-depth addendum

The premium candidate now adds native CSS perspective, `translate3d`,
`rotateX`, and `rotateY` to selected downstream visual planes: shared route-hero
visuals, editorial media, the synthetic product console, and authority-story
cards. The homepage hero artwork and conversation media remain on a stable
two-dimensional plane after visual review showed that scroll depth exposed an
unwanted pale frame. View timelines scrub only shallow downstream depth and
rotation, with a four-degree maximum. Copy, navigation, forms, focus targets,
buttons, and document flow remain on stable two-dimensional planes.

This is progressive CSS 3D, not a WebGL scene. It adds no dependency, canvas,
continuous JavaScript render loop, global smooth-scroll override, snapping, or
scroll interception. The approved composition remains flat at its settled
state. Widths at or below 62rem and `lite` or `reduced` profiles receive a
complete static presentation, covering reduced motion, slow update, coarse or
no-hover input, and Save-Data clients.

## Decision and gate boundary

The project owner has directed the team to prioritize a complete public product
and marketing experience for product education and promotion. The owner also
provided an explicit Milestone 1 acceptance decision on 29 July 2026 and, in
direct response to the requested local visual/manual, keyboard, 200% zoom, and
screen-reader checks, stated `i accept it and i tested it also`. This accepts
`HUM-M1-ACCESSIBILITY` for tested tree
`7109425dc341c6e6ce3e3057ebe8809080961902`. This branch remains a stacked
Milestone 2 implementation candidate based on the validated Milestone 1
recovery head. It does not merge Milestone 2 into the recovery pull request or
claim that Milestone 2 is accepted.

The factual `/company` route is an accepted scope amendment recorded as
`CR-0002` on 29 July 2026. Its current factual scope is authoritative, while
the record remains `Accepted`, not `Implemented`, until the synchronized diff
is validated and separately accepted. The page must be revalidated as StayZa's
real capabilities and company facts progress.

The commercial discovery sample, LOI sample, production deployment approval,
Milestone 2 public brand/accessibility review, and compliant durable lead
storage remain release gates. Until those gates are recorded:

- the public experience is verified locally with deterministic synthetic data;
- no real telephony, STT, TTS, LLM, WhatsApp, payment, or hotel provider is used;
- no production secret, guest data, inventory, rate, policy, or hotel-operation
  data enters the marketing surface;
- lead intake fails closed or uses the documented manual founder-contact path;
- the branch may be reviewed and tested but must not be represented as an
  accepted production release.

## Outcome

Replace the current one-screen placeholder with a premium, truthful,
mobile-first StayZa website that matches the supplied vision board's visual
language while preserving the authoritative product, security, brand,
accessibility, and no-fake-claims rules. The complete route set will explain the
product, show an unmistakably synthetic call-to-booking journey, publish the
unchanged pricing hypotheses, qualify founding-hotel interest, and direct
existing customers to the separate authenticated experience.
The 25-route surface also includes a factual Company page and image-led
editorial sections that restore substantive middle-page storytelling without
creating customer, deployment, or production claims.

## Experience principles

- Use Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark semantic tokens.
- Use official StayZa raster assets unchanged. Do not create or claim an
  approved vector derivative. A generated hero illustration may support the
  page but must not replace or redraw the official logo.
- Match the reference's airy hospitality aesthetic, premium cards, sunset hero,
  clear product dashboard storytelling, and calm blue/violet accent system.
- Use Manrope for display and Inter for body copy through local/system-safe font
  stacks unless locally bundled licensed files are added.
- Keep primary journeys understandable at 320 CSS pixels and for people with
  low digital literacy.
- Use Lucide icons with accessible text; do not ship emoji, CSS drawings,
  placeholder boxes, fake waveforms, fake customer logos, or unverified badges.
- Treat all product screenshots, conversations, calls, room data, payment
  events, and metrics as explicitly labeled synthetic demonstration data.
- Treat generated editorial photographs as illustrative. Record their prompt,
  generator, source path, optimized dimensions, file size, and SHA-256 in the
  marketing asset provenance file, and never identify depicted people or
  properties as StayZa customers, staff, partners, or deployments.

## Public information architecture

| Route | Purpose | Primary action |
|---|---|---|
| `/` | Product promise, workflow, capabilities, safety, plans, FAQ preview | Book a demo |
| `/product` | End-to-end Front Desk product narrative | Explore the demo |
| `/features` | Capability groups and human-control boundaries | Discuss a property |
| `/solutions` | Overview of candidate property contexts and shared operating safeguards | Explore a property context |
| `/solutions/[property-type]` | Allowlisted hotel, villa, lodge, hostel, PG, resort, and service-apartment contexts | Check pilot fit |
| `/how-it-works` | Enquiry to deterministic quote, hold, continuation, verified payment, booking story | See synthetic journey |
| `/pricing` | Unchanged public commercial hypotheses | Request a plan discussion |
| `/demo` | Interactive, deterministic, synthetic call-to-booking simulator | Request a guided demo |
| `/company` | Factual build principles, current pre-revenue position, and explicit non-claims | Review how StayZa is being built |
| `/founding-hotels` | Candidate wedge, eligibility, disqualifiers, and application | Apply for discovery |
| `/pilot` | Supervised pilot hypothesis and later gates | Discuss pilot readiness |
| `/security` | Factual control model and current limitations | Ask a security question |
| `/resources` | Honest launch resources and guides | Contact the team |
| `/faq` | Product, pricing, privacy, deployment, and provider answers | Ask another question |
| `/contact` | Business contact journey | Send an enquiry |
| `/help` | Public help and existing-customer routing | Hotel sign-in |
| `/privacy` | Pre-revenue public and lead-data privacy notice | Contact privacy owner |
| `/terms` | Website and synthetic-demo terms | Contact the team |
| `/get-started` | Route people to demo, discovery, or existing-customer sign-in | Choose a path |

No route in this table requires authentication. `/login` and other Milestone 1
account routes remain separate utilities for existing users and are not part of
the public conversion funnel.

This candidate information architecture resolves to 25 public routes: the 18
explicit routes above plus the seven allowlisted property-type solution routes.

## Implementation map

### Shared public shell and content

- Add `apps/marketing-web/src/components/public-site/header.tsx` for desktop and
  accessible mobile navigation, theme selection, skip link, and existing-hotel
  sign-in routing.
- Add `apps/marketing-web/src/components/public-site/footer.tsx` for grouped
  product, program, company/help, and legal links. Company and Founding Hotels
  remain separate destinations.
- Add `apps/marketing-web/src/components/public-site/page-shell.tsx`,
  `section-heading.tsx`, `cta-band.tsx`, `feature-card.tsx`, and
  `disclosure.tsx` for consistent semantic sections.
- Add `apps/marketing-web/src/content/site-content.ts` as the single typed copy,
  navigation, solution, pricing, FAQ, and legal-summary source.
- Add `apps/marketing-web/src/lib/site-metadata.ts` for canonical metadata,
  Open Graph defaults, robots policy, and structured-data helpers.

### Homepage and product storytelling

- Replace `apps/marketing-web/src/app/page.tsx` with the approved hierarchy:
  premium hero, truthful value proposition, synthetic product console preview,
  six capability cards, how-it-works strip, safety/human-control section,
  pricing-hypothesis preview, FAQ preview, and final demo CTA.
- Add `apps/marketing-web/src/components/home/hero.tsx`,
  `product-console-preview.tsx`, `capability-grid.tsx`, and
  `workflow-strip.tsx`.
- Add substantive image-led editorial sections to Product, Solutions, Pricing,
  Resources, and Company so their middle content remains visible, useful, and
  route-specific. Use a shared semantic component while varying narrative,
  media position, tone, caption, and action by route.
- Store any generated hero illustration under
  `apps/marketing-web/public/images/marketing/` with a documented prompt,
  provenance note, dimensions, and optimized WebP/AVIF delivery through
  `next/image`.

### Public routes

- Add route files for every route in the information-architecture table,
  including the factual `/company` route and the `/solutions` overview.
- Use shared sections and typed content instead of duplicating claims.
- Implement `generateStaticParams` and not-found behavior for the allowlisted
  solution slugs only.
- Add `sitemap.ts`, `robots.ts`, `manifest.ts`, `not-found.tsx`, and route-level
  metadata. Authenticated/account routes remain `noindex` through their existing
  boundary.

### Synthetic demonstration

- Add `apps/marketing-web/src/features/demo/synthetic-call-demo.tsx` and a
  typed deterministic scenario file.
- Provide Start, Pause, Resume, Step, Restart, and transcript controls with a
  non-animated reduced-motion state.
- Label the component and every derived event `Synthetic demonstration — no
  live call, provider, payment, room, or booking`.
- Demonstrate that AI communicates while deterministic services verify
  availability, quote, hold, payment event, and booking state. Never imply a
  real payment or confirmed reservation.

### Lead journey boundary

- Build accessible Demo and Founding Hotel forms as a separate security slice.
- Allowed durable business fields: contact name, work email, business phone,
  property name, city/state, property type, approximate room-count band,
  current enquiry channel, preferred contact method, free-text business need
  with a strict low limit, explicit consent, purpose, and submission metadata.
- Explicitly reject guest data, booking details, room/rate/policy data, identity
  documents, provider credentials, payment data, secrets, URLs, and oversized
  or control-character input.
- Server-side controls must include schema validation, honeypot, bounded body,
  origin/host checks, IP and pseudonymous contact rate limits, idempotency,
  normalized duplicate detection, redacted logs, generic confirmation, storage
  outage behavior, and no n8n dependency.
- Durable storage, encryption, deletion/export, backup, monitoring, access
  control, retention, and spend-cap controls remain fail-closed release gates.
  If unavailable, the UI must disable submission and expose a configurable
  manual founder-contact path without collecting data in the browser.

### Styling and assets

- Replace the placeholder rules in `apps/marketing-web/src/app/globals.css`
  with marketing-specific semantic styles, responsive grids, focus states,
  reduced motion, print-safe legal pages, and high-contrast theme behavior.
- Add `lucide-react` to the marketing workspace using the existing pinned
  catalog version.
- Preserve `packages/ui` theme tokens as the authority; add new shared tokens
  only through `machine/design-tokens.json` and the generator if a reusable
  semantic token is genuinely missing.
- Do not modify official files under `packages/brand/source/drive-originals/`.
- Store generated editorial derivatives under route-specific
  `public/images/marketing/` directories and document their illustrative status
  and full provenance in `public/images/marketing/README.md`.
- Use purpose-built, high-resolution inner-page media: a real code-rendered
  synthetic StayZa workspace for Product, desktop/mobile Indian-hospitality art
  direction for Solutions, and purpose-specific India-hotel imagery for
  Pricing, Resources, and Company. Request quality `90` from the explicit
  `[75, 90]` allowlist and size cover-cropped derivatives for the actual
  rendered footprint rather than the CSS box alone.

## Test-first work packages and commit boundaries

1. **Plan and baseline audit** — record current desktop/mobile screenshots,
   route inventory, reference comparison, branch disposition, and gate state.
2. **Public contract tests** — add failing tests for route availability, public
   no-login behavior, truthful claims, pricing values/labels, solution allowlist,
   SEO, synthetic labels, and forbidden claims.
3. **Shell and design system** — implement header, mobile menu, footer, shared
   sections, themes, typography, focus, and responsive layout.
4. **Homepage visual slice** — implement and compare the homepage to the
   supplied reference at matched desktop and mobile viewports.
5. **Product route set** — implement product, features, solutions,
   how-it-works, pricing, Company, pilot, security, resources, FAQ, help, legal,
   contact, and get-started; preserve substantive, image-led middle content on
   the narrative routes.
6. **Synthetic demo** — add failing interaction/accessibility tests, then the
   deterministic simulator and no-live-provider disclosure.
7. **Lead forms** — add failing schema/consent/abuse/deduplication/failure tests,
   then the fail-closed server and UI boundary; keep it disabled if any release
   control is absent.
8. **SEO and performance** — add metadata, sitemap, robots, manifest, image
   budgets, font strategy, bundle inspection, and low-bandwidth checks.
9. **Accessibility and design QA** — run axe, keyboard paths, focus checks,
   320px/390px reflow, 200% zoom, reduced motion, three themes, long labels,
   screen-reader structure inspection, and reference-versus-build comparison.
10. **Security and full validation** — run repository integrity, secret and
    dependency scans, unit/integration/E2E suites, lint, strict types, production
    builds, OpenAPI/manifest checks where applicable, and an exact-tree hosted
    CI run.
11. **Evidence and review** — write public-experience, lead-security,
    brand/accessibility, performance, rollback, and acceptance reports without
    claiming missing discovery, LOI, human, or deployment gates.
12. **GitHub handoff** — push this branch and open a draft PR stacked on the
    recovery branch. `CR-0003` later authorizes the exact PR `#17` then PR `#18`
    integration sequence after fresh exact-head checks. That one-time repository
    integration does not accept Milestone 2 or bypass its commercial, human,
    legal, operational, field-performance, provider, or release gates.

Each commit must be coherent, tested for its scope, and must not mix repository
recovery history with the public-site implementation.

## Verification matrix

### Functional

- All 25 public routes return 200 and remain usable without cookies or login.
- Desktop and mobile navigation, theme selection, accordions, CTAs, solution
  routing, demo controls, and form states work.
- Unknown solution slugs return 404.
- Pricing displays exactly Essential ₹4,999, Growth ₹9,999, Professional
  ₹19,999, Enterprise Custom, and the ₹4,999 / 150-minute / 14-day Founding
  Hotel hypothesis with an adjacent non-binding hypothesis label.

### Claims and safety

- No fake customer, revenue, uptime, accuracy, certification, deployment,
  provider, language-quality, booking, payment, or security claim is published.
- `Always Perfect`, `never miss`, `guaranteed`, `bank-grade`, and similar
  absolutes are absent unless converted to clearly aspirational language.
- Synthetic data cannot be mistaken for a live hotel, call, WhatsApp message,
  payment, room state, or booking.

### Accessibility

- WCAG 2.2 AA target; no serious/critical axe findings on representative routes.
- One H1 per page, semantic landmarks, logical heading order, labeled controls,
  visible focus, keyboard-complete interactions, accessible status messages,
  and 44px-equivalent primary touch targets.
- No horizontal scroll at 320px or 200% zoom; long content and Indian names,
  cities, phone formats, and rupee values reflow.
- Reduced motion disables nonessential transitions and autoplay.

### Performance

- LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1 at the approved local/preview boundary.
- Hero media is responsive, lazy/nonblocking where appropriate, and has stable
  dimensions. Non-home routes do not download the hero asset unnecessarily.
- Avoid third-party analytics, chat widgets, remote fonts, or provider SDKs in
  the zero-recurring-spend candidate.

### Security and privacy

- No secrets or personal data in the client bundle, source maps, logs, fixtures,
  screenshots, analytics, error text, URLs, or repository history.
- Public inputs have server authority, strict limits, redaction, abuse controls,
  generic errors, and fail-closed storage behavior.
- Security headers, CSP, CORS/origin boundaries, dependency audit, secret scan,
  and noindex boundaries pass.

## Evidence destinations

- `docs/implementation/evidence/milestone-02/BASELINE_AUDIT.md`
- `docs/implementation/evidence/milestone-02/PUBLIC_EXPERIENCE_REPORT.md`
- `docs/implementation/evidence/milestone-02/LEAD_SECURITY_REPORT.md`
- `docs/implementation/evidence/milestone-02/BRAND_ACCESSIBILITY_REPORT.md`
- `docs/implementation/evidence/milestone-02/PERFORMANCE_REPORT.md`
- `docs/implementation/evidence/milestone-02/ROLLBACK_REPORT.md`
- `docs/implementation/evidence/milestone-02/ACCEPTANCE_REPORT.md`

Blank, privacy-scoped instrument definitions for the separate commercial-discovery
and LOI gates are indexed in
[`docs/implementation/templates/milestone-02/`](../templates/milestone-02/README.md).
They remain templates, not evidence, and must not be used to infer interviews,
observations, baselines, signatures, pilotability, provider selection, or
commercial completion.
Every real candidate-derived working copy and derivative remains in the
approved restricted non-synced evidence system. These files do not provide
blanket field-use, privacy, or legal approval.

Screenshots and browser artifacts must be sanitized and must not contain real
credentials, personal data, or business leads.

## Latest local verification record

The 29 July 2026 current-tree verification record is:

- `pnpm test` completed the frontend workspace suite and the selected Python
  suite with **362 passed and 53 deselected**;
- the marketing unit/component workspace passed **18 files and 114 tests**;
- ten matched Product, Solutions, Pricing, Resources, and Company
  desktop/mobile captures returned HTTP 200 with no serious/critical Axe
  finding, console error, or horizontal overflow;
- the six page-specific v2 sources selected `w=1200` derivatives for desktop
  split layouts, `w=1920` for the wide Solutions layout, and `w=640` for
  mobile, all at requested quality `90`;
- the focused public-marketing Playwright suite passed **38/38**;
- root lint and root strict typecheck passed;
- a direct marketing production build exited successfully and generated
  **36/36 route/page entries**; and
- the root Turbo build printed **14/14 successful tasks** and the marketing
  **36/36** generation result, but its process remained alive after reporting
  completion and was terminated. That root command is diagnostic evidence, not
  a clean-exit build result.

The complete current-tree browser matrix passes **55 tests with 2 intentionally
skipped** because the live public-conversion boundary is disabled.
Committed-head hosted CI and every responsible-human,
operational, legal, field-performance, and deployment gate remain open.

## Rollback and disable plan

- Revert the Milestone 2 branch without rewriting Milestone 0 or Milestone 1.
- Independently disable lead submission, synthetic demo, generated media, or
  analytics while preserving factual static pages.
- When lead controls are unavailable, show the configured manual contact path;
  do not queue browser data or silently retry.
- Keep real-provider and production-language flags off.
- Preserve the recovery branch and its evidence as the stable fallback.

## Definition of ready for review

The implementation candidate is ready for responsible-human review only when
the full public route set, synthetic demo, truthful pricing, responsive themes,
SEO, accessibility automation, security checks, performance checks, and exact
build pass with current evidence. Milestone 2 itself remains unaccepted until
the human, discovery, LOI, lead-control, brand, accessibility, and deployment
gates in the milestone contract are all recorded.
