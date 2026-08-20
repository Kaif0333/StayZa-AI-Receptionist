# Milestone 3 preparation v1 physical schema and API appendix

**Artifact state:** Immutable planning-bundle artifact; the current approval
decision is recorded only in the separate `PLAN_APPROVAL.md` record

**Prepared:** 13 August 2026

**Companion plan:** MILESTONE_03_BOUNDED_SYNTHETIC_CONFIGURATION_PREPARATION_IMPLEMENTATION_PLAN.md

**Schema version:** stayza.property-configuration.v1

**Data/source mode:** synthetic / manual

## Authority and non-expansion rule

This appendix freezes the physical schema, state, API, redaction,
canonicalization, and migration choices needed to implement the bounded
preparation plan. It does not authorize implementation until the responsible
human approves the exact two-file bundle.

The appendix is deliberately additive. Migration 0009 must not alter any
existing M01 column, value, default, API request, API response, service,
repository, state transition, or history. In particular:

- no column or foreign key is added to properties;
- properties.name, timezone, currency, address, contact, status, code, and
  version remain M01-only compatibility facts;
- M01 property values are never copied into, inferred as, or projected from an
  M03 configuration;
- the current M03 publication is the single version row in PUBLISHED state
  selected through its partial unique index;
- stable identity and scope registries are organization/property scoped;
  snapshot facts are additionally configuration-version scoped; and
- no table, DTO, command, trigger, or enum may represent import/upload,
  operational room state, availability, inventory, rate, price, fee, quote,
  hold, reservation, booking, payment, provider, message, call, AI, or
  production activation behavior.

Any implementation need that changes a field, enum, nullability, bound,
identity, deletion rule, redaction rule, canonical byte, or state transition
below stops before migration 0009 and requires approval of a new bundle.

## PostgreSQL and naming conventions

- Schema: public.
- Primary IDs: UUID, NOT NULL, DEFAULT gen_random_uuid().
- Timestamps: TIMESTAMP WITH TIME ZONE, NOT NULL, DEFAULT now(), stored in UTC.
- Local wall-clock values: TIME WITHOUT TIME ZONE.
- Dates: DATE.
- Fixed decimal room size: NUMERIC(8,2); it is serialized as a two-decimal JSON
  string and never as a binary floating-point number.
- Digests/HMACs: BYTEA with CHECK octet_length(value) = 32.
- Human text and codes: TEXT with explicit length/format checks. Optional text
  is NULL, never an empty string.
- Every foreign key uses ON UPDATE RESTRICT and ON DELETE RESTRICT. There is no
  ON DELETE CASCADE in this schema.
- Constraint names use the repository convention pk_<table>,
  fk_<table>_<local-purpose>, uq_<table>_<purpose>,
  ck_<table>_<purpose>, and ix_<table>_<purpose>.
- Every foreign key receives deterministic local-column index coverage under
  the exact expansion rule below; PostgreSQL does not create those indexes
  automatically.
- All application-written UUIDs and timestamps are server generated. Request
  bodies cannot supply organization_id, property_id,
  configuration_version_id, snapshot-row id, actor id, digest, normalized key,
  revision, lifecycle state, or timestamp.

Length checks count Unicode code points with char_length after service
normalization. The service applies NFC to display text, trims outer whitespace,
rejects control characters other than a single ordinary space, and rejects an
empty result. Database checks enforce the post-normalization length and
non-empty invariant. Derived key columns are server-only and are recomputed
and compared on every write; they use NFKC, Unicode casefold, trimmed/collapsed
ASCII spaces.

The exact lowercase stable-code database pattern is
^[a-z0-9][a-z0-9._-]{0,63}$. Fixture_id is the only identifier using the
case-preserving pattern stated in its table.

### Shared exact column sets

The following definitions are literal column expansions used by the table
specifications below.

**StableIdentityColumns**

| Column | Type | Null | Default |
|---|---|---:|---|
| id | UUID | no | gen_random_uuid() |
| organization_id | UUID | no | none |
| property_id | UUID | no | none |
| created_at | TIMESTAMPTZ | no | now() |

It has primary key id, unique (id, organization_id, property_id), and foreign
key (property_id, organization_id) to properties(id, organization_id).

**VersionedRowColumns**

| Column | Type | Null | Default |
|---|---|---:|---|
| id | UUID | no | gen_random_uuid() |
| organization_id | UUID | no | none |
| property_id | UUID | no | none |
| configuration_version_id | UUID | no | none |
| created_at | TIMESTAMPTZ | no | now() |
| updated_at | TIMESTAMPTZ | no | now() |

It has primary key id and foreign key
(configuration_version_id, organization_id, property_id) to
property_configuration_versions(id, organization_id, property_id).

**LineageRowColumns**

LineageRowColumns is VersionedRowColumns plus logical_id UUID NOT NULL with no
default exposed to callers; the service generates it on create and retains it
when cloning. Each lineage table has unique
(configuration_version_id, logical_id) and unique
(logical_id, configuration_version_id, organization_id, property_id).
logical_id is comparison lineage only, not a future operational identity.

All versioned tables also have an index
(organization_id, property_id, configuration_version_id). Every stable
identity table has an index (organization_id, property_id, id).

### Deterministic foreign-key index expansion

For every foreign key declared anywhere in this appendix, migration 0009 creates
a B-tree index whose leading columns are the FK's local columns in the exact
declared order, unless a primary key, unique constraint/index, or already
required ordinary index has the same leading columns and covers every row on
which that FK is non-NULL. A nullable single-column or nullable-leading FK index
uses `WHERE <first_local_column> IS NOT NULL`; a non-null FK index is not
partial. No narrower predicate counts as coverage. Additional query indexes
listed by a table remain required even when this rule adds another order.

This expansion explicitly covers, rather than silently omits:

- every version header actor FK (created, last-edited, submitted, reviewed,
  published, and abandoned), plus based_on_version and property scope;
- command actor, source-version, result-version, and property scope;
- knowledge owner and reviewer;
- the common version FK on every snapshot/link table;
- every stable-identity, lineage, hierarchy, code-mix, bed, room, and amenity
  relationship FK; and
- each scope/stable-identity property FK.

Index names follow `ix_<table>_<local-purpose>` from the FK constraint purpose.
Schema-contract tests introspect `pg_constraint` and `pg_index` and fail if any
FK lacks this coverage, if a partial predicate omits a non-NULL FK row, or if an
unreviewed duplicate/redundant FK index is added.

## Closed values

These are case-sensitive database and API values.

| Name | Values |
|---|---|
| version status | DRAFT, IN_REVIEW, CHANGES_REQUESTED, PUBLISHED, SUPERSEDED, ABANDONED |
| structural state | empty, started, valid |
| property type | hotel, resort, guest_house, hostel, serviced_apartment, homestay, other |
| fact state | not_configured, unknown, not_offered, configured |
| contact purpose | front_desk, reservations, manager_on_duty, emergency, billing, other |
| contact channel | phone, email, whatsapp, other |
| reception state | closed, open_interval, open_24_hours |
| code-mix evaluation | untested, evaluation_pending, synthetic_tested |
| smoking fact | not_configured, unknown, non_smoking, smoking_allowed, mixed |
| size unit | sqm, sqft |
| bed kind | single, double, queen, king, twin, bunk, sofa_bed, futon, other |
| amenity category | room, bathroom, accessibility, connectivity, food_beverage, parking_transport, safety, property, other |
| tax mode | inclusive, exclusive |
| policy category | check_in, check_out, cancellation, no_show, child, extra_bed, identity, parking, accessibility, smoking, pet, early_check_in, late_check_out, deposit, other |
| policy value type | text, boolean, integer, local_time, duration_minutes, date |
| knowledge category | directions, transport, dining, wifi, parking, landmark, emergency, invoice, faq, other |
| source mode | manual |
| data mode | synthetic |

## Registry and identity tables

### property_configuration_scopes

This table is not versioned and has no HTTP write operation.

| Column | Type | Null | Default / bound |
|---|---|---:|---|
| property_id | UUID | no | none |
| organization_id | UUID | no | none |
| data_mode | TEXT | no | 'synthetic'; must equal synthetic |
| fixture_id | TEXT | no | normalized ASCII identifier, 1-160 |
| fixture_manifest_sha256 | BYTEA | no | exactly 32 bytes |
| created_at | TIMESTAMPTZ | no | now() |
| updated_at | TIMESTAMPTZ | no | now() |

Constraints:

- primary key (property_id, organization_id);
- foreign key (property_id, organization_id) to
  properties(id, organization_id);
- fixture_id matches ^[A-Za-z0-9][A-Za-z0-9._-]{0,159}$; and
- the pair (fixture_id, fixture_manifest_sha256) must equal an entry in the
  versioned local fixture manifest before the guarded seed writes it. This last
  comparison is a seed/service invariant because the manifest is not a
  database relation.

The migration/seed owner may insert/update/delete a scope during guarded
fixture setup/cleanup. stayza_app receives SELECT only.

### Stable physical identity tables

The following five tables consist of exactly StableIdentityColumns and no
descriptive, status, retirement, or updated_at column:

