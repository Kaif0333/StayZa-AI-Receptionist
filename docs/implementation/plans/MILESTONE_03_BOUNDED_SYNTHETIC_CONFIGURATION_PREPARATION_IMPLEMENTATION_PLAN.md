# Milestone 3 bounded synthetic configuration preparation implementation plan

**Artifact state:** Immutable planning candidate; the current approval decision
is recorded only in the separately validated `PLAN_APPROVAL.md`

**Prepared:** 13 August 2026

**Milestone:** M03 preparation only; M03 itself remains `planned`

**Authority:** Implemented `CR-0004`

**Authority window:** Through 11 November 2026 or an earlier revalidation trigger

**Accepted CR-0004 candidate:**
`7341734e0c573c3113e108b8f7cc8367fcd84bd545acd1bb8c074cee8f2526f6`

**Current committed base:**
`4afa383de3c8b0ea8cb5b6fe5e480965a87feda1`

**Proposed implementation branch:**
`codex/m03-bounded-synthetic-configuration`

## Approval gate

This is the separate file-level plan required by the M03 contract,
`CR-0004`, and `docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`. Creating and
validating this plan is authorized. It does not authorize product code by
itself.

Implementation may begin only after the project owner / responsible human
reviews and approves the exact two-file planning bundle consisting of this plan
and `M03_PREPARATION_V1_SCHEMA_APPENDIX.md`. The approval protocol and stable
bundle serialization are defined at the end of this plan. Approval authorizes
only the synthetic, local/test configuration preparation described here. It
does not:

- accept M02 or M03;
- begin M04;
- authorize imports, rates, availability, bookings, payments, providers,
  production deployment, real data, or public-claim changes;
- authorize a merge to `main` or a push while the owner's current no-commit and
  no-push instruction remains in effect; or
- extend the CR-0004 authority window.

The current worktree contains the separately validated CR-0004 documentation
transition on top of the committed base above. Because the owner currently
forbids commits and pushes, Task 0 must preserve this exact state as a hashed
external patch/inventory and prove restoration in a disposable local worktree
before implementation. An isolated local worktree may then be used, but it is
explicitly an uncommitted, non-shareable working state rather than a clean Git
history boundary. No reset, history rewrite, commit, push, or merge is part of
this planning task or implied by plan approval.

## Risk verdict and pre-mortem

### Product risk: high

M02 still has zero owner/manager interviews, zero front-desk observations, zero
property baselines, zero LOIs, and zero technical-pilotability reviews. The
configuration model may therefore require material adjustment after fieldwork.

### Engineering risk: medium and bounded

The engineering work is reusable if it remains typed, tenant-scoped,
versioned, configurable, synthetic-only, provider-free, and reversible. Risk
becomes unacceptable if provisional geography, room band, language, channels,
staffing, pricing, provider, or hotel behavior is encoded as product truth.

### Main assumption

Different independent-hotel cohorts share a common configuration structure:
property facts, optional hierarchy, room identity, guest-information facts,
review, and publication. The values, requiredness, order, defaults, and later
operational authority remain field unknowns.

### Evidence available now

- Accepted M01 tenancy, RBAC, RLS, audit, property, session, OpenAPI, and typed
  client foundations.
- Implemented CR-0004 and its synchronized propagation evidence.
- Public secondary research and the provisional PI-01 through PI-14 register.
- No target-hotel field evidence.

### Build next

Build only the deterministic configuration foundation and the tests that make
it safe to revise.

### Delay

Delay imports, room operational condition, rate plans, price/tax calculation,
availability, inventory authority, quotes, holds, reservations, bookings,
payments, AI/voice behavior, messaging, providers, deployment, and all real
hotel data.

## Source precedence

Implementation resolves conflicts in this order:

1. Safety, legal, privacy, tenant isolation, booking integrity, and payment
   integrity.
2. `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`.
3. Approved ADRs.
4. Approved specification supplements.
5. Implemented `CR-0004`.
6. This plan and its companion schema appendix after exact responsible-human
   approval of their stable bundle digest.
7. Focused specifications.
8. Implemented tests and code.
9. Mockups, research notes, and exploratory material.

A conflict stops the affected task. It is not averaged, silently resolved, or
converted into an assumption.

## Inspected repository basis

This plan is based on the actual current contents of:

- root and nested `AGENTS.md` files;
- `docs/00-governance/SOURCE_OF_TRUTH.md`;
- `docs/00-governance/change-requests/CR-0004-assumption-gated-m03-preparation.md`;
- the M02 and M03 milestone contracts;
- `docs/implementation/status.md` and the plan index;
- M02 secondary research and M03 provisional inputs;
- product onboarding requirements and user journeys;
- the domain model, database schema, API, RBAC, error, privacy, security,
  accessibility, testing, migration, and Definition of Done specifications;
- the existing `properties`, `tenancy`, `support`, `audit`, authentication, and
  infrastructure backend modules;
- Alembic revisions `0001` through `0008`;
- the hotel protected shell, property page, workspace provider, shared UI,
  i18n package, OpenAPI artifact, and generated API client;
- current M01 tenancy/RBAC/RLS/audit/migration/OpenAPI/browser tests; and
- the current dependency, toolchain, manifest, and repository state.

## Objective

Create a local/test-only, visibly synthetic property-configuration workspace
that lets authorized hotel users:

1. create and autosave a typed configuration draft;
2. configure property basics and contacts;
3. configure an optional building/wing/floor hierarchy;
4. configure room types, amenities, physical rooms, and inert meal-plan facts;
5. configure inert tax facts, structured policies, and knowledge items;
6. generate a bounded room-number range atomically;
7. submit, request changes, publish, and inspect immutable configuration
   versions; and
8. recover safely from validation, permission, network, and concurrency
   failures.

The backend remains deterministic authority. PostgreSQL owns durable state and
integrity. Routes and React components orchestrate but do not own business
rules.

## Preparation success definition

The preparation candidate is successful only when all of the following are
true:

- every tenant-owned object is organization/property scoped; snapshot facts and
  applicable commands are additionally configuration-version scoped;
- explicit service authorization and forced PostgreSQL RLS together deny
  cross-tenant and unauthorized cross-property access;
- draft mutation, review, publication, supersession, and stale-write behavior
  are deterministic and audited;
- published snapshots are immutable;
- the browser never treats local state, a path ID, a role name, or a hidden
  button as authorization;
- a bulk `101` through `110` command creates exactly ten unique configured room
  records or creates none;
- synthetic fixture provenance is explicit and contains no prohibited domain;
- migration upgrade, downgrade to `0008`, and reapply pass without changing
  accepted M00/M01 data or audit history;
- keyboard, screen-reader, 200% zoom, 360 px, three-theme, reduced-motion,
  offline, conflict, and slow-network evidence passes;
- no route, component, schema, table, fixture, request, or public claim adds a
  prohibited capability; and
- all evidence is recorded under
  `EVID-M03-PREP-SYNTHETIC-CONFIGURATION` without changing M02/M03/M04 status.

Preparation completion is not hotel activation, M03 acceptance, production
readiness, or permission to use real data.

## Exact scope

### Included

- The existing M01 organization/property identity and tenant context.
- A separate immutable configuration-version aggregate.
- Property type as a broad configurable value with `other`, never a selected
  wedge restriction.
- Structured address, landmark, website, reception schedule, check-in/check-out
  local time, IANA timezone, ISO 4217 currency, ordered BCP-47 locales, and
  separately identified code-mix profiles.
- Purpose-bound property contacts using synthetic values only.
- Optional buildings, wings, and floors.
- Room types, bed configuration, capacities, accessibility features,
  amenities, and physical room identity.
- Meal-plan definitions without price or rate behavior.
- Tax definitions without calculation, quotation, rate-plan relation, or
  financial authority.
- Structured policies with explicit `configured`, `unknown`, `not_offered`, and
  `not_configured` states.
- Knowledge items, manual source, locale, reviewer, and revalidation date.
- Draft, in-review, changes-requested, published, and superseded states.
- Server-confirmed autosave, optimistic concurrency, deterministic diff,
  review, publish, audit, and history.
- Manual forms and bounded, idempotent room-range generation.
- Dedicated deterministic synthetic local/CI fixtures.
- Feature-disable, migration rollback, and field-reconciliation evidence.

### Prohibited

- CSV, spreadsheet, archive, document, website, PMS, or other product-data
  import.
- Uploads, object storage, quarantine, scanners, product/import archive
  extraction or parsing, formula handling, or malware fixtures. The bounded
  offline standards-registry maintenance parser below is the sole non-product
  exception and cannot ingest hotel/customer data.
- Rate plans, base prices, discounts, fees, deposits, price calculation,
  quotation, or commercial execution.
- Availability, inventory authority, sellability, room blocks, operational room
  condition, occupancy, allocation, holds, reservations, bookings,
  cancellations, refunds, or payments.
- AI behavior, LLM extraction, web search, telephony, STT, TTS, WhatsApp,
  email/SMS delivery, n8n, or provider adapters.
- Provider selection, credentials, traffic, paid resources, or recurring spend.
- Real or candidate hotel, guest, customer, contact, field, or operational data.
- Staging or production activation and remote preview deployment.
- Public marketing, pricing, customer, pilot, accuracy, readiness, or live-data
  claim changes.
- M02/M03 acceptance, M04 entry, or changes to later critical state machines.

## Boundary interpretations

- `PUBLISHED` means an internally reviewed immutable configuration version. It
  never means `LIVE`, available, sellable, provider-enabled, inventory
  authoritative, released to a customer, or approved for production use.
- A configured room is physical identity only. It has no editable operational
  condition and no availability meaning.
- Meal plans and tax rules are inert facts. No record can carry a room price,
  rate-plan ID, computed amount, payment requirement, or quote result.
- Configuration completion does not require imports, rates, providers, calls,
  bookings, or payment evidence.
- Existing `properties.address` and `properties.contact` JSONB remain M01
  compatibility fields, and the M01 property API remains unchanged throughout
  this bounded lane. Existing `name`, `timezone`, `currency`, `address`,
  `contact`, and silent `Asia/Kolkata`/`INR` create defaults are never cloned
  into, inferred as, projected from, or accepted as M03 configuration facts.
Configuration reads use one explicit M03 version only; they may expose M01
`id`/immutable `code` as routing identity but never merge M01 compatibility
values into configuration. `properties.status='active'` never means
configured, sellable, live, or provider-enabled.
- Existing M01 `PATCH /properties/{id}` remains atomic under its optimistic
  version and continues returning its existing safe error contract; it never
  writes M03. The M03 property-row mutex serializes only concurrent database
  transactions, not semantic coupling, and concurrency tests prove M01 patch
  versus M03 mutation cannot deadlock or partially write either aggregate.
- Provider/integration health and inventory-authority state in provisional
  notes remain deferred. Manual configuration may identify itself as manual,
  but it may not claim real-time freshness.
- The current M00 demo fixture is preserved as accepted history and is not the
  M03 preparation fixture because it contains rates, enquiries, bookings, and
  calls.

## Environment, provider, data, and spend matrix

| Dimension | Plan value | Enforcement |
|---|---|---|
| Backend environments | `local` and `test` only | `M03_SYNTHETIC_CONFIGURATION_ENABLED` defaults false and validation rejects true in staging/production |
| Browser environments | development/test only | `NEXT_PUBLIC_STAYZA_M03_SYNTHETIC_CONFIGURATION_ENABLED` defaults false and cannot enable production UI |
| Property allowlist | exact fixture UUID set, empty by default | `M03_SYNTHETIC_ALLOWED_PROPERTY_IDS`, maximum 16, no wildcard; startup rejects malformed/duplicate/non-local enablement |
| Idempotency integrity | one active plus up to three retained local/test HMAC roots | `M03_IDEMPOTENCY_HMAC_ACTIVE_KEY_ID` and `M03_IDEMPOTENCY_HMAC_KEY_PATHS`; ignored access-restricted files, startup file/ID/material validation, property-scoped forced-RLS verifier check on each request, referenced-key retention, no staging/production enablement |
| CI | deterministic local containers and fixtures | no external provider/network dependency |
| Remote preview | not activated by this plan | requires a separately reviewed environment/deployment contract |
| Provider mode | none | boundary tests reject provider adapter imports/routes/calls |
| Data class | synthetic configuration; modeled as Confidential | fixture manifest and secret/PII scans |
| Real data | prohibited | fixture contract, review, and hard stop |
| Recurring spend | zero | no provider or paid infrastructure dependency |
| Secrets | no new external credential; one internal local/test idempotency HMAC keyring | bootstrap-generated ignored files, no raw key in Git/logs/database, maximum four retained keys |
| Public website | unchanged | prohibited-path and diff review |

## Assumption-to-design traceability

| Input | Preparation treatment | Deferred/revalidation boundary |
|---|---|---|
| `PI-01` | Ownership type is not a system restriction or required field. | Reconcile with the full M02 sample. |
| `PI-02` | No market/wedge-derived 15-50-room band or product branch. The 100-room command cap does not define property size; the separately disclosed 10,001-room per-version sort-position bound is a technical schema limit only. | Re-evaluate technical capacity, performance, and batch UX from property baselines. |
| `PI-03` | Address, timezone, currency, and locale are configurable; no Hyderabad/corridor default. | Reconcile geography after candidate mapping. |
| `PI-04` | Buyer/champion concepts never map automatically to RBAC roles. | Reconcile with buyer/champion interviews. |
| `PI-05` | Each configuration version identifies manual source, version, reviewer, and timestamp. No inventory/rate/payment authority is created. | Exact operational authority belongs to later milestones and each property review. |
| `PI-06` | No channel percentage or default is stored. Channel taxonomy is deferred because no execution workflow is in scope. | Representative baseline after fieldwork. |
| `PI-07` | No calls, conversion, missed-call, capacity, or ROI field/default/claim. | Instrumented baseline only. |
| `PI-08` | Ordered BCP-47 tags and separate code-mix profile IDs; no language is production-enabled. | Recorded/native-reviewed corpus. |
| `PI-09` | No payment fields, screenshot authority, or payment behavior exists. | Payment milestone evidence. |
| `PI-10` | Missing/stale/invalid configuration fails closed; no integration fallback or guessed fact. | Later provider/integration failure tests. |
| `PI-11` | FAQs, guest-information facts, and handoff-purpose contacts may be configured; no read-only availability or WhatsApp execution. | Field frequency and workflow acceptance. |
| `PI-12` | Source remains explicit `manual`; no PMS/channel adapter or integration-health state. | Technical-pilotability review. |
| `PI-13` | No willingness-to-pay, plan, price, ROI, or commercial unit. | Buyer interviews and LOIs. |
| `PI-14` | A dedicated fixture exercises optional hierarchy, but optional nodes stay optional and do not define product validity. | Add/replace fixtures after model reconciliation. |

## Architecture

### Existing foundations retained

- FastAPI modular monolith and thin routers.
- SQLAlchemy/Alembic and PostgreSQL as durable authority.
- `TenantAuthorizer`, database-backed permission strings, explicit repository
  scope, transaction-local tenant context, and forced RLS.
- Existing security-definer append-only audit function and redaction.
- Cookie session, CSRF, request/trace context, and safe error envelope. This
  plan adds explicit configuration-route body/cardinality and request-rate
  limits; it does not falsely assume existing auth/public limiters cover these
  protected routes.
- Deterministic OpenAPI export and generated TypeScript client.
- Next.js protected hotel workspace, shared UI tokens, i18n, and semantic
  controls.

### New module placement

Create `services/backend/src/stayza/configuration/` as an application/domain
module inside the existing monolith. It owns only:

