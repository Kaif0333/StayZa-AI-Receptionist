# Experience dependency evaluation register

## Status and boundary

**Review date:** 9 August 2026  
**Owner:** StayZa product engineering  
**Approval:** development evaluation only

The dependencies in this register are exact-pinned development dependencies.
They are available for isolated prototypes and compatibility tests, but no
StayZa application currently imports them. Their presence does not approve a
runtime architecture, production bundle, provider, user claim, or visual
effect.

A feature pull request may move one of these packages into runtime dependencies
only when it includes the implementation, tests, accessibility and reduced
motion behavior, bundle and Core Web Vitals evidence, static fallback, license
review, telemetry/data review, and a rollback path. Competing stacks must not
control the same surface.

## Selection rules

- Use native CSS and browser APIs when they meet the measured requirement.
- Motion is the first React interaction candidate. GSAP is limited to a scoped
  timeline that Motion cannot express clearly. Anime.js is an alternative, not
  a third simultaneous controller.
- Native scrolling remains the default. Lenis or Locomotive Scroll requires a
  measured need, keyboard/touch testing, `prefers-reduced-motion` behavior, and
  one scroll owner. They must not run together.
- Three.js with React Three Fiber and Drei is the first React 3D candidate.
  Babylon.js is an alternative engine. A page must not ship both engines.
- Barba.js must not own navigation in a Next.js App Router application. It can
  be reconsidered only for a separately approved non-Next microsite.
- Assistant UI must use a StayZa-owned, authenticated transport. Its optional
  cloud paths remain unconfigured, and hotel data must never be sent to a
  third party without a provider and privacy review.
- Domain SDK is server-only. It must never enter a client bundle or receive a
  credential until a custom-domain operating procedure, least-privilege role,
  audit log, and destructive-operation confirmation are approved.
- Shadcn is a source generator, not a runtime component library. It must run
  only from an exact version, against a reviewed `components.json`, with a dry
  run and source review before generated files are accepted.

## Dependency review

| Dependency | Evaluation purpose | Provenance and license | Risk, data, region, and telemetry boundary | Rollback |
|---|---|---|---|---|
| `motion` 13.0.0 | React state, layout, and micro-interaction prototypes | [Motion](https://github.com/motiondivision/motion), MIT | Browser animation only when imported; overlaps GSAP and Anime.js. No data flow is configured. | Remove prototype imports, catalog entry, and development dependency. |
| `gsap` 3.15.0 | Complex, scoped timeline and ScrollTrigger prototypes | [GSAP](https://github.com/greensock/GSAP), GreenSock Standard No Charge license | Non-MIT commercial terms require review before distribution. Must not become a global scroll owner. No telemetry is configured. | Replace the scoped scene with Motion, CSS, or browser APIs and remove the package. |
| `animejs` 4.5.0 | Alternative DOM/SVG timeline evaluation | [Anime.js](https://github.com/juliangarnier/anime), MIT | Overlaps Motion and GSAP; no runtime import or data flow. | Remove the alternative prototype and package. |
| `three` 0.185.1 | WebGL/WebGPU-capable 3D scene evaluation | [Three.js](https://github.com/mrdoob/three.js), MIT | GPU, memory, bundle, device and asset-origin review required. Must have a static fallback. | Remove the lazy scene and serve the static fallback. |
| `@types/three` 0.185.4 | TypeScript declarations for Three.js evaluation | [DefinitelyTyped](https://github.com/DefinitelyTyped/DefinitelyTyped), MIT | Type-only development artifact; no runtime data flow. | Remove with the Three.js evaluation. |
| `@react-three/fiber` 9.7.0 | Declarative React renderer for a Three.js prototype | [React Three Fiber](https://github.com/pmndrs/react-three-fiber), MIT | React 19 and GPU lifecycle must be measured; client-only and lazy-loaded if approved. | Remove the canvas boundary and package. |
| `@react-three/drei` 10.7.8 | Narrow helper evaluation for React Three Fiber | [Drei](https://github.com/pmndrs/drei), MIT | Large helper surface; imports must be narrow and assets must be locally governed. | Replace helpers with reviewed local code or remove the scene. |
| `@babylonjs/core` 9.20.0 | Alternative full 3D-engine evaluation | [Babylon.js](https://github.com/BabylonJS/Babylon.js), Apache-2.0 | Competes with Three.js; cannot ship in the same page bundle. GPU and asset boundaries apply. | Retain the selected engine only and remove Babylon.js. |
| `lenis` 1.3.26 | Optional smooth-scroll experiment | [Lenis](https://github.com/darkroomengineering/lenis), MIT | Native scrolling, assistive technology and reduced-motion behavior must remain correct. | Remove the scroll wrapper and restore native scrolling. |
| `locomotive-scroll` 5.0.1 | Alternative scroll-detection/parallax experiment | [Locomotive Scroll](https://github.com/locomotivemtl/locomotive-scroll), MIT | Includes a different Lenis version and must not coexist as an active controller. | Remove the controller and use native scrolling or the selected single library. |
| `@barba/core` 2.10.3 | Research reference for non-React page transitions | [Barba.js](https://github.com/barbajs/barba), MIT | Not approved for the Next.js applications because it conflicts with router ownership. | Remove after evaluation; use Next.js/React view transitions. |
| `@assistant-ui/react` 0.15.11 | Hotel assistant interface prototype | [Assistant UI](https://github.com/assistant-ui/assistant-ui), MIT | Optional cloud transitives exist but are unconfigured. Tenant, prompt and transcript data may not leave StayZa without review. | Remove prototype components and dependency. |
| `@assistant-ui/react-ai-sdk` 1.4.5 | Adapter-shape evaluation for a future authenticated assistant transport | [Assistant UI](https://github.com/assistant-ui/assistant-ui), MIT | No model/provider transport is configured. Authentication, residency, retention and cost gates apply before use. | Remove the adapter and retain the StayZa API boundary. |
| `sonner` 2.0.7 | Noncritical toast interaction prototype | [Sonner](https://github.com/emilkowalski/sonner), MIT | Must not be the only channel for errors, security events or required confirmation. No telemetry is configured. | Remove the toast wrapper and use existing accessible status surfaces. |
| `@opencoredev/domain-sdk` 0.2.0 | Server-side custom-domain API evaluation | [Domain SDK](https://github.com/opencoredev/domain-sdk), MIT | Credentialed and destructive provider operations are prohibited until separately approved; never client-side. Provider region and telemetry remain unreviewed. | Remove the server adapter and revoke any future scoped credential. |
| `shadcn` 4.16.2 | Exact-pinned component source-generator evaluation | [Shadcn UI](https://github.com/shadcn-ui/ui), MIT | Can fetch registries and write source. No `components.json` is approved yet, so generation remains blocked. | Delete rejected generated files and remove the CLI dependency. |

## Compatibility controls

Assistant UI requires NanoID 6 while existing PostCSS paths require NanoID 3.
The workspace therefore uses exact parent-scoped overrides for
`@assistant-ui/core`, `@assistant-ui/react`, and `assistant-stream`. A frozen
install must continue to show NanoID 6 only under those consumers and NanoID 3
under the existing build stack.

## Promotion and removal gate

An evaluation dependency that has no approved prototype or unique measured
benefit at the next dependency review must be removed. Production promotion
requires a dedicated decision record; an exact import allowlist; component,
browser and accessibility tests; device-tier performance evidence; regenerated
SBOMs; and rollback verification.
