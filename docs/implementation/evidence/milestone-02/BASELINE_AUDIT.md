# Milestone 2 public experience baseline audit

**Audit date:** 22 July 2026  
**Audited recovery commit:** `422e9e20efc4b7ac662066622697dcb4de2e54f1`  
**Implementation branch:** `codex/milestone-02-public-marketing`  
**Reference:** `docs/02-design/references/stayza-frontend-vision-board.png`

## Repository and GitHub baseline

- The Milestone 1 recovery candidate is isolated in draft PR 17 and its exact
  GitHub Actions run 29907921180 passed repository integrity, quality/build,
  integration/browser acceptance, and security/SBOM.
- Remote branch cleanup removed 16 obsolete automation, superseded milestone,
  and stale dependency-update branches.
- The retained remote branches are `main`,
  `codex/repository-recovery-and-m1-closure`,
  `milestone-02-intake-simulator`, and `feat/m3-hotel-onboarding`.
- Local obsolete milestone/task branches and their worktrees were removed after
  confirming they contained no irreplaceable work. OneDrive ACL, reparse-point,
  and long-path behavior required explicit ACL normalization and long-path Git
  cleanup; the worktree registry is now clean.
- `main` remains unchanged. The public-site work is stacked from the recovery
  head on `codex/milestone-02-public-marketing`.

The two retained feature branches contain unique work and are not deleted
blindly. The M2 branch provides useful route and simulator ideas, but its visual
implementation and claims are not accepted for reuse as-is. The M3 branch is a
separate future hotel-onboarding slice and is outside the public-site scope.

## Current website capture

The audit ran the current `@stayza/marketing-web` application at 1440 × 1000
and 390 × 844. The browser reported no application errors; the console contained
only the normal React development notice and HMR connection.

- [Desktop baseline](screenshots/baseline-home-desktop.png)
- [Mobile baseline](screenshots/baseline-home-mobile.png)

Observed semantic structure:

- one banner with a placeholder `StayZa Marketing` mark;
- one appearance radio group;
- one H1, one description, and one synthetic-data badge;
- one official raster logo and one theme-preview link;
- no complete public navigation, product story, pricing, demo journey, forms,
  footer, legal navigation, sitemap, or conversion path.

## Reference comparison

The supplied vision board establishes the desired direction: premium
hospitality imagery, a compact branded navigation, a rich sunset hero, clear
product cards, three semantic themes, dashboard storytelling, mobile states,
and a structured capability grid. It is directional rather than a source of
truth for claims or operational data.

The current placeholder differs materially:

| Area | Reference direction | Current baseline | Required correction |
|---|---|---|---|
| Brand | Recognizable StayZa lockup and hospitality positioning | Letter `S` placeholder plus small raster board | Use official lockup without redrawing it |
| Hero | Product, hotel context, conversation, and a clear demo CTA | Text-only empty canvas | Build an image-led, truthful, conversion-focused hero |
| Navigation | Product, solutions, pricing, resources, company/demo | No public navigation | Add accessible desktop/mobile public navigation |
| Product proof | Dashboard, mobile states, call/booking workflow | No product preview | Add clearly labeled synthetic console and workflow |
| Content depth | Capability grid and multiple structured sections | One card | Build the complete route and section hierarchy |
| Mobile | Purpose-built compact app/website composition | Responsive but sparse placeholder | Build full reflow, touch targets, menu, and CTA hierarchy |
| Themes | Light, warm sunset, and dark compositions | Theme control works but content does not use the themes deeply | Apply semantic themes across every component |
| Trust | Safety/reliability concepts | No factual trust explanation | Explain deterministic truth and human control without fake claims |

The reference contains phrases such as `Always Perfect`, `No Missed Bookings`,
and `99.9% uptime`. These are not approved public claims and will not be copied.
Likewise, its hotel, guest, room, call, payment, booking, and revenue values are
visual examples only and must be labeled synthetic if represented.

## Existing M2 branch assessment

`milestone-02-intake-simulator` has four unique commits and adds 27 changed
paths, including public routes, a lead form, and a synthetic simulator. It is a
useful historical reference, but it must not be cherry-picked wholesale because
it includes:

- unverified absolutes such as `Never miss`, `guarantees`, and conversion claims;
- emoji and hand-built visual stand-ins instead of the approved icon/asset path;
- a prominent marketing-site login treatment that conflicts with the intended
  public conversion hierarchy;
- live-looking payment and booking events that need stronger synthetic labels;
- consent selected by default;
- client-defined API fallbacks and incomplete abuse/privacy failure behavior;
- a visually generic page set that does not meet the supplied reference.

Reusable concepts will be independently reimplemented under the current plan,
with new tests and truthful copy.

## Gate state

- Milestone 1 automated implementation and exact hosted CI are green.
- Manual keyboard order, visible focus, 200% zoom, screen-reader evidence, and
  explicit Milestone 1 acceptance are not recorded.
- M2 discovery interviews, observations, baselines, and letters of intent are
  not present and will not be fabricated.
- Five expected approved brand derivatives remain unavailable. Official raster
  sources may be used unchanged; any vector recreation still requires visual
  approval.
- Production deployment and durable lead storage remain fail-closed review
  gates. This branch is a local/CI implementation candidate, not a production
  readiness claim.

## Baseline decision

Replace the placeholder rather than extending its one-screen composition.
Reimplement the useful historical M2 concepts on the clean stacked branch,
preserve the recovery history, and keep all claims, providers, data, and release
state truthful throughout implementation and review.
