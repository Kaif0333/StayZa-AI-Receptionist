# CR-0002: Public Company route and editorial scope

## Stable ID and status

- ID: `CR-0002`
- Status: `Accepted`
- Affected authority: StayZa Master Product and Development Bible Appendix F;
  `docs/02-design/INFORMATION_ARCHITECTURE.md`; Milestone 2 public-route scope
- Coupled ADR or CR: None

## Problem

The Master Bible requires a `Company` item in the public header but its exact
marketing-route appendix and the derived information architecture do not
define a `/company` destination. The project owner subsequently directed that
the missing Company subpage be restored with substantive middle-page content.
Treating the new route as already approved would silently change the exact
public-route contract.

## Current requirement

- The public website is available without login and must remain truthful,
  accessible, performant, and separate from authenticated hotel operations.
- Master Bible Appendix F requires `Company` in the marketing header.
- At proposal time, Appendix F and
  `docs/02-design/INFORMATION_ARCHITECTURE.md` did not define `/company` as an
  exact route.
- Milestone 1 and `HUM-M1-ACCESSIBILITY` are accepted. Milestone 2 remains
  planned and unaccepted because its own commercial, human, legal, operational,
  field-performance, merge, and deployment gates remain open.

## Proposed change

Add `/company` to the exact public marketing route contract. The page will:

- explain StayZa's build principles and staged, pre-revenue position;
- distinguish current implementation candidates from production capability;
- state explicit non-claims;
- use provenance-recorded illustrative media only; and
- provide factual navigation to existing public education and contact routes.

The page must not imply customers, deployed hotel operations, certifications,
funding, team scale, revenue, provider activation, or production readiness.

This accepted decision authorizes coherent propagation of the current route
and factual editorial boundary. The record remains `Accepted`, not
`Implemented`, until the synchronized authority and derivative diff is
validated and separately accepted under change control.

## Explicit supersessions

None. If accepted, this change adds an explicit destination for the already
required `Company` navigation item. It does not supersede any safety, privacy,
booking, payment, tenancy, provider, pricing, or release requirement.

## Reason

A factual Company page gives prospective hotel operators a clear explanation
of how StayZa is being built without forcing that material into the homepage
or inventing traction. Recording the route through change control prevents a
visual implementation request from silently changing the exact application
contract.

## Alternatives

### Keep `Company` as a non-routing header label

Rejected as the candidate design because it creates an inert navigation item
and does not satisfy the requested public information journey.

### Link `Company` to an existing general page

Rejected because Product, Resources, Security, and Contact have different
purposes and would make the navigation label misleading.

### Remove `Company` from the header

Rejected because the Master Bible expressly requires it.

## Product impact

If accepted and propagated, the public marketing surface gains one factual,
unauthenticated editorial route. No hotel workflow, booking state, payment
state, role, permission, provider, public numeric price, or lead schema changes.

## Architecture impact

None. The route remains in the existing marketing Next.js application on the
existing public origin. No new service, database, API, queue, provider,
runtime, deployment topology, or trust boundary is introduced. No ADR is
required.

## Security/privacy impact

The page is static and collects no data. It must not receive guest data,
hotel-operational data, provider credentials, production secrets, or
authenticated application state. Existing content-security, accessibility,
performance, no-fake-claims, and illustrative-media provenance requirements
continue to apply.

## Gate and evidence IDs

- Blocking gate IDs: `QG-M02-WEB-PERFORMANCE`; `QG-M02-ACCESSIBILITY`
- Required evidence IDs: `EVID-M02-PUBLIC-EXPERIENCE`;
  `EVID-M02-BRAND-ACCESSIBILITY`
- Evidence owner: Product and commercial owner, with brand and accessibility
  reviewers
- Due date or milestone-entry boundary: Before Milestone 2 acceptance,
  hotel-product production activation, or public product release. Accepted
  `CR-0003` separately governs the one-time repository-only integration.
- Expiry/revalidation date or trigger: Revalidate whenever Company claims,
  route purpose, public data collection, or deployment status changes

## Data migration

None.

## Coherent rollback set

If this proposal is rejected or later rolled back, remove `/company` from the
marketing application, navigation and sitemap; revert its generated
illustrative asset and provenance record; revert the Milestone 2 contract,
implementation plan, evidence, status, machine roadmap, route tests, indexes,
and documentation manifest together. Do not alter accepted Milestone 0 or
implemented Milestone 1 history.

## Tests

- Repository governance tests must keep human and machine Milestone 2 scope in
  exact sync.
- Marketing unit tests must cover Company navigation, sitemap inclusion,
  factual content, and non-claims.
- Browser tests must cover route availability, meaningful middle content,
  keyboard navigation, responsive reflow, reduced motion, and absence of
  forbidden claims.
- Lint, strict typecheck, production build, secret scan, dependency audit, and
  repository validation must pass on the exact committed candidate.

## Approval

- Reviewer: Project owner / responsible human
- Calendar date: 29 July 2026
- Exact decision wording: `yes i accept`
- Original proposal context: The direct request was: “what happened to
  sub-pages like /product, /solutions, /pricing, /Resources, /company and all
  there pages middle part content is totally removed or not visible. middle
  part is completely gone. Fix it.”
- Decision context: The acceptance directly confirmed the presented wording
  `I accept CR-0002 exactly as written and implemented for the current
  /company page.`
- Accepted implementation scope: Current `/company` candidate at commit
  `e119012842c837607757a3da9769f010861d8f23`.
- Exact approval scope: Accept the factual `/company` route and editorial
  boundary as they exist now. Revalidate and update the page whenever actual
  product capabilities, customers, funding, certifications, team facts,
  deployment status, or other public claims materially change.
- Explicit exclusions: No merge, deployment, production use, provider
  activation, public pricing change, lead-schema change, Milestone 1
  acceptance, Milestone 2 acceptance, or Milestone 3 authorization
- Final synchronized-diff acceptance required: Yes
- Implementation state: `Accepted`, not `Implemented`

Decision: Accepted by the project owner on 29 July 2026