- property_building_identities
- property_wing_identities
- property_floor_identities
- property_room_type_identities
- property_room_identities

An identity UUID, once created, is never reassigned, reused for another entity,
or deleted by a runtime route. Removing an entity from a draft removes only that
version's snapshot row and may leave a reserved identity with no current
snapshot. This bounded lane does not infer retirement or operational state from
that absence; any future retirement model requires field reconciliation and a
separate approved schema change.

stayza_app may SELECT and INSERT. UPDATE, DELETE, and TRUNCATE are revoked.
An insert is valid only for the current RLS organization/property. There is no
runtime delete API. A transaction that creates an identity must create its
draft snapshot in the same transaction; rollback removes both. A later draft
deletion removes only the snapshot and leaves the identity dormant.

## Aggregate and command tables

### property_configuration_versions

| Column | Type | Null | Default / bound |
|---|---|---:|---|
| id | UUID | no | gen_random_uuid() |
| organization_id | UUID | no | none |
| property_id | UUID | no | none |
| revision_number | INTEGER | no | >= 1 |
| schema_version | TEXT | no | 'stayza.property-configuration.v1' only |
| data_mode | TEXT | no | 'synthetic' only |
| source_mode | TEXT | no | 'manual' only |
| status | TEXT | no | 'DRAFT'; closed version-status values |
| version | INTEGER | no | 1; >= 1 |
| based_on_version_id | UUID | yes | none |
| content_sha256 | BYTEA | no | exactly 32 bytes |
| created_by_user_id | UUID | no | none |
| last_edited_by_user_id | UUID | no | none |
| submitted_by_user_id | UUID | yes | none |
| submitted_at | TIMESTAMPTZ | yes | none |
| reviewed_by_user_id | UUID | yes | none |
| reviewed_at | TIMESTAMPTZ | yes | none |
| review_note | TEXT | yes | 1-1000 |
| published_by_user_id | UUID | yes | none |
| published_at | TIMESTAMPTZ | yes | none |
| superseded_at | TIMESTAMPTZ | yes | none |
| abandoned_by_user_id | UUID | yes | none |
| abandoned_at | TIMESTAMPTZ | yes | none |
| abandon_reason | TEXT | yes | 1-1000 |
| created_at | TIMESTAMPTZ | no | now() |
| updated_at | TIMESTAMPTZ | no | now() |

Keys and foreign keys:

- primary key id;
- unique (id, organization_id, property_id);
- unique (organization_id, property_id, revision_number);
- foreign key (property_id, organization_id) to
  properties(id, organization_id);
- foreign key
  (based_on_version_id, organization_id, property_id) to
  property_configuration_versions(id, organization_id, property_id);
- every actor column references users(id);
- all foreign keys are RESTRICT; and
- based_on_version_id cannot equal id.

Indexes:

- unique partial (organization_id, property_id) WHERE status IN
  ('DRAFT','IN_REVIEW','CHANGES_REQUESTED');
- unique partial (organization_id, property_id) WHERE status = 'PUBLISHED';
- (organization_id, property_id, revision_number DESC, id);
- (organization_id, property_id, status, revision_number DESC, id); and
- (based_on_version_id) WHERE based_on_version_id IS NOT NULL.

State-field checks:

- submitted_by_user_id and submitted_at are either both NULL or both non-NULL;
- reviewed_by_user_id and reviewed_at are either both NULL or both non-NULL;
- review_note is NULL when reviewed_by_user_id is NULL;
- published_by_user_id and published_at are either both NULL or both non-NULL;
- abandoned_by_user_id, abandoned_at, and abandon_reason are either all NULL
  or all non-NULL;
- DRAFT has no submitted, reviewed, published, superseded, or abandoned fields;
- IN_REVIEW has submitted fields and no reviewed, published, superseded, or
  abandoned fields;
- CHANGES_REQUESTED has submitted fields and the complete reviewed triplet,
  with no published/superseded/abandoned fields;
- PUBLISHED has submitted, reviewed, and published fields and no superseded or
  abandoned fields;
- SUPERSEDED has submitted, reviewed, published, and superseded timestamps and
  no abandoned fields;
- ABANDONED has the complete abandoned triplet and no published or superseded
  fields; it may retain complete submit/review fields from its earlier state;
- submitted_at, reviewed_at, published_at, superseded_at, and abandoned_at
  cannot precede created_at, and superseded_at cannot precede published_at.

A fresh empty draft stores the empty-snapshot digest pinned below. Clones use
the current PUBLISHED version as based_on_version_id. An empty first draft has
NULL based_on_version_id. Service validation plus a transition trigger requires
a clone base to be PUBLISHED or SUPERSEDED in the same property.

### property_configuration_commands

| Column | Type | Null | Default / bound |
|---|---|---:|---|
| id | UUID | no | gen_random_uuid() |
| organization_id | UUID | no | none |
| property_id | UUID | no | none |
| configuration_version_id | UUID | yes | NULL only for draft.create |
| purpose | TEXT | no | closed list below |
| actor_user_id | UUID | no | none |
| key_id | TEXT | no | exact safe identifier rule below |
| key_verifier | BYTEA | no | exactly 32 bytes |
| key_hash | BYTEA | no | exactly 32 bytes |
| request_fingerprint | BYTEA | no | exactly 32 bytes |
| expected_version | INTEGER | yes | NULL only for draft.create; otherwise >= 1 |
| result_http_status | INTEGER | no | 200-299 |
| result_configuration_version_id | UUID | no | none |
| result_revision_number | INTEGER | no | >= 1 |
| result_status | TEXT | no | closed version status |
| result_aggregate_version | INTEGER | no | >= 1 |
| result_resource_ids | UUID[] | no | empty array; cardinality 0-100, no NULLs |
| completion_state | TEXT | no | 'completed' only |
| created_at | TIMESTAMPTZ | no | now() |
| completed_at | TIMESTAMPTZ | no | now(); >= created_at |

Closed purpose values:

- draft.create
- section.basics.replace
- section.structure.batch
- section.rooms.batch
- section.guest_information.batch
- rooms.generate
- lifecycle.submit
- lifecycle.request_changes
- lifecycle.publish
- lifecycle.abandon

Keys and checks:

- primary key id;
- foreign key (property_id, organization_id) to properties;
- nullable composite foreign key
  (configuration_version_id, organization_id, property_id) to versions;
- composite foreign key
  (result_configuration_version_id, organization_id, property_id) to versions;
- actor_user_id references users(id);
- key_id matches `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$`;
- key_verifier is the domain-separated HMAC verifier for the exact configured
  key material identified by key_id;
- draft.create requires configuration_version_id and expected_version NULL;
- every other purpose requires configuration_version_id and expected_version
  non-NULL;
- result_resource_ids are stored in ascending UUID order and contain no
  duplicate; the service verifies ordering/uniqueness and database checks
  cardinality/no NULL;
- unique partial (organization_id, property_id, purpose, key_hash) WHERE
  configuration_version_id IS NULL; and
- unique partial (organization_id, property_id, configuration_version_id,
  purpose, key_hash) WHERE configuration_version_id IS NOT NULL.

The command row is inserted complete in the same transaction as its domain
mutation and audit record, after the property aggregate mutex has serialized
the request. stayza_app gets SELECT and INSERT only. UPDATE, DELETE, and
TRUNCATE are revoked; a trigger rejects them for every role except the guarded
migration/fixture cleanup path. No raw idempotency key, request body, response
body, contact/address/policy/knowledge value, or canonical snapshot is stored.

## Versioned snapshot tables

Unless a table says otherwise, every text value is NFC/trimmed, every optional
text value is NULL rather than empty, sort_order is INTEGER NOT NULL DEFAULT 0
with 0 <= sort_order <= 10000, and every relationship is RESTRICT.

### property_configuration_basics

VersionedRowColumns plus:

| Column | Type | Null | Bound / rule |
|---|---|---:|---|
| display_name | TEXT | no | 1-160 |
| property_type | TEXT | no | closed property type |
| property_type_other_label | TEXT | yes | 1-160; required iff type=other |
| address_line_1 | TEXT | yes | 1-240 |
| address_line_2 | TEXT | yes | 1-240 |
| landmark | TEXT | yes | 1-240 |
| city | TEXT | yes | 1-160 |
| region | TEXT | yes | 1-160 |
| postal_code | TEXT | yes | 1-32 |
| country_code | TEXT | yes | exactly two uppercase ASCII letters |
| website_url | TEXT | yes | 1-2048; HTTPS and host ends .invalid |
| check_in_local_time | TIME | yes | second precision |
| check_out_local_time | TIME | yes | second precision |
| timezone | TEXT | no | 1-64; pinned IANA registry member |
| currency | TEXT | no | exactly three uppercase ASCII letters; pinned ISO 4217 member |

There is unique (configuration_version_id). The service rejects URI userinfo,
fragments, non-default embedded credentials, IP literals, and a host that is
not exactly invalid or a subdomain ending .invalid. Query strings are allowed
only when empty in v1. Country code is syntactically constrained only; this
lane does not add an unreviewed country registry.

