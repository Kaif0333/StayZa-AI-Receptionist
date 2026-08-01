# Milestone 2 brand and accessibility report

**Evidence date:** 1 August 2026
**Overall state:** automated implementation-candidate checks pass;
responsible-human brand and assistive-technology acceptance remains pending.

## Brand implementation

- The public shell uses the official StayZa app icon from `packages/brand`; it
  does not redraw or replace the official mark.
- The visual north star remains tracked at
  `docs/02-design/references/stayza-frontend-vision-board.png`.
- Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark use the shared
  semantic theme contract in `packages/ui`.
- Variable Manrope and Inter are self-hosted from pinned packages. The browser
  suite verifies that both faces load and that body text resolves to Inter.
- Resort artwork is supporting campaign media, not a customer property,
  product screenshot, live robot, official mark, or deployment claim.
- The final campaign delivery set includes the v5 resort-assistant hero,
  optimized 320 px listening portrait, decorative waveform, India-first
  voice-quality editorial, human-handoff editorial, and seven-context Indian
  hospitality rail. Their prompts, hashes, processing, and non-product
  disclosures are recorded beside the assets. An unused 2.25 MB earlier hero
  generation was removed.
- Five inner-page editorial experiences now use six purpose-built v2 PNG
  sources. Product shows a real code-rendered synthetic StayZa operations
  workspace; Solutions uses separate desktop/mobile Indian-hospitality art
  direction; Pricing, Resources, and Company use page-specific India-hotel
  imagery. The Product presentation disables editorial drift to keep its
  interface text stable. The illustrative sources are not presented as
  customers, employees, partners, live properties, or deployments.
- The editorial component requests quality `90` from the explicit Next.js
  quality allowlist `[75, 90]`. Its cover-aware responsive sizing selected
  `w=1200` on desktop split layouts, `w=1920` for the wide Solutions layout,
  and `w=640` on mobile during DPR-1 coverage. The final DPR-2 matrix selected
  `w=3840` desktop descriptors and `w=1080` compact descriptors while the
  optimizer preserved source limits. Product uses a contained, motion-free
  product frame; compact disclosures move below the visual so they do not
  obscure the page-specific subject.
- `apps/marketing-web/src/app/vision-board.css` owns the reference-matched
  composition layer. Shared `secondary` and `info` semantic colors are sourced
  from `machine/design-tokens.json` and its regenerated UI token output rather
  than ad hoc theme values.
- Exact reference/current and representative-page comparison artifacts are
  recorded in the screenshot evidence directory and evaluated in
  `design-qa.md`.

## Automated accessibility evidence

| Check | Result |
|---|---:|
| Full Chromium matrix | PASS on current tree - 55 passed, 2 intentionally skipped because live public conversion is disabled |
| Enabled conversion profile | Previously recorded baseline - 2/2 |
| Public-route Axe matrix | PASS on current tree - 25/25 routes |
| Three public themes | PASS |
| Mobile overflow/reflow at 414, 390, and 320px | PASS |
| Compact mobile navigation at 320 x 568 | PASS |
| Reduced-motion representative paths | PASS |
| Keyboard mobile navigation and demo controls | PASS |
| Sticky navigation geometry at desktop and mobile | PASS |
| Marketing component tests | PASS on current tree - 21 files / 128 tests |
| Focused public marketing browser journeys | PASS on current tree - 38/38 Playwright checks |
| Page-specific editorial desktop/mobile captures | PASS - 10/10 DPR-2 captures returned HTTP 200; no serious/critical Axe finding, console error, or horizontal overflow |

Every public route has one H1, a visible main landmark, no account redirect,
equal document client/scroll widths at the tested desktop viewport, and no
serious or critical axe finding. Covered interactions include the skip link,
navigation, theme selector, disclosures, deterministic demo, lead form,
analytics choice, feedback status, and separate existing-hotel sign-in.

An initial opacity-based section reveal caused effective dark-theme contrast to
fall below the target. That defect was caught by axe and removed. Scroll
enhancement now uses only transform, translate, and scale. `prefers-reduced-motion`
removes animation and smooth scrolling, while `prefers-contrast: more` removes
translucent surfaces and unnecessary shadows.

