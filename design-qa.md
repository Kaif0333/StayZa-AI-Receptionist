# StayZa public marketing design QA

**Review date:** 1 August 2026
**Merged baseline:** PR `#18` at `b2931df`
**Premium candidate branch:** `codex/premium-marketing-motion-polish`
**Visual state:** Cloud Light for the matched comparison; Warm Horizon Sunset,
Midnight Stay Dark, and 414, 390, and 320 px compact layouts were reviewed
separately.
**final result: passed** — implementation visual QA; Milestone 2 acceptance
remains pending responsible-human review.

## Premium interaction follow-up

The 30 July pass keeps the accepted visual composition while making the
experience more tactile: finite kinetic headings, an operating-signal rail,
sticky authority stories, shallow pointer-responsive decorative depth, and
magnetic feedback on primary calls to action. Home, Product, and How It Works
use distinct semantic narratives rather than decorative empty space.

The system remains progressive and device-aware. Native scrolling is
unchanged; content is server rendered in reading order; `lite` and `reduced`
profiles suppress optional pointer and ambient work; hidden and offscreen
surfaces pause; unsupported scroll timelines receive a complete static
fallback; and 390/320 layouts keep the signal sequence and actions inside the
viewport. Scroll-jacking, cursor replacement, spatial audio, WebGPU/Three.js,
and a competing smooth-scroll runtime were not introduced.

The 1 August spatial pass adds perspective and scroll-scrubbed Z-depth only to
selected downstream visual planes: route illustrations, editorial media, the
synthetic dashboard, and authority cards. The homepage hero is intentionally a
stable two-dimensional composition: its artwork and conversation surfaces do
not tilt, scale, or recede during pointer or scroll interaction. Downstream
rotation is capped at four degrees and settles into the approved flat
composition. Reduced motion, slow update, Save-Data, coarse/no-hover input, and
widths at or below 62rem remain static. Navigation, text, controls, forms, focus
targets, and document scrolling are never transformed or intercepted.

## Comparison contract

- Full visual north star:
  `docs/02-design/references/stayza-frontend-vision-board.png`
  (`1536 x 1024`).
- Premium follow-up captures:
  `premium-home-desktop-1440.png`, `premium-product-desktop-1440.png`,
  `premium-how-it-works-desktop-1440.png`, `premium-home-mobile-390.png`,
  `premium-home-mobile-320.png`, and the three
  `premium-*-authority-story.png` files under
  `docs/implementation/evidence/milestone-02/screenshots/`.
- Marketing reference crop:
  `docs/implementation/evidence/milestone-02/screenshots/vision-board-marketing-reference-crop.png`
  (`1280 x 687`, normalized from the board's approximately `626 x 336`
  marketing panel).
- Current implementation frame:
  `docs/implementation/evidence/milestone-02/screenshots/public-home-vision-board-desktop-final.png`
  (`1280 x 689`, Cloud Light).
- Required same-density side-by-side comparison:
  `docs/implementation/evidence/milestone-02/screenshots/design-qa-vision-board-vs-implementation.png`
  (`2588 x 689`).
- Focused dashboard comparison:
  `docs/implementation/evidence/milestone-02/screenshots/design-qa-dashboard-reference-vs-implementation.png`
  (`2117 x 923`). The board's light dashboard crop and the `1280 x 923`
  implementation capture are resampled proportionally to a shared surface
  height. Neither side is stretched to conceal its real responsive aspect
  ratio.

The reference and implementation were compared at the same visual density and
the same theme state. The implementation is not permitted to copy unsupported
claims, the imagined purple logo derivative, or unlabeled fictional hotel
data. Those differences are intentional source-of-truth corrections, not
fidelity defects.

## Implemented match

- The homepage hero now uses the reference's approximately `1.86:1` cinematic
  frame, integrated compact glass navigation, measured left content column,
  resort/pool sunset scene, headset-equipped assistant, staggered conversation
  cards, voice-preview card, disclosure, and four-item bottom proof strip.
- The headline is a compact two-line display treatment. The reference's unsafe
  "Always Perfect" language is replaced with the Master Bible's approved
  "Answer Every Call. Capture Every Opportunity." direction.
- The next section is a compact `3 x 2` capability grid with pastel icon
  surfaces, restrained borders, and board-matched density.
- The synthetic hotel console uses the reference's compact property bar,
  sidebar, five room-state metrics, `2 x 5` room grid, operations summary,
  recent-call table, and AI-agent status composition.
- Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark preserve the same
  hierarchy while recoloring semantic surfaces, borders, type, status fills,
  and shadows.
- The mobile experience is a faithful, readable reflow rather than a forced
  desktop viewport or device-frame copy: compact navigation and theme control,
  full-width artwork first, copy and actions next, conversation surfaces in
  normal document flow, and a compact proof grid. No content is washed over the
  assistant artwork and no horizontal scrolling is required.
- The floating navigation is now genuinely sticky on the homepage as well as
  every inner route. Its desktop and mobile width/height remain invariant when
  it moves from the opening composition to its scrolled glass state.