primary_locale is not a physical basics column. The API basics projection
derives it from the unique language row with sort_order=0. This resolves the
plan's references to a basics locale projection without creating a second
source of truth.

### property_configuration_reception_periods

LineageRowColumns plus weekday INTEGER NOT NULL (0=Monday through 6=Sunday),
sort_order, state TEXT NOT NULL, open_local_time TIME NULL,
close_local_time TIME NULL, and closes_next_day BOOLEAN NOT NULL DEFAULT false.

Constraints:

- unique (configuration_version_id, weekday, sort_order);
- state is a closed reception state;
- open_interval requires both times; closed/open_24_hours require both NULL;
- closes_next_day may be true only for open_interval;
- an open interval cannot have equal open/close time;
- at most four open_interval rows per weekday, enforced by service validation;
- closed or open_24_hours must be the sole row for that weekday, enforced by
  publication and batch validation; and
- overlapping intervals after next-day expansion are rejected by pure and
  publication validation.

### property_configuration_code_mix_profiles

LineageRowColumns plus code TEXT NOT NULL (lowercase stable-code pattern,
1-64), label TEXT NOT NULL (1-160), evaluation_state TEXT NOT NULL
DEFAULT 'untested', and sort_order.

Unique (configuration_version_id, code), unique
(configuration_version_id, sort_order), and closed evaluation state apply.

### property_configuration_code_mix_profile_members

VersionedRowColumns plus profile_logical_id UUID NOT NULL, language_tag TEXT
NOT NULL (1-64; preferred pinned BCP-47 tag), and sort_order.

Constraints:

- composite foreign key (profile_logical_id, configuration_version_id,
  organization_id, property_id) to the matching profile lineage;
- unique (configuration_version_id, profile_logical_id, language_tag);
- unique (configuration_version_id, profile_logical_id, sort_order); and
- every profile has 2-20 distinct members in every mutable and immutable state,
  member sort_order is contiguous from zero, and every tag exists in the same
  version's language rows; profiles are never production activation.

This normalized child table is the ordered-member representation; no TEXT[],
JSONB, or comma-separated member column exists on the profile.

### property_configuration_languages

LineageRowColumns plus language_tag TEXT NOT NULL (1-64; preferred pinned
BCP-47 tag), code_mix_profile_logical_id UUID NULL, and sort_order.

Constraints:

- unique (configuration_version_id, language_tag);
- unique (configuration_version_id, sort_order);
- nullable composite foreign key (code_mix_profile_logical_id,
  configuration_version_id, organization_id, property_id) to a same-version
  code-mix profile;
- sort orders are contiguous from zero at publication, so exactly one order
  zero row is the primary locale; and
- a referenced profile must contain language_tag as a member.

The final two cross-row rules are enforced by pure validation and the
publication trigger.

### property_configuration_contacts

LineageRowColumns plus purpose TEXT NOT NULL, label TEXT NOT NULL (1-160),
synthetic_name TEXT NULL (1-160), channel TEXT NOT NULL, normalized_value TEXT
NULL (1-240), schedule_note TEXT NULL (1-240), priority INTEGER NOT NULL
DEFAULT 0 (0-10000), and fact_state TEXT NOT NULL DEFAULT 'not_configured'.

Constraints:

- closed purpose/channel/fact-state values;
- configured requires normalized_value; other fact states require it NULL;
- unique (configuration_version_id, logical_id);
- unique (configuration_version_id, purpose, channel, priority, logical_id);
- email values must use a host ending .invalid;
- phone/whatsapp values must match the exact manifest-owned non-routable
  sentinel grammar ^[+]999-[0-9]{4}-[0-9]{4}$; and
- other-channel configured values must begin synthetic: and be at most 240
  characters.

The manifest also allowlists the complete sentinel values; syntax alone never
opts a value into the fixture.

### property_configuration_buildings

VersionedRowColumns plus building_identity_id UUID NOT NULL, name TEXT NOT NULL
(1-160), name_key TEXT NOT NULL (1-320), code TEXT NOT NULL (1-64 lowercase
stable-code pattern), and sort_order.

Constraints:

- composite FK (building_identity_id, organization_id, property_id) to the
  building identity registry;
- unique (building_identity_id, configuration_version_id, organization_id,
  property_id);
- unique (configuration_version_id, building_identity_id);
- unique (configuration_version_id, name_key);
- unique (configuration_version_id, code); and
- unique (configuration_version_id, sort_order).

### property_configuration_wings

VersionedRowColumns plus wing_identity_id UUID NOT NULL,
building_identity_id UUID NOT NULL, name TEXT NOT NULL (1-160),
name_key TEXT NOT NULL (1-320), code TEXT NOT NULL (1-64 lowercase stable-code
pattern), and sort_order.

Constraints:

- both stable identities have tenant/property composite FKs;
- (building_identity_id, configuration_version_id, organization_id,
  property_id) references a same-version building snapshot;
- unique (wing_identity_id, configuration_version_id, organization_id,
  property_id);
- unique (configuration_version_id, wing_identity_id);
- unique (configuration_version_id, building_identity_id, name_key);
- unique (configuration_version_id, building_identity_id, code); and
- unique (configuration_version_id, building_identity_id, sort_order).

### property_configuration_floors

VersionedRowColumns plus floor_identity_id UUID NOT NULL,
building_identity_id UUID NULL, wing_identity_id UUID NULL, label TEXT NOT NULL
(1-160), label_key TEXT NOT NULL (1-320), floor_number INTEGER NULL (-100 to
1000), and sort_order.

Constraints:

- all supplied stable identities have tenant/property composite FKs;
- each supplied building/wing has a same-version snapshot FK;
- wing_identity_id requires building_identity_id;
- the ancestry constraint trigger verifies the wing belongs to the supplied
  building;
- unique (floor_identity_id, configuration_version_id, organization_id,
  property_id);
- unique (configuration_version_id, floor_identity_id);
- unique index (configuration_version_id, building_identity_id,
  wing_identity_id, label_key) NULLS NOT DISTINCT;
- unique index (configuration_version_id, building_identity_id,
  wing_identity_id, floor_number) NULLS NOT DISTINCT WHERE floor_number IS NOT
  NULL; and
- unique index (configuration_version_id, building_identity_id,
  wing_identity_id, sort_order) NULLS NOT DISTINCT.

Both hierarchy columns may be NULL for a property-level floor.

### property_configuration_room_types

VersionedRowColumns plus room_type_identity_id UUID NOT NULL, name TEXT NOT
NULL (1-160), name_key TEXT NOT NULL (1-320), description TEXT NULL (1-4000),
base_occupancy INTEGER NOT NULL, max_occupancy INTEGER NOT NULL,
size_value NUMERIC(8,2) NULL, size_unit TEXT NULL, smoking_fact TEXT NOT NULL
DEFAULT 'not_configured', accessibility_summary TEXT NULL (1-4000), and
sort_order.

Constraints:

- stable identity composite FK;
- 1 <= base_occupancy <= max_occupancy <= 100;
- size_value and size_unit are both NULL or both non-NULL;
- 0 < size_value <= 100000.00;
- size_unit and smoking_fact are closed values;
- unique (room_type_identity_id, configuration_version_id, organization_id,
  property_id);
- unique (configuration_version_id, room_type_identity_id);
- unique (configuration_version_id, name_key); and
- unique (configuration_version_id, sort_order).

### property_configuration_room_type_beds

LineageRowColumns plus room_type_identity_id UUID NOT NULL, bed_kind TEXT NOT
NULL, bed_kind_other_label TEXT NULL (1-160), count INTEGER NOT NULL, and
sort_order.

Constraints:

- stable room-type identity and same-version room-type snapshot composite FKs;
- 1 <= count <= 20;
- other label is required iff bed_kind=other;
- unique (configuration_version_id, room_type_identity_id, sort_order); and
- unique (configuration_version_id, room_type_identity_id, bed_kind,
  bed_kind_other_label) NULLS NOT DISTINCT.

The sum of counts for one room type must be <= 100.

### property_configuration_rooms

VersionedRowColumns plus room_identity_id UUID NOT NULL, room_number TEXT NOT
NULL (1-64), room_number_key TEXT NOT NULL (1-128),
room_type_identity_id UUID NOT NULL, building_identity_id UUID NULL,
wing_identity_id UUID NULL, floor_identity_id UUID NULL, notes TEXT NULL
(1-500), fact_state TEXT NOT NULL DEFAULT 'configured', and sort_order.

Constraints:

- all supplied stable identities have tenant/property composite FKs;
- the room type and every supplied hierarchy object have same-version snapshot
  FKs;
- wing requires building; floor may be property-level but, when the floor
  snapshot names a building/wing, the room must name the exact same path;
- the ancestry trigger verifies the complete supplied path;
- fact_state is closed and is configuration presence only, never condition,
  occupancy, cleanliness, sellability, or availability;
- unique (room_identity_id, configuration_version_id, organization_id,
  property_id);
- unique (configuration_version_id, room_identity_id);
- unique (configuration_version_id, room_number_key); and
- unique (configuration_version_id, sort_order).

### property_configuration_amenities

