# Prompt Registry

## Registry fields

- Prompt ID
- Purpose
- Language
- Flow node
- Version
- Model compatibility
- Input schema
- Allowed tools
- Safety rules
- Maximum response length
- Evaluation dataset/version
- Approval
- Effective date
- Rollback version

## Prompt classes

- Global safety
- Language/persona
- Intent classifier
- Flow-node instruction
- Summary/extraction
- Background analytics wording
- Translation/localization

## Change process

1. Draft.
2. Run text and audio regression.
3. Compare tool calls, critical fields, hallucination, latency, and cost.
4. Native review where language-related.
5. Approve.
6. Canary/property flag.
7. Monitor.
8. Roll back if threshold fails.

Prompts must not contain secrets, unrestricted customer data, or hard-coded operational facts that belong in backend services.
