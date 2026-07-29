# Milestone 2 interview guide and sanitized note schema

**Template state:** Blank template; interview evidence is pending.

**Supported evidence:** `EVID-M02-DISCOVERY`

**Supported gate and decision:** `QG-M02-DISCOVERY-SAMPLE`,
`COM-M2-ICP`

This guide is for owner or manager discovery. It is not a sales script, customer
testimonial, product validation result, or promise of a pilot.

A completed copy contains real candidate operational evidence and remains at
least Confidential after sanitization. Keep it only in the approved restricted
evidence system; never commit it to this repository.

**Repository boundary:** This tracked file is a blank instrument only. Never
complete it in this repository, any worktree, or any OneDrive-synced path. Every
real-candidate-derived record—including pseudonymized, de-identified,
sanitized, aggregated, banded, category-level, or opaque-reference/digest-only
material—is at least Confidential and must remain in the approved encrypted,
access-controlled, non-synced restricted evidence system. Only deliberately
synthetic examples that cannot identify a real person or property may appear in
Git, and they must be labeled `synthetic`.

## Before the conversation

- Assign an opaque `candidate_code` and `session_code`.
- Confirm the participant is an owner, general manager, operations manager, or
  another role authorized to discuss the property's operating workflow.
- Explain the research purpose, voluntary nature, approximate duration, note
  handling, and withdrawal path.
- Do not request guest examples, recordings, credentials, rates, room-level
  inventory, payment information, identity documents, or confidential
  contracts.
- Do not imply that StayZa is deployed, approved for production use, provider-connected,
  or already selected by the property.

## Plain-language consent checkpoint

Use wording reviewed for the actual jurisdiction. The minimum meaning is:

> We are researching how hotel enquiry and front-desk work happens today. Your
> participation is voluntary. We will take limited written notes, remove names
> and direct identifiers, and use only sanitized findings for product
> decisions. Please do not share guest details, credentials, payment data, or
> confidential hotel records. You may skip a question or ask us to stop.
>
> We keep the minimum necessary record only in an approved restricted system
> accessible to authorized reviewers under the approved retention/deletion
> policy. Removing direct identifiers does not make the record anonymous. The
> approved notice explains the withdrawal route, affected processing, any
> authorized hold or backup-expiry boundary, and who to contact.

Record only in the restricted evidence system:

- participation outcome: `granted`, `declined`, or `withdrawn`;
- processing lawful-basis code and approval reference;
- consent notice version;
- research purpose version;
- authority channel, actor/participant reference, and timestamp at the approved
  precision;
- withdrawal/opt-out state and history reference;
- retention/deletion policy version;
- approved retention/deletion due date; and
- deletion or hold disposition when applicable.

If consent is declined, do not create interview notes. If consent is withdrawn,
stop future purpose-dependent processing and follow the approved deletion path
across primary records, derivatives, indexes, caches, exports, links, and the
backup-expiry boundary. Record only the authorized withdrawal and deletion/hold
evidence in the restricted system.

## Interview metadata

| Field | Entry |
|---|---|
| Session code |  |
| Candidate code |  |
| Role band | `owner` / `general_manager` / `operations_manager` / `other_authorized_role` |
| Property-type band |  |
| Room-count band |  |
| Geography band |  |
| Language context |  |
| Interview month |  |
| Consent notice version |  |
| Purpose version |  |
| Participation outcome | `not_recorded` |
| Processing lawful-basis code |  |
| Processing lawful-basis approval reference |  |
| Authority channel |  |
| Authority actor code |  |
| Participant reference |  |
| Authority timestamp |  |
| Withdrawal/opt-out state | `none_recorded` |
| Withdrawal history reference |  |
| Retention/deletion policy version |  |
| Retention/deletion due date |  |
| Deletion/hold disposition | `not_applicable` |
| Participant deduplication state | `not_checked` |
| Restricted deduplication reference |  |
| Researcher code |  |
| Sanitization reviewer code |  |

## Neutral interview guide

### Current enquiry journey

1. What enquiry channels does the property handle today?
2. What normally happens from the first enquiry to a confirmed booking?
3. Which steps are handled by front-desk staff, managers, owners, central
   reservation staff, or an external service?
4. What approved systems or records establish room, rate, tax, policy, payment,
   and booking truth?
5. Where does context most often get lost between people or channels?

### Demand and workload

6. Which enquiry types repeat most often?
7. Which periods or conditions make handling enquiries difficult?
8. How is missed, abandoned, delayed, or after-hours demand understood today?
9. Which workload measures are already available as safe aggregates?
10. What work must never be automated without a person?

### Language and communication

11. Which languages or code-mixed patterns are operationally important?
12. Where do accent, noise, terminology, names, dates, or numbers create
    misunderstanding?
13. What clarification and confirmation behavior feels acceptable?
14. What would require immediate transfer, callback, or WhatsApp continuation?

### Exceptions and recovery

15. Which enquiries require judgement, discretion, or management approval?
16. What happens when availability, price, policy, payment, or booking state is
    uncertain?
17. What are the unacceptable failure modes?
18. What manual fallback must remain available during an outage?

### Current alternative and buying context

19. What combination of staff, phone system, messaging, PMS, OTA, agency, or
    manual process solves this problem today?
20. What works well and should not be disrupted?
21. What creates cost, delay, risk, or staff burden?
22. Who owns the budget decision, operational decision, security/privacy
    review, and day-to-day champion role?
23. What would disqualify the property from discovery or a future supervised
    pilot?