LineageRowColumns plus code TEXT NOT NULL (lowercase stable-code pattern,
1-64), name TEXT NOT NULL (1-160), name_key TEXT NOT NULL (1-320),
category TEXT NOT NULL, fact_state TEXT NOT NULL DEFAULT 'not_configured', and
sort_order.

Unique (configuration_version_id, code), unique
(configuration_version_id, name_key), unique
(configuration_version_id, sort_order), and closed category/fact state apply.

### property_configuration_room_type_amenities

LineageRowColumns plus room_type_identity_id UUID NOT NULL and
amenity_logical_id UUID NOT NULL. Both registries/snapshots are bound through
same-version composite FKs. Unique
(configuration_version_id, room_type_identity_id, amenity_logical_id) applies.

### property_configuration_room_amenities

LineageRowColumns plus room_identity_id UUID NOT NULL and amenity_logical_id
UUID NOT NULL. Both registries/snapshots are bound through same-version
composite FKs. Unique
(configuration_version_id, room_identity_id, amenity_logical_id) applies.
Accessibility-specific facts use an amenity whose category is accessibility;
a deferred publication check enforces this when an accessibility relationship
is represented.

### property_configuration_meal_plans

LineageRowColumns plus code TEXT NOT NULL (lowercase stable-code pattern,
1-64), name TEXT NOT NULL (1-160), name_key TEXT NOT NULL (1-320),
description TEXT NULL (1-4000), fact_state TEXT NOT NULL DEFAULT
'not_configured', and sort_order.

Unique (configuration_version_id, code), unique
(configuration_version_id, name_key), unique
(configuration_version_id, sort_order), and closed fact state apply. The table
has no numeric money, currency, rate, price, fee, or calculation column.

### property_configuration_tax_rules

LineageRowColumns plus code TEXT NOT NULL (lowercase stable-code pattern,
1-64), name TEXT NOT NULL (1-160), name_key TEXT NOT NULL (1-320),
fact_state TEXT NOT NULL DEFAULT 'not_configured', tax_mode TEXT NULL,
basis_points INTEGER NULL, effective_from DATE NULL, effective_to DATE NULL,
and sort_order.

Constraints:

- configured requires tax_mode; all other fact states require tax_mode,
  basis_points, effective_from, and effective_to NULL;
- tax_mode, when present, is inclusive or exclusive;
- 0 <= basis_points <= 10000;
- effective_to >= effective_from when both exist;
- unique (configuration_version_id, code);
- unique (configuration_version_id, name_key);
- unique (configuration_version_id, sort_order); and
- no calculation result, taxable amount, money, rate-plan, quote, booking, or
  payment reference exists.

### property_configuration_policies

LineageRowColumns plus category TEXT NOT NULL, policy_key TEXT NOT NULL
(lowercase stable-code pattern, 1-64), fact_state TEXT NOT NULL DEFAULT
'not_configured', value_type TEXT NULL, value_text TEXT NULL (1-4000),
value_boolean BOOLEAN NULL, value_integer INTEGER NULL (-1000000 to 1000000),
value_local_time TIME NULL, value_duration_minutes INTEGER NULL (0-525600),
value_date DATE NULL, guest_facing_text TEXT NULL (1-4000),
requires_approval BOOLEAN NOT NULL DEFAULT false,
requires_escalation BOOLEAN NOT NULL DEFAULT false, locale TEXT NULL (preferred
BCP-47 tag), effective_from DATE NULL, effective_to DATE NULL, and sort_order.

Constraints:

- closed category, fact state, and nullable value type;
- configured requires value_type and exactly one typed value; its non-NULL
  column must match value_type;
- every other fact state requires value_type IS NULL and all six value columns
  NULL;
- locale is required when guest_facing_text is present;
- effective_to >= effective_from when both exist;
- unique index (configuration_version_id, category, policy_key, locale,
  effective_from) NULLS NOT DISTINCT; and
- unique (configuration_version_id, sort_order).

deposit is descriptive policy metadata only. No amount or payment authority is
allowed.

### property_configuration_knowledge_items

LineageRowColumns plus category TEXT NOT NULL, title TEXT NOT NULL (1-160),
title_key TEXT NOT NULL (1-320), answer TEXT NULL (1-4000), locale TEXT NOT
NULL (preferred BCP-47 tag), source_mode TEXT NOT NULL DEFAULT 'manual',
owner_user_id UUID NOT NULL, reviewer_user_id UUID NOT NULL,
reviewed_on DATE NOT NULL, revalidate_on DATE NOT NULL, fact_state TEXT NOT
NULL DEFAULT 'not_configured', and sort_order.

Constraints:

- owner/reviewer reference users(id);
- owner_user_id and reviewer_user_id are explicit caller-supplied, versioned
  knowledge-governance facts, not the authenticated command actor and not
  inferred by the server. An upsert requires both fields;
- service validation requires both referenced users to have active membership
  in the row organization at write time and again at submit/publish. A missing,
  foreign-organization, or inactive reference returns the same
  `invalid_reference` issue without disclosing user existence;
- writing or changing either field requires policies.edit. Equality is allowed
  in this bounded synthetic lane and creates no separation-of-duties claim;
- configured requires answer; other fact states require answer NULL;
- source_mode is manual only;
- revalidate_on >= reviewed_on;
- closed category and fact state;
- unique (configuration_version_id, logical_id);
- unique index (configuration_version_id, locale, category, title_key); and
- unique (configuration_version_id, sort_order).

## Cross-table database rules

### Same-scope and ancestry

Every composite FK includes the row's organization_id, property_id, and, for a
snapshot target, configuration_version_id. A valid UUID from another tenant,
property, or version therefore fails the write.

Migration 0009 creates one fixed-search-path trigger function,
validate_property_configuration_ancestry(), as an immediate BEFORE
INSERT/UPDATE constraint guard on wings, floors, rooms, room-type amenity
links, and room amenity links. It:

1. selects each referenced snapshot by the complete composite scope;
2. verifies a wing's building;
3. verifies a floor's supplied wing belongs to its supplied building;
4. verifies a room's building/wing/floor exactly matches the selected floor and
   wing path, while permitting all hierarchy IDs NULL;
5. verifies each link target exists in the same version; and
6. raises SQLSTATE 23514 without including the rejected UUID or value.

Ordinary composite foreign keys remain present; the trigger handles only
cross-row ancestry that a nullable FK cannot express. The trigger is not
SECURITY DEFINER and performs no cross-tenant disclosure.

### Mutable-parent guard

Migration 0009 creates prevent_immutable_configuration_mutation() on every
versioned snapshot/relationship table:

- INSERT/UPDATE/DELETE is allowed only when the complete scoped parent version
  is DRAFT or CHANGES_REQUESTED;
- UPDATE cannot change organization_id, property_id,
  configuration_version_id, stable identity, or logical_id;
- DELETE is explicit and affects one selected row/link only;
- a missing, IN_REVIEW, PUBLISHED, SUPERSEDED, or ABANDONED parent raises
  SQLSTATE 55000 with no content in the message; and
- the function runs as invoker under forced RLS.

Stable identity tables reject UPDATE/DELETE. Command rows reject UPDATE/DELETE.
Version headers reject DELETE for stayza_app. The privileged fixture cleanup
and migration downgrade use the migration/fixture role after both feature
guards are disabled and operate in the reverse dependency order below.

### Version transition trigger

validate_property_configuration_version_transition() is a BEFORE
INSERT/UPDATE trigger with these exact rules:

- INSERT is DRAFT, version=1, revision_number=max existing revision+1 under the
  locked property row, with all lifecycle fields in the DRAFT shape;
- content edits are allowed only in DRAFT or CHANGES_REQUESTED and increment
  version by exactly one while updating content_sha256,
  last_edited_by_user_id, and updated_at;
- DRAFT -> IN_REVIEW records submit actor/time and increments version once;
- IN_REVIEW -> CHANGES_REQUESTED records reviewer/time/note and increments
  version once;
- CHANGES_REQUESTED -> IN_REVIEW replaces submit actor/time, clears
  reviewed_by_user_id/reviewed_at/review_note to NULL, and increments version
  once; the prior review remains only in the append-only audit event;
- DRAFT or CHANGES_REQUESTED -> ABANDONED records actor/time/reason and
  increments version once;
- IN_REVIEW -> PUBLISHED records reviewer/time and publisher/time, requires
  them to be the command actor, and increments version once;
- PUBLISHED -> SUPERSEDED changes only status, superseded_at, updated_at, and
  version=old.version+1;
- no other transition or direct lifecycle-field mutation is legal; and
- schema_version, data_mode, source_mode, revision_number, base version,
  creator, property, organization, ID, and canonical content digest are
  immutable after leaving a mutable state. The digest also cannot change
  during PUBLISHED -> SUPERSEDED.

Before IN_REVIEW -> PUBLISHED, the trigger calls the bounded structural
validator: exactly one basics row, at least one language, contiguous language
orders beginning at zero, and every present row/reference/cross-row rule valid.
No rate, import, provider, availability, booking, payment, call, or production
condition is queried.

Publication locks and, if present, updates the previous PUBLISHED row to
SUPERSEDED before changing the target to PUBLISHED. The partial unique index
then guarantees one current publication. Any failure rolls both changes and
the audit/command write back.