- configuration version lifecycle;
- typed snapshot validation and canonical hashing;
- normalized configuration persistence;
- section authorization orchestration;
- deterministic room-range generation; and
- redacted configuration audit summaries.

It is not a new service, database, queue, worker, provider, or deployment
boundary. Future `rooms`, `rates`, `policies`, availability, and booking modules
must consume a reconciled published snapshot later; they are not implemented
here. If implementation reveals that this placement changes an approved domain
boundary, stop and write an ADR before code continues.

### Deterministic authority

- Pydantic schemas validate request shape and normalize values.
- Pure validation functions enforce cross-section rules.
- Application services own transactions, authorization, transitions,
  idempotency, and audit.
- Repositories always receive organization, property, and configuration-version
  scope.
- PostgreSQL constraints, foreign keys, partial unique indexes, RLS, and
  immutability triggers enforce durable invariants.
- React displays server state and preserves unsaved user input; it never owns
  publication, permission, version, or completeness truth.

## Additive data model

Alembic revision `0009_property_configuration_foundation.py` adds the complete
preparation schema in one reviewable, reversible revision. Every tenant-owned
table carries `organization_id`, `property_id`, and where applicable
`configuration_version_id`. Every versioned-to-versioned relationship binds
organization, property, and version. A snapshot-to-stable-identity relationship
instead binds organization, property, and the stable identity ID. Scope rows
and nullable-version command rows follow their explicitly frozen keys in the
companion schema appendix.

### `property_configuration_versions`

- `id`, `organization_id`, `property_id`;
- `revision_number` unique per property;
- `schema_version` constrained to `stayza.property-configuration.v1`;
- `data_mode` constrained to `synthetic`;
- `source_mode` constrained to `manual`;
- `status`: `DRAFT`, `IN_REVIEW`, `CHANGES_REQUESTED`, `PUBLISHED`,
  `SUPERSEDED`, or `ABANDONED`;
- optimistic row `version`;
- optional `based_on_version_id` in the same organization/property;
- `content_sha256` of a canonical normalized snapshot;
- no scheduled/effective activation fields in this bounded lane; publication is
  an immediate internal configuration-state transition only;
- creator/editor/reviewer/publisher IDs and timestamps;
- review note summary, standard timestamps; and
- unique/partial indexes for one open revision and one current published
  revision per property.

Runtime deletion of revision headers is forbidden. Published/superseded/abandoned
content, metadata other than protected supersession fields, and all child rows
are immutable. The only permitted published-header mutation is the
service-controlled `PUBLISHED -> SUPERSEDED` status/timestamp transition inside
the same transaction that publishes its successor.

### Stable physical identity and synthetic scope

Add `property_building_identities`, `property_wing_identities`,
`property_floor_identities`, `property_room_type_identities`, and
`property_room_identities`. Each has `id`, `organization_id`, `property_id`, and
`created_at`, contains no descriptive/configuration fact, and has no runtime
delete API. Versioned snapshot rows reference these stable tenant/property-
bound identities. Creating a draft entity creates its identity and snapshot
atomically; cloning retains identity; removing it from a draft removes only its
snapshot. A stable identity is never reassigned or reused for a different
concept; orphaned preparation identities remain dormant and may gain explicit
retirement only in a later reviewed inventory identity contract. Room number, type, and hierarchy remain versioned attributes. Later
inventory/allocation work must reference stable identities, never a snapshot
row or display label. Amenity, policy, knowledge, contact, meal, and tax
`logical_id`s remain snapshot lineage only unless a later ADR adds a registry.

Add `property_configuration_scopes` with tenant-consistent primary/foreign
scope `(property_id, organization_id)`, `data_mode='synthetic'`, non-null
`fixture_id`, a 32-byte fixture-manifest digest, and timestamps. It has no HTTP
write API; the guarded seed command is its only writer and the app runtime gets
read access only. The current published configuration is resolved exclusively
through the M03 tenant/property-scoped partial unique index; no pointer or
projection is added to `properties` in this preparation lane.

### `property_configuration_commands`

- exact organization/property/purpose scope plus nullable version scope;
- command purpose;
- key ID, non-secret key-material verifier, keyed idempotency hash, request
  fingerprint, result version/status, and timestamps;
- unique scoped idempotency key; and
- no raw key, contact value, complete snapshot, or confidential response body.

Draft creation uses a separate unique constraint on
`(organization_id, property_id, purpose, key_hash)`; version commands use
`(organization_id, property_id, configuration_version_id, purpose, key_hash)`
with `configuration_version_id IS NOT NULL`. This avoids PostgreSQL nullable-
unique ambiguity. It protects draft creation, every singleton/batch section mutation,
bulk generation, and lifecycle commands from lost-response retries. Same key +
same canonical fingerprint replays the stored safe result; same key + different
fingerprint returns `IDEMPOTENCY_CONFLICT`; command and domain writes commit or
  roll back with the redacted audit event in one transaction. Stored safe result
  fields are limited to HTTP/result status, resource/version IDs, revision,
  aggregate version, and command completion state—never DTO values.

Every replay is re-authorized. `key_hash` is HMAC-SHA-256 over key ID, actor,
organization/property/version/purpose scope, and the raw `Idempotency-Key`; it
excludes expected version/body so one raw key always reaches one unique row.
`request_fingerprint` is a separate HMAC-SHA-256 over key ID plus canonical
expected-version/body and is compared after unique-key lookup. Both use the
existing secret-bound fingerprint pattern; raw keys and bodies are never stored.
The local/test keyring contains one active and at most three retained 32-byte
roots. New commands use the active key; replay lookup computes candidates under
every retained key. Each command stores key_id plus a domain-separated
non-secret key_verifier. Process startup validates only file/ID/material shape;
it has no tenant principal and receives no RLS bypass. After normal property
authorization, both limiters, and fixture-scope verification, every request
checks that property's referenced key IDs/verifiers under the normal forced-RLS
context before command/content access. Missing, changed, or ambiguous material
fails with the generic 503. Retired material remains configured until privileged
cleanup removes every referencing command; key IDs match
`^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$` and are never reused with new material. The
companion appendix freezes exact inputs, settings, key-file bounds, and rotation
tests.

Mutation lock order is fixed for every path: existing M01 property row as
aggregate mutex, command row, version headers in revision order, stable
identities by UUID, then affected snapshot rows by lexicographic table/UUID.
Rows are only locked during this phase. After validation, inserts apply
parent-first, updates in stable order, and deletes child/link-first then parent
so RESTRICT foreign keys are respected without a cascade. A same-batch parent
delete is accepted only when every dependant delete is explicit and the final
graph is valid. The scope row remains SELECT-only. Stale-version checks
occur after the aggregate lock. Same-key races, different-key races, lost
responses, permission-revoked replay, lock timeout/deadlock, and audit failure
must prove zero partial mutation and exactly-once aggregate version increment.

### Typed snapshot tables

All versioned entity rows have a snapshot-row UUID. Physical/hierarchy rows use
the stable identity registry above; other repeatable rows use a stable
snapshot-lineage `logical_id` for comparison across versions.

- `property_configuration_basics`: display name, broad property type/custom
  label, structured address, landmark, city/state/postal/country, website,
  check-in/out local times, timezone, currency, and primary locale.
- `property_configuration_reception_periods`: weekday, order, closed/24-hour
  state, open/close local time, and next-day close flag.
- `property_configuration_contacts`: purpose, label, optional synthetic name,
  channel, normalized synthetic value, schedule note, priority, and fact state.
- `property_configuration_languages`: ordered BCP-47 tag; the single lowest
  order row is primary, so no duplicate primary field exists.
- `property_configuration_code_mix_profiles`: logical ID, normalized code,
  label, ordered member BCP-47 tags, evaluation state (`untested`,
  `evaluation_pending`, or `synthetic_tested`), and order. Language rows
  may reference a same-version profile through a composite foreign key.
- `property_configuration_buildings`: stable identity ID, normalized name/code, order.
- `property_configuration_wings`: stable identity ID, same-version building reference,
  normalized name/code, order.
- `property_configuration_floors`: stable identity ID, optional same-version building
  and wing references, normalized label/number, order.
- `property_configuration_room_types`: stable identity ID, name, description,
  base/max occupancy fields, size/unit, smoking fact state, accessibility
  summary, and order.
- `property_configuration_room_type_beds`: same-version room-type reference,
  bed kind, count, and order.
- `property_configuration_rooms`: stable identity ID, canonical room number, same-version
  room-type reference, optional same-version building/wing/floor references,
  notes, and fact state only.
- `property_configuration_amenities`: logical ID, stable code, name, category,
  fact state, and order.
- `property_configuration_room_type_amenities`: same-version room-type and
  amenity relationship.
- `property_configuration_room_amenities`: optional same-version room-specific
  amenity/accessibility relationship.
- `property_configuration_meal_plans`: logical ID, code, name, description,
  fact state, and no money columns.
- `property_configuration_tax_rules`: logical ID, code/name, fact state,
  nullable `inclusive`/`exclusive` mode required only when `configured`,
  optional basis points, effective range, and no
  calculation result or rate-plan relation.
- `property_configuration_policies`: logical ID, category/key, fact state,
  typed value discriminator with exactly one compatible value column,
  guest-facing text, approval/escalation flags, locale, effective range, and
  order.
- `property_configuration_knowledge_items`: logical ID, category, title,
  guest-facing answer, locale, `source_mode='manual'`, owner/reviewer IDs,
  reviewed/revalidate dates, fact state, and order. The caller supplies both
  IDs under `policies.edit`; they are versioned knowledge-governance facts, not
  the command actor. The server validates active same-organization membership
  at write and submit/publish, includes them in the canonical snapshot, exposes
  them only to edit/review/publish callers, and gives `policies.view` only
  assignment booleans plus the review/revalidation dates.

Variable ordered values may use PostgreSQL arrays only when a relational child
table would not add an integrity boundary. Arbitrary unvalidated JSONB is not a
configuration escape hatch.

### Durable constraints

- Exactly one basics row per configuration version.
- Unique normalized BCP-47 tag and order per version; order zero is the primary
  locale and equals the basics locale projection.
- Unique normalized building code and name per version; wing code/name within
  its parent building; floor normalized identity within the full nullable
  building/wing hierarchy; and room-type normalized name per version.
- Unique amenity, meal-plan, tax, policy, knowledge, and code-mix codes/keys in
  their documented version/locale/effective identity.
- Unique canonical room number per property/configuration version.
- One snapshot row per stable building/wing/floor/room-type/room identity and
  version; unique logical ID per remaining lineage entity kind/version.
- Same-version/same-property foreign keys for every hierarchy, room type,
  amenity, and version relationship.
- Composite ancestry constraints require a wing to belong to its building, a
  floor to belong to its supplied building/wing path, and a room's supplied
  building/wing/floor path to be coherent; substitution rejects the complete
  transaction.
- Optional building/wing/floor; no fixture-driven mandatory hierarchy.
- Positive capacities and counts; max values cannot be lower than base values.
- Non-reversed effective/revalidation ranges.
- Exactly one primary locale when languages exist, derived from order rather
  than a second boolean truth.
- `unknown`, `not_offered`, `not_configured`, and `configured` remain distinct.
- Child insert/update/delete only when the parent is `DRAFT` or
  `CHANGES_REQUESTED`.
- Legal lifecycle transitions only.
- Atomic old-published to `SUPERSEDED` plus new-version to `PUBLISHED`.
- No columns or relations for rates, prices, operational condition,
  availability, reservations, payments, providers, imports, or uploads.

### Frozen v1 value, requiredness, and deletion contract

Preparation publication validates structure, not market completeness. It
requires one valid basics row and at least one ordered language; every other
section is optional, but any present row/reference must be valid. UI state is
only `empty`, `started`, or `valid`; no percentage, hotel-readiness score, or
field-evidence-derived requiredness exists.

Exact closed values:

| Domain | v1 values |
|---|---|
| Property type | `hotel`, `resort`, `guest_house`, `hostel`, `serviced_apartment`, `homestay`, `other`; `other` requires a custom label |
| Fact state | `not_configured`, `unknown`, `not_offered`, `configured` |
| Contact purpose | `front_desk`, `reservations`, `manager_on_duty`, `emergency`, `billing`, `other` |
| Contact channel | `phone`, `email`, `whatsapp`, `other`; this is inert contact metadata, not messaging activation |
| Reception period | `closed`, `open_interval`, `open_24_hours` |
| Smoking fact | `not_configured`, `unknown`, `non_smoking`, `smoking_allowed`, `mixed` |
| Size unit | `sqm`, `sqft` |
| Bed kind | `single`, `double`, `queen`, `king`, `twin`, `bunk`, `sofa_bed`, `futon`, `other` |
| Amenity category | `room`, `bathroom`, `accessibility`, `connectivity`, `food_beverage`, `parking_transport`, `safety`, `property`, `other` |
| Tax mode | nullable `inclusive` or `exclusive`; required only when fact state is `configured`; still no calculator/quote authority |
| Code-mix evaluation | `untested`, `evaluation_pending`, `synthetic_tested`; none activates a production language |
| Policy category | `check_in`, `check_out`, `cancellation`, `no_show`, `child`, `extra_bed`, `identity`, `parking`, `accessibility`, `smoking`, `pet`, `early_check_in`, `late_check_out`, `deposit`, `other` |
| Policy value type | `text`, `boolean`, `integer`, `local_time`, `duration_minutes`, `date`; exactly one compatible typed column |
| Knowledge category | `directions`, `transport`, `dining`, `wifi`, `parking`, `landmark`, `emergency`, `invoice`, `faq`, `other` |

Field boundaries: normalized display names/labels are 1-160 characters; stable
ASCII codes 1-64; short address/landmark/schedule fields at most 240; website at
most 2,048 and restricted to `https`/`.invalid` in the fixture; postal value at
most 32; descriptions, guest-facing answers, and policy text at most 4,000;
internal notes at most 500; review/change reason at most 1,000. Counts and
occupancy are positive integers with schema maxima of 100, bed counts max 20,
sort order 0-10,000, basis points 0-10,000, and fixed-decimal physical size
greater than zero and at most 100,000.00. Exact per-field nullability is pinned
in `docs/implementation/plans/M03_PREPARATION_V1_SCHEMA_APPENDIX.md` and golden
OpenAPI examples; optional text uses
`null`, never ambiguous empty strings.

Manual room numbers are 1-64 characters, preserve NFC display text, but uniqueness uses NFKC,
collapsed whitespace, and casefold. Bulk prefix/suffix are optional ASCII
letters/numbers/hyphens up to 16 characters, range endpoints are integers
0-999999, padding is 1-6, and the inclusive result must be 1-100 rooms. The
server generates `prefix + zero-padded number + suffix`, previews the exact
canonical results through the protected non-mutating preview endpoint, and
rejects any collision atomically. For commit, after the property/version locks
and expected-version check, generated rooms are processed in ascending numeric
range order and receive the lowest currently unused `sort_order` values from
0-10,000. Insufficient free values rejects the whole command; no room identity,
snapshot, command, or audit row is written. The 10,001 available room sort
positions are a technical schema bound, not a hotel-size or market assumption.

Tenant/property parents and stable identity foreign keys use `ON DELETE
RESTRICT`. Snapshot/relationship deletion is explicitly ordered by the service;
no database cascade may erase another entity/version. Runtime grants/triggers
forbid revision/identity deletion. Only the privileged local/test fixture
cleanup and migration downgrade may remove the coherent preparation graph in
dependency order while preserving the append-only audit relation.

