# Future Modules

Future documents are option records, not an implementation backlog, provider
selection, production commitment, or permission to expand the current product.
M1 human acceptance is pending and M2 remains blocked. No future module starts
until its prerequisites and the Milestone 22 portfolio gate are accepted.

## Milestone 22 cycle

StayZa evaluates and activates one module at a time through this exact cycle:

1. discovery and willingness-to-pay
2. scope and non-goals
3. architecture and security
4. simulator vertical slice
5. funding gate
6. paid supervised pilot
7. evidence-controlled scale

Each step has an approved plan, owner, environment, data class, provider and
spend boundaries, tests, evidence state, decision, expiry/revalidation trigger,
and rollback. A step does not authorize the next step automatically. Evidence
from one module cannot satisfy another module's gate.

## Portfolio constraints

- Work remains one module at a time. No parallel future-module activation or
  bundle may hide a failing module, shared dependency, or unfunded capacity.
- The base booking, inventory, payment, tenant, permission, audit, provider, and
  human-decision contracts remain authoritative.
- AI may communicate and propose; deterministic services validate; PostgreSQL
  protects inventory; verified provider events protect online payments; named
  humans control exceptions.
- Simulator work precedes real provider/customer data. Production secrets are
  not assumed available to planning or cloud agents.
- Provider, model, region, language, pricing, retention, recording, identity,
  state-machine, and production activation changes retain their own approvals.
- n8n remains limited to approved internal automation and never becomes the
  authority for live calls or critical transactional state.

## Candidate records

The files in this directory describe candidate modules and research questions.
Their order is not priority. Candidate names, architectures, integrations, and
commercial ideas remain unapproved until the exact M22 cycle produces accepted
evidence and a responsible-human decision.

`PMS_OTA_INTEGRATION_SPEC.md` contains one narrow inventory-truth exception that
may be reviewed before broad M22 integration work only when a selected pilot
cannot operate safely under another inventory arrangement. It is separately
reviewed and does not activate broad PMS/OTA integration.