A DEFERRABLE INITIALLY DEFERRED constraint trigger on version status changes
enforces the other half of the invariant at transaction end: for a property
with any row whose published_at is non-NULL, exactly one row is PUBLISHED.
Consequently a runtime transaction cannot commit a standalone
PUBLISHED -> SUPERSEDED change. The trigger's only exception is the explicitly
guarded local/test fixture cleanup or migration downgrade after both feature
flags are disabled; those privileged paths are unavailable to stayza_app.

### Lock order

Every mutation uses this order, with no exception:

1. read/verify the scope row and fixture digest without a write lock;
2. SELECT the existing M01 properties row FOR UPDATE as the aggregate mutex;
3. look up the scoped command; when absent, continue under the property mutex
   and insert the completed command only with the final result;
4. SELECT version headers FOR UPDATE in ascending revision_number then id;
5. SELECT stable identity rows FOR UPDATE in ascending UUID order; and
6. SELECT every affected snapshot row FOR UPDATE in lexicographic table name
   then UUID order, without applying a mutation during lock acquisition.

After every affected row is locked and the expected version/final-state graph
is validated, inserts apply parent-first, updates apply in lexicographic table
name then UUID order, and deletes apply child/link-first then parent. A command
may delete a parent and its dependants only when every dependant delete is
explicitly present in the same bounded batch and the final graph is valid;
otherwise it fails atomically. Lock order and mutation order are deliberately
different: lock order prevents deadlocks, while dependency order satisfies the
RESTRICT foreign keys without introducing a cascade.

The expected-version check occurs after steps 2-4. Existing M01 property PATCH
is not changed to add an explicit SELECT FOR UPDATE: its single PostgreSQL
UPDATE ... WHERE version=:expected_version acquires the same property-row lock
as part of the UPDATE and rechecks the predicate after a wait. It acquires no
M03 lock before that UPDATE and never locks an M03 row. M03 explicitly acquires
the property-row lock at step 2 before every M03 lock. The two paths therefore
serialize on the existing property row without semantic coupling or a
reverse-order M01/M03 lock cycle; concurrency tests must prove the waiting M01
optimistic UPDATE either succeeds atomically or returns its existing
VERSION_CONFLICT with no M03 write.

Same-key and different-key requests are serialized by the property mutex.
After acquiring it, the service rechecks the command ledger. Same key and
fingerprint reauthorizes and replays; same key and different fingerprint
returns IDEMPOTENCY_CONFLICT. No advisory lock is introduced.

## RLS, helper routine, and grants

### Exact helper

Migration 0009 creates:

    public.has_active_property_permission(
        p_user_id uuid,
        p_organization_id uuid,
        p_property_id uuid,
        p_permission text
    ) RETURNS boolean

It is STABLE, SECURITY DEFINER, has search_path = pg_catalog, public, and
returns false unless all are true:

- app.audience is exactly app;
- p_user_id equals the valid non-empty app.user_id;
- p_organization_id equals the valid non-empty app.organization_id;
- p_property_id equals the valid non-empty app.property_id;
- the property belongs to the organization;
- an active membership exists for that user and organization; and
- a role_permission grants p_permission through a membership_role whose
  organization matches and whose property_id is either NULL (approved
  organization-wide scope) or exactly p_property_id.

The permission argument is compared to permissions.code; role names are never
tested. The function returns false for a NULL/unknown permission. PUBLIC gets
no EXECUTE; stayza_app receives EXECUTE. The exact signature is added to the
runtime database privilege allowlist.

### Policy expression

RLS is ENABLED and FORCED on all 27 new tenant tables. Each gets one
tenant_isolation policy for SELECT/INSERT/UPDATE/DELETE using the equivalent of:

    CASE
      WHEN app audience and all three context UUID strings are syntactically valid
      THEN organization_id = context organization
       AND property_id = context property
       AND has_active_property_permission(
             context user, organization_id, property_id, 'property.view')
      ELSE false
    END

The same expression is the WITH CHECK expression. The explicit syntax guard
prevents malformed settings from becoming a successful cast; missing,
malformed, wrong-audience, wrong-organization, and wrong-property contexts
deny. Every route also performs service permission authorization. No policy is
created for admin, support, voice, or internal audiences.

### Runtime relation privileges

| Relation group | stayza_app privileges |
|---|---|
| property_configuration_scopes | SELECT |
| five stable identity tables | SELECT, INSERT |
| property_configuration_versions | SELECT, INSERT, UPDATE |
| property_configuration_commands | SELECT, INSERT |
| all 19 snapshot/link tables, including code-mix members | SELECT, INSERT, UPDATE, DELETE |

There are 19 snapshot/link tables because basics through knowledge includes the
normalized code-mix-member child. PUBLIC receives no privilege. stayza_app
receives no TRUNCATE, REFERENCES, TRIGGER, ownership, grant option, sequence
privilege, schema creation, or bypass-RLS capability. Trigger functions are
revoked from PUBLIC. Only has_active_property_permission is directly
executable by stayza_app; row triggers execute through their table operations.

## Exact API contract

All models forbid unknown keys. UUIDs use lowercase canonical text. Dates and
times use the canonical forms below. Responses are direct typed JSON models,
consistent with the existing API; there is no new generic data envelope.
Errors retain the existing ErrorEnvelope.

### Common response models

**ConfigurationVersionMetadata**

- id, revision_number, schema_version, data_mode, source_mode, status,
  aggregate_version, based_on_version_id, structural_state;
- created_at and updated_at;
- submitted_at, reviewed_at, published_at, superseded_at, abandoned_at when
  authorized and present;
- lifecycle actor IDs only for configuration.review or configuration.publish
  callers in configuration endpoints;
- review_note/abandon_reason only for configuration.review or
  configuration.publish; and
- content_sha256 only for configuration.review or configuration.publish.

**ConfigurationSummary**

- property_id;
- synthetic=true;
- disclaimer='Synthetic configuration preparation - not a live hotel';
- published: ConfigurationVersionMetadata or NULL;
- open_version: ConfigurationVersionMetadata or NULL only when the caller can
  view at least one draft section;
- structural_state and validation_summary only for the version visible to the
  caller;
- allowed_actions: sorted unique values from
  create_draft, edit_basics, edit_structure, edit_rooms,
  edit_guest_information, submit, request_changes, publish, abandon,
  view_history, view_audit; and
- no percentage, activation, readiness, provider, availability, price, or
  booking field.

**ValidationIssue / ValidationSummary**

- ValidationIssue has code (stable ASCII enum), path (canonical JSON pointer),
  and limit (integer/string or NULL). It never includes a rejected value.
- v1 issue codes are required, invalid_enum, invalid_length, invalid_format,
  invalid_reference, duplicate, reversed_range, overlap,
  missing_primary_language, non_contiguous_order, inconsistent_hierarchy,
  invalid_fact_state_value, capacity_exceeded, prohibited_field, and
  too_many_validation_issues.
- ValidationSummary has valid BOOLEAN and issues, an array sorted by path then
  code. issues is capped at 100; when more exist, the final issue is
  too_many_validation_issues with path '/' and the exact limit 100.
- structural_state is empty only for the canonical empty snapshot, valid only
  when publication structural validation succeeds, and started otherwise.

**MutationResult**

- command_id, configuration_version_id, revision_number, status,
  aggregate_version, resource_ids (0-100, ascending UUID), replayed, and
  allowed_actions. A caller re-fetches the authorized version DTO for content,
  validation state, digest, and section values.

**CollectionPage**

- collection (closed allowlist), items (discriminated DTOs), next_cursor
  (opaque string or NULL), and aggregate_version.
- default limit 50, maximum 100.

Version/history/diff pages default to 20 and cap at 100. Every response has
Cache-Control: private, no-store.

**Entity view identity**

- BasicsView has no resource ID and contains the basics business fields plus
  derived primary_locale.
- Every stable-identity entity exposes resource_id equal to its stable identity
  UUID.
- Every lineage entity, including language and both amenity-link kinds,
  exposes resource_id equal to logical_id.
- Code-mix members have no separately addressable ID and appear only as the
  profile's ordered member_tags.
- Relationship fields expose stable/logical IDs, never snapshot-row IDs.
- Entity views contain their public business fields and no organization,
  property, version, snapshot-row, derived-key, command/lifecycle actor, digest,
  or timestamp column unless the redaction table explicitly permits metadata.
- KnowledgeItemView treats owner_user_id, reviewer_user_id, reviewed_on, and
  revalidate_on as explicit versioned governance attributes. policies.edit,
  configuration.review, or configuration.publish receives all four;
  policies.view receives reviewed_on/revalidate_on plus boolean
  owner_assigned/reviewer_assigned and never either user UUID.

**Endpoint result map**

