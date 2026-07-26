# StayZa public marketing design QA

**Review date:** 26 July 2026

**Candidate branch:** `codex/milestone-02-public-marketing`
**Result:** implementation-candidate visual QA passed; responsible-human brand,
accessibility, legal, and production acceptance remain open.

final result: passed

## Visual target and identity boundary

- North star:
  `docs/02-design/references/stayza-frontend-vision-board.png`
- Exact comparison artifact:
  `docs/implementation/evidence/milestone-02/screenshots/design-qa-reference-vs-current.png`
- Representative page-system artifact:
  `docs/implementation/evidence/milestone-02/screenshots/design-qa-public-page-system.jpg`
- The north star is a composite covering public marketing, hotel workspace,
  mobile, typography, palette, and three themes. It is not a one-to-one page
  screenshot.
- The implementation retains the official app icon from `packages/brand`. The
  imagined purple mark in the north star is not treated as an approved logo
  replacement.

## Final art direction

The public experience uses a deliberate editorial hierarchy rather than a
generic card template:

- self-hosted variable Manrope for display type and variable Inter for body
  text, with browser assertions proving both faces load;
- Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark through semantic
  product tokens;
- a resort/assistant campaign image with measured negative space, a controlled
  content fade, and an explicit synthetic-artwork disclosure;
- full-width editorial page heroes when no evidence panel is needed and a
  balanced evidence-panel composition when one is required;
- operational previews, deterministic journey cards, workflow steps, pricing
  hypotheses, FAQ disclosures, and conversion surfaces with consistent but
  non-identical visual rhythm;
- transform-only scroll progress, hero depth, and surface reveals as
  progressive enhancement; and
- complete reduced-motion and increased-contrast fallbacks.

No GSAP, Three.js, locomotive-scroll, parallax runtime, remote font, third-party
tracker, or decorative animation framework was added. The site keeps the
premium visual result while avoiding main-thread animation loops and duplicated
motion stacks.

## Rendered comparison evidence

Focused browser captures:

- `public-home-desktop-viewport-final.png` — 1440 × 1000, Cloud Light;
- `public-home-desktop-sunset-final.png` — 1440 × 1000, Warm Horizon Sunset;
- `public-home-desktop-dark-final.png` — 1440 × 1000, Midnight Stay Dark;
- `public-home-desktop-dark-full-final.jpg` — full homepage, dark theme;
- `public-home-mobile-viewport-final.png` — 390 × 844, Cloud Light; and
- `public-demo-desktop-light-final.png` — deterministic demo.

Representative page captures cover product, solutions, pricing, security, FAQ,
and Founding Hotel routes. The final screenshot set contains synthetic
presentation data only.

## Interaction and accessibility QA

- The normal Chromium matrix passed **20/20 executed journeys**, with two
  explicit opt-in conversion tests skipped in the default-disabled profile.
- The explicit enabled conversion profile passed **2/2** additional journeys.
- All 24 approved public routes returned 200, rendered one H1 and a main
  landmark, avoided account gates and forbidden claims, had no horizontal
  overflow, and passed the automated serious/critical axe scan.
- Theme controls, primary/mobile navigation, CTAs, FAQ disclosures, forms,
  deterministic-demo controls, analytics choices, and existing-hotel sign-in
  boundaries are keyboard operable in the covered journeys.
- A real contrast regression was found when opacity was first applied to
  scrolling sections. Opacity animation was removed; movement now uses only
  transform/translate/scale, and the three-theme accessibility run is green.
- Evidence capture is an explicit mode so ordinary CI does not mutate or lock
  synchronized image files.

## Asset provenance

The hero was generated for this implementation with the image-generation tool.
Prompt direction: a premium Indian hospitality resort at sunset, an original
friendly assistant robot on the right, clean negative space on the left,
StayZa-aligned blue/warm tones, and no text, logo, people, provider, guest, or
customer data.

The final asset is
`apps/marketing-web/public/images/marketing/stayza-resort-assistant-hero-v1.png`.
Its dimensions, hash, generation source, and use restrictions are recorded in
the adjacent `README.md`.

## Open human gates

Automated and screenshot QA do not replace responsible-human checks for full
keyboard order, screen-reader output, 200% zoom, 320 CSS-pixel reflow, long
Indian labels, real-device rendering, final public brand approval, or legal
review. The in-app preview browser was unavailable in this session; the
comparison used repository Playwright captures and exact side-by-side artifacts.

No P0 or P1 implementation defect remains open from this comparison. This
`passed` result applies only to the local implementation candidate. It does not
mean Milestone 2 is accepted, hosted, production-approved, field-performance
proven, or live at a hotel.
