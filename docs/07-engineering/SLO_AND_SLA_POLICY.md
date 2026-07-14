# SLO and SLA Policy

## Internal objectives

Initial engineering objectives:

- Core transactional API: 99.9% monthly
- Hotel dashboard: 99.5% monthly
- Voice answering path including fallback: 99.5% monthly
- Confirmed room overlap: zero
- RPO: 15 minutes or better
- RTO: 4 hours or better

## Error budgets

Measure availability and critical-journey success. When an error budget is exhausted:

- Freeze risky releases
- Prioritize reliability
- Review provider/fallback/capacity
- Communicate impact

## Public SLA

Do not publish a contractual SLA until:

- Sufficient production history
- Staff/on-call coverage
- Provider contracts
- Exclusions and remedies
- Legal/commercial approval

SLO is an internal target; SLA is a contract.