| Operation | Successful response |
|---|---|
| GET configuration | ConfigurationSummary |
| GET versions | {items: ConfigurationVersionMetadata[], next_cursor: string or NULL} |
| GET one version | {version: ConfigurationVersionMetadata, authorized_sections: sorted closed-name array}; no section values or counts |
| GET basics | BasicsView |
| GET collection | CollectionPage |
| GET diff | {items: DiffEntry[], next_cursor: string or NULL, aggregate_version: integer} |
| POST draft | MutationResult, HTTP 201 on first execution and stored 201 on replay |
| PUT basics | MutationResult, HTTP 200 |
| POST section command | MutationResult, HTTP 200 |
| POST room-generation preview | RoomGenerationPreview, HTTP 200 |
| POST room generation | MutationResult, HTTP 200 |
| POST lifecycle command | MutationResult, HTTP 200 |

### Write DTOs

BasicsWrite contains exactly the public business fields in
property_configuration_basics plus derived response-only primary_locale is
omitted. BasicsReplaceRequest is:

    { expected_version: integer >= 1, basics: BasicsWrite }

DraftCreateRequest is an empty object. The server selects the current
PUBLISHED base or an empty typed template; callers cannot select a foreign or
older base.

Each section command body is:

    {
      expected_version: integer >= 1,
      operations: discriminated upsert/delete operations whose mutation-budget weight is 1..100
    }

An operation has op, entity_kind, and:

- upsert: attributes plus resource_id NULL for create or the existing
  stable-identity/logical ID for update; the server assigns the ID on create,
  and update is a complete replacement of that entity's mutable attributes;
  and
- delete: resource_id only.

structure entity_kind is reception_period, contact, language,
code_mix_profile, building, wing, or floor. rooms entity_kind is room_type,
room_type_bed, room, amenity, room_type_amenity, or room_amenity.
guest-information entity_kind is meal_plan, tax_rule, policy, or
knowledge_item. Each attributes object contains exactly its table's public
business columns, excluding scope, IDs, lineage/stable keys, derived keys,
timestamps, and server state. Relationship IDs are stable identity/logical
IDs, never snapshot-row IDs. A code-mix profile create/update embeds member
objects {language_tag, sort_order}; its normalized child rows are atomic with
the profile operation. It contains exactly 2-20 members. Every code_mix_profile
upsert or delete has a conservative mutation-budget weight of 41: one profile
row, up to 20 existing member-row removals, and up to 20 inserted/updated member
rows. Every other direct operation has weight one. The sum must be at most 100
and is checked from entity_kind discriminants before any lock or write. This
fixed worst-case weight covers old child rows omitted from an update/delete, so
a request cannot hide mutations that are absent from its body. The sole actor-
like write exception is knowledge_item:
its attributes explicitly require owner_user_id and reviewer_user_id because
they are versioned knowledge-governance facts. They are validated and projected
under the preceding contract and are never substituted with the command actor.

RoomGenerationInput contains exactly:

- expected_version INTEGER >= 1;
- start INTEGER 0-999999;
- end INTEGER 0-999999 and >= start;
- padding INTEGER 1-6;
- prefix TEXT NULL, ASCII [A-Za-z0-9-], 1-16 when present;
- suffix TEXT NULL, ASCII [A-Za-z0-9-], 1-16 when present;
- room_type_identity_id UUID;
- building_identity_id UUID NULL;
- wing_identity_id UUID NULL;
- floor_identity_id UUID NULL; and
- fact_state, which must be configured in v1.

RoomGenerationPreviewRequest is exactly RoomGenerationInput.
RoomGenerationCommitRequest is exactly RoomGenerationInput. The preview request
does not accept an Idempotency-Key; the commit request requires one.

RoomGenerationPreview contains configuration_version_id, aggregate_version,
and results: an ascending array of 1-100 exact objects
`{room_number: TEXT, sort_order: INTEGER}`. It contains no room identity,
room_number_key, foreign content, reservation token, or guarantee that a later
commit will succeed.

The inclusive range must contain 1-100 results. Preview and commit use the same
pure function over the normalized request plus explicit existing-number/order
sets: prefix + zero-padded decimal + suffix, canonical room-number normalization,
existing-number collision check, and deterministic sort allocation. For a
successful preview, the service uses one read-only REPEATABLE READ transaction,
requires `expected_version` to equal its snapshot's current aggregate version,
reads all referenced hierarchy/room-type rows and existing room numbers/orders
from that same snapshot, orders proposed rooms by ascending numeric source
value, and assigns each the lowest unused integer `sort_order` in 0-10000. It
returns no partial preview when a canonical room-number collision, invalid
reference, or insufficient free sort positions exists. `capacity_exceeded` uses
path `/sort_order` and limit 10001. Preview is classified as a bulk operation at
both limiter stages.

For commit, after the property mutex, command resolution, version-header lock,
and expected-version check, the service locks existing room snapshots in the
frozen snapshot-row order and repeats that exact function against locked state.
All room identities and snapshots are then inserted atomically in ascending
numeric source order with those allocated sort positions. Same-key replay
returns the stored command result without allocating again. A different-key
concurrent command serializes on the property mutex and recomputes against the
winner's state. Any collision, exhausted capacity, reference failure, audit
failure, or insert failure rolls back every generated identity, room, command,
version increment, digest, and audit write. Preview reserves nothing; if state
changes after preview, commit's stale `expected_version` returns
VERSION_CONFLICT before allocation.

Lifecycle bodies:

- submit: {expected_version};
- request-changes: {expected_version, reason}, reason 1-1000;
- publish: {expected_version,
  confirmation:'PUBLISH_SYNTHETIC_CONFIGURATION'};
- abandon: {expected_version, reason}, reason 1-1000.

Every mutation requires a visible-ASCII Idempotency-Key header of 16-200
characters and the existing CSRF contract. The non-mutating room-generation
preview `POST` also requires CSRF but rejects an Idempotency-Key because it
creates no command/replay record. Bodies are <=256 KiB before JSON parsing. Path
scope is authoritative; body scope fields are forbidden.

### Stable error mapping

The existing ErrorEnvelope is used without echoing rejected values. Exact
configuration mappings are:

- malformed/pre-parse body-size overflow: REQUEST_REJECTED, HTTP 400,
  retryable=false;
- missing/foreign/non-fixture resource: RESOURCE_NOT_FOUND, HTTP 404,
  retryable=false;
- visible but unauthorized action: PERMISSION_DENIED, HTTP 403,
  retryable=false;
- schema, field, cardinality, range, registry, or structural validation:
  VALIDATION_ERROR, HTTP 422, retryable=false;
- stale expected_version: VERSION_CONFLICT, HTTP 409, retryable=true;
- same idempotency key with a different fingerprint: IDEMPOTENCY_CONFLICT,
  HTTP 409, retryable=false;
- visible resource in an illegal lifecycle state:
  CONFIGURATION_STATE_CONFLICT, HTTP 409, retryable=false;
- authenticated configuration-rate exhaustion: RATE_LIMITED, HTTP 429,
  retryable=true, with a bounded Retry-After header; and
- unavailable configuration limiter/infrastructure dependency:
  SERVICE_TEMPORARILY_UNAVAILABLE, HTTP 503, retryable=true, with generic
  message 'The service is temporarily unavailable. Try again shortly.'

SERVICE_TEMPORARILY_UNAVAILABLE is distinct from the existing
PROVIDER_TEMPORARILY_UNAVAILABLE code: this lane has no provider and the error
must not name Redis or reveal tenant/resource existence. On that 503, no
configuration, command, or audit row is written. Reads fail closed as well; the
only emitted signal is the plan's redacted degraded metric.

### Request-processing order

The configuration router must not use framework body-model binding that parses
or validates a mutation body before the authentication and tenant boundary
below. Every request uses this fixed two-stage limiter order:

1. match the allowlisted route/method and apply the existing generic
   request/header controls;
2. enforce the 256 KiB streaming byte cap before JSON parsing; an overflow
   returns the generic REQUEST_REJECTED shape and allocates no tenant-scoped
   limiter key;
3. authenticate the cookie session; for mutations and room-generation preview,
   validate CSRF;
4. consume the coarse authenticated-principal/operation/trusted-network limiter
   before any property lookup; Redis unavailability returns the generic 503 for
   every configuration request and writes no denial audit;
5. parse the path UUID, resolve its organization without exposing foreign
   existence, establish transaction-local app user/organization/property
   context, and require property.view;
6. consume the authorized user/organization/property/operation limiter; Redis
   unavailability returns the same generic 503 before configuration lookup;
7. require both environment guards, exact property allowlist membership, and
   the matching scope/fixture-manifest digest; failure uses the same
   RESOURCE_NOT_FOUND shape;
8. under the normal forced-RLS property context, verify every command-row key
   ID/verifier for this property against the retained keyring; missing,
   ambiguous, or changed material returns the generic 503 before command/content
   access or denial-audit write;
9. authorize fixed-action endpoints immediately. For a section batch, perform
   one bounded shallow JSON envelope decode that returns no field diagnostics,
   collect only the closed entity_kind discriminants, and authorize the union
   of their permissions. A malformed envelope returns generic
   REQUEST_REJECTED. reception_period/contact/language/code_mix_profile require
   property.edit; building/wing/floor and every rooms entity require
   rooms.manage; every guest-information entity requires policies.edit. A
   mixed batch requires every represented permission. Draft creation and
   abandon require property.edit + rooms.manage + policies.edit; basics
   replacement requires property.edit; room-generation preview and commit
   require rooms.manage;
   submit requires the complete property.edit + rooms.manage + policies.edit
   aggregate edit set; request-changes requires
   configuration.review; publish requires configuration.publish;
