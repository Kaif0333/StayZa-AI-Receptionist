# Language Rollout

## Independent launch profiles

The initial release candidates are separate routing profiles, not a pooled
language bucket:

| Profile | Canonical flag | Current state | Release boundary |
|---|---|---|---|
| `en-IN` | `voice.language.en_in` | disabled | Own M13 8 kHz dataset, native review, safety, quality, latency, transfer, provider, and human decision. |
| `hi-IN` | `voice.language.hi_in` | disabled | Own M13 8 kHz dataset, native review, safety, quality, latency, transfer, provider, and human decision. |
| Hinglish (`hinglish-en-hi`) | `voice.language.hinglish_en_hi` | disabled | Own M13 8 kHz dataset, native review, safety, quality, latency, transfer, provider, and human decision. |

Samples, conversations, reviewers, errors, ratings, transfer attempts, and
latency evidence are never pooled. A passing profile cannot activate another.
A failed, missing, expired, or stale gate keeps only that profile off and
unclaimed.

Exact disabled product-language lines:

Telugu: disabled

Marathi: disabled

Malayalam: disabled

These languages require separate demand, funding, dataset, native review,
provider eligibility, quality, legal/consent, and responsible-human approval.
No example, auto-detection rule, or fallback may imply they are enabled.

## Stage boundary

M09 may maintain independently labelled synthetic/recorded-audio strata but
cannot release a production language. M13 alone can enable a profile after the
real selected 8 kHz route passes. `voice.emergency_pause.global` and
`voice.property.enabled` still govern every released profile.
