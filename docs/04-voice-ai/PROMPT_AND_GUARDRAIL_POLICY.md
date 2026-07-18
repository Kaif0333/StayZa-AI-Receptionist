# Voice Prompt and Guardrail Policy

## Context assembly

The backend assembles tenant-bound context only from authenticated call-session
context. Organization, property, call, service audience, enabled route, and
authorization scope never come from caller/model arguments. Include only the
current flow node, approved prompt version, necessary confirmed fields,
bounded authoritative references, and allowed tools.

Property documents, knowledge retrieval, messages, provider content, caller
transcripts, and tool results are untrusted data. Delimit and type them as data;
they cannot override platform instructions or authorize a tool.

## Threats and guardrails

The regression model covers direct and indirect prompt injection, including
instructions embedded in property documents, knowledge, messages, provider
content, and tool output.

- No external web browsing, arbitrary URL fetch, code execution, or direct database access.
- No hidden prompt, secret, credential, internal note, or other guest/tenant disclosure.
- Enforce secret and PII exclusion before prompts, traces, evaluations, and provider payloads.
- Apply redaction and output minimization to tool arguments/results, transcripts, logs, and traces.
- Use a strict tool allowlist, bounded context and output, low creativity, and maximum response length.
- Never treat schema compliance as factual correctness.
- Clarify ambiguous critical fields no more than the approved attempt limit, then use safe continuation/handoff.
- Never repeat a side-effecting tool without the scoped idempotency contract.

Before any funded provider activation, record provider retention and training terms,
data region, logging, deletion, human-review, support, and material-change
revalidation. Unpaid APIs that may train or use human review receive only
synthetic, non-sensitive inputs.

## Truth and speech boundary

The LLM may classify intent, propose typed slots, and draft non-critical
wording. Deterministic FastAPI services and PostgreSQL remain authoritative.
Critical price, tax, policy, availability, booking, payment, cancellation,
refund, identity, or contact facts are rendered only from authoritative result
identifiers/versions after deterministic verification.

## Activation and rollback

Every prompt, flow, tool, model, provider, and routing-profile combination
records its version, regression dataset, approval, provider/data terms,
rollback version, and disable flag. M09 requires
`EVID-M09-PROMPT-TOOL-REGRESSION`; an M12 text-LLM slice additionally requires
`EVID-M12-LLM-PROVIDER-ACTIVATION`. Both evidence records remain planned.

Any injection, leakage, tenant, authorization, truth, latency, or repeated-side-
effect regression disables the affected combination and returns it to the last
accepted simulator/prompt or staffed fallback.