10. fully decode the already bounded JSON, reject unknown keys, validate the
   exact typed DTO, cardinality, registries, and normalized values; and
11. acquire the database locks in the frozen order, re-authorize within the
   transaction, resolve idempotency, check expected_version, run aggregate
   validation, mutate, audit, and insert the completed command atomically.

Reads use steps 1 and 3-9, then execute the permission-projected query under RLS.
Room-generation preview uses steps 1-10, then starts one forced-RLS, read-only
REPEATABLE READ transaction, reauthorizes `rooms.manage`, checks the current
version/references against `expected_version`, reads the consistent existing
room-number/order sets, and executes the shared pure preview function. It does
not execute step 11, resolve or insert an idempotency command, acquire a write
lock, allocate an identity, mutate a row, append audit, or increment a version.
If either limiter is unavailable, every configuration request stops at step 4
or 6 with SERVICE_TEMPORARILY_UNAVAILABLE and performs no configuration or
denial-audit write. An unauthenticated,
foreign-tenant, unassigned-property, non-fixture, or action-unauthorized probe
is bounded by the earliest safe limiter available, never reaches typed
field/domain validation, and (unless it passes the manifest-bound scope check)
never reaches any M03 table beyond the scope boundary row. The shallow
discriminant decode is not business validation and never returns whether any
attributes are valid.

### Read DTO derivation and redaction

| Caller permission | Published content | Open/review content |
|---|---|---|
| property.view only | basics; contacts expose purpose/channel/state plus the deterministic masked synthetic value | none; open-version existence is omitted |
| rooms.view | basics plus hierarchy, room types/beds, rooms, amenities and links | none without rooms.manage/review/publish |
| policies.view | basics plus meal plans, tax facts, policies, knowledge; knowledge user UUIDs are replaced by assignment booleans | none without policies.edit/review/publish |
| property.edit | basics and full synthetic contacts | open basics/contacts/languages/reception/code-mix profiles and embedded members |
| rooms.manage | room sections | open room sections |
| policies.edit | guest-information sections | open guest-information sections |
| configuration.review or configuration.publish | every configuration section and validation/diff metadata | every section |
| audit.view | no additional configuration content by itself | actor/history audit through the existing audit API only |

Section permission is evaluated separately; holding one edit permission never
reveals another section. A draft creator has the complete three-edit
permission set by contract.

`audit.view` never broadens a configuration endpoint DTO. It may expose the
existing audit API's separately authorized/redacted actor and event metadata,
but raw events and their projections remain outside every configuration route.

Contact masking is deterministic:

- email: first Unicode character + ***@ + the .invalid host;
- phone/whatsapp: ***- plus the final two decimal digits;
- other: ***;
- NULL remains NULL.

Masking occurs in the response schema after authorization, never in storage.
Errors, logs, traces, metrics, command rows, and audit summaries never contain
contact values, address values, policy values/text, knowledge answers, notes,
raw bodies, canonical snapshots, or idempotency keys.

Diff entries are:

    {
      path: stable logical JSON pointer,
      change: added | removed | changed,
      before_present: boolean,
      after_present: boolean,
      before: authorized scalar/object or omitted,
      after: authorized scalar/object or omitted
    }

When a section is not authorized, the entire entry is omitted, including its
count, path, digest, cursor, and presence. Mask-only contact viewers receive
masked before/after values. Version lookup outside scope and a non-fixture
property use RESOURCE_NOT_FOUND with the same shape.

### Idempotency canonical inputs

The local/test-only keyring is configured by
`M03_IDEMPOTENCY_HMAC_ACTIVE_KEY_ID` and
`M03_IDEMPOTENCY_HMAC_KEY_PATHS`. The latter is a JSON object containing one to
four key_id-to-local-file-path entries. Every key ID must match
`^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$`; the active ID must be present; each ignored,
access-restricted file contains exactly one base64url-encoded 32-byte root key;
decoded key material must be unique. Values, paths, and raw keys are never
logged or committed. Bootstrap creates the first ignored local key without
replacing existing material. These are internal integrity keys, not a provider
credential, and the settings are rejected outside local/test together with the
feature guard.

Process startup validates only the configured keyring's syntax, file controls,
decoded lengths/uniqueness, and active-key membership; it has no tenant
principal, receives no RLS bypass, and never scans a configuration table.

New commands use the active key. For a replay, the service computes candidate
key hashes under every retained key (maximum four), queries the exact scoped
`(key_id, key_hash)` candidates, and requires zero or one match. A match uses
that row's key to recompute and constant-time compare the fingerprint. More than
one match is a hard integrity failure. A retired key remains configured until
no command row references its key_id. After normal session/property
authorization, both limiters, and fixture-scope verification, but before any
command/content read or mutation, every configuration request scans distinct
`(key_id, key_verifier)` values for that exact property under the normal forced-
RLS context. It fails with the generic 503 when a referenced key is missing, one
ID has multiple verifiers, or configured material does not reproduce the stored
verifier. Reusing a key ID with changed material is therefore prohibited; key
removal is allowed only after guarded cleanup removes every referencing command
row. The privileged local/test runner may preflight all manifest fixture scopes
under its guarded fixture authority, but application startup never bypasses RLS
or impersonates a tenant.

key_verifier is HMAC-SHA-256 under the root key over the exact ASCII bytes
formed by the domain string, one LF byte, and key_id (with no trailing LF):

    stayza.m03.idempotency.key-verifier.v1
    <key_id>

key_hash is HMAC-SHA-256 over this UTF-8 length-prefixed tuple:

    stayza.m03.idempotency.key-hash.v1, key_id, actor_user_id, organization_id, property_id,
    configuration_version_id-or-empty, purpose, raw Idempotency-Key

request_fingerprint is HMAC-SHA-256 over:

    stayza.m03.idempotency.request-fingerprint.v1, key_id,
    expected_version-or-empty, canonical normalized request body

Length-prefixing is unsigned 32-bit big-endian byte length followed by bytes.
UUIDs are lowercase canonical strings. The raw key/body is never logged or
stored. HMAC comparison uses constant-time comparison. Replays always repeat
current service authorization before returning the stored safe result.

## Canonical snapshot and golden vectors

### Canonical object

The canonical snapshot is a fixed object with these keys; basics is an object
or NULL and every other key is an array:

- basics
- reception_periods
- contacts
- languages
- code_mix_profiles (each profile embeds ordered member_tags)
- buildings
- wings
- floors
- room_types
- room_type_beds
- rooms
- amenities
- room_type_amenities
- room_amenities
- meal_plans
- tax_rules
- policies
- knowledge_items

Objects include every schema field, using explicit NULL for absent optional
values. The flat basics address_line_1, address_line_2, landmark, city, region,
postal_code, and country_code columns serialize as the single nested address
object shown in golden vector 2; no flat address keys remain beside it.
They exclude organization/property/version scope, snapshot-row IDs,
created/updated/lifecycle timestamps, command/lifecycle actor IDs, derived
normalized-key columns, aggregate/revision versions, command data,
structural/validation state, and the digest itself. Knowledge owner_user_id and
reviewer_user_id are included because this appendix defines them as explicit
versioned governance facts, not command/lifecycle actors. Stable physical
identity IDs and repeatable-row logical IDs are included because they preserve
semantic lineage. A profile's
member rows serialize only as member_tags objects containing language_tag and
sort_order.

Text is NFC. Codes, preferred registry values, and normalized URLs use their
validated form. Dates are YYYY-MM-DD, local times HH:MM:SS, UUIDs lowercase,
NUMERIC size is a two-decimal string, integers remain JSON integers, and no
NaN, Infinity, exponent, or JSON float is permitted.

Collections sort as follows, with the final identity/logical ID tie-breaker:

- reception: weekday, sort_order, logical_id;
- contacts: priority, purpose, channel, logical_id;
- languages: sort_order, language_tag, logical_id;
- profiles: sort_order, code, logical_id; members by sort_order, language_tag;
- buildings: sort_order, code, building_identity_id;
- wings: building_identity_id, sort_order, code, wing_identity_id;
- floors: building-or-empty, wing-or-empty, sort_order, label_key,
  floor_identity_id;
- room types: sort_order, name_key, room_type_identity_id;
- beds: room_type_identity_id, sort_order, bed_kind, logical_id;
- rooms: room_number_key, room_identity_id;
- amenities/meal plans: sort_order, code, logical_id;
- links: first target identity, amenity_logical_id, link logical_id;
- tax rules: sort_order, code, effective_from-or-empty, logical_id;
- policies: sort_order, category, policy_key, locale-or-empty,
  effective_from-or-empty, logical_id; and
- knowledge: sort_order, locale, category, title_key, logical_id.