- Each homepage region now has its own code-native visual language: operational
  signal miniatures, a workspace grid, a call-to-review connector, hospitality
  key rack, telephone-audio benchmark field, authority rail, human-control
  relay, plan horizon, editorial FAQ field, and connection-horizon CTA/footer.
- Every inner route now receives a claim-free, route-specific product frame
  instead of a repeated disclosure-only treatment. Eighteen route variants use
  six coherent mini-scene layouts—workspace, tiles, steps, conversation,
  documents, and support—while product, hospitality, commercial, trust/legal,
  and learning/support families retain one visual grammar.
- The solutions, voice-quality, and human-control regions now use three
  optimized editorial images with explicit generated-artwork disclosures.
  Product UI, labels, workflows, and controls remain code-native.

## Iteration history and findings

### Rejected first implementation

The previous generic editorial SaaS layout was reopened and rejected as a P1
fidelity failure. It had the wrong hero aspect ratio, oversized multi-line
headline, separate heavy header, opaque image fade, missing conversation/voice
composition, missing proof strip, insufficient dashboard density, and weak
relationship to the supplied board.

### Final comparison

- **P0:** none.
- **P1:** none.
- **P2:** none.
- **P3:** the official raster app icon does not look identical to the imagined
  purple board mark. Repository brand authority requires the official asset,
  so no unapproved vector/logo recreation was introduced. Responsible-human
  approval of any future official logo derivative remains a separate gate.

Automated regressions found during final browser QA were corrected:

1. the existing-customer sign-in remained available as a low-emphasis desktop
   utility while staying out of the public conversion hierarchy;
2. the mobile theme selector remained keyboard and screen-reader available;
3. the 390 px guest card, voice preview, and boundary note now use the same
   normal-flow compact stack as 414 and 320 px, eliminating two intersections;
4. the human-control eyebrow was lightened after axe measured a 4.28:1
   contrast ratio, clearing the WCAG AA threshold; and
5. compact route frames now size to their content, while browser geometry
   guards keep all six scene layouts above their captions and disclosures. The
   mobile call ledger also exposes a visible horizontal-scroll cue.

## Interaction, accessibility, and performance review

- All 24 approved public routes remain unauthenticated and retain one H1,
  `main#main-content`, no horizontal overflow, no framework/console error, and
  no serious or critical axe finding in the covered browser matrix.
- Theme controls, desktop/mobile navigation, CTAs, disclosure controls, demo
  controls, and the separate existing-hotel sign-in boundary remain
  keyboard-operable.
- Compact-menu focus returns to the visible brand when the responsive layout
  crosses into desktop navigation; initial home hero geometry remains stable
  before the sticky header starts moving.
- Reduced motion removes nonessential animation and smooth scrolling.
- Increased contrast replaces translucent decoration with solid semantic
  surfaces.
- One shared `IntersectionObserver` reveals transform-only surfaces once and
  pauses the few ambient waveform/orbit treatments outside the viewport. A
  single passive scroll listener updates only the sticky header's boolean
  surface state.
- Finite entry animations release their individual transform properties after
  completion, preserving the cards' authored hover motion and disclosure
  transitions. Slow-update, reduced-motion, and print paths force a fully
  static presentation.
- The implementation adds no GSAP, Three.js, Locomotive Scroll, AOS, Framer
  Motion, remote font, tracker, or continuous JavaScript animation loop.
- The hero uses local generated media through `next/image`; Manrope and Inter
  remain self-hosted.
- Browser interaction QA covered sticky geometry at 1440 and 390 CSS pixels;
  collision-free hero composition at 414, 390, and 320; six representative
  compact route layouts at 414 and 320; compact navigation at 320 x 568;
  reduced motion; all three themes; zero horizontal overflow throughout a
  complete mobile scroll; no console error; and zero observed layout shift in
  the local 390 x 844 session.
- Browser QA also verified that native `scrollY` progresses without scroll
  snapping, spatial transforms advance on the desktop `full` profile, and every
  spatial plane resolves to `animation-name: none` and `transform: none` under
  reduced motion.

## Generated asset provenance

The final hero candidate uses
`apps/marketing-web/public/images/marketing/stayza-resort-assistant-hero-v5.png`
(`1710 x 920`, SHA-256
`eb9c2bc8d67453f8ab5c4ec736d92b4568825be0c8b017212b7cd2d4ebd43ea2`).
Generation mode: `precise-object-edit`. The approved vision board and prior
generated resort composition were used as references. The final placement
keeps the assistant's face and silhouette clear of the HTML conversation cards
while preserving the left-side copy area.

The synthetic dashboard listening card uses the optimized delivery asset
`apps/marketing-web/public/images/marketing/stayza-assistant-listening-v1-320.webp`
(`320 x 320`, SHA-256
`b2788f6370287544e9c1dfa01ea7a539054c26ed410634e4b89563bdc9f2220d`).
Generation mode: `reference-consistent isolated product illustration`; the
generated source was optimized locally with the repository-installed Sharp
pipeline.

