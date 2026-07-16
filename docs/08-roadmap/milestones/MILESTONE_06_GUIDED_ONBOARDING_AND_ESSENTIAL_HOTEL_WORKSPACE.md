# Milestone 6: Guided onboarding and essential hotel workspace

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M06 |
| Stage | C |
| Status | `planned` |
| Type | `hotel_workspace` |
| Critical path | `true` |
| Environment | `preview_synthetic` |
| Provider mode | `simulator` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Product and frontend engineering owner |
| Reviewers | Project owner; hotel-operations reviewer; accessibility reviewer; security reviewer |

## Objective

Turn the accepted deterministic configuration and booking core into a thin,
usable, mobile-aware hotel and internal-admin workspace whose primary room view
is selected through evidence rather than assumed breadth.

## Required dependencies

- `M05` — Milestone 5 holds, reservations, outbox, and workers is explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work runs in synthetic preview with no production secrets, guest data, hotel-
operational data, or real providers. Approved free or credit-backed hosting may
be evaluated under a capped, disposable preview, but metadata spend remains
`zero_recurring` and the preview must have a documented shutdown path.

## Scope

- Provide guided configuration progress, readiness states, missing-item explanations, change requests, and safe resume behavior.
- Build a today/front-desk overview for room availability, arrivals, checkouts, holds, approvals, payments, handoffs, and urgent staff actions.
- Implement one primary room-status view selected through measured usability evidence with non-technical hotel users.
- Provide essential bookings, guests, holds, pending approvals, handoffs, payments, and urgent mobile actions.
- Provide essential internal-admin review, evidence inspection, readiness decision support, and change requests without casual guest-data browsing.
- Preserve explicit permission-denied, loading, empty, stale, degraded, error, and recovery states on every critical route.
- Implement Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark through shared semantic tokens.
- Meet the WCAG 2.2 AA target with keyboard operation, visible focus, 200% zoom, reduced motion, touch targets, screen-reader semantics, long translations, and color-independent status.
- Support low-cost Android devices, 360-pixel layouts, slow networks, offline/retry guidance, and plain-language error correction.
- Add SSE only where measured user value requires one-way updates and where reconnect, authorization, tenant scope, and stale-state behavior are safe.
- Cover wrong property selection, expired session, missing permission, stale write, partial data, empty property, worker/provider degradation, SSE loss, slow network, and mobile recovery.

## Explicit non-goals

- Building calendar, list, timeline, advanced analytics, or multiple equal-priority room visualization variants without measured usability/value evidence.
- Adding SSE or WebSockets merely for architectural completeness.
- Real provider activation, live calls, production messaging, guest payment processing, or go-live.
- Letting the UI calculate or override availability, rate, tax, policy, payment, reservation, or permission truth.
- Replacing official brand assets or weakening themes/accessibility to match an exploratory mockup.

## Security, privacy, and tenant impact

- Derive every route and action from authenticated organization/property context and backend permission checks; frontend hiding is not authorization.
- Mask sensitive guest/payment/call data by permission and avoid PII in browser logs, analytics, error reports, and cached client state.
- Keep internal-admin access stronger, MFA-ready, reason-specific, time-limited for support, and fully audited.
- Authenticate and tenant-scope SSE streams, revoke them on session/grant expiry, bound replay, and prevent cross-tenant channel subscription.
- Use secure, HTTP-only cookies, CSRF protection for state changes, safe redirects, narrow audiences, and central session revocation.

## Required work method

- Create the exact M06 implementation plan after inspecting M05 APIs/read models and conducting a usability-research plan for the primary room-status view.
- Write failing component, accessibility, permission, responsive, slow-network, degraded, recovery, and end-to-end tests first.
- Keep business logic in backend services and consume generated typed API contracts.
- Test all three themes and every route state at representative mobile, tablet, and desktop sizes.
- Run focused and relevant full suites, lint, strict types, builds, accessibility, visual, performance, security, and repository validation before acceptance.

## Quantitative exit gates

- `QG-M06-PRIMARY-ROOM-VIEW` — one primary room-status view is selected through documented task-based usability evidence and material issues are dispositioned.
- `QG-M06-ACCESSIBILITY` — WCAG 2.2 AA target, keyboard, 200% zoom, screen reader, reduced motion, touch target, long-label, and color-independent status checks pass.
- `QG-M06-MOBILE-RECOVERY` — all urgent actions remain usable on the approved low-cost Android/slow-network matrix with loading, retry, denied, degraded, and recovery states.
- `QG-M06-PERMISSION-TENANCY` — all route/action permission and cross-tenant denial scenarios pass, including SSE authorization and revocation where SSE is justified.

## Required evidence

- `EVID-M06-USABILITY-WORKSPACE` — planned: research method, participants, task results, primary-view choice, issue dispositions, and deferred-variant rationale.
- `EVID-M06-ACCESSIBILITY-THEMES` — planned: WCAG, keyboard, zoom, screen-reader, reduced-motion, touch-target, long-label, contrast, and three-theme evidence.
- `EVID-M06-MOBILE-DEGRADED` — planned: low-cost Android, 360-pixel, slow-network, empty, loading, denied, stale, degraded, error, retry, and recovery evidence.
- `EVID-M06-PERMISSION-ADMIN` — planned: hotel/admin RBAC, support access, masking, audit, session/CSRF, and SSE boundary evidence.

## Rollback and disable path

Disable the affected route, action, room-view feature, or SSE path through a
scoped feature flag; fall back to the last accepted static/read-only or manual
workflow; preserve backend booking/payment truth and audit history; provide
staff-visible degraded guidance; and revert the UI change without altering
Milestone 5 domain state.

## Ownership and acceptance

- Owner: Product and frontend engineering owner.
- Reviewers: Project owner, hotel-operations reviewer, accessibility reviewer, and security reviewer.
- Acceptance authority: Project owner / responsible human after all quantitative gates and required evidence are current.
- Next milestone boundary: Milestone 6 acceptance contributes to Milestone 11 and Milestone 14 dependencies but does not authorize either.
