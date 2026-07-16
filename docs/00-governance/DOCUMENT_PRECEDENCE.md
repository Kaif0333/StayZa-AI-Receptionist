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
2. Check accepted ADRs and accepted change requests.
3. Check repository configuration and tests.
4. Mark it as an external decision or blocker.
5. Ask for approval only when work cannot continue independently.

Approved design specifications and `Proposed` governance records are review
evidence, not operational authority. They remain non-authoritative until the
coupled CR/ADR is accepted and its decision is propagated into the Master
Bible. `Accepted` records guide that propagation but do not silently amend the
Bible or prove completed implementation.

## Contradiction resolution

Do not merge contradictory requirements. The higher-authority source wins. If both have equal authority, create a decision request.

An accepted CR cannot silently override safety, legal, privacy, tenant
isolation, booking integrity, payment integrity, retention, recording, identity,
or other higher-authority rules. Any intended change to those boundaries must
be named explicitly, approved through its own required gate, and propagated
coherently.

## Completion language

Use:

- “Implemented and verified by…”
- “Simulated because credentials are unavailable…”
- “Blocked by…”
- “Not yet production validated…”

Do not say “production-ready” without satisfying the go-live gates.