### RLS and grants

- Enable and force RLS on every new tenant-owned table.
- Reuse the proven transaction-local user/organization/property context and add
  an application-audience predicate to every new policy. Service RBAC plus
  forced RLS together deny unauthorized scope; M01's deliberate organization-
  wide owner context remains distinct from a property-scoped manager context.
- Deny absent, malformed, wrong-audience, wrong-organization, and unauthorized
  wrong-property context, including a matching organization/property under a
  support/admin audience.
- New-table `USING` and `WITH CHECK` predicates require
  `app.audience='app'`, non-empty user/organization/property context, exact row
  organization/property equality, and a fixed-search-path security-definer
  `has_active_property_permission(user, organization, property,
  'property.view')` resolver result. The resolver verifies active membership
  and the exact property assignment (or approved organization-wide owner
  scope), so manually setting a same-organization foreign property context is
  still denied by the normal runtime role.
  `admin`, `support`, `voice`, and `internal` receive no M03 policy. The guarded
  local/test seed is outside the app runtime path; RLS is defense in depth and
  never replaces service permission checks.
- Grant the runtime role only the operations needed for draft commands and
  reads; triggers/RLS prevent mutation of immutable versions.
- Extend the exact database privilege/routine allowlist in
  `services/backend/src/stayza/infrastructure/database.py` with every reviewed
  M03 relation privilege and the exact
  `has_active_property_permission(uuid, uuid, uuid, text)` routine signature.
  Bootstrap must still reject any unlisted relation, routine, owner, or extra
  grant; widening the generic allowlist is forbidden.
- Migration owner/superuser success is not RLS evidence. Tests use the normal
  runtime role.

## Configuration lifecycle

```text
no version -> DRAFT
DRAFT -> IN_REVIEW
IN_REVIEW -> CHANGES_REQUESTED
CHANGES_REQUESTED -> IN_REVIEW
DRAFT or CHANGES_REQUESTED -> ABANDONED
IN_REVIEW -> PUBLISHED
previous PUBLISHED -> SUPERSEDED (same publication transaction)
PUBLISHED -> new DRAFT cloned from published (new revision)
```

Rules:

- One open draft/review version per property; `ABANDONED` is closed and
  immutable.
- Published, superseded, and abandoned versions are immutable.
- Draft creation is idempotent and starts from the current published snapshot
  or an empty typed template.
- Aggregate draft create/clone requires the complete create permission set in
  the action matrix, so cloning cannot copy or disclose a section the caller is
  unauthorized to read/edit.
- Autosave sends the expected aggregate optimistic version plus a scoped
  idempotency key. Basics uses one typed singleton replacement; all other
  sections use atomic typed upsert/delete delta batches and never delete rows
  merely because they are omitted. The client uses one aggregate-wide save
  queue, not parallel per-section saves.
- An in-review version is read-only.
- Submit runs bounded configuration validation only. Missing rates, imports,
  providers, availability, bookings, payments, and activation evidence cannot
  block this preparation submission.
- Request changes records a redacted reason and reopens the same version as
  `CHANGES_REQUESTED`.
- Publish requires explicit confirmation and `configuration.publish`. Only
  `ORG_OWNER` receives that permission by default; services authorize the
  permission string and never a role name. Publication never triggers a
  provider, job, notification, availability cache, public claim, or go-live
  state.
- A stale row version returns `VERSION_CONFLICT` without partial mutation.
- An illegal lifecycle command returns `CONFIGURATION_STATE_CONFLICT` (`409`).
- Editors with the complete `property.edit + rooms.manage + policies.edit`
  aggregate edit set may submit; requesting
  changes requires `configuration.review`; publication requires
  `configuration.publish`. Every lifecycle body includes `expected_version`.
- A draft may be abandoned only through a separately audited, idempotent reset
  command while no review is active. It creates no published mutation and
  preserves the revision/audit record as an abandoned immutable version.

## Permission contract

Add the exact permissions already anticipated by the RBAC specification plus
two narrow lifecycle permissions:

- `rooms.view`
- `rooms.manage`
- `policies.view`
- `policies.edit`
- `configuration.review`
- `configuration.publish`

### Action matrix

| Action | Required permission |
|---|---|
| View configuration summary/basics | `property.view` |
| Create/clone aggregate draft | `property.edit` + `rooms.manage` + `policies.edit` |
| Edit basics, contacts, timezone, currency, locale | `property.edit` |
| View hierarchy, room types, amenities, rooms | `rooms.view` |
| Edit hierarchy, room types, amenities, rooms; run bulk generation | `rooms.manage` |
| View meal plans, tax facts, policies, knowledge | `policies.view` |
| Edit meal plans, tax facts, policies, knowledge | `policies.edit` |
| Submit for review | `property.edit` + `rooms.manage` + `policies.edit` |
| Request changes | `configuration.review` |
| Abandon an open draft or changes-requested revision | `property.edit` + `rooms.manage` + `policies.edit` |
| Publish configuration facts | `configuration.publish` |
| View full immutable audit history | `audit.view` |

Every request also requires `property.view` for non-enumerating visibility.
The backend returns `allowed_actions`; the browser does not infer permission
from role names.

### Default role bundles after migration

- `ORG_OWNER`: all six new permissions.
- `PROPERTY_MANAGER`: `rooms.view`, `rooms.manage`, `policies.view`,
  `policies.edit`, and `configuration.review`; no publish by default.
- `FRONT_DESK_AGENT`: `rooms.view` and `policies.view`; published read-only
  content only.
- `STAYZA_SUPPORT` and `STAYZA_ADMIN`: no implicit tenant permission.

Expected catalog after migration: 24 permissions, 5 roles, and 44 default
role-permission mappings. Tests must derive/verify the catalog, not rely on an
unreviewed stale count.

Support does not receive a new delegable permission in this preparation lane.
Any future support access requires an explicit, separately reviewed read-only
allowlist change and the existing exact property/time/reason grant boundary.

## Audit contract

Write append-only redacted events for:

- `configuration.draft.created`;
- `configuration.section.saved`;
- `configuration.rooms.generated`;
- `configuration.submitted`;
- `configuration.changes_requested`;
- `configuration.published`;
- `configuration.version.conflict`; and
- `configuration.state.conflict`; and
- `configuration.draft.abandoned`.

These are security/administrative audit action names, not transactional domain
events. This plan adds no outbox publisher and does not change the event
catalog. Authorization denial retains the existing `tenant.access.denied`
action with safe configuration operation/resource context rather than adding a
duplicate configuration-specific denial record.

Safe audit summaries contain resource IDs, revision number, optimistic version,
changed section names, entity counts, lifecycle state, permission, and content
digest. They never contain contact values, full addresses, policy text,
knowledge answers, notes, raw snapshots, idempotency keys, secrets, or future
real PII.

## API contract

All resources remain nested under an already authorized property so scope is
established before a version lookup.

### Summary and history

- `GET /api/v1/properties/{property_id}/configuration`
- `GET /api/v1/properties/{property_id}/configuration/versions`
- `GET /api/v1/properties/{property_id}/configuration/versions/{version_id}`
- `GET /api/v1/properties/{property_id}/configuration/versions/{version_id}/sections/basics`
- `GET /api/v1/properties/{property_id}/configuration/versions/{version_id}/collections/{collection}`

The summary returns current draft/published metadata, structural state
(`empty`, `started`, or `valid`), validation summary, `synthetic: true`, and
server-computed `allowed_actions` without inventing a completion percentage or
leaking sections the caller cannot view.

Every read has an explicit projection:

- callers with `property.view` see the published basics projection plus contact
  purpose/channel/state and the deterministic masked synthetic value; they see
  no draft/open-version existence;
- `rooms.view` adds published hierarchy/room sections;
- `policies.view` adds published guest-information sections;
- draft/review metadata and content require the applicable edit/review
  permissions and never appear to front-desk-only callers;
- version-list responses expose only permitted version metadata and use opaque
  cursor pagination; and
- raw audit events remain outside these endpoints and require `audit.view`.

`GET .../versions/{version_id}` returns only authorized version metadata and a
sorted closed-name list of sections the caller may fetch. It returns no section
values or counts. Basics uses its singleton endpoint; every collection remains
behind its bounded paginated endpoint, so repeated preparation batches cannot
create an unbounded version response.

All configuration responses use `Cache-Control: private, no-store`. Contact
viewers without edit/review authority receive purpose/channel/state and a
masked synthetic value only. Validation/conflict responses contain stable code,
field path, limit, and current aggregate version—not rejected values or either
snapshot. Idempotency replay returns safe IDs/status/version, then the client
re-fetches its authorized DTO. Omitted sections expose neither values, counts,
digests, draft existence, nor foreign cursors.

Add
`GET /api/v1/properties/{property_id}/configuration/versions/{version_id}/diff`
for a server-deterministic, permission-projected field diff against the base or
current published version. It returns stable logical paths and redacted
before/after presence/change markers; contact/address/policy/knowledge values
are returned only to callers authorized for that section and never enter logs.

### Draft and section commands

- `POST /api/v1/properties/{property_id}/configuration/drafts`
- `PUT /api/v1/properties/{property_id}/configuration/versions/{version_id}/sections/basics`
- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/sections/structure/commands`
- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/sections/rooms/commands`
- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/sections/guest-information/commands`
- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/room-generation-preview`
- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/room-generation-commands`

Basics is a complete typed singleton replacement. Other section requests are
typed batches with a mutation-budget cap of 100 and `expected_version`. Every
ordinary operation has weight one. Every code-mix-profile upsert/delete has a
conservative weight of 41, covering one parent, removal of up to 20 old members,
and insertion/update of up to 20 new members—including old children absent from
the request. Each profile contains exactly 2-20 distinct, same-version language
members with contiguous order. The entity-kind weight is rejected before locks
or writes. Aggregate validation runs over durable server state, not only the
browser page. Every section request also requires `Idempotency-Key`; a response-
loss retry replays the original safe result rather than becoming a false version
conflict.
Bulk generation accepts a start/end numeric range, optional prefix/suffix,
target room type/hierarchy IDs, and an expected version. It is capped at 100
new rooms per command for transaction/request safety, not property-size policy;
multiple reviewed commands may be used. Duplicate/collision/foreign-reference
or free-sort-position exhaustion rejects the entire command. The preview route
is a protected, non-mutating `POST` because configuration values do not enter a
query string. It requires the normal session, CSRF token, both limiter stages,
fixture boundary, `rooms.manage`, and current `expected_version`, but no
`Idempotency-Key`. It returns at most 100 generated display room numbers with
their proposed deterministic sort positions and the observed aggregate version;
it allocates no identity, command, audit, or snapshot row. Preview and commit
call the same pure number/collision/allocation function over the normalized
request plus explicit existing-number/order sets. Preview runs in one read-only
repeatable-read transaction and counts in the bulk-operation limiter class at
both stages. Commit revalidates every input and allocation under the aggregate
lock; an intervening save produces `VERSION_CONFLICT`, so a preview never
reserves capacity or guarantees a later commit.

`collection` is an allowlisted enum for reception periods, contacts, languages,
code-mix profiles, buildings, wings, floors, room types, room-type beds, rooms,
amenities, room/room-type amenity links, meal plans, tax facts, policies, and
knowledge items. Responses are discriminated typed pages, never arbitrary
table access.

Technical abuse limits are not market assumptions: mutation bodies are capped
at 256 KiB before JSON parsing; each batch and room-generation command is capped
at 100 mutation-budget units; a code-mix profile operation conservatively weighs
41 and every other direct operation weighs one; text fields use schema-specific
lengths no greater than
4,000 characters; collection pages default to 50/max 100; version/history and
diff pages default to 20/max 100. Cursors are opaque and bound to tenant,
property, version, collection, sort key, and stable ID. Exceeding a limit or
reusing a foreign cursor fails without mutation or disclosure. Repeated reviewed
batches support collections beyond one request up to the frozen 0-10,000 sort
position bound; that technical safety bound is not a market, wedge, or target-
hotel-size assumption.

Request processing uses one fail-closed two-stage order. The transport/body
guard reads at most 256 KiB plus one byte and rejects an over-limit body with the
same generic shape before JSON parsing or tenant lookup. The service then
authenticates the app session/audience and enforces CSRF for mutations and the
room-generation preview `POST`. Before any property resolution, it consumes a
coarse limiter keyed only by authenticated principal, operation class, and
trusted network identifier; this bounds random property probes and denial-audit
amplification without putting an unverified tenant/property ID in a limiter key.
It next performs non-enumerating property access authorization, consumes the
authorized property-scoped configuration limiter, and verifies the environment
guard, exact allowlist entry, and the manifest-bound synthetic scope row. The
scope row is the only M03 boundary table a non-fixture probe may touch; such a
probe never reaches version, command, identity, snapshot, diff, or content
tables.

For fixed endpoints, action authorization then uses the frozen static permission
set. A section batch performs only a bounded shallow envelope/discriminant decode
and authorizes the union of its closed entity-kind permissions before full typed
validation. Submit and abandon require the complete aggregate edit set, so they
do not need a draft-content lookup to determine authorization. Only then does
the service fully parse/validate the bounded body and execute the idempotent
transaction. The room-generation preview follows the same boundary and full
typed validation, then uses one forced-RLS, read-only repeatable-read transaction
to reauthorize, check the current aggregate version/references, and run the
shared pure preview function; it never enters the mutation/idempotency/lock/audit
path. Reads follow both limiter stages, authorization, and fixture checks before
querying permission-projected configuration state. If either limiter is
unavailable, every configuration request fails closed with the same generic 503
before a configuration lookup or denial-audit write. Tests cover coarse and
property limiter exhaustion/outage, random property probes, malformed batches,
all denial stages, and bounded audit counts.

The coarse principal/network stage permits 120 reads/minute, 60 section
saves/minute, 20 lifecycle/draft commands per 5 minutes, and 20 bulk commands
per 10 minutes. The second authorized-property stage is keyed by user,
organization, property, operation class, and trusted network identifier and
permits 60 reads/minute, 30 section saves/minute, 10 lifecycle/draft commands
per 5 minutes, and 10 bulk commands per 10 minutes. Both use exact fixed windows
with injected clocks; neither replaces existing auth/public limiters. Exceeding
body/cardinality or
rate limits creates no mutation and exposes no cross-tenant existence. The
pre-parse byte cap returns existing `REQUEST_REJECTED` (`400`), typed
cardinality/field limits return `VALIDATION_ERROR` (`422`), and rate exhaustion
returns existing `RATE_LIMITED` (`429`) with bounded `Retry-After`.

If Redis/limiter state is unavailable, every configuration request fails closed
with new
`SERVICE_TEMPORARILY_UNAVAILABLE` (`503`, retryable, generic message) and no
domain/audit/command write.
Injected outage tests cover both limiter stages, fixed timeout, no mutation, no
existence leak, no denial-audit amplification, and no raw dimension in logs.

### Lifecycle commands

- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/submit`
- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/request-changes`
- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/publish`
- `POST /api/v1/properties/{property_id}/configuration/versions/{version_id}/abandon`

Draft creation, section saves, room-generation commit, and lifecycle commands
require an `Idempotency-Key`. Protected mutations and the non-mutating room
preview `POST` require CSRF. The preview never accepts an idempotency key. All
operations declare auth mode, tenant scope, permission strings, idempotency,
and stable safe errors in `openapi_contract.py`.

Use existing stable errors wherever possible:

- `VALIDATION_ERROR` (`422`);
- `VERSION_CONFLICT` (`409`);
- `IDEMPOTENCY_CONFLICT` (`409`);
- `RESOURCE_NOT_FOUND` (`404`); and
- `PERMISSION_DENIED` (`403`).