24. What evidence would be required before considering a limited pilot?

### Closing

25. Is there a non-sensitive aggregate or workflow artifact the property could
    lawfully provide after a separate review?
26. May the research team follow up through the approved business-contact
    system?
27. Is any captured statement too sensitive to retain even after
    sanitization?

Do not lead the participant toward an AI, provider, price, language, or pilot
conclusion.

## Sanitized note schema

Only the following fields may appear in the minimized interview record held in
the approved restricted evidence system.

| Field | Required | Allowed form | Privacy transformation |
|---|---:|---|---|
| `schema_version` | Yes | Approved version string | No free text |
| `session_code` | Yes | Opaque non-sequential code | No name, contact, or source-system ID |
| `candidate_code` | Yes | Opaque non-sequential code | Re-identification map stays separately controlled in the restricted system |
| `role_band` | Yes | Approved role band | Do not record title or person name |
| `property_type_band` | Yes | Approved M2 property-type category | Combine rare categories when identifying |
| `room_count_band` | Yes | Approved range | Never record exact room inventory |
| `geography_band` | Yes | State/region or approved market band | No exact address or pinpoint locality |
| `language_context` | Yes | Approved language/code-mix categories | No voice sample or identifying quotation |
| `interview_month` | Yes | `YYYY-MM` where allowed | Avoid exact time |
| `consent_notice_version` | Yes | Approved version | No signature or contact data |
| `purpose_version` | Yes | Approved version | No free text |
| `participation_outcome` | Yes | `granted` | Declined sessions create no notes; withdrawn sessions follow the approved deletion/hold path |
| `processing_lawful_basis_code` | Yes | Approved code | Must not be inferred from participation |
| `processing_lawful_basis_approval_reference` | Yes | Opaque restricted-system reference | No legal advice or approval contents |
| `authority_channel` | Yes | Approved channel/category | No contact handle or message content |
| `authority_actor_code` | Yes | Opaque workforce code | Identity mapping remains in the restricted audit system |
| `participant_reference` | Yes | Opaque restricted-system reference | No source-system ID or direct identifier |
| `authority_timestamp` | Yes | Approved timestamp | Restricted-system field; do not generalize to month for the authority record |
| `withdrawal_opt_out_state` | Yes | Approved state | Record future-processing stop state |
| `withdrawal_history_reference` | No | Opaque restricted-system reference | No source contents or direct identifier |
| `retention_deletion_policy_version` | Yes | Approved version | Policy authority, not free text |
| `retention_deletion_due_at` | Yes | Approved timestamp/date | Derived from the current policy and purpose |
| `deletion_hold_disposition` | Yes | Approved state | Any hold needs authority, scope, owner, and review condition |
| `participant_deduplication_state` | Yes | `not_checked` / `unique` / `possible_duplicate` / `duplicate` | Comparison occurs only in the restricted system |
| `restricted_deduplication_reference` | No | Opaque restricted-system reference | Never include a contact, hotel name, or lookup key |
| `enquiry_channels` | Yes | Approved category array | No account handles or phone numbers |
| `source_of_truth_categories` | Yes | Approved category array | No credentials, exports, inventory, rates, or policies |
| `repeat_enquiry_categories` | Yes | Approved category array | No guest examples |
| `busy_period_bands` | No | Approved categorical bands | No staff schedules |
| `language_risk_categories` | No | Approved category array | Paraphrase; no voice or verbatim quote |
| `exception_categories` | Yes | Approved category array | No incident-specific identifiers |
| `manual_fallback_categories` | Yes | Approved category array | No private procedures or credentials |
| `unacceptable_failure_categories` | Yes | Approved category array | Paraphrase without customer/guest details |
| `current_alternative_categories` | Yes | Approved category array | Public vendor facts belong in the separate register |
| `buyer_role_band` | No | Approved role band | No name |
| `champion_role_band` | No | Approved role band | No name |
| `disqualifier_categories` | Yes | Approved category array | No unsupported fit conclusion |
| `evidence_requested_categories` | No | Approved category array | Do not attach raw artifacts |
| `researcher_summary` | Yes | Bounded sanitized paraphrase | No quotations, identities, or customer claim |
| `open_questions` | No | Bounded sanitized list | No contact or operational secrets |
| `sanitization_review_state` | Yes | `pending` / `passed` / `rejected` | `passed` requires a named reviewer in the restricted audit system |
| `source_artifact_reference` | No | Opaque restricted-system reference | No path, URL token, or source contents |

## Prohibited note content

- Direct or indirect personal identifiers
- Exact hotel name, address, phone, email, domain, or social handle
- Guest, booking, room, rate, policy, payment, identity, or credential data
- Verbatim quotations that could identify a participant or property
- Audio, video, photographs, screenshots, transcripts, exports, or call logs
- Unsupported interpretations presented as facts
- A customer, partner, pilot, purchase, fit, or provider-selection claim

## Interview disposition

- Interview execution state: `not_run`
- Sanitization review state: `pending`
- Evidence state: `planned`
- ICP decision state: `unresolved`

Only an `owner`, `general_manager`, or `operations_manager` record with granted
participation, `participant_deduplication_state: unique`, passed sanitization,
and current independent review may count toward the 15–20 interview sample.
Other roles and unchecked, possible-duplicate, or duplicate records are
supplemental and excluded.

Do not change these template values. A completed sanitized working copy
receives its own review and evidence disposition in the restricted system and
must not enter source control.