The decorative voice trace uses
`apps/marketing-web/public/images/marketing/stayza-voice-waveform-v1.webp`
(`512 x 160`, SHA-256
`0803ff88bb2007ffc1a63cf033a9ebb4842342d4789bc763ff8b2ae2311bd6e8`).
It is synthetic campaign artwork, not a recording or speech-quality result.
Exact prompts, processing details, and restrictions are recorded in
`apps/marketing-web/public/images/marketing/README.md`.

The below-fold voice-quality, human-control, and property-context editorials
use optimized WebP deliveries. They depict no customer, employee, live call,
production workflow, or deployed property. Their exact prompts, dimensions,
hashes, processing details, and restrictions are recorded in the same asset
README.

## Page-specific editorial asset QA — 29 July 2026

The Product, Solutions, Pricing, Resources, and Company routes received a
separate source-versus-rendered review against the product-interface-led visual
north star.

### Asset and route fit

- Product uses an actual code-rendered StayZa synthetic operations workspace,
  not stock photography or a generated dashboard. The complete interface,
  including the product rail, room state, operational summaries, simulated call
  outcomes, and human-handoff states, remains visible. The frame uses
  `object-fit: contain`, disables image drift, and places the full synthetic-data
  disclosure below the interface.
- Solutions uses separate desktop and mobile art direction. The desktop
  panorama and compact seven-context composition represent hotels, villas,
  lodges, hostels, PGs, resorts, and service apartments without implying
  deployed properties or integration evidence.
- Pricing illustrates a careful written commercial review rather than a
  checkout, receipt, activation, or unsupported price promise.
- Resources illustrates practical hotel-operations learning, with playbooks,
  notes, reception context, and a tablet rather than generic office imagery.
- Company illustrates field discovery with an owner/operator workflow and a
  product researcher. It does not represent StayZa staff, customers, founders,
  or a deployed hotel.

### Delivery and crop corrections

The first rendered comparison exposed a real blur mechanism: split-layout
media requested `384`–`750` pixel derivatives and enlarged them inside
near-square frames. The corrected contract:

- allows image quality `90` alongside the existing default `75`;
- requests at least a `1200`-pixel desktop split derivative, `1920` pixels for
  the wide Solutions composition, and `640` pixels on compact DPR-1 screens;
- uses a dedicated mobile Solutions source;
- prevents photographic hover/view drift from being applied to the Product
  screenshot;
- preserves the complete Product interface in a dedicated contained frame; and
- moves compact-view disclosures into a caption band below the image instead
  of obscuring 25–40% of the visual.

The final high-density QA was rerun at device-pixel-ratio `2`. Each of the ten
route/viewport states selected a `1080`-pixel compact or `3840`-descriptor
desktop candidate while the optimizer preserved source limits. Source and
browser-media screenshots were then compared in a DPR-1 evidence surface at
their natural rendered size, avoiding the false softness caused by enlarging a
`368`-CSS-pixel capture to an `860`-pixel comparison frame.

### Final route matrix

| Route | Desktop | Compact | Result |
|---|---|---|---|
| `/product` | Complete product UI, contained and sharp | Complete product UI with disclosure below | Pass |
| `/solutions` | Seven-context panorama | Dedicated seven-context compact composition | Pass |
| `/pricing` | Commercial-review subject and focal crop | Subject preserved; disclosure below | Pass |
| `/resources` | Hotel-operations learning subject | Subject and work materials preserved | Pass |
| `/company` | Hotel field-discovery workflow | All three roles and workflow preserved | Pass |

All ten captures returned HTTP `200`, had no console/page error, no horizontal
overflow, and no serious or critical Axe finding. The Product image reported
no animation. The focused-skip-link state seen in an intermediate element
screenshot was verified as a capture artifact: before final media capture the
active element was `body`, the skip link did not match `:focus`, and its
computed transform kept it off-screen. Clean media captures contain no sticky
header or skip-link overlay.

The generated image prompts, dimensions, SHA-256 hashes, restrictions, and
truthful non-customer/non-deployment disclosures are recorded in
`apps/marketing-web/public/images/marketing/README.md`. The durable
desktop/compact media matrix is
`docs/implementation/evidence/milestone-02/screenshots/editorial-route-media-contact-sheet.png`.
Runtime source, implementation, and comparison captures are in
`.runtime/editorial-design-qa-2026-07-29/` for this local review.

## Scope of this pass

The refreshed equal-density comparisons and exact-tree verification leave no
unresolved P0, P1, or P2 implementation design defect against the supplied
marketing and dashboard references. This closes local implementation visual QA
only. It is not responsible-human brand approval, production approval, or
Milestone 2 acceptance.

Responsible-human brand, assistive-technology, legal/privacy, real-device,
field-performance, committed-head hosted CI/GitGuardian, production, and
Milestone acceptance gates remain open. This report does not claim production
deployment, live hotel use, voice-agent quality, uptime, accuracy, or Milestone
2 acceptance.

final result: passed
