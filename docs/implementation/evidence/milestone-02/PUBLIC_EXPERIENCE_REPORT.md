# Milestone 2 public experience report

**Evidence date:** 29 July 2026

**Documentation update:** 29 July 2026

**Candidate branch:** `codex/milestone-02-public-marketing`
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
routes and must not be represented as 36 public marketing pages. The root Turbo
build separately printed **14/14 successful workspace tasks** and the marketing
**36/36** generation result, but its process remained alive after reporting
completion and was terminated. The direct marketing command is the clean-exit
build evidence; the root command is retained only as a diagnostic.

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
Generated Company, Resources, and Pricing photographs are illustrative only.
Their prompts, source-generation locations, optimized dimensions, file sizes,
and SHA-256 hashes are recorded in
`apps/marketing-web/public/images/marketing/README.md`. They do not represent
customers, employees, partners, or live StayZa installations.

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
| Marketing unit/component suite | PASS - 17 files / 108 tests |
| Selected Python/repository/security tests within `pnpm test` | PASS - 362 passed, 53 deselected |
| Live PostgreSQL/Redis integration suite | PASS on current tree under pinned Node 24.18.0 - 53/53 |
| Full Chromium matrix | PASS on current tree - 55 passed, 2 intentionally skipped because live public conversion is disabled |
| Enabled lead/analytics browser profile | Previously recorded baseline - 2/2 |
| Public route HTTP/claim/layout/Axe matrix | PASS on current tree - 25/25 routes |
| Focused public marketing browser suite | PASS on current tree - 38/38 Playwright checks |
| Sticky/motion/mobile browser regression suite | PASS - desktop and 390px sticky geometry, initial no-shift geometry, breakpoint focus recovery, 320 x 568 menu, normal/offscreen motion, preserved hover transitions, reduced motion, 414/390/320 hero collision checks, and six representative compact route-scene layouts |
| Direct marketing production build | PASS on current tree - clean exit; 36/36 route/page entries |
| Root Turbo production-build command | Printed 14/14 successful tasks and marketing 36/36, then lingered and was terminated; not a clean-exit result |
| Migration lifecycle | PASS - 2/2 |
| OpenAPI/client drift | PASS — SHA-256 `b28de9616d24a2947f3159223c891079d66725dd36e410f133a9c60e7876fdf0` |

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
  editorial media with recorded provenance; and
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

The evidence directory also retains baseline, mobile contact, deterministic
demo, and representative page-system captures. `design-qa.md` records the local
visual decision and remaining human gates. This is implementation QA evidence,
not responsible-human brand approval or Milestone 2 acceptance. Current-tree
focused browser, unit, lint, typecheck, and direct marketing-build evidence is
recorded above. The current-tree browser rerun passed 55 tests with 2
live-conversion checks intentionally skipped. Committed-head hosted CI remains
open, together with the manual and external gates below.

## Open acceptance/release gates

- Milestone 1 explicit acceptance and its manual accessibility checks;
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