Add only `CONFIGURATION_STATE_CONFLICT` (`409`) for a visible resource whose
lifecycle disallows the command and `SERVICE_TEMPORARILY_UNAVAILABLE` (`503`)
for a fail-closed infrastructure dependency outage. Neither code names Redis
or leaks tenant/resource state. Generate OpenAPI and the TypeScript client;
never hand-edit generated artifacts.

## Hotel web contract

### Routes

- `/properties` remains the permitted-property entry page.
- `/properties/[propertyId]/configuration`
- `/properties/[propertyId]/configuration/basics`
- `/properties/[propertyId]/configuration/structure`
- `/properties/[propertyId]/configuration/rooms`
- `/properties/[propertyId]/configuration/guest-information`
- `/properties/[propertyId]/configuration/review`
- `/properties/[propertyId]/configuration/history`

Each route requires an explicit path property and re-fetches server authority.
An empty `All properties` selector or stale browser selection is never
authority. On nested routes the visible selector is synchronized to and locked
to the authorized path property; switching properties navigates only after
  dirty-state confirmation. Every screen carries a persistent “Synthetic
  configuration preparation - not a live hotel” banner.

### Section UX

- **Basics:** typed property/address/contact/timezone/currency/locale inputs.
- **Structure:** optional building/wing/floor editor with relationship checks.
- **Rooms:** room types, beds, capacities, amenities, physical rooms, and room
  range preview/generation; no operational status.
- **Guest information:** inert meal-plan/tax facts, structured policies, and
  knowledge; explicit fact states.
- **Review:** deterministic server diff, validation summary, submit, request
  changes, and `configuration.publish`-gated confirmation; only `ORG_OWNER`
  receives that permission by default.
- **History:** immutable version metadata and permission-filtered paginated diffs
  only by default. A separate audit panel is rendered only with `audit.view`
  through the existing audited endpoint; it never merges raw audit access into
  ordinary configuration history.

### Autosave

- Keep unsaved values in component memory only; never persist configuration in
  localStorage or sessionStorage.
- Debounce valid edits by 900 ms and provide a visible `Save now` fallback.
- Allow one in-flight save for the entire configuration aggregate. Coalesce
  only multiple unsent edits to the same singleton/entity key into the newest
  delta; preserve distinct keys, explicit deletes, and section order so omitted
  rows are never lost and the shared aggregate version cannot self-conflict.
- Abort and ignore old responses when property/section/version changes.
- Replace authoritative browser state only with a successful server response.
- Announce saving/saved through a restrained polite live region.
- On failure, preserve input, state “Not saved”, offer retry, and warn before
  dirty navigation/close.
- On `VERSION_CONFLICT`, stop autosave, fetch latest, preserve both copies,
  present a keyboard-accessible field diff, and require explicit review before
  reapply. Never last-write-win automatically.

### Accessibility and resilience

- Native semantic controls by default.
- Persistent labels, instructions, and linked field errors.
- Focused error summary linking to invalid fields.
- Ordered step navigation with text/icon state and `aria-current`.
- Visible keyboard focus and correct dialog focus restoration/Escape behavior.
- Status is never color-only.
- 44 px touch targets where controls permit.
- 360 px layout, 200% zoom/reflow, long labels, slow network, offline recovery,
  reduced motion, and all three themes.
- No animation/3D dependency is added to this operational workflow.

## Synthetic fixture contract

Create `packages/test-data/m03-synthetic-property-configuration.v1.json` with:

- `schema_version: stayza.property-configuration.fixture.v1`;
- `synthetic: true` and a non-customer disclaimer;
- one plainly fictional organization/property using `example.invalid` and
  reserved fictional contact values, including a deliberately non-routable
  synthetic phone sentinel accepted only when `data_mode=synthetic`;
- optional building/wing/floor examples without making them mandatory;
- room types and a `101` through `110` range of exactly ten rooms;
- amenities, inert meal plans/tax facts, policies, knowledge, locales, and
  code-mix profile examples;
- manual source and review/revalidation metadata; and
- no rate, price, fee, availability, booking, reservation, payment, provider,
  guest, enquiry, call, import, upload, or live-data keys.

Negative cross-tenant, duplicate, stale, invalid, and missing cases are built
inside tests rather than stored as seedable valid data.

A local-only seed script may load this fixture when both the backend and browser
M03 flags are explicitly enabled. It refuses non-local/test environments,
remains idempotent, stores no secret, and is invoked only through an explicit
platform command. Its privileged local/test cleanup mode may delete only the
transitively manifest-owned M03 graph, including server-generated command,
identity, snapshot, and version UUIDs, after disabling the feature. The static
manifest binds the exact organization/property root, fixture ID, and scope
digest; it does not pretend to enumerate later runtime-generated IDs. Cleanup
loads the complete graph and requires every row's tenant/property plus
version/identity/command ancestry to resolve to that root, otherwise it stops
without deleting anything. Version headers are deleted
newest/referencing-first in descending revision/id order after proving the
based_on_version_id chain is acyclic, so RESTRICT never blocks a referenced-base
cleanup; tests cover a published-version-to-clone chain. It is not a runtime
API, cannot run in staging/production, and preserves immutable audit events. It
does not alter the accepted M00 fixture.

All M03 routes additionally require the current property ID in the exact
environment allowlist and a matching `property_configuration_scopes` row with
the reviewed fixture manifest digest. An enabled flag is insufficient: a non-
fixture property is denied before any configuration lookup or write with the
same unavailable/not-found shape. The seed refuses a property absent from the
versioned fixture manifest; no API/UI can opt a property in. The seed reuses the
deterministic existing M01 primary local fixture organization, property, users,
memberships, membership-role rows, and assignments exactly as read-only tenant
anchors; it does not insert, update, delete, or reinterpret any M01 row. It adds
only the manifest-bound M03 scope/configuration graph for that existing fixture
property. Because append-only audit events hold `RESTRICT` foreign
keys to their fixture organization/property, privileged cleanup removes only
the manifest-owned M03 configuration/scope/identity/command graph. It preserves
the existing M01 fixture organization, property, memberships, membership-role
rows, users, and append-only audit as durable synthetic test/audit anchors; the
seed remains idempotent against those preserved rows. Runtime access stays
disabled when the guards are false.

### Deterministic enabled-path test runner

Add root command `pnpm test:m03:preparation`, owned by `scripts/platform.mjs`.
It bootstraps the existing local stack, sets a fixed manifest property UUID in
`M03_SYNTHETIC_ALLOWED_PROPERTY_IDS`, seeds the dedicated fixture, starts the
API with backend guard enabled and hotel web with the public build-time guard
enabled, runs focused PostgreSQL integration plus both M03 Playwright suites,
then disables the guards and runs privileged fixture cleanup in a `finally`
block. `playwright.config.ts` injects these server variables only when the
dedicated runner sets `STAYZA_E2E_M03_PREPARATION=true`; ordinary E2E remains
disabled. Unit tests inject Settings directly. Missing seed/flags or a non-
fixture property must make enabled-path tests fail, not skip silently.

## Security, privacy, and abuse cases

- Configuration is treated as Confidential even while values are synthetic.
- This is a governed local/test-only prohibition, not a claim that software can
  recognize every real-world string. Fixtures and repository examples use only
  reserved deterministic values; validators enforce formats, reserved domains,
  and fixture provenance where technically possible. If real hotel, candidate,
  guest, or personal data is discovered, stop the lane, disable both guards,
  remove the affected synthetic rows through privileged cleanup, preserve audit
  evidence, and report the incident.
- Every synthetic write rejects routable email/web domains and accepts only
  `.invalid`; phone/WhatsApp accepts only the exact manifest-owned non-routable
  sentinel syntax and is never passed to the normal telephony canonicalizer.
  Free-text names/addresses may still be unknowably real, so the human warning,
  fixture scope, and hard-stop process remain mandatory rather than claiming
  perfect automatic detection.
- Every object/query/count/search/mutation/audit path is tested across two
  organizations and two properties within one organization.
- Cross-tenant and unassigned-property object IDs remain indistinguishable from
  missing IDs.
- Denials do not leak identifiers, counts, content, or cross-property state.
- Composite tenant foreign keys reject relationship-ID substitution.
- RLS tests cover missing/malformed context and the normal runtime role.
- Bulk generation is bounded, atomic, idempotent, and duplicate safe.
- Version/state conflicts create no partial writes.
- Support/admin identities receive no implicit hotel access.
- Audit remains append-only and recursively redacted.
- No application/runtime/startup/test/CI/seed/browser/provider network fetch,
  provider callback, background worker, object store, cache authority, external
  credential, or provider secret system is introduced. The sole integrity
  material is the bounded ignored local/test idempotency HMAC keyring frozen
  above. The sole network exception is the explicitly reviewed,
  manually invoked, local-developer registry maintenance script below. Its
  **network acquisition mode** cannot be reached from application/runtime,
  startup, tests, CI, seed, browser, or verification paths; its offline parser
  and deterministic generator are intentionally imported and tested against
  committed safe fixtures without network access.
- Existing retention/privacy rules remain unchanged. Synthetic cleanup cannot
  delete immutable audit history.

### Data protection and operational disposition

| Concern | Frozen preparation behavior |
|---|---|
| Transport and storage | Local/test contains synthetic data only. This plan makes no unverified localhost transport or database-at-rest encryption claim and adds no external credential, object store, cache authority, export, or external processor. The internal idempotency HMAC roots live only in ignored access-restricted local/test files and protect integrity, not data confidentiality. Staging/production and real data remain prohibited; their verified TLS/at-rest controls are later explicit gates. Configuration is nevertheless modeled Confidential. |
| Retention | Runtime APIs retain published/superseded/abandoned revision history. The dedicated test runner may remove every transitively manifest-owned M03 row during privileged teardown, while the M01 fixture anchors and immutable audit evidence remain. Retired idempotency roots remain configured until no command references them. A real-data retention period is deliberately not invented. |
| Deletion | Runtime APIs cannot delete revision history. Fixture cleanup targets only the validated transitive M03 graph rooted at the deterministic fixture scope, records selected IDs/counts/digest, and preserves the audit-referenced M01 fixture anchors plus immutable audit. Migration downgrade removes only M03 schema/permissions after proving no real data and no later dependency. |
| Logs, traces, metrics | Emit operation, permission, tenant/property/version IDs, counts, duration, result/error code, and content digest only. Never emit section bodies, contact/address/policy/knowledge values, idempotency keys, or canonical snapshots. |
| Incident and disable owner | Product/backend engineering owner disables both environment guards; security reviewer owns data/security disposition; project owner decides revalidation/resumption. Non-fixture access, real data, leakage, RLS/audit failure, or scope expansion is a hard stop. |
| Deployment/provider effect | None. There is no staging/production enablement, provider credential, network call, recurring spend, public claim, or live workflow to unwind. |

### Canonicalization and validation appendix

- Canonical snapshot format is UTF-8 RFC 8259 JSON with sorted object keys,
  compact separators, NFC-normalized text, preferred IANA timezone, uppercase
  registry-backed ISO 4217 currency code, preferred registry-backed BCP-47 tag, ISO dates,
  `HH:MM:SS` local times, UTC timestamps ending `Z`, integer counts/basis points,
  and no floating-point values.
- Sections have a fixed schema order; entity collections sort by entity kind,
  stable logical/room identity, locale, effective range, and explicit display
  order as applicable. Audit/timestamps/command-or-lifecycle actor IDs/row IDs,
  optimistic version, and command metadata are excluded from `content_sha256`.
  Knowledge owner/reviewer IDs are included because they are explicit
  versioned governance facts under the companion appendix.
- The server alone produces canonical bytes, SHA-256, and diff paths. PostgreSQL
  stores the digest but does not independently reserialize JSON; tests pin exact
  golden vectors across create/save/refetch.
- Timezone authority is repository-pinned `tzdata==2026.3` and Python
  `ZoneInfo`. Currency and language validation uses offline repository-versioned
  generated catalogs derived from the official ISO 4217 maintenance source and
  IANA Language Subtag Registry. `registry-provenance.json` records source URL,
  source edition/date, retrieval date, raw SHA-256, generator version, and output
  SHA-256. Runtime performs no catalog network call; missing or unreviewed
  provenance is a hard stop. No geography supplies a default, deprecated tags
  normalize only through an explicit preferred-value mapping, and a code-mix
  profile is never a BCP-47 tag or production-language activation.
- The exact v1 enums, nullability, lengths, typed-policy discriminators,
  room-number/prefix/padding normalization, delete actions, structural validity
  rules, API redaction schemas, and golden vectors are frozen in the companion
  `M03_PREPARATION_V1_SCHEMA_APPENDIX.md`. That appendix and this plan form one
  approval bundle. Task 3 cannot begin unless the responsible human approves
  the exact bundle digest; implementation cannot invent or widen any material
  field, enum, nullability, deletion, redaction, or canonicalization choice.

### Official registry acquisition contract

Catalog acquisition is a bounded developer-only maintenance action, never a
runtime, startup, test, CI, seed, or browser action. The only approved primary
sources for the first reviewed generation are:

- IANA Language Subtag Registry:
  `https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry`;
- SIX Financial Data Standards landing page, which identifies SIX as the ISO
  4217 Maintenance Agency:
  `https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html`;
- SIX website terms of use:
  `https://www.six-group.com/en/services/legal/terms-and-conditions/terms-of-use.html`; and
- SIX List One XML linked by that page:
  `https://www.six-group.com/dam/download/financial-information/data-center/iso-currrency/lists/list-one.xml`.

`update_configuration_registries.py` is offline by default and accepts explicit
local raw-input paths. Its separately invoked `--acquire-reviewed-sources` mode
is permitted only in a local developer environment after the responsible
legal/security license reviewer signs
`docs/implementation/evidence/milestone-03-preparation/REGISTRY_ACQUISITION_AUTHORIZATION.md`.
That pre-acquisition record contains exactly the authoritative owner, approved
purpose, source URLs, source-terms URLs, permitted host/path/redirect boundary,
preliminary raw/derivative/redistribution disposition, required notice,
reviewer identity/role, decision/date, decision expiry, limitations, and
revalidation triggers. It must approve acquisition before any source bytes are
downloaded; it deliberately cannot claim future raw/output hashes.

The exact allowlisted source/terms URLs for v1 are:

- `https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry`;
- `https://www.iana.org/help/licensing-terms`;
- `https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html`; and
- `https://www.six-group.com/en/services/legal/terms-and-conditions/terms-of-use.html`; and
- `https://www.six-group.com/dam/download/financial-information/data-center/iso-currrency/lists/list-one.xml`.

Acquisition and generation remain in the access-restricted external temporary
directory. Before any generated catalog enters the repository, the same
responsible legal/security license reviewer signs
`docs/implementation/evidence/milestone-03-preparation/REGISTRY_SOURCE_AND_LICENSE_REVIEW.md`.
That post-generation record binds the acquisition-authorization hash and, for
each source, the authoritative owner, exact source and terms URL, source
edition/file date, retrieval UTC, raw SHA-256/byte count, captured terms-page
SHA-256/byte count, parser/generator version, generated-output SHA-256/byte
count, raw retention/deletion proof, final derivative-use/redistribution
decision, required notice, reviewer identity/role, decision/date, limitations,
and revalidation triggers. Missing fields, an expired/non-approved pre-record,
a non-approved final disposition, or a digest mismatch fails closed; temporary
bytes are deleted and no generated artifact enters the tree. That mode:

