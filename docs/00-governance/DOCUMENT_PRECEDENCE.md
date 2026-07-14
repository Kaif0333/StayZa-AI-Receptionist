# Document Precedence and Agent Anti-Hallucination Rules

## Never infer silently

An agent must not invent:

- Missing provider credentials
- Hotel policies
- Legal approval
- Production account availability
- Final native voice selection
- Customer count
- Certifications
- Performance results
- Completion evidence
- Public prices different from the active configuration

## Unknown behavior

When information is genuinely missing:

1. Check the Master Bible.
2. Check ADRs and active change requests.
3. Check repository configuration and tests.
4. Mark it as an external decision or blocker.
5. Ask for approval only when work cannot continue independently.

## Contradiction resolution

Do not merge contradictory requirements. The higher-authority source wins. If both have equal authority, create a decision request.

## Completion language

Use:

- “Implemented and verified by…”
- “Simulated because credentials are unavailable…”
- “Blocked by…”
- “Not yet production validated…”

Do not say “production-ready” without satisfying the go-live gates.
