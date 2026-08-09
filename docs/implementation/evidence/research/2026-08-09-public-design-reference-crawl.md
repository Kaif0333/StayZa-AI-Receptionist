# Public design-reference crawl

**Evidence date:** 9 August 2026  
**Purpose:** bounded, anonymous research for StayZa's frontend evaluation  
**Result:** 49 of 49 supplied public HTTPS sites completed

## Method and limits

The hardened crawler used passive, same-origin `GET`/`HEAD` navigation only.
Each origin was limited to 12 pages and depth 2. It did not sign in, submit
forms, accept cookies, click account controls, collect credentials, bypass
access controls, or download executable source for reuse. The temporary output
contained route maps and screenshots only; it produced 547 files and remains
outside the repository.

This is not a claim that every dynamically generated page or private resource
was captured. It is a reproducible bounded sample for pattern comparison, not
permission to copy proprietary layouts, source code, artwork, video, fonts, or
brand assets.

## Public origins sampled

1. `animejs.com`
2. `motion.dev`
3. `kokonutui.com`
4. `manus.im`
5. `neuform.ai/skills`
6. `supahero.io`
7. `shadergradient.co`
8. `dark.design`
9. `durves.com`
10. `recent.design`
11. `minimal.gallery`
12. `tailark.com`
13. `ui.watermelon.sh`
14. `motion-primitives.com`
15. `haikei.app`
16. `useblank.design`
17. `ui.lukacho.com`
18. `sprrrint.com`
19. `skiper-ui.com`
20. `animmasterlib.dev`
21. `21st.dev`
22. `motionsites.ai`
23. `pikaicons.com`
24. `ls.graphics`
25. `uiverse.io`
26. `ui.unlumen.com`
27. `magicui.design`
28. `smoothui.dev`
29. `gsap.com`
30. `string-tune.fiddle.digital`
31. `domain-sdk.dev`
32. `canvasui.dev`
33. `sandbox-sdk.app`
34. `isitagentready.com`
35. `pro.beui.dev`
36. `sonner.emilkowal.ski`
37. `number-flow.barvian.me`
38. `toolfolio.com`
39. `fffuel.co`
40. `iconbuddy.com`
41. `webgradients.com`
42. `endlesstools.io`
43. `magicanimator.com`
44. `iconsax.io`
45. `svgator.com`
46. `jitter.video`
47. `originkit.dev`
48. `particles.casberry.in`
49. `lightswind.com`

## Reusable findings for StayZa

- Premium motion depends on hierarchy, pacing, typography, and restraint more
  than on the number of libraries.
- Native scrolling, semantic markup, visible focus, keyboard operation, and
  reduced-motion behavior remain the baseline.
- State and layout micro-interactions suit a React-native motion layer; complex
  scroll timelines should be isolated rather than installed as global page
  ownership.
- 3D scenes should be lazy, optional, device-aware, and paired with a static
  visual fallback. A homepage does not become better merely because it uses a
  canvas.
- Component registries are references or source generators. Every accepted
  component must be adapted to StayZa tokens, content, accessibility, claims,
  and performance budgets.
- Route transitions must preserve Next.js navigation, focus, browser history,
  deep links, and server-rendered reading order.

Package selection and promotion controls are recorded in
`docs/07-engineering/EXPERIENCE_DEPENDENCY_EVALUATION_REGISTER.md`.
