# Milestone 2 public performance report

**Evidence date:** 1 August 2026
**Overall state:** local build and performance-oriented implementation checks
pass; approved preview/field Core Web Vitals remain open.

## Performance design

- A direct current-tree marketing production build exited successfully and
  generated 36/36 route/page entries.
- The v5 hero uses Next.js `Image`, responsive `sizes`, a stable aspect surface,
  priority loading for the expected LCP image, and runtime image optimization.
- The supporting dashboard portrait is a 320 x 320, 7,844-byte WebP. The
  decorative 512 x 160 waveform is reused across preview surfaces instead of
  adding a JavaScript audio visualization runtime.
- Three new below-fold editorial images are optimized WebP assets with explicit
  dimensions and responsive `sizes`: 43,038 bytes for voice quality, 60,124
  bytes for human handoff, and 154,322 bytes for the seven-context property
  rail. Next.js keeps them lazy by default. An unused 2.25 MB earlier hero
  generation was removed.
- Five route-specific editorial experiences use six high-resolution v2 PNG
  sources with stable intrinsic dimensions. Product uses a real code-rendered
  synthetic StayZa workspace; Solutions uses separate desktop/mobile art
  direction; Pricing, Resources, and Company use purpose-specific India-hotel
  imagery. The original PNGs preserve review and provenance quality, while
  Next.js supplies responsive optimized derivatives instead of transferring
  every source at full size.
- Next.js explicitly allowlists image qualities `[75, 90]`, and the editorial
  component requests quality `90`. Cover-aware `sizes` selected `w=1200`
  derivatives for desktop split layouts, `w=1920` for the wide Solutions
  layout, and `w=640` for mobile in DPR-1 coverage. The final DPR-2 matrix
  selected `w=3840` desktop descriptors and `w=1080` compact descriptors while
  the optimizer preserved source limits. This corrects the earlier under-sized
  derivative request that was subsequently enlarged by the cover crop.
- `imageKind="product"` disables editorial drift for the Product workspace,
  uses `object-fit: contain`, and keeps the complete interface in-frame,
  preserving UI sharpness and avoiding cropping or continuous resampling.
  Compact disclosures are placed below the image instead of over its pixels.
- Variable Manrope and Inter are self-hosted with `font-display: swap` and
  unicode ranges. No runtime font provider is contacted.
- Sections remain in normal document flow so the page length, scroll progress,
  focus targets, and evidence captures do not change as offscreen content
  approaches the viewport.
- Scroll progress for downstream authority and route visuals retains CSS
  scroll-driven enhancement where supported. The homepage hero remains flat and
  registers no pointer-depth or scroll-depth transform. One shared
  `IntersectionObserver` controls the transform-only finite surface entries and
  pauses ambient decorative motion offscreen. The same controller supplies a
  route presentation hook; route frames are code-native React and CSS and add no
  route-specific observer or animation loop. One passive scroll listener
  schedules at most one paint-aligned boolean header-state update; it is not a
  requestAnimationFrame loop.
- The premium controller retains one delegated pointer listener. Pointer work
  runs only in the `full` profile and coalesces movement to at most one
  paint-aligned update. Reduced motion, slow update, coarse pointer, no hover,
  Save-Data, hidden documents, and offscreen loop state disable the
  corresponding optional work.
- Kinetic headings are finite CSS reveals; authority progress uses native CSS
  scroll timelines where available and a complete static fallback elsewhere.
  No continuous JavaScript animation loop or new heavy animation dependency
  was introduced.
- The 3D-feel pass uses compositor-oriented `translate3d`, `rotateX`,
  `rotateY`, and scale on selected downstream visual planes through native view
  timelines. It adds no canvas, WebGL/WebGPU context, animation package, network
  request, or JavaScript scroll loop. Desktop `full` profiles receive at most
  four degrees of downstream rotation; the homepage hero plus narrow, reduced,
  slow-update, coarse/no-hover, and Save-Data profiles stay flat.