- permits HTTPS only, exact hosts `www.iana.org` and `www.six-group.com`, and the
  exact paths above; permits at most two redirects and validates the scheme,
  host, port, and path of **every** redirect target before issuing that next
  request—an unallowlisted intermediate or final hop is rejected; normal system
  CA-chain and hostname verification is mandatory, certificate warnings fail,
  and there is no insecure/TLS-bypass option;
- uses a 10-second connect timeout, 30-second total timeout, maximum 5 MiB per
  decompressed response, and rejects an unknown/missing length after the cap is
  reached;
- accepts only `text/plain` for the IANA registry,
  `application/xml`/`text/xml` for SIX List One, and `text/html` for the exact
  IANA licensing and SIX standards/terms pages. HTML is captured as bounded
  opaque UTF-8 evidence for hashing/legal review only—no script, stylesheet,
  image, subresource, DOM execution, or link traversal—with no credentials,
  cookies, form submission, executable content, or third-party analytics
  request;
- rejects transfer/content encodings it cannot bound, truncated bodies, DTD and
  `DOCTYPE`, `ENTITY` declarations, external entities, XInclude, processing
  instructions, external schema/reference resolution, and entity expansion;
  parses XML only with a no-network hardened parser under explicit depth,
  element-count, attribute-count, text-length, and aggregate-output limits;
- writes raw inputs only to an access-restricted OS temporary directory, records
  retrieval UTC timestamp, final URL, response media type, byte count, source
  edition/file date, and SHA-256, and never writes a raw source into Git unless
  a later explicit redistribution-license review authorizes its exact path;
- deletes temporary raw inputs after generated outputs, provenance, license
  disposition, golden-vector tests, and post-generation signature are complete;
  if redistribution or derivative-use terms are unclear, no generated catalog
  enters the tree; and
- produces deterministic minimized catalogs only. CI verifies the committed
  output/provenance hashes and generator fixtures without network access.

Unit tests include unallowlisted intermediate/final redirects, redirect loops,
wrong per-path MIME, HTML subresource non-fetch, over-limit/chunked/compressed
bodies, truncation, DTD/entity
expansion, external entity/XInclude/schema references, processing instructions,
excessive depth/elements/attributes/text, and malformed XML. Every case fails
closed without an output artifact.

Any URL, host, edition, parser, generator, license, timeout, size cap, or output
schema change is a plan/evidence revalidation trigger rather than an automatic
update.

## Migration and rollback contract

### Upgrade

Revision `0009_property_configuration_foundation`:

1. adds the six permission rows and reviewed default mappings;
2. adds normalized configuration tables, indexes, constraints, RLS policies,
   triggers, and runtime grants;
3. does not backfill `properties.address` or `properties.contact`;
4. does not change or delete M00/M01 tables/history; and
5. leaves the feature disabled until explicit local/test configuration.

The paired source candidate updates the fail-closed relation/routine allowlist
before migration/bootstrap validation. That source edit is not part of the
Alembic transaction. The database transaction permits exactly the six
permission and 13 role-mapping additions to pre-0009 data and otherwise leaves
every pre-0009 table/data count unchanged; after commit, bootstrap verifies the
new grants against the exact source allowlist before serving a request.

### Verification sequence

1. Upgrade `0008 -> 0009`.
2. Validate schema/model/permission parity and runtime-role RLS.
3. Seed only the dedicated synthetic fixture.
4. Exercise draft/review/publish and audit.
5. Disable both environment guards.
6. Downgrade `0009 -> 0008` through the existing local-target safeguard.
7. Verify M00/M01 properties, memberships, roles, sessions, support grants, and
   audit events remain intact.
8. Reapply `0009`, rerun parity/RLS, and prove deterministic fixture behavior.

### Disable/rollback

- Disable backend and browser flags first.
- Stop new configuration requests; do not weaken tenant or audit boundaries.
- Remove only the validated transitive M03 configuration/scope/identity/command
  graph rooted at the deterministic fixture scope through the privileged
  local/test cleanup path; preserve
  the audit-referenced M01 fixture organization/property/membership graph,
  runtime revision deletion remains forbidden, and audit history remains intact.
- Downgrade only revision `0009` after preserving evidence.
- Delete new role mappings before new permission rows.
- Remove only M03 preparation tables/triggers/policies/grants.
- Preserve existing `properties`, M00/M01 tenancy/security state, and immutable
  audit history.
- Return execution guidance to strict M02-accepted-before-M03 entry if CR-0004
  expires, is withdrawn, or is invalidated.

## Exact file responsibility map

### Backend: create

- `services/backend/src/stayza/configuration/__init__.py`
- `services/backend/src/stayza/configuration/models.py`
- `services/backend/src/stayza/configuration/schemas.py`
- `services/backend/src/stayza/configuration/validation.py`
- `services/backend/src/stayza/configuration/limits.py`
- `services/backend/src/stayza/configuration/idempotency.py`
- `services/backend/src/stayza/configuration/rate_limit.py`
- `services/backend/src/stayza/configuration/repository.py`
- `services/backend/src/stayza/configuration/service.py`
- `services/backend/src/stayza/configuration/router.py`
- `services/backend/alembic/versions/0009_property_configuration_foundation.py`
- `services/backend/scripts/create_local_m03_configuration_fixture.py`
- `services/backend/scripts/update_configuration_registries.py`
- `services/backend/src/stayza/configuration/data/bcp47_registry.json`
- `services/backend/src/stayza/configuration/data/iso4217_currency_codes.json`
- `services/backend/src/stayza/configuration/data/registry-provenance.json`
- focused unit/integration tests named in the task graph.

### Backend/contracts: modify

- `package.json`
- `pyproject.toml` and `uv.lock` only to add direct runtime `tzdata==2026.3` and
  direct developer-tool `defusedxml==0.7.1` (already present transitively in the
  lock) for hardened offline registry XML parsing; no other Python dependency
  change is authorized
- `.env.example`
- `services/backend/src/stayza/config.py`
- `services/backend/src/stayza/main.py`
- `services/backend/src/stayza/models.py`
- `services/backend/src/stayza/infrastructure/database.py` only to add exact M03
  relation privileges and the exact reviewed permission-resolver signature to
  the existing fail-closed database boundary allowlist
- `services/backend/src/stayza/tenancy/permissions.py`
- `services/backend/src/stayza/common/errors.py`
- `services/backend/src/stayza/api/router.py`
- `services/backend/src/stayza/api/openapi_contract.py`
- `machine/roles-permissions.yaml`
- `machine/api-error-catalog.yaml`
- `docs/03-architecture/API_ERROR_CATALOG.md`
- `docs/03-architecture/API_SPEC.md`
- `docs/03-architecture/DATABASE_SCHEMA.md`
- `docs/03-architecture/DOMAIN_MODEL.md`
- `docs/03-architecture/STATE_MACHINES.md`
- `docs/03-architecture/MULTI_TENANCY_AND_RBAC.md`
- `docs/07-engineering/ENVIRONMENT_VARIABLES.md`
- `docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md` and
  `machine/requirements-traceability.json` only to record the exact preparation
  implementation/evidence state actually achieved, without changing M02/M03
  milestone status
- `docs/07-engineering/THIRD_PARTY_LICENSE_REGISTER.md` for the reviewed
  offline registry-data provenance/license disposition
- `docs/api/openapi.json` through generation only
- `packages/api-client/src/contracts.generated.ts` through generation only
- `scripts/platform.mjs` only for the explicit local fixture/test command; and
- `playwright.config.ts` for deterministic test-only server flags and the
  dedicated M03 fixture lifecycle.

The backend and browser enablement settings are environment guards, not governed
rollout feature flags; `machine/feature-flags.yaml` is therefore unchanged. The
property allowlist and idempotency keyring settings are fail-closed local/test
scope/integrity configuration, not rollout flags. Any future remotely controlled
or production-capable flag requires a separate reviewed contract.

### Frontend/shared: create

- `apps/hotel-web/vitest.config.ts`
- `apps/hotel-web/src/features/property-configuration/config.ts`
- `apps/hotel-web/src/features/property-configuration/api.ts`
- `apps/hotel-web/src/features/property-configuration/types.ts`
- `apps/hotel-web/src/features/property-configuration/section-registry.ts`
- `apps/hotel-web/src/features/property-configuration/configuration-provider.tsx`
- `apps/hotel-web/src/features/property-configuration/use-configuration-autosave.ts`
- `apps/hotel-web/src/features/property-configuration/configuration-shell.tsx`
- `apps/hotel-web/src/features/property-configuration/configuration-status.tsx`
- `apps/hotel-web/src/features/property-configuration/save-status.tsx`
- `apps/hotel-web/src/features/property-configuration/version-conflict-dialog.tsx`
- `apps/hotel-web/src/features/property-configuration/basics-editor.tsx`
- `apps/hotel-web/src/features/property-configuration/structure-editor.tsx`
- `apps/hotel-web/src/features/property-configuration/rooms-editor.tsx`
- `apps/hotel-web/src/features/property-configuration/room-range-generator.tsx`
- `apps/hotel-web/src/features/property-configuration/guest-information-editor.tsx`
- `apps/hotel-web/src/features/property-configuration/review-panel.tsx`
- `apps/hotel-web/src/features/property-configuration/version-history.tsx`
- `apps/hotel-web/src/features/property-configuration/property-configuration.module.css`
- `apps/hotel-web/src/features/property-configuration/test-setup.ts`
- `apps/hotel-web/src/app/(protected)/properties/[propertyId]/configuration/layout.tsx`
- `apps/hotel-web/src/app/(protected)/properties/[propertyId]/configuration/page.tsx`
- `apps/hotel-web/src/app/(protected)/properties/[propertyId]/configuration/basics/page.tsx`
- `apps/hotel-web/src/app/(protected)/properties/[propertyId]/configuration/structure/page.tsx`
- `apps/hotel-web/src/app/(protected)/properties/[propertyId]/configuration/rooms/page.tsx`
- `apps/hotel-web/src/app/(protected)/properties/[propertyId]/configuration/guest-information/page.tsx`
- `apps/hotel-web/src/app/(protected)/properties/[propertyId]/configuration/review/page.tsx`
- `apps/hotel-web/src/app/(protected)/properties/[propertyId]/configuration/history/page.tsx`
- one `.test.tsx` beside each created feature component and one `.test.ts` beside
  each hook/API/config module;
- `tests/e2e/property-configuration-ui.spec.ts`; and
- `tests/e2e/property-configuration-live.spec.ts`.

### Frontend/shared: modify

- `apps/hotel-web/package.json`
- `apps/hotel-web/src/app/(protected)/properties/page.tsx`
- `apps/hotel-web/src/features/workspace/workspace-provider.tsx`
- `packages/i18n/messages/en.json`
- `pnpm-lock.yaml` only through the workspace package manager if explicit test
  dependencies are missing.

`apps/hotel-web/src/proxy.ts` already matches `/properties/:path*`; tests prove
the nested routes retain its safeguards. Modify it only if that assertion
demonstrates a real gap.

### Shared UI primitives

Task 10 first inventories existing native/`packages/ui` controls. If a missing
primitive is proven by a failing consumer test, revise this exact plan with its
filename and ownership before creating it; this candidate does not authorize
conditional unnamed shared files. Feature-specific controls remain under the
property-configuration feature directory.

Do not introduce a component library, animation engine, assistant UI, or
3D/rendering dependency for this work.

### Planning contract: created before approval

- `docs/implementation/plans/M03_PREPARATION_V1_SCHEMA_APPENDIX.md`

This companion is part of the exact approval bundle and is not created or
materially changed by an implementation task.

### Approval evidence: created mechanically after approval and before Task 0

- `docs/implementation/evidence/milestone-03-preparation/PLAN_APPROVAL.md`

Its exact permitted contents and synchronization set are frozen in the approval
protocol below.

### Fixtures/evidence: create later during implementation

- `packages/test-data/m03-synthetic-property-configuration.v1.json`
- `docs/implementation/evidence/milestone-03-preparation/REGISTRY_ACQUISITION_AUTHORIZATION.md`
- `docs/implementation/evidence/milestone-03-preparation/REGISTRY_SOURCE_AND_LICENSE_REVIEW.md`
- `docs/implementation/evidence/milestone-03-preparation/TEST_REPORT.md`
- `ASSUMPTION_TO_SCHEMA_TRACEABILITY.md`
- `DATA_MODEL_AND_MIGRATION_REPORT.md`
- `SECURITY_TENANT_RBAC_AUDIT_MATRIX.md`
- `ACCESSIBILITY_REPORT.md`
- `ROLLBACK_REPORT.md`
- `FIELD_RECONCILIATION_CHECKLIST.md`
- `SYNTHETIC_FIXTURE_MANIFEST.json`
- `PROHIBITED_BOUNDARY_REPORT.md`

## Test-first task graph

Each implementation task starts with the named test failing for the expected
missing behavior, then the smallest implementation makes it pass. A task does
not begin while a predecessor or boundary test is red.

Dependency graph:

```text
Task 0 -> Task 1
Task 1 -> Task 2 -> Task 3 -> Task 4
Task 4 -> Tasks 5 and 6
Tasks 2-6 -> Task 7 -> Task 8
Task 8 -> Tasks 9 and 10
Task 10 -> Tasks 11 and 12
Tasks 11 and 12 -> Task 13
Tasks 9 and 13 -> Task 14 -> Task 15
```

Tasks 5/6, 9/10, and 11/12 may run concurrently only when each task owns
disjoint files and its required predecessor is green. Task 10 owns shared
frontend configuration/provider/section-registry/shell/i18n foundations before
Tasks 11 and 12 split into distinct editor files. Task 13 owns later shared
autosave/lifecycle integration. No parallel task may edit the same migration,
permission catalog, generated artifact, manifest, shared provider, shared copy,
or evidence file. Task 8 exclusively owns OpenAPI/generated client integration;
Task 14 exclusively owns status, traceability, evidence indexes, changelog, and
documentation-manifest integration after every implementation lane is frozen.
Task 15 owns no repository file; it seals and verifies the final tree.

### Task 0 - preserve authority and establish isolated work

**Depends on:** exact responsible-human approval of the immutable two-file
planning bundle and completion of the disclosed approval-record finalization.

**Actions:** verify CR-0004 is Implemented/current, M02/M03 remain planned,
M04 remains blocked, and current tree is understood. Export the complete staged
and unstaged binary diffs to an access-restricted local directory outside the
repository. Separately enumerate untracked non-ignored files using Git's NUL-
delimited output and archive their exact bytes with their relative paths;
ignored files and secrets are excluded and separately asserted absent. Create a
sorted status/path/type/hash/size inventory covering tracked, staged, unstaged,
and untracked layers; hash every patch/archive/inventory artifact. Restore all
three layers successfully in a disposable worktree, compare `git status` plus
the complete inventory byte-for-byte, then create the dedicated local
implementation worktree and verify its pre-product tree matches that inventory
exactly. Preserve the primary worktree untouched.

The snapshot root is exactly
`$env:LOCALAPPDATA\StayZa\m03-preparation-snapshots\<approved-bundle-digest>`
after resolving the path. It must be on a fixed local NTFS volume, must not be
inside the repository, OneDrive/Dropbox/Google Drive or another sync root, a
UNC/network path, a removable drive, or a reparse-point target. Before export,
run the repository secret scanner against tracked and untracked non-ignored
content, enumerate ignored files only to prove they are excluded without adding
their bytes to the archive, and stop on any suspected secret. Resolve and reject
every tracked or untracked candidate that is a symbolic link, junction,
reparse-point, device/special file, or resolves outside the repository before
scanning or archiving; record the rejection check in restoration evidence so a
skipped link cannot make the snapshot incomplete. Disable inherited
ACLs and grant inheritable `Modify` only to the current Windows user; SYSTEM may
retain inheritable Full Control, and no broad Users/Everyone/network principal
is allowed. The
local implementation operator is custodian and the security reviewer verifies
location, ACL, hashes, and exclusion evidence.

