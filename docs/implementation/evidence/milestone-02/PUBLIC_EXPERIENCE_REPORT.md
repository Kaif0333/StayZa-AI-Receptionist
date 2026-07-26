# Milestone 2 public experience report

**Evidence date:** 26 July 2026

**Candidate branch:** `codex/milestone-02-public-marketing`
**Overall state:** verified local implementation candidate; Milestone 2 is not
accepted and no production release is authorized.

## Delivered public surface

The original one-screen placeholder is replaced by a coherent public product
experience with these 24 approved routes:

- `/`, `/product`, `/features`, `/solutions`, `/how-it-works`, `/pricing`,
  `/demo`, `/founding-hotels`, `/pilot`, `/security`, `/resources`, `/faq`,
  `/contact`, `/help`, `/privacy`, `/terms`, and `/get-started`; and
- `/solutions/hotels`, `/solutions/villas`, `/solutions/lodges`,
  `/solutions/hostels`, `/solutions/pgs`, `/solutions/resorts`, and
  `/solutions/service-apartments`.

Public education requires no account. `/login` remains a separate entry for an
existing authorized hotel user. The site also includes route metadata, sitemap,
robots policy, web-app manifest, not-found handling, security headers, three
semantic themes, self-hosted variable typography, and a deterministic
eight-step browser demo.

The full production build passed **14/14 workspace tasks** and generated
**35/35 marketing route/page entries**. The 35 count includes account and system
routes and must not be represented as 35 public marketing pages.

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
| Formatting, lint, strict typing | PASS |
| Marketing unit/component suite | PASS - 54/54 |
| Selected Python/repository/security tests | PASS - 351 passed, 41 deselected |
| Live PostgreSQL/Redis integration suite | PASS - 41/41 |
| Normal Chromium matrix | PASS - 47 executed, 2 explicit-profile skips |
| Enabled lead/analytics browser profile | PASS - 2/2 |
| Public route HTTP/claim/layout/axe matrix | PASS - 24/24 |
| Focused public marketing browser suite | PASS - 32/32 isolated journey contracts |
| Sticky/motion/mobile browser regression suite | PASS - desktop and 390px sticky geometry, initial no-shift geometry, breakpoint focus recovery, 320 x 568 menu, normal/offscreen motion, preserved hover transitions, reduced motion, 414/390/320 hero collision checks, and six representative compact route-scene layouts |
| Production build | PASS - 14/14 tasks; 35/35 marketing entries |
| Migration lifecycle | PASS - 2/2 |
| OpenAPI/client drift | PASS — SHA-256 `7b37ff899de1d59fa16120c026f91a51ed797589f447b2bfa1a70f670352b144` |

## Visual evidence

Local implementation visual QA passed with no unresolved P0, P1, or P2 design
defect. The refreshed evidence inventory includes:

- the final Cloud Light hero composition and dashboard preview;
- desktop and mobile viewport captures;
- Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark captures;
- the compact capability grid, route-specific product frames, India-first
  voice-quality editorial, human-handoff editorial, and hospitality property
  rail; and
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
not responsible-human brand approval or Milestone 2 acceptance.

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
