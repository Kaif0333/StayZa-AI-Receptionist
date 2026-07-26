# Milestone 2 public performance report

**Evidence date:** 26 July 2026
**Overall state:** local build and performance-oriented implementation checks
pass; approved preview/field Core Web Vitals remain open.

## Performance design

- The marketing production build generated 35/35 route/page entries.
- The v5 hero uses Next.js `Image`, responsive `sizes`, a stable aspect surface,
  priority loading for the expected LCP image, and runtime image optimization.
- The supporting dashboard portrait is a 320 x 320, 7,844-byte WebP. The
  decorative 512 x 160 waveform is reused across preview surfaces instead of
  adding a JavaScript audio visualization runtime.
- Variable Manrope and Inter are self-hosted with `font-display: swap` and
  unicode ranges. No runtime font provider is contacted.
- Below-fold sections use `content-visibility: auto` with an intrinsic-size
  estimate to defer unnecessary rendering work.
- Scroll progress, hero depth, section reveal, and card reveal use CSS
  scroll-driven animation only when supported. They animate compositor-friendly
  transform/translate/scale properties and create no requestAnimationFrame loop.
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
| Production build | PASS - 14/14 workspace tasks |
| Marketing static generation | PASS - 35/35 |
| Public route loop | PASS - 24/24 |
| Horizontal overflow | PASS on all 24 routes at tested desktop; mobile representative paths pass at 390px |
| Reduced motion | PASS on covered public/auth/theme paths |
| Console/page errors | none in covered public journeys |

The final visual pass also covered 1440 x 1000 desktop and 390 x 844 mobile
viewports across Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark. No
horizontal overflow or browser-console error was observed in those local
captures.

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