Retain the snapshot only through final pass B and reviewer disposition or an
invoked rollback, with an absolute maximum of 30 days and never beyond the
CR-0004 authority window. Then remove the snapshot using the same local account
and record path, artifact hashes, deletion time, and post-deletion absence in
the external verification log. If local storage cannot guarantee these
controls, implementation remains blocked.

**Expected result:** no product change; a reproducible, hashed, locally isolated
but explicitly uncommitted/non-shareable preparation base. Do not call this a
clean Git history boundary. If export, hash, or restoration proof fails, product
implementation remains blocked. A later commit/push still requires separate
owner authority.

Every `Review boundary` label below names a logical diff/review checkpoint only.
It is not a commit instruction while the owner's no-commit/no-push boundary is
active.

**Review boundary:** `docs(m03): approve bounded synthetic preparation plan`.

### Task 1 - add red prohibited-boundary and feature-disable contracts

**Depends on:** Task 0.

**Create:** `test_m03_preparation_boundary.py` and repository boundary tests.

**Modify:** backend/browser configuration helpers and `.env.example` only after
red tests exist; synchronize `docs/07-engineering/ENVIRONMENT_VARIABLES.md` with
the exact local/test-only guards, property allowlist, idempotency keyring, key
retention/verifier checks, and refusal behavior.

**Red reason:** flags and forbidden-route/import assertions do not exist.

**Green result:** disabled/empty-allowlist by default; impossible to enable in
staging/production; fixture scope+manifest required; non-fixture denial; no
prohibited application/runtime/startup/test/CI/seed/browser network, storage,
provider, or product/import parser surface. Missing/reused/changed/over-cap
idempotency key material fails closed, retained-key replay works, and removal of
a referenced key is refused. The manually invoked, bounded registry-maintenance
script is the only reviewed developer-tool network exception.

**Review boundary:** `test(m03): freeze synthetic preparation boundary`.

### Task 2 - implement the approved typed schema, normalization, and pure validation

**Depends on:** Task 1. It precedes the migration so database authors do not
invent enum/nullability/identity/API details.

**Consume without widening:** the approved
`M03_PREPARATION_V1_SCHEMA_APPENDIX.md`.

**Create:** offline registry artifacts/provenance, configuration
schemas/validation, canonical golden vectors, and unit tests.

**Modify:** `pyproject.toml` and `uv.lock` only to add the exact direct runtime
pin `tzdata==2026.3` and developer-group pin `defusedxml==0.7.1`; update the
third-party license register for both and the reviewed registry-source/output
disposition. The registry maintenance script must use
`defusedxml.ElementTree` with `forbid_dtd`, `forbid_entities`, and
`forbid_external` enabled, implement the additional explicit parser/resource
limits above, and remain offline by default.

**Review:** approve exact sources, terms URLs, purpose, and acquisition boundary
in `REGISTRY_ACQUISITION_AUTHORIZATION.md` before any download. After bounded
acquisition/generation, review official-source provenance,
redistribution/license terms, generated-data minimization, and exact hashes in
`REGISTRY_SOURCE_AND_LICENSE_REVIEW.md` before registry artifacts enter the
tree. The responsible legal/security license reviewer must sign both phases
with every required field; Task 2 fails closed otherwise.

**Red reason:** no exact typed aggregate, registry-backed code validation,
canonicalization, or rule validation exists.

**Green result:** the already approved exact fields/enums/nullability/limits,
hierarchy/ancestry, capacity/identity, locale/code-mix, effective range, fact
state, redaction, and prohibited-field tests pass without DB access. Any need
to change the appendix stops implementation and requires a new exact planning-
bundle approval before Task 3.

**Review boundary:** `feat(m03): freeze typed configuration contract`.

### Task 3 - add permissions, schema, constraints, RLS, and rollback

**Depends on:** Task 2 and its reviewed exact schema appendix/golden vectors.

**Create:** migration, ORM models, schema metadata tests.

**Modify:** model graph, permission enum/catalog/default bundles, migration/RLS
tests, and the fail-closed database relation/routine privilege allowlist. Add
only exact M03 table privileges and the exact reviewed permission-resolver
signature; unexpected extra grants must still fail. Do not modify the M01
property model/schema/repository/service or add an M01 pointer/projection.
Synchronize `DATABASE_SCHEMA.md`, `DOMAIN_MODEL.md`, `STATE_MACHINES.md`, and
`MULTI_TENANCY_AND_RBAC.md` to the approved appendix without changing full-M03
or M04 authority.

**Red reason:** six permissions, stable identities, synthetic scope, and
normalized configuration tables are absent.

**Green result:** exact 24/5/44 catalog, composite FKs/ancestry, partial indexes,
app-audience forced RLS, protected immutability transition, runtime grants,
M01 non-mutation, downgrade/reapply.

**Review boundary:** `feat(m03): add configuration schema rbac and rls`.

### Task 4 - implement draft repository/service and canonical snapshots

**Depends on:** Tasks 2 and 3.

**Create:** repository/service and unit tests using fakes or transaction-safe
fixtures.

**Red reason:** no draft create/read/section-save/version-conflict behavior.

**Green result:** scoped idempotent draft creation, bounded singleton/batch
mutation, canonical content hash, aggregate version, fixed lock order plus
dependency-safe mutation order, retained-key replay/verifier enforcement, no
partial update, redacted atomic audit.

**Review boundary:** `feat(m03): add versioned configuration drafts`.

### Task 5 - implement review, changes, publish, and history

**Depends on:** Task 4. It may run alongside Task 6 in disjoint tests/service
helpers only; shared service/repository edits require serialized ownership.

**Extend:** lifecycle service/repository tests first.

**Red reason:** lifecycle commands and immutability are absent.

**Green result:** legal transitions and safe abandon only, in-review read-only,
`configuration.publish`-authorized atomic publish/supersede, immutable history,
M01 non-mutation, and state/version conflict audit.

**Review boundary:** `feat(m03): add configuration review and publication`.

### Task 6 - implement atomic idempotent room-range generation

**Depends on:** Task 4. It may run alongside Task 5 under the ownership rule
above.

**Create/extend:** protected non-mutating preview, pure generator, deterministic
lowest-free sort allocation, service, idempotency, collision, capacity, and
transaction tests. Cover sparse existing orders, full/exhausted order space,
same-key replay, different-key concurrency, an intervening preview-to-commit
write, and zero partial rows on every failure.

**Red reason:** no deterministic bulk command exists.

**Green result:** preview of `101-110` returns the exact ten canonical display
numbers and proposed lowest-free sort positions without a write; commit produces
the same ten unique rooms when the aggregate version is unchanged; retry returns
the same stored result; different-body key conflict, concurrent collision,
intervening change, or insufficient sort capacity produces zero new rooms.

**Review boundary:** `feat(m03): add bounded room generation`.

### Task 7 - prove tenant/RBAC/audit behavior against PostgreSQL

**Depends on:** Tasks 2 through 6.

**Create:** `test_property_configuration_integration.py`,
`test_property_configuration_rls.py`,
`test_property_configuration_concurrency.py`, and
`test_property_configuration_rate_limit.py`.

**Extend:** permission catalog, migration lifecycle, tenancy RLS, support/audit
regressions.

**Red reason:** no live configuration schema/service exists.

**Green result:** permission matrix, app/support audience, organization-wide
owner versus property-scoped manager, two-org/two-property/non-fixture denial,
same-shape 404, runtime-role RLS, stale/racing edit, immutability, atomic
publish/audit failure rollback, redaction, migration rollback/reapply all pass.

**Review boundary:** `test(m03): prove tenant concurrency and rollback`.

### Task 8 - publish API/OpenAPI/client contracts

**Depends on:** Task 7.

**Create:** `services/backend/tests/unit/test_property_configuration_router.py`,
`services/backend/tests/unit/test_property_configuration_openapi.py`, and
`services/backend/tests/integration/test_property_configuration_api.py`.

**Modify:** router registration, operation authority map, error catalog.

**Synchronize:** `API_SPEC.md` and `API_ERROR_CATALOG.md` from the generated,
permission-safe contract.

**Generate:** OpenAPI and TypeScript client.

**Red reason:** operations, safe state error, and generated types are absent.

**Green result:** every operation declares auth/tenant/permission/CSRF/
idempotency/limits/errors; paginated permission projections and server diff are
typed; artifact and client drift checks pass.

**Review boundary:** `feat(api): publish synthetic configuration contracts`.

### Task 9 - add dedicated fixture and local-only seed path

**Depends on:** Task 8. It may run alongside Task 10 in disjoint files.

**Create:** fixture, fixture contract tests, local seed script.

**Modify:** platform command only after local refusal/idempotency tests fail.

**Red reason:** the existing fixture contains prohibited domains and no safe M03
fixture exists.

**Green result:** exact schema/provenance, reserved fictional values,
scope/allowlist manifest binding, non-local refusal, idempotent local seed,
dedicated enabled-path runner with guaranteed cleanup, M00 fixture unchanged.

**Review boundary:** `test(m03): add safe synthetic configuration fixture`.

### Task 10 - add frontend test harness, route shell, and permission-safe client

**Depends on:** Task 8. It owns all shared frontend foundations and may run
alongside Task 9.

**Create:** hotel Vitest/jsdom setup, config/API/section registry/provider,
shell/structural-status/save-state tests.

**Modify:** hotel package dev dependencies only for existing catalog-pinned
`@testing-library/react`, `@testing-library/jest-dom`,
`@testing-library/user-event`, and `jsdom`; property entry page, nested-nav/path
context matching, and i18n. Do not add a runtime UI/motion dependency.

**Red reason:** no generated-client configuration feature or nested route shell.

**Green result:** disabled boundary, explicit property path and synchronized
selector, server allowed actions, loading/empty/denied/error/retry states,
nested navigation, no role inference.

**Review boundary:** `feat(hotel-web): add configuration workspace shell`.

### Task 11 - implement basics and structure editors

**Depends on:** Task 10. It may run alongside Task 12 but owns only basics and
structure editor files/tests.

**Create tests first:** labels, validation, optional hierarchy, autosave request
shape, permission/read-only, property-switch abort.

**Red reason:** editors are absent.

**Green result:** accessible typed basics/contact/time/locale/code-mix-profile
and optional building/wing/floor editing through generated API operations only,
with each section projected only under its frozen permission.

**Review boundary:** `feat(hotel-web): add basics and structure configuration`.

### Task 12 - implement rooms, guest-information, and bulk UX

**Depends on:** Task 10. It may run alongside Task 11 but owns only rooms,
guest-information, and bulk editor files/tests.

**Create tests first:** room/capacity/reference validation, amenity/meal/tax/policy
fact states, server range preview, deterministic sparse sort allocation,
preview-to-commit conflict, collision, and prohibited-component absence.

**Red reason:** section editors and range UX are absent.

**Green result:** authorized configuration only; exact ten-card range; no
rate/availability/booking/payment/provider/import/upload action or copy.

**Review boundary:** `feat(hotel-web): add rooms and guest information`.

### Task 13 - implement autosave conflict, review, publish, and history UX

**Depends on:** Tasks 11 and 12. It owns shared lifecycle integration.

**Create tests first:** debounce/in-flight queue, offline retention, dirty
navigation, conflict diff, publish permission/confirmation, immutable history.

**Red reason:** recovery and lifecycle UI are absent.

**Green result:** no browser persistence, no silent overwrite, explicit
synthetic/not-live publication, correct focus/live-region behavior.

**Review boundary:** `feat(hotel-web): add safe configuration lifecycle`.

### Task 14 - integrate, run preliminary verification, and materialize evidence

**Depends on:** Tasks 9 and 13.

**Create:** live and controlled-failure Playwright suites plus the evidence
package.

**Red reason:** complete integrated evidence has not been run.

**Actions:** generate OpenAPI and the typed client before evidence is written;
run the complete preparation verification as preliminary pass A; perform the
manual accessibility review below; then write evidence, status, traceability,
indexes, changelog, and manifest from those actual results. Refresh the
documentation manifest last among repository writes.

**Green result:** preliminary pass A is green; evidence contains commands,
counts, hashes, limitations, screenshots where appropriate, reviewer state,
rollback observations, and no unsupported claim; every changed artifact is in
the refreshed manifest. This task does not yet claim that the now-materialized
evidence tree itself has passed the final exact-tree verification. No M02/M03
`QG-*` gate is promoted by this task.

Automated axe/Playwright semantics are not called a screen-reader test. The
accessibility report separately records manual NVDA with the repository-tested
Windows Chromium browser (exact versions captured at run time), reviewer,
keyboard-only sign-in/property selection, every editor, validation/error
summary, autosave status, conflict dialog, submit/review/publish permission
states, and history navigation. It records pass/fail observations and known
limits; unavailable manual assistive-technology review remains pending rather
than being promoted to a pass.

**Review boundary:** `docs(m03): record bounded preparation evidence`.

### Task 15 - seal, verify, and request preparation evidence review

**Depends on:** Task 14 with all intended repository writes complete.

Compute a sorted path/hash/size inventory and candidate digest after Task 14.
Run the complete exact verification sequence as pass B on that frozen tree;
capture command output, versions, counts, timestamps, and the candidate digest
in an access-restricted external log without modifying the repository. If any
check fails or any repository file changes, return to Task 14, update truthful
evidence/manifest state, and repeat pass B. After a green pass B, make no
repository edit and present that exact digest, the repository evidence, and the
external final-verification log to the required reviewers. Do not mark M02 or
M03 accepted and do not begin M04.

## Focused test files

### Backend unit

- `services/backend/tests/unit/test_m03_preparation_boundary.py`
- `services/backend/tests/unit/test_property_configuration_schemas.py`
- `services/backend/tests/unit/test_property_configuration_validation.py`
- `services/backend/tests/unit/test_property_configuration_registries.py`
- `services/backend/tests/unit/test_property_configuration_canonicalization.py`
- `services/backend/tests/unit/test_property_configuration_limits.py`
- `services/backend/tests/unit/test_property_configuration_idempotency.py`
- `services/backend/tests/unit/test_property_configuration_rate_limit.py`
- `services/backend/tests/unit/test_property_configuration_service.py`
- `services/backend/tests/unit/test_property_configuration_router.py`
- `services/backend/tests/unit/test_property_configuration_openapi.py`
- `services/backend/tests/unit/test_m03_synthetic_fixture.py`
- `tests/repository/test_m03_preparation_contract.py`
- existing schema, permission, API, audit-redaction, and database-safety tests.

### Backend integration

- `services/backend/tests/integration/test_property_configuration_integration.py`
- `services/backend/tests/integration/test_property_configuration_rls.py`
- `services/backend/tests/integration/test_property_configuration_concurrency.py`
- `services/backend/tests/integration/test_property_configuration_rate_limit.py`
- `services/backend/tests/integration/test_property_configuration_api.py`
- existing migration lifecycle, tenancy permission catalog, tenancy RLS,
  tenancy RBAC, and support/audit tests.

### Frontend/unit

