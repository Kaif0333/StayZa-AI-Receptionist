# Voice Evaluation Dataset Specification

## Independent profile strata

Maintain separate manifests for `en-IN`, `hi-IN`, and approved Hinglish. Each
profile independently contains at least 500 utterances and at least 100
complete booking conversations. Never pool samples or reviewers to satisfy a
profile minimum.

Each profile covers multiple native speakers, gender and age diversity,
regional accents, code mixing, 8 kHz telephone and clean audio, reception and
traffic noise, weak-network/packet impairment, Indian names/localities,
ambiguous dates, rupee prices/numbers, room categories, policy questions,
interruptions, barge-in, silence, and failure/fallback cases.

## Asset manifest

Every source and derived evaluation asset records:

- provenance and source owner;
- speaker/data consent or licence and proof reference;
- permitted use and prohibited use, including training and human review;
- access boundary and authorized reviewer group;
- data classification and minimum necessary metadata without unnecessary PII;
- collection/creation date and profile/accent/audio condition;
- ground-truth transcript, expected entities, intent/tool behavior, and critical facts;
- source and derivative manifest hash with transformation lineage;
- retention and deletion rule, owner, due date, and deletion evidence; and
- version, review status, and material-change revalidation trigger.

M09 accepts deterministic synthetic assets and licensed, manifest-hashed
recorded fixtures. Unpaid provider endpoints that permit training or human
review receive only synthetic, non-sensitive assets. Guest, hotel-operational,
confidential, or credential data is prohibited.

## Voice rights

All custom and cloned voices remain disabled until speaker rights and explicit
consent cover the intended use, legal review is accepted, provenance and
deletion are auditable, and the applicable TTS-slice eligibility and M13
profile gates pass. Marketing availability or a technically successful clone
is not consent or release evidence.
