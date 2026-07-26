# Milestone 2 brand and accessibility report

**Evidence date:** 26 July 2026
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
- The final campaign delivery set is the v5 resort-assistant hero, optimized
  320 px listening portrait, and decorative waveform. Their prompts, hashes,
  processing, and non-product disclosures are recorded beside the assets.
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
| Normal Chromium matrix | PASS - 20 executed, 2 explicit-profile skips |
| Enabled conversion profile | PASS - 2/2 |
| Approved public-route axe matrix | PASS - 24/24 |
| Three public themes | PASS |
| Mobile overflow/reflow at 390px | PASS |
| Reduced-motion representative paths | PASS |
| Keyboard mobile navigation and demo controls | PASS |
| Marketing component tests | PASS - 38/38 |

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

The final local visual pass covered 1440 x 1000 desktop and 390 x 844 mobile
views across Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark. It found
no horizontal overflow or browser-console error. The dense synthetic dashboard
keeps a 12 px minimum visible type size in the inspected state, its room cards
remain within their grid, and the assistant face remains clear of the hero
conversation cards.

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

Milestone 1's separate manual accessibility gate and explicit acceptance also
remain open. Automated results do not authorize Milestone 2 acceptance or
production deployment.
