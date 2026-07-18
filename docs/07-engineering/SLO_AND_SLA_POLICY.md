# SLO and SLA policy

These are internal engineering objectives, not contractual uptime, certification, or public marketing claims:

- core transactional API: 99.9% internal availability objective;
- hotel dashboard: 99.5% internal availability objective;
- voice path: 99.5% internal availability objective.

Each indicator has a defined numerator, denominator, valid/invalid exclusions, source, property/provider/environment dimensions, owner, review window, and fallback action. Availability excludes no failure merely because a provider caused it; provider and platform causes are reported separately. Booking/payment correctness, tenant isolation, and active-call safety are release gates rather than expendable error budget.

Error-budget burn triggers investigation, admission control, provider/feature pause, rollback, supervised/manual operation, and capacity work. New activation pauses when evidence is missing, telemetry is untrustworthy, or the budget is exhausted. No external SLA, credit, accuracy, or uptime promise may be published without approved commercial/legal authority and a measured production baseline.
