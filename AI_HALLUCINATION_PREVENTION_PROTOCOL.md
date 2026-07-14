# AI Hallucination Prevention Protocol

## Requirement hallucination

An agent must not invent a requirement.

When uncertain:

1. Search approved repository documents.
2. Cite the authoritative path.
3. State the unresolved point.
4. Use a simulator/configurable interface if independent work can continue.
5. Request a decision only when needed.

## Implementation hallucination

An agent must not claim:

- A command passed without running it
- A file exists without verifying it
- A provider works without a real or simulated test
- A deployment succeeded without health checks
- A feature is production-ready from code inspection
- Legal/compliance approval
- Native-language quality
- Performance/accuracy without measured evidence

## Provider hallucination

Dynamic provider facts require:

- Official source
- Checked date
- Exact model/API/version
- Commercial/account availability
- Local benchmark before production

## Data hallucination

Never generate fake hotel data in production paths. Synthetic fixtures must be clearly labeled.

## Completion report

Every completion report distinguishes:

- Code written
- Automated tests
- Simulated integration
- Staging validation
- Real provider validation
- Pilot validation
- Remaining blockers
