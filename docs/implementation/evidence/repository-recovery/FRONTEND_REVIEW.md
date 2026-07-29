# Frontend vision and current-state review

**Review date:** 22 July 2026
**Reference:** `docs/02-design/references/stayza-frontend-vision-board.png`
**Reference SHA-256:**
`2e4f3af9e63a230bee25cffabca649ca855b03a9059ac48b473a7f8b0f7b65c5`

## Outcome

The current three websites are Milestone 0/1 foundations, not the final StayZa
experience. Live local review confirmed that the marketing shell and current
hotel shell are visually far below the founder's reference. The existing
authentication surfaces work and the official image asset loads after the
development server is warm; an initial cold screenshot taken during Next.js
image compilation was not reproduced as a product defect.

The board is retained as a directional composition reference. It is not an
authority for claims, colors, state models, data, product scope, or milestone
acceptance.

## Current route inventory

- Marketing has `/`, `/theme-preview`, `/login`, `/register`,
  `/forgot-password`, `/reset-password`, and `/verify`. The root is a Milestone
  0 shell; the other routes are Milestone 1 account foundations. Product,
  pricing, demonstration, and complete public-site routes do not exist yet.
- Hotel has `/`, `/theme-preview`, `/overview`, `/account`, `/sessions`,
  `/properties`, and `/team`. These are shell and protected tenancy/session
  foundations, not rooms, bookings, guests, calls, payments, or front-desk
  operations.
- Admin has `/`, `/theme-preview`, `/login`, `/mfa`, and `/status`. These are
  separate-audience/MFA foundations, not the final operations console.

## What may guide implementation

- Clean hospitality-specific composition with a high-confidence hero.
- Consistent desktop and mobile product language.
- Dense but readable hotel operations cards and tables.
- Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark presentations.
- Clear AI state, human handoff, booking, guest, room, and operational cues.

## What must change before shipping

- Use official semantic design tokens and approved StayZa brand assets rather
  than copying the board's literal indigo/orange palette.
- Replace “Always Perfect,” “No Missed Bookings,” “bank-grade,” numeric uptime,
  accuracy, customer-count, and unverified 24/7 or language statements with
  truthful approved copy.
- Label simulated calls, bookings, revenue, occupancy, guests, and hotel data
  as synthetic demonstrations.
- Keep occupancy, booking, cleaning, maintenance, payment, and AI confidence as
  distinct deterministic states. A visual card cannot invent backend truth.
- Keep the public marketing and lead journey available without login. Login is
  an entry for an existing hotel customer, not a marketing prerequisite.
- Preserve mobile-first reflow, keyboard navigation, visible focus, screen
  reader semantics, reduced motion, low-bandwidth behavior, and simple wording
  for users with low digital literacy.

## Unresolved design-system drift

The Master Bible and `docs/02-design/UI_UX_SPEC.md` define Midnight primary as
`#5275FF`, and the accepted Milestone 0 plan assigns the same value to
`roomOccupied`. `machine/design-tokens.json` and generated CSS currently use
`#587CFF` for primary and `#6E8BFF` for occupied. The original implementation
used the authoritative values; they changed during Milestone 0 acceptance
testing without a recorded change request or rationale. This recovery does not
silently select either side. Record measured contrast evidence and resolve the
conflict through the source-of-truth change process before the Milestone 2
design-system freeze.

The current shared shell also says `Synthetic demo data`, whereas future
public demonstrations require the visible label `Synthetic demonstration`.
Exact Manrope/Inter delivery and five missing approved brand derivatives are
not yet proven. The generic `S` placeholder mark must not become the final
public header.

## Inspected implementation debt

- The three app roots and `/theme-preview` routes still compose the shared
  Milestone 0 prototype shell. Hotel and admin root routing is not a final
  authenticated entry experience.
- Hotel/admin `X-Robots-Tag` coverage applies only to the current protected
  matcher set. Root, authentication, MFA, and preview routes need a complete
  no-index contract before any public deployment, and preview routes must stay
  out of sitemaps.
- The three app-level `globals.css` files duplicate prototype `app-proof`
  styles. Remove that duplication when the prototype roots are replaced; do
  not promote it into a new shared legacy layer.
- `packages/ui/src/shell/protected-shell.tsx` is intentionally narrow for M1.
  At Milestone 6, app-owned navigation may compose shared primitives, but hotel
  workflow and permission logic must not migrate into the generic UI package.
- Manrope and Inter are named in CSS but no approved font-loading path is
  implemented in the app layouts. Typography is therefore not visually signed
  off yet.

## Milestone ownership

| Surface | Delivery boundary |
|---|---|
| Public landing, product explanation, pricing posture, demo and founding-hotel lead journey | Milestone 2 after Milestone 1 acceptance and an approved file-level plan |
| Hotel onboarding and configuration | Milestone 3 after Milestone 2 acceptance |
| Rooms, rates, policies, and availability truth | Milestone 4 and later accepted operational contracts |
| Core hotel workspace and dashboards | Milestone 6 |
| Guest booking/continuation experience | Milestone 7 and subsequent channel milestones |
| Full internal administration surface | Milestone 14 |

The complete board must not be implemented as one speculative frontend. Each
surface is built against real APIs, deterministic state models, tenant/RBAC
controls, accessibility tests, synthetic fixtures, and its own acceptance
gate. The immediate product step remains Milestone 1 human review; the next
coding step after acceptance is the exact Milestone 2 plan and red-first public
experience implementation.
