# Milestone 2 front-desk observation guide

**Template state:** Blank template; observation evidence is pending.

**Supported evidence:** `EVID-M02-DISCOVERY`

**Supported gate and decision:** `QG-M02-DISCOVERY-SAMPLE`,
`COM-M2-ICP`

This template supports non-intrusive workflow observation. It does not
authorize recording guests, accessing hotel systems, collecting operational
exports, or evaluating employee performance.

A completed observation record remains Confidential even after aggregation and
sanitization. Keep it only in the approved restricted evidence system; never
commit it to this repository.

**Repository boundary:** This tracked file is a blank instrument only. Never
complete it in this repository, any worktree, or any OneDrive-synced path. Every
real-candidate-derived record—including pseudonymized, de-identified,
sanitized, aggregated, banded, category-level, or opaque-reference/digest-only
material—is at least Confidential and must remain in the approved encrypted,
access-controlled, non-synced restricted evidence system. Only deliberately
synthetic examples that cannot identify a real person or property may appear in
Git, and they must be labeled `synthetic`.

## Preconditions

- Assign opaque candidate, observation, observer, and reviewer codes.
- Obtain property authorization and an approved participant/worker notice.
- Agree the observation zone, time band, stop conditions, and prohibited data.
- Keep the observer away from screens, documents, calls, messages, payment
  terminals, identity documents, and guest conversations where identifying
  information is visible or audible.
- Do not connect to hotel Wi-Fi, PMS, telephony, WhatsApp, payment, booking, or
  CCTV systems.
- Do not photograph, record, transcribe, or copy a guest interaction.
- Stop immediately if consent is withdrawn or sensitive data cannot be avoided.

If the approved authority, consent, or lawful basis is absent, do not begin. If
consent is withdrawn or an opt-out applies, stop purpose-dependent processing
and execute the approved deletion path across notes and derivatives, retaining
only the minimum authorized deletion/hold audit in the restricted system.

## Observation metadata

| Field | Entry |
|---|---|
| Observation code |  |
| Candidate code |  |
| Property-type band |  |
| Room-count band |  |
| Geography band |  |
| Observation month |  |
| Time band | `opening` / `ordinary` / `busy` / `after_hours` |
| Duration band |  |
| Authorization notice version |  |
| Purpose version |  |
| Participant/worker notice outcome | `not_recorded` |
| Processing lawful-basis code |  |
| Processing lawful-basis approval reference |  |
| Authorization/notice channel |  |
| Authorization/notice actor code |  |
| Participant/worker reference |  |
| Authorization/notice timestamp |  |
| Withdrawal/opt-out state | `none_recorded` |
| Withdrawal history reference |  |
| Retention/deletion policy version |  |
| Retention/deletion due date |  |
| Deletion/hold disposition | `not_applicable` |
| Observer code |  |
| Sanitization reviewer code |  |
| Observation state | `not_run` |

## What to observe

Observe workflow categories, transitions, and aggregate counts only:

- enquiry arrival channel;
- first responsible role band;
- clarification categories;
- approved source-of-truth categories consulted;
- number of handoffs by role band;
- wait-time band;
- outcome category such as answered, callback, message continuation, human
  escalation, or unresolved;
- exception category;
- manual fallback used;
- context-loss category;
- repeated work category; and
- interruption or concurrency band.

Do not judge an individual worker. The unit of analysis is the workflow.

## Event tally

| Event category | Aggregate count or band | Workflow stage | Source-of-truth category | Handoff category | Outcome category | Sanitized note |
|---|---:|---|---|---|---|---|
|  |  |  |  |  |  |  |

Every row must represent a category-level observation. Never include a name,
phone number, message, quotation, room number, stay date, payment amount,
booking identifier, or other transaction detail.

## Workflow sketch

Record only category transitions:

```text
enquiry category
  -> role band
  -> clarification category
  -> approved source-of-truth category
  -> outcome or handoff category
```

Do not include raw interface screenshots, system fields, credentials, rates,
inventory, policies, or guest examples.

## Observation review

### Repeated work

- Repeated enquiry categories:
- Duplicate-entry categories:
- Common clarification categories:
- Avoidable handoff categories:

### Risk and recovery

- Uncertainty categories:
- Exception categories:
- Manual fallback categories:
- Unacceptable failure categories:
- Situations that must remain human-controlled:

### Language and environment

- Language/code-mix categories:
- Noise and channel categories:
- Accessibility or low-digital-literacy observations:
- Longer-label or terminology risks:

### Baseline inputs

- Aggregate measures eligible for the candidate-property baseline:
- Measures unavailable or not comparable:
- Method limitations:
- Follow-up requiring separate authorization:

## Sanitization and small-cell review

- [ ] No direct identifiers, guest/booking/payment content, credentials, exact
      inventory/rates/policies/schedules, or identifying combinations
- [ ] Remaining candidate-derived operational fields are still Confidential
      and remain in the restricted evidence system
- [ ] No verbatim speech or identifying incident narrative
- [ ] No exact property address or identifying schedule
- [ ] Small or rare cells suppressed or combined
- [ ] Counts and time values use approved aggregates or bands
- [ ] Interpretations are separated from observations
- [ ] Observer and reviewer codes are opaque
- [ ] Raw notes were created and retained only in the approved restricted
      non-synced evidence system, or securely deleted there through its approved
      deletion path; none entered Git, a worktree, synced storage, prompts,
      chat, issues, or CI artifacts
- [ ] Authorization/notice version, purpose, actor, timestamp, withdrawal
      history, participant/worker notice outcome, processing lawful-basis code
      and approval, channel, participant reference, retention/deletion policy,
      and disposition are current in the restricted system

## Observation disposition

- Observation execution state: `not_run`
- Sanitization review state: `pending`
- Evidence state: `planned`
- Included in discovery sample: `no`

A template or unreviewed observation does not count toward the required 5–8
front-desk observations.