Serialization is UTF-8 RFC 8259 JSON, object keys sorted by Unicode code point,
compact separators ',' and ':', ensure_ascii=false, and no trailing newline.
The hash input is domain-separated ASCII
stayza.property-configuration.v1 followed by one LF byte (0A), followed by the
exact canonical JSON bytes. content_sha256 is SHA-256 over that complete byte
sequence. The prefix is not returned as JSON and is not stored separately.

### Scalar vectors

| Input | Canonical result |
|---|---|
| display Cafe followed by U+0301 | Café (NFC) |
| key input space, full-width A, two spaces, 101, space | a 101 |
| currency inr | INR |
| BCP-47 EN-in | en-IN, if the pinned preferred registry mapping accepts it |
| local time 14:30 | 14:30:00 |
| NUMERIC 42.5 | JSON string 42.50 |
| room range prefix A-, start 1, end 3, padding 3, no suffix | A-001, A-002, A-003; keys a-001, a-002, a-003 |

### Golden vector 1: empty draft

Exact canonical bytes:

    {"amenities":[],"basics":null,"buildings":[],"code_mix_profiles":[],"contacts":[],"floors":[],"knowledge_items":[],"languages":[],"meal_plans":[],"policies":[],"reception_periods":[],"room_amenities":[],"room_type_amenities":[],"room_type_beds":[],"room_types":[],"rooms":[],"tax_rules":[],"wings":[]}

SHA-256 of domain prefix + LF + canonical bytes:

    78986db6a2af7674db35781a6380f4119560a56a5bfe54f6ea88d561f59679c8

### Golden vector 2: minimal structurally valid synthetic snapshot

Exact canonical bytes:

    {"amenities":[],"basics":{"address":{"address_line_1":null,"address_line_2":null,"city":null,"country_code":null,"landmark":null,"postal_code":null,"region":null},"check_in_local_time":null,"check_out_local_time":null,"currency":"INR","display_name":"StayZa Synthetic Hotel","property_type":"hotel","property_type_other_label":null,"timezone":"Asia/Kolkata","website_url":"https://m03.example.invalid"},"buildings":[],"code_mix_profiles":[],"contacts":[],"floors":[],"knowledge_items":[],"languages":[{"code_mix_profile_logical_id":null,"language_tag":"en-IN","logical_id":"00000000-0000-4000-8000-000000000001","sort_order":0}],"meal_plans":[],"policies":[],"reception_periods":[],"room_amenities":[],"room_type_amenities":[],"room_type_beds":[],"room_types":[],"rooms":[],"tax_rules":[],"wings":[]}

SHA-256 of domain prefix + LF + canonical bytes:

    0d865d85bd441d89ac432a76047b92fe9668148709b04a4654dcf7bd46ba9f75

The canonicalization unit test must independently build both objects, assert
the prefix bytes, exact JSON bytes, combined hash input, and digest; a separate
test process recomputes both displayed hashes from the literal vectors. Both
vectors then round-trip through typed models and PostgreSQL and repeat after
draft clone. A mismatch is a hard stop, not a fixture update.

## Migration and downgrade order

### Upgrade 0008 to 0009

Before Alembic runs, the same reviewed code candidate must already contain the
exact M03 relation/routine entries in
`services/backend/src/stayza/infrastructure/database.py`. That source change is
not a database migration operation and cannot occur inside the Alembic
transaction. No application/bootstrap process may start between applying only
one side of this paired code-and-migration candidate.

One database transaction performs this exact order:

1. Assert the expected revision, PostgreSQL features, object owners, runtime
   role shape, and absence of every new relation/routine.
2. Insert the six permission rows and the reviewed role mappings by stable
   codes; assert final catalog counts 24 permissions, 5 roles, 44 mappings.
3. Create has_active_property_permission, revoke PUBLIC, and grant only its
   exact EXECUTE privilege.
4. Create property_configuration_scopes and the five stable identity tables.
5. Create property_configuration_versions and its partial/ordinary indexes.
6. Create property_configuration_commands and its two partial unique indexes.
7. Create snapshot parents in this order: basics, reception periods,
   code-mix profiles, languages, contacts, buildings, room types, amenities,
   meal plans, tax rules, policies, knowledge items.
8. Create dependent children in this order: code-mix profile members, wings,
   floors, room-type beds, rooms, room-type amenities, room amenities.
9. Add all composite FKs, NULLS NOT DISTINCT unique indexes, ordinary FK/query
   indexes, and checks.
10. Create the ancestry, immutable-parent, stable-identity/command
    immutability, and version-transition functions/triggers; revoke PUBLIC
    routine privileges.
11. Enable then FORCE RLS on every new relation and create the exact policy.
12. Revoke PUBLIC/table defaults and grant only the relation matrix above.
13. Assert the exact database-side schema, grant, and permission-catalog shape.
    Every pre-0009 table definition and data count is unchanged except for the
    exact six new permission rows and 13 new role-permission rows inserted in
    step 2; properties and all other pre-0009 data remain unchanged.

After commit and before serving a request, the existing bootstrap database
boundary validates the exact updated source allowlist against grants/routines,
and schema-contract tests verify ORM/model parity. Both still reject any
missing or extra object/privilege/column.

There is no data backfill, property update, fixture seed, HTTP enablement,
catalog network access, or audit deletion in the migration.

### Guarded fixture cleanup

After both feature guards are false, the privileged local/test cleanup deletes
only manifest-owned rows in this order:

1. room amenity links, room-type amenity links, rooms, room-type beds;
2. floors, wings, buildings;
3. code-mix profile members, languages, code-mix profiles;
4. contacts, reception periods, basics;
5. knowledge, policies, tax rules, meal plans, amenities, room types;
6. command rows;
7. version headers in descending revision_number then descending id after
   proving the based_on_version_id graph is acyclic, so every referencing clone
   is deleted before its referenced base;
8. dormant room, room-type, floor, wing, and building identities;
9. configuration scope.

Manifest ownership is transitive, not an enumeration of runtime-generated
UUIDs. The reviewed fixture manifest identifies the exact organization,
property, fixture_id, and scope digest. A row is cleanup-owned only when its
organization/property matches that root and its version, stable-identity, or
command/snapshot foreign-key ancestry resolves completely to that scope. Before
deletion, cleanup loads and validates the complete M03 graph, rejects any
cross-scope/orphaned/broken ancestry, and records the selected IDs/counts and
digest in teardown evidence. This safely includes server-generated runtime UI
and API UUIDs without pretending they were listed in the static manifest.

The dedicated M01 fixture organization, property, membership-role rows,
memberships, users, and append-only audit events are preserved. Audit events
hold `RESTRICT` foreign keys to the organization/property, so deleting those
anchors while preserving audit is forbidden. The seed is idempotent against the
preserved graph. Cleanup refuses any row outside the transitive manifest-owned
scope or a non-local/test database.

Teardown tests must include an empty first draft, a published version, and at
least one later clone whose based_on_version_id references that publication.
They prove reverse-dependency header deletion succeeds under RESTRICT, leaves
no M03 row, and preserves every M01 anchor and audit row.

### Downgrade 0009 to 0008

Downgrade requires the existing local-target safeguard, both flags disabled,
no later Alembic dependency, and zero non-manifest M03 rows. It then:

1. revokes stayza_app grants for new tables and the helper;
2. drops RLS policies and disables RLS only on the tables being removed;
3. drops row triggers, then trigger/helper functions;
4. drops child tables in reverse step-8 order;
5. drops parent snapshot tables in reverse step-7 order;
6. drops command, version, stable identity, and scope tables;
7. deletes exactly the 13 new default role-permission mappings—six for
   ORG_OWNER, five for PROPERTY_MANAGER, and two for FRONT_DESK_AGENT—then the
   six permission rows, and asserts the restored catalog is 18 permissions, 5
   roles, and 31 mappings;
8. requires the paired downgraded code revision to remove the exact M03 entries
   from the runtime privilege allowlist before an application/bootstrap process
   can start; this source change is outside the database transaction; and
9. verifies the 0008 schema, M00/M01 data, sessions, grants, properties,
   memberships, roles, and immutable audit history.

Reapply follows the upgrade order and must reproduce identical schema,
permission, fixture, canonicalization, RLS, and migration evidence. Failure to
cleanly downgrade/reapply blocks the preparation evidence and leaves M02/M03
planned and M04 blocked.

## Frozen implementation checks

Before Task 3, tests must prove:

- every table/column/type/null/default/bound in this appendix matches ORM and
  migration metadata;
- every PK/FK/unique/check/index/delete action is present;
- all 27 tenant relations have forced RLS and the exact runtime grants;
- M01 properties and APIs are byte-for-byte contract compatible;
- illegal ancestry, cross-version substitution, immutable mutation, direct
  identity/command deletion, and every illegal state transition fail;
- the two golden canonical vectors and scalar vectors pass;
- OpenAPI accepts/rejects the exact DTO fields and unknown keys;
- every response projection/redaction case above is covered;
- upgrade/downgrade/reapply and fixture cleanup preserve M00/M01/audit; and
- prohibited-domain schema/route/import scans remain empty.

This appendix supplies no M02 or M03 acceptance evidence. It can support only
EVID-M03-PREP-SYNTHETIC-CONFIGURATION after implementation and exact-tree
verification under CR-0004.
