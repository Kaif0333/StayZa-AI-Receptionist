# Milestone 2 public experience report

**Evidence date:** 1 August 2026

**Documentation update:** 1 August 2026

**Merged baseline:** PR `#18` at `b2931df`
**Premium candidate branch:** `codex/premium-marketing-motion-polish`
**Overall state:** verified local implementation candidate; Milestone 2 is not
accepted and no production release is authorized.

## Delivered public surface

The original one-screen placeholder is replaced by a coherent public product
experience with these 25 candidate routes:

- `/`, `/product`, `/features`, `/solutions`, `/how-it-works`, `/pricing`,
  `/demo`, `/company`, `/founding-hotels`, `/pilot`, `/security`, `/resources`,
  `/faq`, `/contact`, `/help`, `/privacy`, `/terms`, and `/get-started`; and
- `/solutions/hotels`, `/solutions/villas`, `/solutions/lodges`,
  `/solutions/hostels`, `/solutions/pgs`, `/solutions/resorts`, and
  `/solutions/service-apartments`.

Public education requires no account. `/login` remains a separate entry for an
existing authorized hotel user. The site also includes route metadata, sitemap,
robots policy, web-app manifest, not-found handling, security headers, three
semantic themes, self-hosted variable typography, and a deterministic
eight-step browser demo.

A direct current-tree marketing production build exited successfully and
generated **36/36 route/page entries**. The 36 count includes account and system
routes and must not be represented as 36 public marketing pages. The premium
candidate root Turbo build also exited successfully after **14/14 workspace
tasks** and the marketing **36/36** generation result.

## Company and restored middle-page storytelling

`/company` is a factual public page about StayZa's build principles, staged
development path, current pre-revenue position, and explicit non-claims. It
does not claim customers, hotel deployments, certifications, funding, team
scale, or production readiness. Company and Founding Hotels remain separate
navigation destinations.

Substantive image-led middle content is present on Product, Solutions, Pricing,
Resources, and Company. The shared editorial structure preserves route-specific
copy, captions, actions, media positioning, responsive behavior, and
reduced-motion behavior instead of leaving visually empty page middles.

The final page-specific delivery set contains six high-resolution v2 PNG
sources:

- Product uses a real code-rendered capture of StayZa's synthetic operations
  workspace, rather than generic campaign photography. Its
  `imageKind="product"` presentation disables the editorial image drift so UI
  text and controls remain optically stable. A contained product frame keeps
  the complete rail, room-state workspace, call outcomes, and handoff controls
  visible instead of cover-cropping the interface.
- Solutions uses separate desktop and mobile art direction so all seven
  illustrative Indian hospitality contexts remain legible at each layout.
- Pricing shows transparent written commercial review before payment;
  Resources shows practical hotel-operations learning; and Company shows
  hotel-led field discovery and responsible product building.

The generated Solutions, Pricing, Resources, and Company media is illustrative
only. It does not represent customers, employees, partners, live properties,
or deployed StayZa installations. Capture/generation prompts, dimensions, file
sizes, and SHA-256 hashes for all six sources are recorded in
`apps/marketing-web/public/images/marketing/README.md`.

Next.js delivery explicitly allows qualities `[75, 90]` and requests quality
`90` for this editorial component. Corrected cover-aware `sizes` produced
`w=1200` derivatives for the desktop split stories, `w=1920` for the wide
Solutions story, and `w=640` for mobile in DPR-1 coverage. The final DPR-2
matrix selected `w=3840` desktop descriptors and `w=1080` compact descriptors
while the optimizer preserved source limits. Compact disclosures are rendered
below the visual. These changes remove the under-sized derivative, cover crop,
and overlaid-caption combination that made earlier inner-page media appear
soft or visually blocked.

## Product and claim boundary

- Every visible hotel, room, guest label, conversation, amount, status, and
  outcome in the public preview is fictional.
- The demo contacts no microphone, telephony, STT, TTS, LLM, WhatsApp,
  payment, email, SMS, or hotel provider.
- AI communication remains separate from deterministic availability, rate,
  tax, policy, payment, booking, permission, and room-state authority.
- Pricing and Founding Hotel values remain clearly labelled, non-binding launch
  hypotheses. There is no checkout or automatic production activation.
- Rendered-route tests reject configured fake-customer, certification,
  accuracy, uptime, autonomy, revenue, booking, and production-readiness claims.

## Premium interaction architecture

- Home and inner-page H1s remain one semantic heading while finite,
  word-level reveal wrappers provide the visual treatment.
- Home uses a semantic operating-signal description and an `ol`-based
  five-stage authority story. Product and How It Works use ordered,
  route-specific authority narratives while preserving their original
  authority and safety copy.
- One delegated controller provides `full`, `lite`, and `reduced` motion
  profiles. Pointer work is restricted to fine-pointer, hover-capable,
  non-Save-Data clients; optional ambient motion pauses offscreen and while the
  document is hidden.
- Native document scrolling and normal reading order remain the baseline.
  CSS scroll timelines are progressive enhancement with complete static
  fallbacks.
- Selected downstream visual planes now use native CSS perspective and shallow
  scroll-scrubbed Z-depth. Rotation is capped at four degrees and no text,
  action, form, focus target, or sticky navigation surface is transformed. The
  homepage hero is intentionally flat: its image and conversation surfaces do
  not tilt, scale, or recede on pointer movement or scroll.
- No GSAP, Three.js, Locomotive, Framer Motion, WebGPU, custom-cursor, or
  spatial-audio runtime was added.
- The premium layer introduces no new product, provider, customer, payment,
  voice-quality, accuracy, uptime, or production-readiness claim.

## Conversion boundary