- `apps/hotel-web/src/features/property-configuration/config.test.ts`
- `apps/hotel-web/src/features/property-configuration/api.test.ts`
- `apps/hotel-web/src/features/property-configuration/section-registry.test.ts`
- `apps/hotel-web/src/features/property-configuration/configuration-provider.test.tsx`
- `apps/hotel-web/src/features/property-configuration/use-configuration-autosave.test.tsx`
- `apps/hotel-web/src/features/property-configuration/configuration-shell.test.tsx`
- `apps/hotel-web/src/features/property-configuration/configuration-status.test.tsx`
- `apps/hotel-web/src/features/property-configuration/save-status.test.tsx`
- `apps/hotel-web/src/features/property-configuration/version-conflict-dialog.test.tsx`
- `apps/hotel-web/src/features/property-configuration/basics-editor.test.tsx`
- `apps/hotel-web/src/features/property-configuration/structure-editor.test.tsx`
- `apps/hotel-web/src/features/property-configuration/rooms-editor.test.tsx`
- `apps/hotel-web/src/features/property-configuration/room-range-generator.test.tsx`
- `apps/hotel-web/src/features/property-configuration/guest-information-editor.test.tsx`
- `apps/hotel-web/src/features/property-configuration/review-panel.test.tsx`
- `apps/hotel-web/src/features/property-configuration/version-history.test.tsx`
- `apps/hotel-web/src/features/property-configuration/configuration-routes.test.tsx`
- existing workspace/provider, nested navigation, i18n, generated-client,
  storage, and prohibited-operation tests.

### Browser

- controlled network/error UI suite in
  `tests/e2e/property-configuration-ui.spec.ts`;
- real local FastAPI/PostgreSQL/Redis flow in
  `tests/e2e/property-configuration-live.spec.ts`.

The live suite covers owner, manager, and front desk; section save/reload;
cross-property denial; stale write; range generation; review/publish/history;
keyboard/axe/reflow/themes; storage inspection; network-path allowlist; and no
console or failed-resource error.

## Exact verification commands

### Planning candidate

```powershell
corepack pnpm exec prettier --check docs/implementation/plans/MILESTONE_03_BOUNDED_SYNTHETIC_CONFIGURATION_PREPARATION_IMPLEMENTATION_PLAN.md docs/implementation/plans/M03_PREPARATION_V1_SCHEMA_APPENDIX.md docs/implementation/plans/README.md docs/implementation/status.md machine/documentation-manifest.json
uv run python -m unittest discover -s tests/repository -q
uv run python scripts/refresh_documentation_manifest.py --check
uv run python scripts/refresh_master_bible_hashes.py --check
uv run python scripts/security/scan-secrets.py
corepack pnpm validate:repository
git diff --check
```

Immediately after these commands, execute the read-only component/bundle recipe
in `Exact planning approval` below. A planning candidate is not reviewable unless
all commands pass, both component hashes are printed, and the bundle digest is
recomputed from the exact current bytes. After approval-record finalization,
also execute the fail-closed approval-record validator from that section before
Task 0; a missing or mismatched record blocks implementation.

### Focused backend during implementation

```powershell
uv run pytest services/backend/tests/unit/test_m03_preparation_boundary.py services/backend/tests/unit/test_property_configuration_schemas.py services/backend/tests/unit/test_property_configuration_validation.py services/backend/tests/unit/test_property_configuration_registries.py services/backend/tests/unit/test_property_configuration_canonicalization.py services/backend/tests/unit/test_property_configuration_limits.py services/backend/tests/unit/test_property_configuration_idempotency.py services/backend/tests/unit/test_property_configuration_rate_limit.py services/backend/tests/unit/test_property_configuration_service.py services/backend/tests/unit/test_property_configuration_router.py services/backend/tests/unit/test_property_configuration_openapi.py services/backend/tests/unit/test_m03_synthetic_fixture.py services/backend/tests/integration/test_property_configuration_integration.py services/backend/tests/integration/test_property_configuration_rls.py services/backend/tests/integration/test_property_configuration_concurrency.py services/backend/tests/integration/test_property_configuration_rate_limit.py services/backend/tests/integration/test_property_configuration_api.py -q
corepack pnpm test:m03:preparation
```

### Contracts and frontend during implementation

```powershell
corepack pnpm openapi:generate
corepack pnpm openapi:check
corepack pnpm --filter @stayza/api-client test
corepack pnpm --filter @stayza/api-client typecheck
corepack pnpm --filter @stayza/hotel-web test
corepack pnpm --filter @stayza/hotel-web lint
corepack pnpm --filter @stayza/hotel-web typecheck
corepack pnpm test:m03:preparation
```

### Exact implementation candidate

Use the repository-pinned Node 24.18.0 and pnpm 11.13.0. Guarantee cleanup in
a `finally` block.

```powershell
function Invoke-Checked {
  param([string]$Label, [scriptblock]$Command)
  & $Command
  if ($LASTEXITCODE -ne 0) { throw "$Label failed with exit code $LASTEXITCODE" }
}

$failure = $null
try {
  Invoke-Checked "pnpm install" { corepack pnpm install --frozen-lockfile }
  Invoke-Checked "uv sync" { uv sync --frozen --all-groups }
  Invoke-Checked "bootstrap" { corepack pnpm bootstrap }
  Invoke-Checked "migration check" { corepack pnpm migration:check }
  Invoke-Checked "unit tests" { corepack pnpm test:unit }
  Invoke-Checked "integration tests" { corepack pnpm test:integration }
  Invoke-Checked "ordinary e2e" { corepack pnpm test:e2e }
  Invoke-Checked "M03 enabled path" { corepack pnpm test:m03:preparation }
  Invoke-Checked "OpenAPI drift" { corepack pnpm openapi:check }
  Invoke-Checked "lint" { corepack pnpm lint }
  Invoke-Checked "format" { corepack pnpm format:check }
  Invoke-Checked "typecheck" { corepack pnpm typecheck }
  Invoke-Checked "tests" { corepack pnpm test }
  Invoke-Checked "build" { corepack pnpm build }
  Invoke-Checked "security" { corepack pnpm security }
  Invoke-Checked "repository validation" { corepack pnpm validate:repository }
  Invoke-Checked "repository contracts" { uv run python -m unittest discover -s tests/repository -q }
  Invoke-Checked "documentation manifest" { uv run python scripts/refresh_documentation_manifest.py --check }
  Invoke-Checked "Bible hashes" { uv run python scripts/refresh_master_bible_hashes.py --check }
  Invoke-Checked "secret scan" { uv run python scripts/security/scan-secrets.py }
  Invoke-Checked "diff check" { git diff --check }
} catch {
  $failure = $_
} finally {
  & corepack pnpm stop
  if ($LASTEXITCODE -ne 0 -and $null -eq $failure) {
    $failure = "pnpm stop failed with exit code $LASTEXITCODE"
  }
}
if ($null -ne $failure) { throw $failure }
```

Record exact pass/fail/skip counts and limitations. An unavailable or timed-out
required check is not a pass.

## Gate and evidence disposition

`cr_accepted` below means the threshold definition was accepted; it does **not**
mean the gate passed. A missing artifact/hash/verifier/date, unfrozen sample, or
expired record fails closed.

### M02 dependency decisions and gates

| ID / type | State | Comparator, threshold, and minimum sample | Owner / approver | Expiry and revalidation | Source and blocked behavior |
|---|---|---|---|---|---|
| `COM-M2-ICP` decision | `unresolved` | Accept only after the complete discovery sample and sanitized baselines support one wedge/geography/language pair/buyer/champion/disqualifier set; evidence `EVID-M02-DISCOVERY` | Product/commercial owner / responsible human-project owner | Due before M02 acceptance; revalidate on evidence expiry/withdrawal or material scope, policy, provider, architecture, security, legal, funding, or operational change | `machine/human-decisions.json` + M02 contract; keep M02 unaccepted and all ICP/public claims hypothetical |
| `COM-M2-LOI` decision | `unresolved` | Comparator `all`: 3 current signed same-wedge LOIs and 2 technically pilotable properties; evidence `EVID-M02-LOI` | Product/commercial owner / responsible human-project owner | Due before M02 acceptance; same material-change/evidence triggers | `machine/human-decisions.json` + M02 contract; keep M02/full M03 blocked; only this CR-0004 prep lane remains allowed |
| `QG-M02-DISCOVERY-SAMPLE` gate | `cr_accepted`, not passed | Comparator `all`; at least 15 owner/manager interviews, 5 front-desk observations, and 5 sanitized candidate-property baselines in the candidate-wedge stratum; `EVID-M02-DISCOVERY` required | Product/commercial owner / project owner with M02 security, accessibility, and brand reviewers | No expiry recorded before evidence exists; revalidate on instrument, wedge, baseline, candidate, LOI, pilotability, window, or evidence-expiry change | M02 contract; blocks `COM-M2-ICP`, M02 acceptance, and ordinary M03+ entry |
| `QG-M02-LOI-SAMPLE` gate | `cr_accepted`, not passed | Comparator `all`; at least 3 same-wedge signed LOIs and 2 technically pilotable properties; `EVID-M02-LOI` required | Product/commercial owner / project owner with M02 reviewers | No expiry recorded before evidence exists; same M02 material/evidence triggers | M02 contract; blocks `COM-M2-LOI`, M02 acceptance, and ordinary M03+ entry |
| `QG-M02-WEB-PERFORMANCE` gate | `planned_freeze` | Comparator `all`; LCP <=2.5 s, INP <=200 ms, CLS <=0.1 at an approved measurement boundary; `EVID-M02-PUBLIC-EXPERIENCE` required; minimum sample/strata not frozen, therefore cannot pass | Product/commercial owner / project owner with M02 reviewers | No expiry before evidence; revalidate on evidence, scope, method, architecture, provider, security, data, or M02-contract change | M02 contract; blocks M02 acceptance/activation and invokes rollback/disable |
| `QG-M02-ACCESSIBILITY` gate | `planned_freeze` | Comparator `all`; required public/form routes meet WCAG 2.2 AA target, keyboard, 200% zoom, reduced motion, long-label, and low-cost Android checks; `EVID-M02-BRAND-ACCESSIBILITY` required; minimum sample/strata not frozen | Product/commercial owner / project owner with M02 reviewers | No expiry before evidence; same general M02 material-change triggers | M02 contract; blocks M02 acceptance/activation and invokes rollback/disable |
| `QG-M02-LEAD-CONTROL` gate | `planned_freeze` | Comparator `all`; encryption, abuse, minimization, retention/deletion, export/backup, monitoring, hard-cap, and manual-fallback controls all pass; `EVID-M02-LEAD-SECURITY` required; minimum sample/strata not frozen | Product/commercial owner / project owner with M02 reviewers | No expiry before evidence; same general M02 material-change triggers | M02 contract; blocks M02 acceptance/activation and invokes rollback/disable |

CR-0004 bypasses only the ordinary entry sequence for this bounded preparation
lane. It does not pass, waive, or contribute evidence to any record above.

### M03 gates remain unchanged and unpassed

| Gate | State | Comparator, threshold, and minimum sample | Owner / approver | Expiry and revalidation | Source and blocked behavior |
|---|---|---|---|---|---|
| `QG-M03-CONFIGURATION-INTEGRITY` | `planned_freeze` | Comparator `all`; requires `EVID-M03-CONFIGURATION`; minimum sample is not frozen, therefore cannot pass | Product/backend engineering / project owner with security, data, accessibility reviewers | No expiry before evidence; revalidate on evidence, scope, method, architecture, provider, security, data, or contract change | M03 contract; blocks M03 acceptance/activation and invokes rollback/disable |
| `QG-M03-IMPORT-MALWARE-SAFETY` | `cr_accepted`, not passed | Comparator `all`; requires complete `EVID-M03-IMPORT-MALWARE-SAFETY`; every approved control/type/path/tenant/environment and at least one complete frozen boundary sample; missing coverage fails | Import-security owner with tenant/backend review / project owner with M03 reviewers | No expiry before evidence; revalidate on parser, scanner, archive/path, storage, quarantine, policy, or M16 change | M03 contract/Bible fixed security evidence; imports remain prohibited and gate blocks M03/import scope, never “not applicable” |
| `QG-M03-CROSS-TENANT-DENIAL` | `planned_freeze` | Comparator `all`; requires `EVID-M03-RECOVERY`; minimum sample is not frozen, therefore cannot pass | Product/backend engineering / project owner with M03 reviewers | No expiry before evidence; same general M03 material-change triggers | M03 contract; blocks M03 acceptance/activation and invokes rollback/disable |

### Evidence records

| Evidence | State / required artifact and minimum | Owner / approver | Expiry and revalidation | Source and blocked behavior |
|---|---|---|---|---|
| `EVID-M02-DISCOVERY` | `planned`; no path/hash/verifier/date; must cover the exact discovery sample above | Product/commercial owner / responsible human-project owner | None until verified; revalidate on milestone, gate, decision, method, implementation, or authoritative-contract change | M02 contract; keep M02 planned/blocked and invoke its rollback |
| `EVID-M02-LOI` | `planned`; no path/hash/verifier/date; must cover exactly 3 same-wedge LOIs and 2 pilotable properties | Product/commercial owner / responsible human-project owner | None until verified; same M02 evidence triggers | M02 contract; keep M02/full M03 blocked |
| `EVID-M02-PUBLIC-EXPERIENCE` | `planned`; no path/hash/verifier/date; approved web-performance sample/method not frozen | Product/commercial owner / project owner with M02 reviewers | None until verified; revalidate on milestone/gate/decision/method/implementation/contract change | M02 contract; keep M02 planned/blocked and invoke rollback/disable |
| `EVID-M02-BRAND-ACCESSIBILITY` | `planned`; no path/hash/verifier/date; approved accessibility route/device sample not frozen | Product/commercial owner / project owner with M02 reviewers | None until verified; same M02 evidence triggers | M02 contract; keep M02 planned/blocked and invoke rollback/disable |
| `EVID-M02-LEAD-SECURITY` | `planned`; no path/hash/verifier/date; complete lead-control environment/sample not frozen | Product/commercial owner / project owner with M02 reviewers | None until verified; same M02 evidence triggers | M02 contract; keep M02 planned/blocked and invoke rollback/disable |
| `EVID-M03-PREP-SYNTHETIC-CONFIGURATION` | `planned`; exact plan plus all named tenant/RBAC/RLS/audit/version/concurrency/migration/fixture/accessibility/rollback/prohibited-boundary tests on one exact candidate; no field sample | Product/backend engineering / project owner, security, data, accessibility reviewers | Authority expires 11 November 2026; revalidate on CR expiry, field contradiction, real data, provider/import/rate/transactional/public/deployment proposal, M02 acceptance, or material prep change | CR-0004 + M03 contract; disable prep, remove only M03 fixture configuration rows, preserve audit-referenced M01 fixture anchors, downgrade tested schema, preserve M00/M01/audit, keep M02/M03 planned/M04 blocked |
| `EVID-M03-CONFIGURATION` | `planned`; no artifact/hash/verifier/date; full configuration minimum remains gated/unfrozen | Product/backend engineering / project owner with M03 reviewers | None until verified; general M03 material-change triggers | M03 contract; cannot be supplied by prep evidence and keeps M03 blocked |
| `EVID-M03-IMPORT-MALWARE-SAFETY` | `planned`; no artifact/hash/verifier/date; every enabled type/path/tenant/environment and frozen safety control required | Product and backend engineering owner / project owner with M03 reviewers | None until verified; import stack/policy/M16 triggers | M03 contract/Bible; import remains disabled and M03 blocked; the separate gate owner remains the import-security owner with tenant/backend review |
| `EVID-M03-RECOVERY` | `planned`; no artifact/hash/verifier/date; full recovery/cross-tenant minimum remains unfrozen | Product/backend engineering / project owner with M03 reviewers | None until verified; general M03 material-change triggers | M03 contract; keeps M03 planned/blocked |

