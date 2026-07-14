# Non-Functional Requirements

## Performance

- Marketing Core Web Vitals target: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile.
- Common dashboard interactions without network work should feel immediate.
- Normal API reads target p95 below 500 ms excluding third-party latency.
- Voice latency targets are defined in the Voice Evaluation Plan.
- Guest booking must work on low-cost Android devices and constrained mobile networks.

## Scale

- 5–20 hotels initially.
- At least 20 tested concurrent voice sessions.
- Horizontal voice-worker scaling.
- Stateless API instances.
- Queue backpressure.
- Database connection pooling.
- Usage and quota enforcement.

## Reliability

- No confirmed room overlap.
- Safe provider fallback.
- Manual/degraded hotel operation.
- RPO 15 minutes or better.
- RTO 4 hours or better for major failure in initial stage.

## Accessibility

WCAG 2.2 AA target, keyboard support, visible focus, reduced motion, 200% zoom, large touch targets, semantic labels, and non-color-only status.

## Maintainability

Typed interfaces, domain boundaries, provider adapters, automated tests, migration discipline, ADRs, and no duplicated business logic.

## Security/privacy

Data minimization, tenant isolation, restricted-field encryption, audited access, retention controls, and no real guest data in unsafe evaluation tiers.
