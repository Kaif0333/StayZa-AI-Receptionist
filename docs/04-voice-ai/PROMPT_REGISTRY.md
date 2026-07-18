# Prompt Registry

## Registry record

Every prompt record contains:

- prompt ID, purpose, class, language/routing profile, and flow node;
- immutable version and content hash;
- exact model/provider compatibility and route state;
- typed input/output schema and allowed tools;
- maximum context and response length;
- safety, tenant-bound context, redaction, and output-minimization rules;
- evaluation dataset and fixture manifest versions;
- provider retention/training/region/deletion/logging terms reference;
- approval owner, evidence state, effective/expiry date, and revalidation trigger;
- rollback version; and
- disable flag and tested fallback.

Prompt classes include global safety, language/persona, intent classifier,
flow-node instruction, summary/extraction, background analytics wording, and
translation/localization. No prompt contains secrets, unrestricted guest or
hotel data, or operational facts owned by backend services.

## Change process

1. Draft a new immutable version with its intended route and dataset.
2. Run text/audio regression for direct/indirect injection, hidden-prompt and
   data leakage, cross-tenant isolation, unauthorized tools, typed schemas,
   critical-field truth, redaction, output minimization, latency, and cost.
3. Complete independent native review when language-related.
4. Record responsible approval without changing the evidence state falsely.
5. Release only through the applicable disabled-by-default property/profile
   and provider flags.
6. Monitor the exact version/route and roll back or disable on threshold drift.

Evidence states for this program remain:

- `EVID-M09-PROMPT-TOOL-REGRESSION`: `planned`
- `EVID-M12-LLM-PROVIDER-ACTIVATION`: `planned`

The M12 record cannot be accepted from the M09 simulator evidence and cannot
activate any other provider slice.