The demo and Founding Hotel routes include a secure business-only lead path,
disabled by default. When enabled with complete operational configuration:

- the browser collects explicit purpose consent and never stores form contents;
- FastAPI applies origin, host, CSRF, body-size, schema, control-character,
  honeypot, IP/contact rate, idempotency, deduplication, and hard monthly-cap
  controls;
- PostgreSQL stores AES-GCM ciphertext and purpose-bound keyed hashes through a
  least-privilege runtime role;
- logs and responses remain generic and do not disclose stored lead state; and
- export, deletion, and retention-purge operations are admin-only.

Optional first-party analytics is also disabled by default. After explicit
opt-in it stores only daily aggregate counts by approved route/event. It stores
no visitor identifier, form content, IP address, user agent, referrer, or query.

## Verification

| Check | Result |
|---|---:|
| Root lint and strict typecheck | PASS on current tree |
| Frontend workspace suite within `pnpm test` | PASS |
| Marketing unit/component suite | PASS - 21 files / 128 tests |
| Selected Python/repository/security tests within `pnpm test` | PASS - 363 passed, 53 deselected |
| Live PostgreSQL/Redis integration suite | PASS on current tree under pinned Node 24.18.0 - 53/53 |
| Full Chromium matrix | PASS on current tree - 55 passed, 2 intentionally skipped because live public conversion is disabled |
| Enabled lead/analytics browser profile | Previously recorded baseline - 2/2 |
| Public route HTTP/claim/layout/Axe matrix | PASS on current tree - 25/25 routes |
| Focused public marketing browser suite | PASS on current tree - 38/38 Playwright checks |
| Sticky/motion/mobile browser regression suite | PASS - desktop and 390px sticky geometry, flat-hero transform invariance, downstream native spatial-scroll progression without snapping, initial no-shift geometry, breakpoint focus recovery, 320 x 568 menu, normal/offscreen motion, preserved hover transitions, reduced/static spatial fallback, media-first 414/390/320 hero collision checks, and six representative compact route-scene layouts |
| Direct marketing production build | PASS on current tree - clean exit; 36/36 route/page entries |
| Root Turbo production-build command | PASS on the premium candidate - clean exit; 14/14 successful workspace tasks and marketing 36/36 |
| Migration lifecycle | PASS - 2/2 |
| OpenAPI/client drift | PASS — SHA-256 `b28de9616d24a2947f3159223c891079d66725dd36e410f133a9c60e7876fdf0` |
| Page-specific editorial capture matrix | PASS - Product, Solutions, Pricing, Resources, and Company at desktop and mobile DPR-2; 10/10 returned HTTP 200 with no serious/critical Axe finding, console error, or horizontal overflow |

## Visual evidence

Local implementation visual QA passed with no unresolved P0, P1, or P2 design
defect. The refreshed evidence inventory includes:

- the final Cloud Light hero composition and dashboard preview;
- desktop and mobile viewport captures;
- Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark captures;
- the compact capability grid, route-specific product frames, India-first
  voice-quality editorial, human-handoff editorial, and hospitality property
  rail;
- the factual Company page plus illustrative Company, Resources, and Pricing
  editorial media with recorded provenance;
- the real code-rendered synthetic Product workspace, responsive
  desktop/mobile Solutions art direction, and quality-90 image delivery for all
  five editorial routes;
- the durable DPR-2 page-specific media matrix at
  [`screenshots/editorial-route-media-contact-sheet.png`](screenshots/editorial-route-media-contact-sheet.png);
  and
- equal-density vision-board/implementation and focused-dashboard comparison
  artifacts.

The interaction pass also verifies an invariant-size sticky navigation capsule,
an animated but inert-when-closed mobile disclosure, and distinct code-native
visual/motion treatments for every homepage region. Product, hospitality,
commercial, trust/legal, and learning/support routes also receive distinct
semantic hero and section motifs through a shared route-aware product-frame
system. Its six compact scene layouts are geometry-tested at 414 and 320 CSS
pixels, while the homepage conversation stack is separately checked at 414,
390, and 320. No new product, provider, customer, certification, accuracy,
uptime, or production claim was introduced.

The refreshed premium follow-up adds durable desktop captures for Home, Product, and How
It Works, dedicated Home/Product/How It Works authority-story captures, and
390/320 homepage captures under `screenshots/premium-*.png`. These are
synthetic local implementation evidence; they are not field-performance,
customer, deployment, or responsible-human acceptance evidence.

The evidence directory also retains baseline, mobile contact, deterministic
demo, and representative page-system captures. `design-qa.md` records the local
visual decision and remaining human gates. This is implementation QA evidence,
not responsible-human brand approval or Milestone 2 acceptance. Current-tree
focused browser, unit, lint, typecheck, and direct marketing-build evidence is
recorded above. The current-tree browser rerun passed 55 tests with 2
live-conversion checks intentionally skipped. Committed-head hosted CI remains
open, together with the manual and external gates below.

## Open acceptance/release gates

- Milestone 1 and `HUM-M1-ACCESSIBILITY` are accepted; the broader
  Milestone 2-specific responsible-human public brand, assistive-technology,
  real-device, and constrained-network review remains open;
- responsible-human public brand and assistive-technology review;
- legal/privacy approval and an owned operating contact;
- production key, monitoring, backup/restore, deletion, incident, and spend-cap
  ownership for the lead boundary;
- approved field Core Web Vitals and real-device/network evidence;
- discovery interviews, front-desk observations, sanitized baselines, and
  signed same-wedge LOIs;
- exact committed-head hosted CI and GitGuardian results; and
- explicit production deployment approval.

These gates cannot be inferred from code, screenshots, or broad development
permission. The branch remains a stacked implementation candidate.