Preparation evidence intentionally satisfies no M02/M03 acceptance gate by
itself. M02 and M03 remain `planned`; M04 remains blocked by M03.

## Evidence/status updates after implementation only

After implementation suites have passed preliminary pass A, and not before:

- regenerate OpenAPI/client artifacts before writing evidence;
- write the M03 preparation evidence package;
- update `docs/implementation/status.md` and `CHANGELOG.md` with achieved facts;
- update `PRODUCTION_EVIDENCE_INDEX.md` and `machine/evidence-index.json` with
  actual paths, hashes, dates, reviewer state, and limitations;
- update traceability only to the exact preparation state achieved;
- refresh `machine/documentation-manifest.json` last; and
- preserve all M02/M03/M04 statuses and acceptance dependencies.

Then freeze all repository files and run final exact-tree pass B as defined in
Task 15. Pass B writes only to the external verification log. Any repository
edit invalidates pass B and requires the materialize/freeze/verify cycle again.

Do not modify CR-0004 unless an expiry/revalidation/scope trigger requires a
new synchronized decision.

## Hard stops

Stop the affected work, preserve safe completed work, and report the exact
blocker if any of the following occurs:

- the exact two-file planning bundle is not approved or its approval record is
  not synchronized;
- 11 November 2026 arrives without responsible-human revalidation;
- reviewed field evidence materially contradicts the model;
- any real/candidate/customer/guest/hotel-operational data enters the lane;
- any import/upload/storage/scanner, rate/price, availability/inventory,
  booking/payment, provider, recurring-spend, remote-deployment, public-claim,
  M04, or production action is proposed;
- a new architecture, state-machine, data-security, privacy, identity, or legal
  boundary requires an ADR/CR not supplied;
- RLS, permission, audit, idempotency, validation, concurrency, migration,
  rollback, accessibility, security, or required full-suite evidence fails or
  cannot run;
- a critical/high security finding lacks an approved time-bounded exception;
- a requested edit rewrites accepted M00/M01 history or fabricates M02/M03
  evidence; or
- M02 becomes accepted, which ends this exception and requires a refreshed full
  M03 plan based on field reconciliation.

At a hard stop, disable the preparation feature where relevant, identify the
gate/decision and safe rollback state, and state the evidence/authority needed
to resume.

## Field reconciliation before full M03

The later field-evidence review must compare every PI input and every schema,
requiredness, default, role, section order, workflow, fixture, batch limit, and
publication rule against:

- 15-20 owner/manager interviews;
- 5-8 front-desk observations;
- at least five sanitized property baselines;
- three same-wedge LOIs;
- two properties pilotable without a new complex inventory integration; and
- reviewed minority/contradictory evidence.

The review records keep/change/remove decisions and backward-safe migrations.
It must occur before full M03 acceptance and before M04.

## Responsible-human planning-bundle approval protocol

The approved planning files remain immutable. Approval is recorded separately
so recording the decision cannot change the artifact that was approved.

The approval bundle contains exactly these two paths:

1. `docs/implementation/plans/MILESTONE_03_BOUNDED_SYNTHETIC_CONFIGURATION_PREPARATION_IMPLEMENTATION_PLAN.md`
2. `docs/implementation/plans/M03_PREPARATION_V1_SCHEMA_APPENDIX.md`

For each path, compute the lowercase SHA-256 of its exact bytes. Sort the paths
ordinally, serialize each row as `<relative-path>\t<lowercase-file-sha256>`, join
rows with LF, append one trailing LF, encode UTF-8 without BOM, and SHA-256 the
payload. The resulting lowercase digest is the stable planning-bundle ID.

Before approval, run this read-only recipe from repository root in Windows
PowerShell 5.1 or PowerShell 7. It prints the two component hashes and stable
bundle digest used in the approval request and writes no file:

```powershell
$paths = [string[]]@(
  'docs/implementation/plans/MILESTONE_03_BOUNDED_SYNTHETIC_CONFIGURATION_PREPARATION_IMPLEMENTATION_PLAN.md',
  'docs/implementation/plans/M03_PREPARATION_V1_SCHEMA_APPENDIX.md'
)
[Array]::Sort($paths, [StringComparer]::Ordinal)
$rows = foreach ($path in $paths) {
  if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { throw "Missing bundle file: $path" }
  $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  [pscustomobject]@{ path = $path; sha256 = $hash }
}
$utf8 = [Text.UTF8Encoding]::new($false)
$payload = (($rows | ForEach-Object { "$($_.path)`t$($_.sha256)" }) -join "`n") + "`n"
$sha256 = [Security.Cryptography.SHA256]::Create()
try {
  $bundle = ([BitConverter]::ToString(
    $sha256.ComputeHash($utf8.GetBytes($payload))
  )).Replace('-', '').ToLowerInvariant()
} finally {
  $sha256.Dispose()
}
[pscustomobject]@{ bundle_sha256 = $bundle; components = $rows } |
  ConvertTo-Json -Depth 4
```

The future `PLAN_APPROVAL.md` contains exactly one JSON object between the
literal markers `<!-- BEGIN M03 PLAN APPROVAL JSON -->` and
`<!-- END M03 PLAN APPROVAL JSON -->`. Its schema is:

```json
{
  "schema_version": "stayza.m03-preparation-plan-approval.v1",
  "reviewer_identity": "<RESPONSIBLE_HUMAN_DISPLAY_NAME_OR_STABLE_ID>",
  "reviewer_role": "Project owner / responsible human",
  "decision": "approved",
  "decision_date": "<YYYY-MM-DD>",
  "authority_expires_at": "2026-11-11",
  "planning_bundle_sha256": "<VALIDATED_BUNDLE_SHA256>",
  "components": [
    {"path": "<ORDINALLY_FIRST_PATH>", "sha256": "<LOWERCASE_SHA256>"},
    {"path": "<ORDINALLY_SECOND_PATH>", "sha256": "<LOWERCASE_SHA256>"}
  ],
  "exact_approval_wording": "<EXACT_SINGLE_LINE_APPROVAL_SENTENCE>",
  "scope": ["local", "ci", "synthetic-only", "M03 preparation under CR-0004"],
  "exclusions": ["M02 acceptance", "M03 acceptance", "M04 entry", "real or candidate hotel data", "imports or uploads", "rates or availability", "bookings or payments", "providers or recurring spend", "deployment or public claims", "commit push or merge"],
  "commit_push_merge_authorized": false
}
```

`reviewer_identity` must be 1-160 Unicode characters after trimming, must not
begin with `<` or end with `>`, and must contain the responsible human's actual
display name or stable project identity. Generic non-empty/responsible-human,
placeholder, unfinished-work, unknown, and replacement template markers are
forbidden case-insensitively. The value is an approval attribution, not
authentication material or a secret.

After mechanical finalization and before Task 0, rerun the component recipe and
this read-only fail-closed validation. The validation must be copied/executed
exactly from this already approved plan; it writes no repository or external
file. It deliberately invokes the already-synchronized repository
`.venv\Scripts\python.exe` and fails if that pinned environment is absent; it
does not invoke `uv`, install a tool, or create a cache during approval
validation:

~~~~powershell
$python = Resolve-Path -LiteralPath '.venv\Scripts\python.exe'
@'
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
from pathlib import Path


def reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    value: dict[str, object] = {}
    for key, item in pairs:
        if key in value:
            raise ValueError(f"duplicate JSON key: {key}")
        value[key] = item
    return value


def load_json_exact(text: str) -> object:
    return json.loads(text, object_pairs_hook=reject_duplicate_keys)


root = Path.cwd()
record_path = root / "docs/implementation/evidence/milestone-03-preparation/PLAN_APPROVAL.md"
if not record_path.is_file():
    raise SystemExit("Missing PLAN_APPROVAL.md")
record_text = record_path.read_text(encoding="utf-8")
pattern = re.compile(
    r"\s*<!-- BEGIN M03 PLAN APPROVAL JSON -->\s*```json\s*(\{.*\})\s*```\s*"
    r"<!-- END M03 PLAN APPROVAL JSON -->\s*",
    re.DOTALL,
)
marked = list(pattern.finditer(record_text))
match = pattern.fullmatch(record_text)
if len(marked) != 1 or match is None:
    raise SystemExit("Approval record must contain exactly one marked JSON object and no other content")
record = load_json_exact(match.group(1))
if not isinstance(record, dict):
    raise SystemExit("Approval JSON must be an object")

required_record_fields = {
    "schema_version", "reviewer_identity", "reviewer_role", "decision",
    "decision_date", "authority_expires_at", "planning_bundle_sha256",
    "components", "exact_approval_wording", "scope", "exclusions",
    "commit_push_merge_authorized",
}
if set(record) != required_record_fields:
    raise SystemExit("Approval record field set mismatch")

paths = sorted([
    "docs/implementation/plans/MILESTONE_03_BOUNDED_SYNTHETIC_CONFIGURATION_PREPARATION_IMPLEMENTATION_PLAN.md",
    "docs/implementation/plans/M03_PREPARATION_V1_SCHEMA_APPENDIX.md",
])
components = [
    {"path": path, "sha256": hashlib.sha256((root / path).read_bytes()).hexdigest()}
    for path in paths
]
payload = "".join(f"{item['path']}\t{item['sha256']}\n" for item in components).encode("utf-8")
bundle = hashlib.sha256(payload).hexdigest()
expected_scope = ["local", "ci", "synthetic-only", "M03 preparation under CR-0004"]
expected_exclusions = [
    "M02 acceptance", "M03 acceptance", "M04 entry",
    "real or candidate hotel data", "imports or uploads",
    "rates or availability", "bookings or payments",
    "providers or recurring spend", "deployment or public claims",
    "commit push or merge",
]
expected_wording = (
    "I approve the exact Milestone 3 bounded synthetic configuration preparation planning "
    f"bundle SHA-256 {bundle} for local/CI synthetic-only implementation under CR-0004 and "
    "authorize only the disclosed mechanical approval-record finalization. I acknowledge "
    "that this does not accept M02 or M03, begin M04, authorize real/candidate hotel data, "
    "imports/uploads, rates, availability, bookings, payments, providers, deployment, "
    "public claims, recurring spend, or any commit/push/merge."
)
forbidden_identity_markers = (
    "NON_EMPTY",
    "RESPONSIBLE_HUMAN",
    "PLACEHOLDER",
    "TO" + "DO",
    "T" + "BD",
    "UNKNOWN",
    "REPLACE",
)

checks = [
    (record["schema_version"] == "stayza.m03-preparation-plan-approval.v1", "Wrong approval schema"),
    (
        isinstance(record["reviewer_identity"], str)
        and record["reviewer_identity"] == record["reviewer_identity"].strip()
        and 1 <= len(record["reviewer_identity"]) <= 160
        and not record["reviewer_identity"].startswith("<")
        and not record["reviewer_identity"].endswith(">")
        and not any(
            marker.casefold() in record["reviewer_identity"].casefold()
            for marker in forbidden_identity_markers
        )
        and not any(ord(char) < 32 or ord(char) == 127 for char in record["reviewer_identity"]),
        "Reviewer identity is missing, unbounded, non-canonical, or still a template",
    ),
    (record["reviewer_role"] == "Project owner / responsible human", "Reviewer role mismatch"),
    (record["decision"] == "approved", "Decision is not approved"),
    (record["authority_expires_at"] == "2026-11-11", "Authority expiry mismatch"),
    (record["planning_bundle_sha256"] == bundle, "Bundle digest mismatch"),
    (record["exact_approval_wording"] == expected_wording, "Approval wording mismatch"),
    (type(record["commit_push_merge_authorized"]) is bool and not record["commit_push_merge_authorized"], "Commit/push/merge boundary mismatch"),
    (record["scope"] == expected_scope, "Scope mismatch"),
    (record["exclusions"] == expected_exclusions, "Exclusions mismatch"),
    (record["components"] == components, "Component records mismatch"),
]
for passed, message in checks:
    if not passed:
        raise SystemExit(message)
if not all(isinstance(item, dict) and set(item) == {"path", "sha256"} for item in record["components"]):
    raise SystemExit("Component field set mismatch")

if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", record["decision_date"]):
    raise SystemExit("Decision date format mismatch")
decision_date = dt.date.fromisoformat(record["decision_date"])
expiry_date = dt.date.fromisoformat(record["authority_expires_at"])
today = dt.datetime.now(dt.timezone.utc).date()
if not dt.date(2026, 8, 13) <= decision_date <= today <= expiry_date:
    raise SystemExit("Decision date or CR-0004 authority window invalid")

cr = (root / "docs/00-governance/change-requests/CR-0004-assumption-gated-m03-preparation.md").read_text(encoding="utf-8")
required_cr_lines = [
    "- Status: `Implemented`",
    "- Implementation date: 2026-08-13",
    "- Reviewed candidate identifier: `7341734e0c573c3113e108b8f7cc8367fcd84bd545acd1bb8c074cee8f2526f6`",
    "- Revalidation date: 2026-11-11",
]
for line in required_cr_lines:
    if sum(candidate == line for candidate in cr.splitlines()) != 1:
        raise SystemExit(f"CR-0004 exact authority line missing or duplicated: {line}")

catalog = load_json_exact((root / "machine/human-decisions.json").read_text(encoding="utf-8"))
decisions = [item for item in catalog["decisions"] if item.get("id") == "CR-0004"]
if len(decisions) != 1 or decisions[0].get("status") != "accepted" or decisions[0].get("expires_at") != "2026-11-11":
    raise SystemExit("CR-0004 machine decision missing, duplicated, inactive, or expired")

print("M03 preparation planning approval: VALID")
'@ | & $python
if ($LASTEXITCODE -ne 0) { throw 'M03 preparation planning approval validation failed' }
~~~~

After the responsible human supplies the exact approval sentence below, the
only mechanically authorized planning-finalization edits are:

- create
  `docs/implementation/evidence/milestone-03-preparation/PLAN_APPROVAL.md` with
  the reviewer, UTC/date, exact sentence, bundle digest, both component hashes,
  scope, exclusions, CR-0004 window, and no-commit/no-push boundary;
- change only the current approval-state sentences in
  `docs/implementation/plans/README.md` and `docs/implementation/status.md` from
  awaiting approval to approved-but-Task-0/not-product-code status;
- refresh `machine/documentation-manifest.json`; and
- rerun the planning-candidate verification commands plus the exact approval
  validation above and report the final approval-record hash externally.

This mechanical set does not edit either approved bundle file and does not
authorize code, staging, commit, push, merge, deployment, evidence promotion, or
milestone acceptance. Task 0 remains blocked until the synchronized approval
record validates.

Approval template (replace `<VALIDATED_BUNDLE_SHA256>` with the digest in the
final handoff):

> I approve the exact Milestone 3 bounded synthetic configuration preparation
> planning bundle SHA-256 `<VALIDATED_BUNDLE_SHA256>` for local/CI
> synthetic-only implementation under CR-0004 and authorize only the disclosed
> mechanical approval-record finalization. I acknowledge that this does not
> accept M02 or M03, begin M04, authorize real/candidate hotel data,
> imports/uploads, rates, availability, bookings, payments, providers,
> deployment, public claims, recurring spend, or any commit/push/merge.

Until that exact decision is recorded and synchronized, Task 0 and all product
implementation remain blocked.
