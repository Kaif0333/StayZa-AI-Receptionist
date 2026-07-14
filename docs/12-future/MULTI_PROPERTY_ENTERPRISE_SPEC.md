# Multi-Property and Enterprise Specification

## Objective

Provide central oversight, shared standards, consolidated analytics, and controlled local autonomy.

## Users

- Group owner
- Regional manager
- Property manager
- Corporate admin

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- property_group
- regional_scope
- policy_template
- rate_guardrail
- consolidated_report
- enterprise_role

## Primary workflow

1. Create group hierarchy.
2. Assign regional/property permissions.
3. Publish templates with local overrides.
4. Consolidate analytics/usage.
5. Manage enterprise integrations and billing.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- Strict property isolation within authorized hierarchy.
- Template changes versioned.
- No accidental cross-property guest exposure.

## Events

- `enterprise.property_added`
- `enterprise.template_published`
- `enterprise.report_generated`

## Minimum acceptance criteria

- Scoped access.
- Local override visibility.
- Consolidated metrics reconcile.
- Enterprise audit.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