The homepage header now remains sticky without resizing at both 1440 and 390
CSS pixels. The compact menu stays mounted for a real transition but is
`aria-hidden` and inert while closed; Escape closes it and restores trigger
focus. Crossing from the compact layout into the desktop layout closes the
menu and restores focus to the visible StayZa home link. Skip-to-main lands on
a focusable main landmark with sticky-header clearance. One shared observer
controls finite entry states and pauses ambient decorative motion offscreen;
server-rendered content remains fully present without opacity-based hiding.
Entry animation uses backward fill only, so it releases translate and scale
after completion and does not replace card hover or disclosure transitions.

Inner public routes now share a route-aware visual grammar without changing
their factual content: product, hospitality, commercial, trust/legal, and
learning/support routes receive distinct semantic accents and claim-free
code-native hero/section motifs. Route identity is exposed only as a local
`data-route` presentation hook and has lifecycle cleanup coverage.

The final local visual pass covered 1440 x 1000 desktop and 414, 390, and 320
CSS-pixel compact layouts across Cloud Light, Warm Horizon Sunset, and Midnight
Stay Dark. It found no horizontal overflow or browser-console error. The dense
synthetic dashboard and route-scene metadata keep a 12 px minimum visible type
size in the inspected states, room cards remain within their grid, the mobile
call ledger exposes its horizontal-scroll affordance, and the assistant face,
conversation cards, voice preview, and boundary note do not overlap.

All non-home public heroes now contain a route-specific, claim-safe product
frame. Browser geometry checks cover the workspace, tiles, steps,
conversation, documents, and support layouts at 414 and 320 CSS pixels and
verify that scene content remains above its synthetic-data caption and
disclosure.

The premium layer keeps every H1 as one accessible heading and expresses
workflow storytelling through ordered lists, articles, headings, and
supporting asides. Kinetic word wrappers are presentational; raw heading text
and accessible names remain complete. The signal rail has a single descriptive
accessible equivalent, and its repeated visual sequence is hidden from
assistive technology.

Pointer-responsive depth changes only decorative or media layers and never
moves the target, text, or hit area. Magnetic feedback is limited to primary
calls to action and is unavailable in `lite` and `reduced` profiles. Reduced
motion, slow update, coarse or no-hover input, Save-Data, hidden documents,
unsupported scroll timelines, and narrow 390/320 layouts all retain complete
static content. The static signal rail wraps without clipping at 390 and 320
CSS pixels.

Progressive spatial scrolling follows the same boundary. Perspective and
shallow Z-axis transforms apply only to visual media and authority cards on
desktop `full` profiles. Rotation is capped at four degrees; the settled state
is flat. Native scrolling, reading order, sticky navigation, focus targets,
links, forms, and reduced-motion content remain unchanged. Component tests
verify the ordered-list and heading semantics, while the browser matrix verifies
normal scroll progression, static reduced motion, and no horizontal overflow.

## Human/device checks still required

`QG-M02-ACCESSIBILITY` remains open until a responsible reviewer records:

- full keyboard order, focus visibility, disclosure behavior, and absence of
  focus traps across every route;
- 200% browser zoom and contractual 320 CSS-pixel reflow;
- screen-reader landmarks, names, status output, lead errors, pricing,
  disclosures, and demo behavior;
- long Indian names, cities, phone formats, rupee values, and long labels;
- real Android/iOS device and constrained-network checks;
- final all-state color/legibility review; and
- public approval of the official icon, generated campaign media, typography,
  spacing, motion, themes, and responsive composition.

The project owner accepted Milestone 1 and directly attested completion of the
requested local visual/manual, keyboard, 200% zoom, and screen-reader checks on
tested tree `7109425dc341c6e6ce3e3057ebe8809080961902`, closing
`HUM-M1-ACCESSIBILITY`. That Milestone 1 attestation does not close the broader
Milestone 2-specific human/device checklist above. Automated results and the
Milestone 1 decision do not authorize Milestone 2 acceptance or production
deployment.
