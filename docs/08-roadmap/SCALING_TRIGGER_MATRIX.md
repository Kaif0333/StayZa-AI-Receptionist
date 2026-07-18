# Scaling Trigger Matrix

Scaling follows accepted evidence, not forecasts, customer interest, or elapsed
time. Limits are preactivation caps: properties above the current cap cannot be
activated. Existing calls follow the accepted safe recovery path; cap
enforcement applies to new activation and new-session admission.

Do not make speculative infrastructure or provider expansion. A topology,
database, worker, region, provider, route, quota, or fallback change requires a
measured bottleneck or accepted next-property forecast, the owning milestone
gate, funded capacity, security/legal/provider review, tests, evidence, and a
rollback. Customer count alone is never sufficient.

## Property caps

| Boundary | Maximum activation |
|---|---|
| Before M19 acceptance | at most 3 active properties |
| After M19 acceptance and before M20 | at most 5 active properties |
| After M20 acceptance and before M21 | at most 10 active properties |
| After M21 acceptance | at most 20 active properties pending any later approved contract |

A milestone's acceptance does not activate a property automatically. Every
property still requires current commercial, legal, provider, inventory,
capacity, support, and human approvals.

In words, the caps are at most three before M19, at most five after M19, at most
ten after M20, and at most twenty after M21. The numeric table above is the same
contract, not a second threshold set.

## Evidence-controlled gates

| Gate | Frozen requirement before expansion | Failure action |
|---|---|---|
| M19 operating window | two consecutive green weeks under a cohort, incident definition, observation clock, exclusions, and sample frozen before observation | Remain at at most 3 active properties; stop the expansion review |
| M19 capacity | forecast voice utilization is strictly below 60% after the proposed activation under the approved demand and percentile model | Do not activate; fund or reduce scope and rerun the frozen forecast |
| M19 economics | cohort contribution is strictly greater than zero under the approved percentile and cost-allocation policy; no property failure is hidden by aggregation | Do not activate; reconcile costs and repeat a newly approved cohort |
| M19 safety/reliability | no unresolved material safety, privacy, tenant, booking, inventory, payment, or provider incident and all frozen release gates pass | Pause expansion and invoke the affected rollback/disable path |
| M20 readiness | capacity, reliability, support-load, incident, provider, security, and contribution thresholds plus samples are frozen before observation and accepted for expansion to at most 10 | Remain at at most 5 active properties |
| M21 readiness | scale, disaster recovery, safe cost routing, stable operations, security, provider, support, and contribution thresholds plus samples are frozen before observation | Remain at at most 10 active properties |

## Utilization and usage controls

- M19's expansion threshold is strict: 60% is a failure because the forecast must
  be strictly below 60%.
- Usage notifications remain 70% / 85% / 100% of the accepted quota or budget.
  They are alert thresholds, not permission to exceed funded capacity.
- Forecast version, input window, concurrency definition, provider route,
  property mix, percentile, exclusions, headroom, and spend envelope are frozen
  before results are observed.
- Queue age, database lock/latency, provider error/latency, transfer failures,
  fallback use, staff load, complaint load, and cost variance have named pause
  and rollback actions in the accepted milestone plan.

## Expansion evidence

The controlling evidence packages are `EVID-M19-FIVE-HOTEL-READINESS`,
`EVID-M20-TEN-HOTEL-READINESS`, and `EVID-M21-TWENTY-HOTEL-READINESS`.
They remain `planned`. A dashboard snapshot, projection, vendor claim, or report
marked `not-run` or `blocked` does not satisfy a gate.