- Reduced-motion disables smooth scrolling and animation. Increased-contrast
  preferences replace translucent presentation with solid semantic surfaces.
- Dense below-fold links avoid unnecessary automatic prefetching.
- The synthetic demo is browser state only and contacts no provider.
- Optional analytics and lead capture are disabled by default and never block
  page interaction when enabled.

This intentionally avoids a combined GSAP/Three.js/Locomotive/AOS/Framer stack.
The visual result remains premium while the implementation avoids duplicated
scroll ownership, large runtimes, hydration cost, and main-thread motion loops.
The direction follows MDN scroll-timeline and reduced-motion guidance and
web.dev's transform-oriented animation guidance.

## Verification

| Check | Result |
|---|---:|
| Direct marketing production build | PASS on current tree - clean exit |
| Marketing static generation | PASS on current tree - 36/36 route/page entries |
| Root Turbo production-build command | PASS on the premium candidate - clean exit; 14/14 successful workspace tasks and marketing 36/36 |
| Public route loop | PASS - 25/25 within the current-tree focused browser verification |
| Focused public marketing browser journeys | PASS on current tree - 38/38 Playwright checks |
| Full browser matrix | PASS on current tree - 55 passed, 2 intentionally skipped because live public conversion is disabled |
| Horizontal overflow | PASS on all 25 routes at tested desktop; mobile representative paths pass at 414, 390, and 320px |
| Complete mobile scroll overflow sample | PASS at 390 x 844; sticky header remained at 8px |
| Compact menu bounds | PASS at 320 x 568 |
| Reduced motion | PASS on covered public/auth/theme paths |
| Slow-update and print motion fallback | Implemented by exact cascade contract; representative device/print review remains a human gate |
| Console/page errors | none in covered public journeys |
| Page-specific editorial desktop/mobile matrix | PASS - 10/10 DPR-2 route/viewports returned HTTP 200 with no serious/critical Axe finding, console error, or horizontal overflow |
| Editorial derivative selection | PASS - DPR-1: `w=1200` desktop split, `w=1920` desktop wide, `w=640` mobile; DPR-2: `w=3840` desktop descriptor and `w=1080` mobile descriptor; quality `90` |

The final visual pass also covered 1440 x 1000 desktop and 414, 390, and 320
CSS-pixel compact layouts across Cloud Light, Warm Horizon Sunset, and Midnight
Stay Dark. No horizontal overflow or browser-console error was observed in
those local captures. Route frames use content-driven compact heights, and
browser geometry checks confirm that all six route-scene layouts remain above
their captions and disclosures.

The current interaction-pass diagnostic observed CLS `0` while exercising the
390 x 844 homepage, sticky header, menu, and complete scroll path. It was a
local development-browser diagnostic, not a cold production build or field
measurement, so it does not close the quantitative gate below.

An earlier warm loopback diagnostic measured LCP below 0.5 seconds and CLS 0,
but it predates the final v5 artwork and composition pass. It is not used as a
release result or field-performance claim.

## Open quantitative gate

`QG-M02-WEB-PERFORMANCE` requires an approved boundary showing LCP <= 2.5 s,
INP <= 200 ms, and CLS <= 0.1. Before promotion or production, record:

1. the exact committed build, host region, cache/CDN state, viewport,
   device/CPU profile, and network profile;
2. cold and warm checks for home, product, pricing, demo, Founding Hotel,
   contact, solution, and legal archetypes;
3. request count, transferred bytes, image variants, font timing, JavaScript
   execution, long tasks, LCP, INP, CLS, and failure traces;
4. a real modest Android device and constrained Indian mobile-network check;
5. CDN, cache, TLS, DNS, origin, and monitoring configuration; and
6. an agreed regression budget and preview/CI enforcement rule.

No uptime, field performance, scalability, production-readiness, or no-lag
claim is made from local evidence.
