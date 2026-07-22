# StayZa Revenue-Gated Roadmap Documentation Implementation Plan

> **Recovery status:** Tasks 1-13 produced the preserved roadmap candidate.
> Task 14 exact responsible-human acceptance is pending; do not execute it yet.
> Execution is paused under the active 22 July 2026 repository-recovery plan.
> Historical task content remains below as evidence, not as a second work queue.

**Historical approval:** Approved for execution by the project owner on 16 July 2026.
Execution is now paused; the recovery plan is the sole active delivery plan.

**Approved input:** `docs/superpowers/specs/2026-07-16-stayza-revenue-gated-roadmap-design.md`, approved by the project owner on 16 July 2026.

**Plan approval evidence:** After receiving candidate commit
`decfa23a5bbe769a401a793efb56a9b7f259e87f` and plan SHA-256
`0600ca3500f50a9c14e99881503f7216d8978a73db04a78ee84bfcf6e32500a8`,
the project owner replied on 16 July 2026, “i approve everything just complete
everything correctly and with perfection.” In the direct context of the
presented commit/hash and requested recording-only update, this approves the
security-hardened plan and authorizes this approval-record update. It does not
accept the not-yet-presented Task 1 CR-0001/ADR-0012 proposal or the not-yet-
validated Task 13 synchronized candidate diff; those later checkpoints require
their own exact responsible-human decisions.

**Execution correction approval:** On 18 July 2026, after review of Tasks 1-5
and the remaining execution plan, the project owner instructed the delivery
agent to complete all planning and documentation work, organize it coherently,
perform deep current research for the voice stack, and apply all necessary
security hardening. This authorizes the bounded Task 7-13 clarifications below:
current provider research remains benchmark input rather than provider
selection; voice facts must pass a deterministic pre-TTS verifier; asynchronous
workers must reauthorize; teammate pull requests are untrusted; secret scans
cover the working tree and history; controlled imports are digest-bound and
sandboxed; roadmap comparators and evidence-currentness semantics are made
fail-closed; and provider checked dates use the actual research date. This
correction does not authorize production deployment, production credentials,
provider activation or replacement, public pricing changes, critical state-
machine changes, retention/recording/identity-policy changes, or prospective
Task 13 candidate acceptance.

**Goal:** Convert the approved revenue-gated roadmap design into one coherent, authoritative, machine-validated StayZa documentation baseline without changing product code or falsely advancing Milestone 1.

**Architecture:** Apply the redesign through formal change control. First propose and separately approve CR-0001 plus ADR-0012; then rewrite the Master Bible, align every affected focused specification and milestone contract, generate machine-readable gates and dependency records, and make drift a CI failure. Historical Milestone 0 and Milestone 1 plans/evidence remain immutable records; only current specifications receive the new Master Bible checksum.

**Tech Stack:** Markdown, JSON, YAML, JSON Schema Draft 2020-12, Python 3.13.14, `jsonschema==4.26.0`, `unittest`/pytest, Prettier, Ruff, Git, GitHub Actions.

## Global Constraints

- Work only on `codex/revenue-gated-roadmap-redesign`, stacked on design commit `d5d2e5e8befc444d5b30a9043fba78ba9c859093`.
- Use repository precedence: safety/legal/privacy/tenant/booking/payment rules, Master Bible, accepted ADRs, approved supplements/change requests, active plan, focused specifications, tests/code, mockups.
- Do not change product code, database schema, API behavior, production infrastructure, provider configuration, public numeric pricing, official logo, recording/retention policy, identity policy, or a critical state machine in this documentation program.
- Preserve the accepted Milestone 0 contract, plan, evidence, and commits as historical records.
- Preserve the implemented Milestone 1 contract, plan, evidence, and commits; keep Milestone 1 `awaiting_human_acceptance` until keyboard, 200% zoom, and screen-reader evidence is completed and explicitly accepted.
- Milestone 2 product implementation remains blocked throughout this plan.
- Founder-funded recurring software/provider spend remains ₹0 by default before revenue; the ₹2,000–₹3,000 reserve is not authorized for speculative subscriptions.
- Do not introduce production secrets or require real provider credentials for validation.
- Public marketing remains accessible without login; Login routes existing customers to the authenticated hotel app.
- Current public plan values remain explicitly labeled hypotheses. This program does not authorize changing, hiding, or removing their numeric values.
- Preserve deterministic booking/payment authority, PostgreSQL inventory protection, verified provider events, tenant isolation, RBAC, audit, idempotency, human fallback, official brand assets, and the three semantic themes.
- Every new provider fact must include its official source and checked date, and remain an activation-time revalidation gate.
- Use `apply_patch` for hand-edited repository files. Mechanical formatting, lockfile regeneration, checksum refresh, and manifest refresh may use their repository commands.
- Before every manifest refresh, inspect `git status --short --untracked-files=all` and stop if any path falls outside the active task's declared file list. The manifest includes tracked and untracked non-ignored files, so unrelated user files must never be absorbed into it.
- Treat each native command shown in a multi-line PowerShell block as a separate checked operation: capture its exit code, stop immediately on non-zero, and record that code in evidence. Windows PowerShell can otherwise continue after a failed native command and mask it with a later success; the displayed blocks are ordered command lists, not permission to inspect only the final exit code.
- Keep CR-0001 and ADR-0012 `Proposed` until the explicit Task 1 approval checkpoint. Do not edit the Master Bible before that approval.
- Treat the CR-0001/ADR-0012 acceptance and the final synchronized documentation diff as separate responsible-human approvals.
- Treat plan-execution approval, Task 1 atomic CR-0001/ADR-0012 acceptance, and
  Task 13 synchronized-candidate acceptance as three distinct checkpoints. None
  may be inferred from general permission, and the latter two cannot be
  prospectively approved.
- Use exact pinned toolchains: Node 24.18.0, pnpm 11.13.0, Python 3.13.14, and the repository-pinned uv release.
- Do not use `TBD`, `TODO`, `FIXME`, fake evidence, unsupported completion claims, or guessed business thresholds.

---

## Pre-Execution Approval Checkpoint

This checkpoint is satisfied by the plan approval evidence above.
Subagent-Driven Development is selected under the delegated approach authority.
Plan approval cannot be reused as the Task 1 atomic CR-0001/ADR-0012 acceptance
or the Task 13 synchronized-candidate acceptance.

At the beginning of every new PowerShell process used to execute this plan,
run this preflight before any `uv`, Python, Node, pnpm, or repository command:

```powershell
$RepositoryRoot = (Get-Location).Path
$NodeHome = (Resolve-Path -LiteralPath '.tools/node/node-v24.18.0-win-x64').Path
$ToolsBin = (Resolve-Path -LiteralPath '.tools/bin').Path
$UvHome = (Resolve-Path -LiteralPath '.tools/uv').Path
$env:Path = "$NodeHome;$ToolsBin;$UvHome;$env:Path"
$env:UV_CACHE_DIR = Join-Path $RepositoryRoot '.runtime/uv-cache'
New-Item -ItemType Directory -Force -Path $env:UV_CACHE_DIR | Out-Null
if ((node --version).Trim() -ne 'v24.18.0') { throw 'Pinned Node 24.18.0 is required' }
if ((pnpm.cmd --version).Trim() -ne '11.13.0') { throw 'Pinned pnpm 11.13.0 is required' }
if ((uv --version).Trim() -notmatch '^uv 0\.11\.28(?:\s|$)') { throw 'Pinned uv 0.11.28 is required' }
if ((uv run python --version 2>&1).Trim() -ne 'Python 3.13.14') { throw 'Pinned Python 3.13.14 is required' }
```

If the runner starts a fresh shell for a later code block, repeat the preflight
in that shell; environment changes from a prior process must not be assumed.

---

## File and Responsibility Map

### Governance and authority

- `docs/superpowers/specs/2026-07-16-stayza-revenue-gated-roadmap-design.md` — approved design and approval evidence.
- `docs/00-governance/change-requests/README.md` — change-request status, numbering, and approval rules.
- `docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md` — product/scope change authority.
- `docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md` — architecture/environment promotion authority.
- `docs/00-governance/DECISION_LOG.md` — proposed/accepted ADR index.
- `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md` — final authoritative product and engineering rules.
- `docs/00-governance/{SOURCE_OF_TRUTH,EXECUTION_BASELINE,ASSUMPTIONS_AND_CONSTRAINTS,DECISIONS_LOCKED,OPEN_QUESTIONS_AND_EXTERNAL_GATES,CHANGE_CONTROL}.md` — live governance state.

### Product, experience, and commercial alignment

- `docs/01-product/{PRODUCT_CHARTER,PERSONAS_AND_ROLES,MVP_SCOPE,PRD,PRODUCT_REQUIREMENTS,USER_JOURNEYS,GOALS_AND_SUCCESS_METRICS,PRICING_BILLING_AND_UNIT_ECONOMICS,REQUIREMENTS_TRACEABILITY_MATRIX,FUTURE_ROADMAP}.md`
- `docs/02-design/{INFORMATION_ARCHITECTURE,UI_UX_SPEC,CONTENT_DESIGN_AND_COPY,SEO_AND_CONTENT_STRATEGY}.md`

These files define the evidence-labeled launch wedge, lean public site, human-approved activation, guided onboarding, inventory-authority choices, pilot economics, and deferred breadth.

### Voice, provider, messaging, and automation alignment

- `docs/03-architecture/{SYSTEM_ARCHITECTURE,SUBDOMAIN_AND_NETWORK_ARCHITECTURE,PROVIDER_ADAPTERS,FEATURE_FLAG_STRATEGY,INTEGRATION_CONTRACTS}.md`
- `docs/03-architecture/WEBHOOK_CONTRACTS.md`
- `docs/04-voice-ai/{VOICE_AI_SPEC,STT_TTS_LLM_TELEPHONY,VOICE_EVALUATION_PLAN,VOICE_COST_AND_LATENCY_BUDGET,LANGUAGE_ROLLOUT}.md`
- `docs/04-voice-ai/{PROMPT_AND_GUARDRAIL_POLICY,PROMPT_REGISTRY,TOOL_CONTRACTS}.md`
- `docs/05-automation-messaging/{N8N_AUTOMATION_SPEC,N8N_CREDENTIAL_AND_LICENSE_POLICY,BACKGROUND_JOBS,WHATSAPP_EMAIL_SMS,WORKFLOW_CATALOG}.md`
- `docs/06-security/{VENDOR_AND_PROVIDER_RISK,COMPLIANCE_AND_LEGAL_GATES}.md`

These files define simulator-first work, independently funded provider slices, real 8 kHz evaluation, per-profile language activation, pre-revenue messaging work, and demand/license-gated n8n.

### Security, delivery, and operations alignment

- `docs/06-security/{THREAT_MODEL,PRIVACY_AND_RETENTION,SECURE_SDLC,SECURITY_TEST_PLAN}.md`
- `docs/06-security/{SECURITY_ARCHITECTURE,INCIDENT_RESPONSE,ACCESS_REVIEW_AND_KEY_ROTATION,DATA_CLASSIFICATION}.md`
- `docs/03-architecture/MULTI_TENANCY_AND_RBAC.md`
- `docs/07-engineering/{ENVIRONMENT_SETUP,CI_CD,DEPLOYMENT_AND_INFRASTRUCTURE,FINOPS_AND_COST_CONTROLS,DEFINITION_OF_DONE,QA_ACCEPTANCE,LOAD_AND_CHAOS_TEST_PLAN,SLO_AND_SLA_POLICY,BACKUP_AND_DR_RUNBOOK,OBSERVABILITY_RUNBOOK,RELEASE_PROCESS,PROVIDER_SIMULATORS,RISK_REGISTER,ON_CALL_AND_SUPPORT_RUNBOOK,OPERATIONS_MANUAL}.md`
- `docs/07-engineering/DEPENDENCY_AND_VERSION_POLICY.md` — confirmed existing
  repository path for dependency and release supply-chain policy.
- `docs/runbooks/{local-development,production-operations}.md`

These files make security, metering, observability, backup, privacy, accessibility, and rollback incremental rather than late hardening work.

### Roadmap, milestone, pilot, and execution alignment

- `docs/08-roadmap/ROADMAP.md` — human-readable M0–M22 dependency roadmap.
- `docs/08-roadmap/milestones/MILESTONE_02_*.md` through `MILESTONE_16_*.md` — replaced contracts.
- `docs/08-roadmap/milestones/MILESTONE_17_*.md` through `MILESTONE_22_*.md` — new contracts.
- `docs/08-roadmap/{PILOT_PLAN,PRODUCTION_READINESS_REVIEW,GO_LIVE_CHECKLIST,SCALING_TRIGGER_MATRIX,CUSTOMER_ONBOARDING_AND_SUCCESS_PLAYBOOK,POST_LAUNCH_OPERATIONS,FINAL_HUMAN_DECISION_REGISTER}.md`
- `docs/12-future/{README,FUTURE_IMPLEMENTATION_SEQUENCE,PMS_OTA_INTEGRATION_SPEC}.md`
- `docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`
- `docs/10-templates/{CHANGE_REQUEST_TEMPLATE,STATUS_TEMPLATE,TEST_REPORT_TEMPLATE}.md`
- `docs/implementation/plans/README.md`

### Machine contracts and validation

- `machine/{roadmap,quality-gates,human-decisions,evidence-index}.schema.json` — structural schemas for roadmap and blocking catalogs.
- `machine/roadmap.json` — stages, dependencies, spend/provider mode, decisions, gates, evidence, rollback, and ownership.
- `machine/quality-gates.json` — inherited and CR-approved quantitative gates.
- `machine/human-decisions.json` — external/human gate states.
- `machine/evidence-index.json` — verified, pending-human, and planned evidence IDs.
- `machine/{requirements-traceability,provider-matrix}.json` — expanded traceability and provider eligibility facts.
- `machine/{feature-flags}.yaml` and `machine/state-machines.json` — release controls and approved inventory/payment/call guards without changing state lists.
- `machine/master-bible-hash-inventory.json` and `machine/validation-allowlist.json` — explicit checksum declarations and reviewed validation exceptions.
- `scripts/roadmap_contract.py` — JSON Schema plus semantic/DAG validation.
- `scripts/master_bible_hash.py` and `scripts/refresh_master_bible_hashes.py` — current-spec checksum propagation and checking.
- `scripts/repository_files.py` — safe tracked-plus-untracked candidate discovery shared by manifest, repository, and secret validation.
- `scripts/validate-repository.py` — aggregate repository validation.
- `tests/repository/{test_roadmap_governance_contract,test_roadmap_document_contract,test_roadmap_milestone_contract,test_roadmap_machine_contract,test_master_bible_hash_contract,test_repository_candidate_files,test_repository_structural_validation}.py` — regression contracts.
- `pyproject.toml`, `uv.lock`, `docs/07-engineering/THIRD_PARTY_LICENSE_REGISTER.md` — exact `jsonschema==4.26.0` validation dependency and license record.

### Final status and evidence

- `README.md`, `DOCUMENTATION_INDEX.md`, `QUALITY_GATE_MATRIX.md`, `PRODUCTION_EVIDENCE_INDEX.md`, `CHANGELOG.md`
- `docs/implementation/status.md`
- `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md`
- `machine/README.md`, `machine/documentation-manifest.json`

---

### Task 1: Propose CR-0001 and ADR-0012, then stop for atomic approval

**Files:**

- Create: `docs/00-governance/change-requests/README.md`
- Create: `docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md`
- Create: `docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md`
- Create: `tests/repository/test_roadmap_governance_contract.py`
- Modify: `docs/00-governance/DECISION_LOG.md`
- Modify: `DOCUMENTATION_INDEX.md`

**Interfaces:**

- Consumes: approved design at `docs/superpowers/specs/2026-07-16-stayza-revenue-gated-roadmap-design.md`.
- Produces: proposed `CR-0001`, proposed `ADR-0012`, and one explicit human approval checkpoint. No higher-authority file consumes them until both become `Accepted` together.

- [ ] **Step 1: Write the failing governance contract test**

```python
from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class RoadmapGovernanceContractTest(unittest.TestCase):
    def test_approved_design_and_proposed_governance_records_exist(self) -> None:
        design = (
            ROOT
            / "docs/superpowers/specs/2026-07-16-stayza-revenue-gated-roadmap-design.md"
        ).read_text(encoding="utf-8")
        change = (
            ROOT
            / "docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md"
        ).read_text(encoding="utf-8")
        adr = (
            ROOT
            / "docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md"
        ).read_text(encoding="utf-8")

        self.assertIn("Approved by the project owner on 16 July 2026", design)
        self.assertIn("## Status\n\nProposed", change)
        self.assertIn("## Status\n\nProposed", adr)
        self.assertIn("two API/web instances", change)
        self.assertIn("n8n main/worker", change)
        self.assertIn("125% of the P90 30-day", change)
        self.assertIn("HUM-M16-SECURITY-ACCEPTANCE", change)
        self.assertIn("QG-M03-IMPORT-MALWARE-SAFETY", change)
        self.assertIn("QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE", change)
        for evidence_id in (
            "EVID-M03-IMPORT-MALWARE-SAFETY",
            "EVID-M07-WEBHOOK-SECURITY-SIMULATOR",
            "EVID-M09-PROMPT-TOOL-REGRESSION",
            "EVID-M12-WEBHOOK-SECURITY-REAL-SLICE",
            "EVID-M12-LLM-PROVIDER-ACTIVATION",
            "EVID-M15-N8N-HARDENING",
            "EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "EVID-M16-DAST-API-SECURITY",
            "EVID-M16-CI-TRUST-BOUNDARY",
            "EVID-M16-UPLOAD-MALWARE-REVALIDATION",
            "EVID-M16-RISK-ACCEPTANCE",
        ):
            self.assertIn(evidence_id, change)
        self.assertIn("No production deployment is authorized", adr)

    def test_proposed_adr_is_not_listed_as_accepted(self) -> None:
        log = (ROOT / "docs/00-governance/DECISION_LOG.md").read_text(encoding="utf-8")
        self.assertIn("## Proposed decisions", log)
        self.assertIn("| 0012 | Revenue-gated environment and provider promotion |", log)
        accepted_section = log.split("## Proposed decisions", 1)[0]
        self.assertNotIn("| 0012 |", accepted_section)


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: Run the test and confirm the proposal files are missing**

Run:

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_governance_contract -v
```

Expected: FAIL with `FileNotFoundError` for `CR-0001-revenue-gated-roadmap-and-launch-sequencing.md`.

- [ ] **Step 3: Create the change-request registry and CR-0001**

Create the new parent directory before the first `apply_patch` call:

```powershell
New-Item -ItemType Directory -Force -Path 'docs/00-governance/change-requests' | Out-Null
```

`docs/00-governance/change-requests/README.md` must define:

```markdown
# Change Request Register

Change requests use `CR-NNNN-kebab-case-title.md`, remain `Proposed` until an
explicit responsible-human decision, and are never treated as approved merely
because a branch or pull request exists. Product-behavior changes update the
Master Bible and every affected derivative in one coherent change set.

| Change request | Status | Decision |
|---|---|---|
| CR-0001 | Proposed | Revenue-gated roadmap and launch sequencing |
```

`CR-0001` must contain every template heading and these exact decisions:

- Normatively adopt the approved 16 July 2026 revenue-gated roadmap design by path and approved digest, subject to higher safety/legal/privacy authority, while enumerating every supersession and new threshold below so approval is reviewable without implication.
- Preserve M0 and M1 history; do not accept M1 or start M2 product work.
- Replace the M2–M16 serial plan with M2–M22 dependency gates.
- Block M2 entry on `HUM-M1-ACCESSIBILITY`; use the 15–50-room single-property candidate wedge only as a hypothesis until `COM-M2-ICP` and `COM-M2-LOI` pass with the selected geography, language pair, buyer, champion, disqualifiers, current-alternative/competitor comparison, and baseline method.
- Adopt the M2 samples exactly: 15–20 owner/manager interviews, 5–8 front-desk observations, sanitized baseline data from at least five candidate properties, three same-wedge signed LOIs, and at least two properties pilotable without a new complex inventory integration.
- Require `COM-D-FUNDS`, `LEGAL-D-ACTIVATION`, two additional qualified design-partner candidates, and a signed inventory-authority arrangement before M11; require `PROVIDER-D-ELIGIBILITY` independently for each M12 slice and `HUM-M16-GO-LIVE` before M17.
- Adopt all four inventory-authority arrangements and permit automatic normal booking only for arrangements 1, 2, or 4 after safety gates pass; arrangement 3 always requires staff approval.
- Permit one compact API/web deployment for the first paid pilot only when measured capacity, rollback, monitoring, and manual fallback pass; explicitly supersede the old two-instance expectation for this stage.
- Phase n8n after funding and license/demand evidence; formalize `LEGAL-M15-N8N-LICENSE` for the exact commercial-use model; explicitly supersede the old mandatory pre-pilot main/worker queue topology without weakening ADR-0005.
- Adopt eligible funding as cleared spendable cash net of GST liability, collection fees, expected credits/refunds, and refundable obligations; require setup plus 125% of the P90 30-day incremental forecast across providers, infrastructure, messaging, storage, native review/test callers, legal/commercial work, and incremental support.
- Permit cardless StayZa pilot-fee collection only through approved bank transfer, UPI, invoice, or payment link with verified settlement, GST treatment, reconciliation, refund/credit terms, and audit evidence; hotel merchant credentials never collect StayZa fees.
- Adopt transfer success ≥95% over ≥50 controlled attempts, zero silent loss, and an approved fallback for every failed transfer.
- Adopt M17 as one paid property for 14 days and up to the currently documented 150 included live AI minutes unless separately approved commercial terms change the cap.
- Adopt M18 as two-to-three same-wedge hotels and 500–1,000 funded live minutes, with at least two renewals/second paid cycles/equivalent continuation orders and average staff satisfaction ≥4/5 with every material complaint dispositioned.
- Adopt M19/M20/M21 caps of at most five, ten, and twenty active hotels; for M19 additionally require two consecutive green weeks, no unresolved critical issue, forecast utilization below 60% after the next property, support/fallback evidence, and positive projected cohort contribution. Require each rollout gate to freeze its sample and numeric safety, retention, contribution, onboarding, support, reliability, and capacity thresholds before expansion.
- Require every paid activation to name its owner, INR cap, expiry date, quota-alert path, and shutoff/fallback rule before spend is enabled.
- Preserve and make machine-blocking the existing secure-SDLC requirement that
  controlled imports remain disabled until reviewed type/size, private
  quarantine, malware, archive/path, formula-injection, tenant binding, audit,
  and safe-deletion evidence passes. Adopt
  `QG-M03-IMPORT-MALWARE-SAFETY` with comparator `all`,
  required-evidence semantics, and
  `EVID-M03-IMPORT-MALWARE-SAFETY`; require M16 revalidation before paid
  production. This decision freezes no new numeric upload limit.
- Preserve and make machine-blocking the existing release-security requirement
  for dependency/secret/SAST/DAST/API/container/IaC checks as applicable, CI
  trust boundaries, SBOM/provenance, artifact checksum/signature/attestation
  verification, webhook/SSRF/replay, prompt/tool leakage, n8n, telemetry,
  backup, incident/key-rotation, and time-bounded residual-risk evidence. Adopt
  `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` with comparator `all` and its named
  M16 evidence set; unavailable required coverage blocks activation rather than
  creating a false pass.
- Adopt these stable blocking evidence IDs and exact ownership semantics:
  `EVID-M03-IMPORT-MALWARE-SAFETY` belongs to M03;
  `EVID-M07-WEBHOOK-SECURITY-SIMULATOR` to M07;
  `EVID-M09-PROMPT-TOOL-REGRESSION` to M09;
  `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` and
  `EVID-M12-LLM-PROVIDER-ACTIVATION` to their applicable M12 slices;
  `EVID-M15-N8N-HARDENING` to M15; and
  `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`,
  `EVID-M16-DAST-API-SECURITY`, `EVID-M16-CI-TRUST-BOUNDARY`,
  `EVID-M16-UPLOAD-MALWARE-REVALIDATION`, and
  `EVID-M16-RISK-ACCEPTANCE` to M16. Each remains `planned` until its named
  milestone produces reviewable repository evidence; missing, rejected,
  expired, or stale blocking evidence keeps the related feature, provider
  slice, n8n deployment, or M17 activation disabled.
- Adopt `HUM-M16-SECURITY-ACCEPTANCE` as a distinct M17 entry gate, separate
  from `HUM-M16-GO-LIVE`. It requires an independent security reviewer,
  evidence-linked residual-risk and compensating-control decisions, owner,
  expiry/revalidation, and rollback/disable consequence. M17 remains blocked
  unless both decisions are current and accepted.
- Keep current public numeric pricing hypothetical and unchanged.
- Record no data migration and no production/provider activation.
- Define rollback as reverting CR/ADR/Bible/derived/machine files together while preserving M0/M1 history.
- End with `Decision: Pending explicit atomic approval with ADR-0012`.

- [ ] **Step 4: Create proposed ADR-0012**

The ADR must use the repository template and decide:

```markdown
## Decision

StayZa promotes work through Local -> CI -> Preview -> Pre-revenue public ->
Customer-funded staging -> Paid supervised pilot -> Revenue scale.

Pre-revenue public stores only consented business-contact leads. Real guest or
hotel-operational data requires the customer-funded staging controls.

For the first paid pilot, logical domain, cookie, audience, webhook, voice, and
database boundaries remain mandatory, while compatible web/API/worker
processes may share minimal compute. Managed PostgreSQL backup/PITR, private
storage, monitoring, rollback, and an independently controllable voice worker
remain required before live traffic.

n8n remains an internal non-authoritative automation engine. Its production
deployment is demand- and license-gated and is not on the first booking-path
critical path.

Provider slices remain simulated until eligible funding, dated eligibility,
commercial terms, data terms, quotas, payment method, and rollback are
approved. This ADR selects no provider and authorizes no production deployment.
```

Alternatives must explicitly reject the unchanged serial roadmap, unsafe free-tier production, an oversized first-pilot topology, and a manual-only product. Security/privacy impact must cover lead minimization, guest-data prohibition, tenant isolation, secrets, provider data terms, backup, and cost-abuse controls.

- [ ] **Step 5: Index the proposed records without calling them accepted**

Add `docs/00-governance/change-requests/` to `DOCUMENTATION_INDEX.md`. Add a `## Proposed decisions` table after the accepted ADR table in `DECISION_LOG.md`; leave ADR-0012 out of the accepted table.

- [ ] **Step 6: Run the focused governance test**

Run:

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_governance_contract -v
```

Expected: 2 tests PASS.

- [ ] **Step 7: Refresh the manifest and commit only the proposal checkpoint**

```powershell
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
git add docs/00-governance/change-requests/README.md docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md docs/00-governance/DECISION_LOG.md DOCUMENTATION_INDEX.md tests/repository/test_roadmap_governance_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: propose revenue-gated roadmap governance"
```

Expected: one commit containing proposed governance only.

- [ ] **Step 8: HARD STOP for explicit atomic approval**

Present CR-0001 and ADR-0012 to the project owner. Continue only after the owner explicitly states that both are accepted together. General repository permission, design approval, plan approval, or silence does not satisfy this checkpoint.

---

### Task 2: Accept the governance records and rewrite the Master Bible

**Files:**

- Modify: `docs/00-governance/change-requests/README.md`
- Modify: `docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md`
- Modify: `docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md`
- Modify: `docs/00-governance/DECISION_LOG.md`
- Modify: `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`
- Modify: `docs/00-governance/ASSUMPTIONS_AND_CONSTRAINTS.md`
- Modify: `docs/00-governance/DECISIONS_LOCKED.md`
- Modify: `docs/00-governance/OPEN_QUESTIONS_AND_EXTERNAL_GATES.md`
- Modify: `docs/00-governance/CHANGE_CONTROL.md`
- Modify: `docs/00-governance/DOCUMENT_PRECEDENCE.md`
- Modify: `docs/00-governance/AI_AGENT_GOVERNANCE.md`
- Modify: `docs/10-templates/CHANGE_REQUEST_TEMPLATE.md`
- Modify: `tests/repository/test_roadmap_governance_contract.py`
- Create: `tests/repository/test_roadmap_document_contract.py`

**Interfaces:**

- Consumes: explicit atomic owner acceptance of CR-0001 and ADR-0012.
- Produces: the sole authoritative M0–M22 product/delivery rules. Later tasks may align derivatives but must not invent additional scope or thresholds.

- [ ] **Step 1: Replace the proposal-state assertions and require accepted authority plus the new Bible contracts**

Replace Task 1's `test_approved_design_and_proposed_governance_records_exist` and
`test_proposed_adr_is_not_listed_as_accepted` methods so they retain the design-
approval assertion but require both governance records to be accepted. Do not
leave the mutually exclusive `Proposed` assertions in the suite. Add these
assertions before changing the documents:

```python
def test_change_request_and_adr_are_accepted_together(self) -> None:
    change = (ROOT / "docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md").read_text(encoding="utf-8")
    adr = (ROOT / "docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md").read_text(encoding="utf-8")
    log = (ROOT / "docs/00-governance/DECISION_LOG.md").read_text(encoding="utf-8")
    self.assertIn("## Status\n\nAccepted", change)
    self.assertIn("## Status\n\nAccepted", adr)
    self.assertIn("| 0012 | Revenue-gated environment and provider promotion |", log.split("## Proposed decisions", 1)[0])
```

Create `tests/repository/test_roadmap_document_contract.py` as a complete
executable test module:

```python
from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]

class RoadmapDocumentContractTest(unittest.TestCase):
    def test_master_bible_contains_revenue_gated_delivery_contract(self) -> None:
        bible = (ROOT / "docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md").read_text(encoding="utf-8")
        required = (
            "candidate launch wedge",
            "COM-M2-ICP",
            "COM-M2-LOI",
            "COM-D-FUNDS",
            "125% of the P90 30-day",
            "Automatic reservation confirmation is permitted only",
            "Pre-revenue public",
            "QG-M03-IMPORT-MALWARE-SAFETY",
            "QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "HUM-M16-SECURITY-ACCEPTANCE",
            "EVID-M03-IMPORT-MALWARE-SAFETY",
            "EVID-M07-WEBHOOK-SECURITY-SIMULATOR",
            "EVID-M09-PROMPT-TOOL-REGRESSION",
            "EVID-M12-WEBHOOK-SECURITY-REAL-SLICE",
            "EVID-M12-LLM-PROVIDER-ACTIVATION",
            "EVID-M15-N8N-HARDENING",
            "EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE",
            "EVID-M16-DAST-API-SECURITY",
            "EVID-M16-CI-TRUST-BOUNDARY",
            "EVID-M16-UPLOAD-MALWARE-REVALIDATION",
            "EVID-M16-RISK-ACCEPTANCE",
            "Milestone 22 — Future-module portfolio gate",
        )
        for text in required:
            with self.subTest(text=text):
                self.assertIn(text, bible)

    def test_historical_milestone_status_is_not_rewritten(self) -> None:
        status = (ROOT / "docs/implementation/status.md").read_text(encoding="utf-8")
        self.assertIn("Milestone 1 acceptance is pending", status)


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: Run the tests and confirm they fail on proposed status/old Bible**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_governance_contract tests.repository.test_roadmap_document_contract -v
```

Expected: FAIL because CR-0001/ADR-0012 remain proposed and the Bible lacks the M0–M22 clauses.

- [ ] **Step 3: Record the exact atomic approval**

Change CR-0001 and ADR-0012 to `Accepted`; copy the reviewer identity, decision wording, and calendar date from the owner’s explicit atomic approval message. Move ADR-0012 into the accepted decision table, remove it from proposed decisions, and mark CR-0001 accepted in its register. Do not infer an approval date or reuse the design/plan approval as the atomic decision.

- [ ] **Step 4: Rewrite only the affected Master Bible sections**

Use the approved design wording as the source. Bump the Bible from version 1.3
to `1.4 — Revenue-Gated Roadmap and Launch Sequencing Edition`, set the source-
of-truth/review date to the real atomic-approval date, and add the revision to
Appendix S. Apply these exact section contracts:

| Bible section | Required authoritative change |
|---|---|
| §4 | Preserve the full 10–80-room target market; add the 15–50-room single-property hotel/lodge candidate launch wedge, discovery requirement, and disqualifiers as evidence-labeled hypotheses. |
| §5 | Preserve the full Front Desk vision; identify the pilot-critical enquiry → quote → hold → WhatsApp/payment → verified booking → human recovery slice and make deferred breadth non-blocking. |
| §7.1 | Replace instant self-service activation with founder-led discovery, LOI, paid pilot, guided onboarding, readiness review, and human-approved activation. |
| §12 | Keep public routes and login boundary; require demo labeling, hypothesis pricing, secure business-lead intake, no guest/operational data, accessibility, low bandwidth, and approved brand derivatives. |
| §13 | Split property/configuration onboarding from later provider activation and go-live readiness; remove payment/WhatsApp/telephony tests from the configuration milestone exit. |
| §22.8–22.9 | Permit free/credit-backed feasibility in synthetic work; make unavailable paid candidates non-blocking external gates; put funded 8 kHz selection in M12–M13; list Sarvam only as an optional challenger. |
| §23 examples | Remove any example that implies Telugu, Marathi, or Malayalam is enabled; examples must show only independently approved `en-IN`, `hi-IN`, or Hinglish profiles and disabled-by-default release flags. |
| §24 | Keep inherited accuracy/dataset/voice/latency gates; add the CR-approved transfer test, explicit `en-IN`/`hi-IN`/Hinglish strata, and independent profile activation. |
| §26.6 | Preserve ADR-0005 safety/license boundaries; phase minimal n8n after demand/license/funding and queue mode after measured need. |
| §33 | Define Local, CI, Preview, Pre-revenue public, Customer-funded staging, Paid pilot, 5, 10, and 20-hotel stages; allow compact first-pilot compute while retaining logical boundaries, managed backup/PITR, monitoring, rollback, and voice isolation. |
| §35 | Define eligible funding net of liabilities; setup + 125% of P90 30-day costs; 14-day/150-minute first pilot; funded cumulative 500–1,000-minute M18 cohort; canonical contribution formula. |
| §39 | Add Pre-revenue public and customer-funded Staging; forbid production secrets and guest/operational data in preview. |
| §40 | Replace the old M0–M16 list with M0–M22 and the exact dependency/external-gate model in the approved design. |
| §41 | Add four inventory-authority modes, permanent staff approval for reconciliation mode, one-hotel M17, cohort M18, numeric gate freeze, and stop/rollback rules. |
| §42 | Add M22 portfolio selection; allow minimal PMS/OTA work to move earlier only to preserve truthful inventory. |
| §43 | Add build-before-validation, external-inventory, unfunded-provider, payment-method, lead-data, and support-capacity risks with mitigations. |
| §44 | Make security, privacy, metering, observability, accessibility, rollback, and evidence incremental for every milestone. Preserve the controlled-import malware boundary; define the M03 and M16 evidence-only security gates; adopt the exact M03/M07/M09/M12/M15/M16 blocking evidence IDs enumerated by CR-0001 with planned/verified/stale semantics and milestone ownership; require fail-closed CI/supply-chain and release assurance; and keep `HUM-M16-SECURITY-ACCEPTANCE` separate from go-live approval. |
| §45 | Replace simple serial execution with dependency-gated planning, while keeping one approved implementation plan and evidence set per active milestone. |
| Appendix F.1 (`/`, `/pricing`, `/demo`) | Remove mandatory n8n lead delivery; use a secure internal/manual lead path, preserve the login boundary, and label demos/pricing accurately. |
| Appendix O | Add distinct `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE` decisions, eligible funding, inventory authority, provider-slice, staff transfer, import-malware, release-supply-chain, and emergency-pause checks. |
| Appendix P | Keep 14-day first pilot separate from the cumulative M18 validation cohort; do not call the first pilot 30 days. |
| Appendix Q | Add eligible-funding, inventory-authority, external-gate, and launch-profile records. |
| Appendix R.2 | Add staged activation caps while preserving the 20-session synthetic-load evidence requirement. |
| Appendix S | Add a revision changelog and remap requirement ownership to M2–M22. |
| Appendix T.4/T.7/T.8 | Replace serial plan references with dependency plans and retain every responsible-human gate. |

The Stage D entry text must carry every approved prerequisite verbatim: one
executed paid-pilot order with cleared eligible funding; two additional
qualified design-partner candidates; signed inventory authority; dated
provider eligibility; the setup-plus-125%-of-P90 rule; a hard minute cap; and
legal/responsible-human review. It must also retain the approved bank-transfer,
UPI, invoice, and payment-link settlement controls.

Do not alter reservation/payment/call state lists, official logo rules, current numeric public prices, or retention policy in this task.

- [ ] **Step 5: Align the short governance documents**

- `ASSUMPTIONS_AND_CONSTRAINTS.md`: add unavailable-card constraint, eligible funding definition, simulator-only unpaid providers, candidate wedge as hypothesis, and inventory-authority requirement.
- `DECISIONS_LOCKED.md`: add revenue-gated environment/promotion as ADR-0012; keep provider selection and public pricing undecided.
- `OPEN_QUESTIONS_AND_EXTERNAL_GATES.md`: assign stable IDs from the approved design plus `HUM-M16-SECURITY-ACCEPTANCE`, and list owner/evidence/revalidation requirements without marking them resolved.
- Every external-decision record must include a calendar due date or an explicit milestone-entry due boundary, evidence references, expiry/revalidation date or trigger, and the concrete rollback/blocked-state consequence. Include `LEGAL-M15-N8N-LICENSE` as the machine-resolvable license decision already required by approved M15 scope; it does not replace or broaden `LEGAL-D-ACTIVATION`.
- `CHANGE_CONTROL.md`: add the change-request directory; define `Proposed`, `Accepted`, `Implemented`, `Rejected`, and `Superseded`; require atomic CR/ADR approval when product and architecture change together; distinguish decision acceptance from completed propagation; and require final synchronized-diff acceptance before `Implemented`.
- `DOCUMENT_PRECEDENCE.md`: state that approved design specs and proposed governance records remain non-authoritative until the accepted CR/ADR is propagated into the Bible; accepted CRs cannot silently override safety/legal/privacy rules.
- `AI_AGENT_GOVERNANCE.md`: replace assumed serial execution with dependency/gate checks and require agents to stop at unresolved human/external decisions.
- `CHANGE_REQUEST_TEMPLATE.md`: add stable ID, status, affected authority, explicit supersessions, gate/evidence IDs, expiry/revalidation, coherent rollback set, and exact approval scope.
- `APPROVED_SUPPLEMENTS.md`: leave the design spec unlisted because it is approval evidence, not a new authority tier.

- [ ] **Step 6: Run the focused authority tests**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_governance_contract tests.repository.test_roadmap_document_contract -v
```

Expected: all tests PASS; `docs/implementation/status.md` still says Milestone 1 acceptance is pending.

- [ ] **Step 7: Inspect the authority rewrite, but do not create a stale-hash commit**

```powershell
git diff --check
git status --short
```

Expected: only the Task 2 authority/governance files are modified. Do not stage,
commit, push, switch branches, or pause here because current checksum
declarations are intentionally stale. Execute Task 3 immediately; Task 3 closes
the checksum/manifest invariant and commits both tasks atomically.

---

### Task 3: Enforce current Master Bible checksum propagation

**Files:**

- Create: `scripts/master_bible_hash.py`
- Create: `scripts/refresh_master_bible_hashes.py`
- Create: `scripts/repository_files.py`
- Create: `tests/repository/test_master_bible_hash_contract.py`
- Create: `tests/repository/test_repository_candidate_files.py`
- Create: `machine/master-bible-hash-inventory.json`
- Modify: `scripts/validate-repository.py`
- Modify: `scripts/refresh_documentation_manifest.py`
- Modify: `scripts/security/scan-secrets.py`
- Modify: `README.md`
- Modify: `docs/00-governance/SOURCE_OF_TRUTH.md`
- Modify: `docs/00-governance/EXECUTION_BASELINE.md`
- Modify: every current Markdown file containing `**Master Bible SHA-256:**`

**Interfaces:**

- Produces: `calculate_master_bible_sha256(root: Path) -> str`, `find_current_hash_mismatches(root: Path) -> list[str]`, and `refresh_current_hash_markers(root: Path) -> int`.
- Preserves: the received-pack hash in `SOURCE_OF_TRUTH.md`, the M0 implementation-plan hash requirement, and the 14 July live-review report as historical facts.

- [ ] **Step 1: Write failing checksum tests**

```python
from __future__ import annotations

import json
import pathlib
import subprocess
import unittest

from scripts.master_bible_hash import calculate_master_bible_sha256, find_current_hash_mismatches

ROOT = pathlib.Path(__file__).resolve().parents[2]
RECEIVED_HASH = "50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566"


class MasterBibleHashContractTest(unittest.TestCase):
    def test_every_current_hash_marker_matches_the_bible(self) -> None:
        self.assertEqual([], find_current_hash_mismatches(ROOT))

    def test_historical_hash_records_remain_historical(self) -> None:
        plan = (ROOT / "docs/implementation/plans/MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md").read_text(encoding="utf-8")
        review = (ROOT / "docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md").read_text(encoding="utf-8")
        self.assertIn(RECEIVED_HASH, plan)
        self.assertIn(RECEIVED_HASH, review)

    def test_historical_review_is_byte_identical_to_milestone_one_base(self) -> None:
        relative = "docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md"
        expected = subprocess.run(
            ["git", "show", f"52920e5344226e1d2c598ba6ee41d9a217e2416d:{relative}"],
            cwd=ROOT,
            check=True,
            capture_output=True,
        ).stdout
        self.assertEqual(expected, (ROOT / relative).read_bytes())

    def test_inventory_matches_baseline_declarations_and_historical_exclusions(self) -> None:
        inventory = json.loads(
            (ROOT / "machine/master-bible-hash-inventory.json").read_text(encoding="utf-8")
        )
        baseline = "52920e5344226e1d2c598ba6ee41d9a217e2416d"
        output = subprocess.run(
            ["git", "grep", "-F", "-l", "**Master Bible SHA-256:**", baseline, "--", "README.md", "docs"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.splitlines()
        expected_current = {line.split(":", 1)[1] for line in output}
        expected_current.update(
            {"docs/00-governance/SOURCE_OF_TRUTH.md", "docs/00-governance/EXECUTION_BASELINE.md"}
        )
        self.assertEqual(expected_current, set(inventory["current"]))
        self.assertEqual(
            {
                "docs/implementation/plans/MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md",
                "docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md",
            },
            set(inventory["historical"]),
        )

    def test_source_of_truth_distinguishes_received_and_current_hashes(self) -> None:
        source = (ROOT / "docs/00-governance/SOURCE_OF_TRUTH.md").read_text(encoding="utf-8")
        self.assertIn(f"Received pack-generation SHA-256: `{RECEIVED_HASH}`", source)
        self.assertIn(calculate_master_bible_sha256(ROOT), source)
```

- [ ] **Step 2: Run the checksum tests and confirm the helper is missing**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_master_bible_hash_contract -v
```

Expected: FAIL with `ModuleNotFoundError: No module named 'scripts.master_bible_hash'`.

- [ ] **Step 3: Implement the checksum helper**

```python
from __future__ import annotations

import hashlib
import json
import pathlib
import re

MASTER_BIBLE = pathlib.PurePosixPath(
    "docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md"
)
CURRENT_MARKER = re.compile(
    r"(?P<prefix>\*\*(?:Current approved )?Master Bible SHA-256:\*\* `)"
    r"(?P<digest>[0-9a-f]{64})(?P<suffix>`)"
)


def calculate_master_bible_sha256(root: pathlib.Path) -> str:
    content = root.joinpath(*MASTER_BIBLE.parts).read_bytes()
    return hashlib.sha256(content).hexdigest()


def current_marker_files(root: pathlib.Path) -> list[pathlib.Path]:
    inventory = json.loads(
        (root / "machine/master-bible-hash-inventory.json").read_text(encoding="utf-8")
    )
    return [root / pathlib.PurePosixPath(item) for item in inventory["current"]]


def find_current_hash_mismatches(root: pathlib.Path) -> list[str]:
    expected = calculate_master_bible_sha256(root)
    errors: list[str] = []
    registered = {path.relative_to(root).as_posix() for path in current_marker_files(root)}
    candidates = [root / "README.md", *sorted((root / "docs").rglob("*.md"))]
    discovered = {
        path.relative_to(root).as_posix()
        for path in candidates
        if CURRENT_MARKER.search(path.read_text(encoding="utf-8-sig"))
    }
    for relative in sorted(discovered - registered):
        errors.append(f"{relative}: unregistered current hash marker")
    for path in current_marker_files(root):
        if not path.is_file():
            errors.append(f"{path.relative_to(root).as_posix()}: current hash file missing")
            continue
        matches = list(CURRENT_MARKER.finditer(path.read_text(encoding="utf-8-sig")))
        if len(matches) != 1:
            errors.append(f"{path.relative_to(root).as_posix()}: expected one current hash marker")
        for match in matches:
            if match.group("digest") != expected:
                errors.append(f"{path.relative_to(root).as_posix()}: stale Master Bible SHA-256")
    return errors


def refresh_current_hash_markers(root: pathlib.Path) -> int:
    expected = calculate_master_bible_sha256(root)
    changed = 0
    for path in current_marker_files(root):
        content = path.read_text(encoding="utf-8-sig")
        updated = CURRENT_MARKER.sub(
            lambda match: f"{match.group('prefix')}{expected}{match.group('suffix')}",
            content,
        )
        if updated != content:
            path.write_text(updated, encoding="utf-8", newline="\n")
            changed += 1
    return changed
```

`machine/master-bible-hash-inventory.json` must explicitly list every current
declaration path and the two historical paths. Reject duplicate entries,
absolute paths, non-Markdown paths, `.`/`..` traversal, missing files, and any
resolved path outside the repository before reading or writing. The baseline-
derived test means deleting a marker and its inventory entry cannot pass
silently; dynamic discovery rejects an unregistered new marker. Add mutation
tests for duplicate and `../outside.md` entries. The CLI wrapper accepts
`--check` and `--paths-file <path>`, prints only counts/paths, and never rewrites
historical entries. When `--paths-file` is supplied, write the exact current
repository-relative paths so the commit step never needs a broad `git add docs`.

- [ ] **Step 4: Make all repository/security validators include untracked candidate files**

Implement `candidate_repository_files(root: Path) -> list[Path]` in
`scripts/repository_files.py` with `git ls-files --cached --others
--exclude-standard -z`. Reject absolute/traversing output and return a sorted,
deduplicated list. Reuse it in the documentation manifest refresher,
`scripts/validate-repository.py`, and `scripts/security/scan-secrets.py` so new
M17–M22/report/catalog files receive every check available at that task boundary
before staging; Task 11 adds YAML/placeholder checks. The two scripts directly
under `scripts/` import sibling helpers; the nested security scanner explicitly
adds the resolved repository root to `sys.path` before importing
`scripts.repository_files`. `test_repository_candidate_files.py` must mock Git
output containing a tracked and untracked file, assert both are returned, and
assert ignored, absolute, duplicate, and traversing entries are rejected.

Import `find_current_hash_mismatches` in `scripts/validate-repository.py` and
append its errors after JSON/link/manifest validation. Update
`SOURCE_OF_TRUTH.md` to hold both the received pack-generation hash and a bold
`Current approved Master Bible SHA-256` marker. Update `EXECUTION_BASELINE.md`
and `README.md` to use the current marker.

- [ ] **Step 5: Refresh all current markers and prove idempotence**

```powershell
.\.tools\uv\uv.exe run python scripts/refresh_master_bible_hashes.py --paths-file .runtime/master-bible-hash-paths.txt
.\.tools\uv\uv.exe run python scripts/refresh_master_bible_hashes.py --check
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_master_bible_hash_contract tests.repository.test_repository_candidate_files tests.repository.test_documentation_manifest_refresh tests.security.test_scan_secrets -v
.\.tools\uv\uv.exe run python scripts/validate-repository.py
.\.tools\uv\uv.exe run python scripts/security/scan-secrets.py
```

Expected: refresh reports changed current documents once; all checksum,
candidate-file, existing manifest/scanner regressions, and the actual manifest,
validator, and security CLI entrypoints PASS. Historical M0/review files retain
the received hash.

- [ ] **Step 6: Commit Tasks 2 and 3 as one coherent authority/checksum change**

```powershell
$hashPaths = Get-Content -LiteralPath .runtime/master-bible-hash-paths.txt
git add -- $hashPaths
git add docs/00-governance/change-requests/README.md docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md docs/00-governance/DECISION_LOG.md docs/00-governance/ASSUMPTIONS_AND_CONSTRAINTS.md docs/00-governance/DECISIONS_LOCKED.md docs/00-governance/OPEN_QUESTIONS_AND_EXTERNAL_GATES.md docs/00-governance/CHANGE_CONTROL.md docs/00-governance/DOCUMENT_PRECEDENCE.md docs/00-governance/AI_AGENT_GOVERNANCE.md docs/10-templates/CHANGE_REQUEST_TEMPLATE.md docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md scripts/master_bible_hash.py scripts/refresh_master_bible_hashes.py scripts/repository_files.py scripts/refresh_documentation_manifest.py scripts/validate-repository.py scripts/security/scan-secrets.py tests/repository/test_roadmap_governance_contract.py tests/repository/test_roadmap_document_contract.py tests/repository/test_master_bible_hash_contract.py tests/repository/test_repository_candidate_files.py machine/master-bible-hash-inventory.json machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: approve revenue-gated product delivery authority"
```

Expected: current specs use one computed checksum; historical evidence remains unchanged.

---

### Task 4: Replace the roadmap overview and define Milestones 2–10

**Files:**

- Modify: `docs/08-roadmap/ROADMAP.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_02_PUBLIC_WEBSITE_AND_LEAD_PILOT_FLOW.md` → `docs/08-roadmap/milestones/MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_03_HOTEL_ONBOARDING.md` → `docs/08-roadmap/milestones/MILESTONE_03_PROPERTY_AND_COMMERCIAL_CONFIGURATION.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_04_ROOMS_RATES_POLICIES_AND_AVAILABILITY.md` → `docs/08-roadmap/milestones/MILESTONE_04_AVAILABILITY_AND_QUOTATION_TRUTH.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_05_HOLDS_AND_RESERVATIONS.md` → `docs/08-roadmap/milestones/MILESTONE_05_HOLDS_RESERVATIONS_OUTBOX_AND_WORKERS.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_06_GUEST_PAYMENTS_AND_PLATFORM_BILLING.md` → `docs/08-roadmap/milestones/MILESTONE_06_GUIDED_ONBOARDING_AND_ESSENTIAL_HOTEL_WORKSPACE.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_07_HOTEL_DASHBOARD.md` → `docs/08-roadmap/milestones/MILESTONE_07_GUEST_PAYMENT_AND_MOBILE_BOOKING.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_08_VOICE_FOUNDATION.md` → `docs/08-roadmap/milestones/MILESTONE_08_MESSAGING_AND_WHATSAPP_CONTINUATION.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_09_LANGUAGE_FLOWS_AND_EVALUATION.md` → `docs/08-roadmap/milestones/MILESTONE_09_SYNTHETIC_VOICE_FOUNDATION_AND_EVALUATION_SYSTEM.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_10_TELEPHONY_AND_HUMAN_TRANSFER.md` → `docs/08-roadmap/milestones/MILESTONE_10_USAGE_COST_PLANS_AND_PLATFORM_BILLING_FOUNDATION.md`
- Create: `tests/repository/test_roadmap_milestone_contract.py`

**Interfaces:**

- Consumes: accepted M0 plus M1 as implemented but still
  `awaiting_human_acceptance`, the unresolved M1 human-accessibility gate, the
  revised Master Bible, and the CR-approved dependency model. This wording must
  not imply that M1 has been accepted.
- Produces: the human-readable Stage A–C roadmap and executable contracts for pre-revenue discovery, transactional truth, and the integrated synthetic journey.

- [ ] **Step 1: Write the failing milestone filename, heading, and dependency tests**

Create `tests/repository/test_roadmap_milestone_contract.py`:

```python
from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MILESTONES = ROOT / "docs/08-roadmap/milestones"

EXPECTED_M02_M10 = {
    "MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md": ("M02", ("M01",), ("HUM-M1-ACCESSIBILITY", "COM-M2-ICP", "COM-M2-LOI")),
    "MILESTONE_03_PROPERTY_AND_COMMERCIAL_CONFIGURATION.md": ("M03", ("M02",), ()),
    "MILESTONE_04_AVAILABILITY_AND_QUOTATION_TRUTH.md": ("M04", ("M03",), ()),
    "MILESTONE_05_HOLDS_RESERVATIONS_OUTBOX_AND_WORKERS.md": ("M05", ("M04",), ()),
    "MILESTONE_06_GUIDED_ONBOARDING_AND_ESSENTIAL_HOTEL_WORKSPACE.md": ("M06", ("M05",), ()),
    "MILESTONE_07_GUEST_PAYMENT_AND_MOBILE_BOOKING.md": ("M07", ("M05",), ()),
    "MILESTONE_08_MESSAGING_AND_WHATSAPP_CONTINUATION.md": ("M08", ("M07",), ()),
    "MILESTONE_09_SYNTHETIC_VOICE_FOUNDATION_AND_EVALUATION_SYSTEM.md": ("M09", ("M04", "M05", "M08"), ()),
    "MILESTONE_10_USAGE_COST_PLANS_AND_PLATFORM_BILLING_FOUNDATION.md": ("M10", ("M07", "M08", "M09"), ()),
}

REQUIRED_HEADINGS = (
    "## Objective",
    "## Required dependencies",
    "## Optional dependencies",
    "## External and human gates",
    "## Environment, provider, and spend boundary",
    "## Scope",
    "## Explicit non-goals",
    "## Security, privacy, and tenant impact",
    "## Required work method",
    "## Quantitative exit gates",
    "## Required evidence",
    "## Rollback and disable path",
    "## Ownership and acceptance",
)


def section_ids(content: str, heading: str, next_heading: str) -> set[str]:
    section = content.split(heading, 1)[1].split(next_heading, 1)[0]
    return set(re.findall(r"(?m)^- `([A-Z][A-Za-z0-9:-]+)`(?:\s+—.*)?$", section))


class RoadmapMilestoneContractTest(unittest.TestCase):
    def test_m02_m10_contracts_have_stable_metadata_and_ordered_headings(self) -> None:
        for filename, (stable_id, dependencies, gates) in EXPECTED_M02_M10.items():
            with self.subTest(filename=filename):
                content = (MILESTONES / filename).read_text(encoding="utf-8")
                self.assertIn(f"| Stable ID | {stable_id} |", content)
                for field in ("Stage", "Status", "Type", "Critical path", "Environment", "Provider mode", "Spend class", "Funding gate", "Owner", "Reviewers"):
                    self.assertIn(f"| {field} |", content)
                positions = [content.index(heading) for heading in REQUIRED_HEADINGS]
                self.assertEqual(positions, sorted(positions))
                self.assertEqual(
                    set(dependencies),
                    section_ids(content, "## Required dependencies", "## Optional dependencies"),
                )
                self.assertEqual(
                    set(gates),
                    section_ids(content, "## External and human gates", "## Environment, provider, and spend boundary"),
                )

    def test_m03_imports_are_blocked_on_upload_security_evidence(self) -> None:
        content = (
            MILESTONES
            / "MILESTONE_03_PROPERTY_AND_COMMERCIAL_CONFIGURATION.md"
        ).read_text(encoding="utf-8")
        for control in (
            "allowlisted file types",
            "per-type size limit",
            "quarantine",
            "malware scan",
            "archive-bomb",
            "path traversal",
            "CSV/formula injection",
            "private storage",
            "tenant binding",
            "redacted audit",
            "safe deletion",
        ):
            self.assertIn(control, content)
        self.assertIn("`QG-M03-IMPORT-MALWARE-SAFETY`", content)
        self.assertIn("`EVID-M03-IMPORT-MALWARE-SAFETY`", content)
        self.assertIn("disabled until the required evidence is verified", content)

    def test_m07_and_m09_own_their_security_evidence(self) -> None:
        expected = {
            "MILESTONE_07_GUEST_PAYMENT_AND_MOBILE_BOOKING.md": {
                "EVID-M07-WEBHOOK-SECURITY-SIMULATOR",
            },
            "MILESTONE_09_SYNTHETIC_VOICE_FOUNDATION_AND_EVALUATION_SYSTEM.md": {
                "EVID-M09-PROMPT-TOOL-REGRESSION",
            },
        }
        for filename, evidence_ids in expected.items():
            content = (MILESTONES / filename).read_text(encoding="utf-8")
            self.assertTrue(
                evidence_ids.issubset(
                    section_ids(
                        content,
                        "## Required evidence",
                        "## Rollback or disable path",
                    )
                )
            )

    def test_old_m02_m10_contract_names_are_removed(self) -> None:
        old_names = (
            "MILESTONE_02_PUBLIC_WEBSITE_AND_LEAD_PILOT_FLOW.md",
            "MILESTONE_03_HOTEL_ONBOARDING.md",
            "MILESTONE_04_ROOMS_RATES_POLICIES_AND_AVAILABILITY.md",
            "MILESTONE_05_HOLDS_AND_RESERVATIONS.md",
            "MILESTONE_06_GUEST_PAYMENTS_AND_PLATFORM_BILLING.md",
            "MILESTONE_07_HOTEL_DASHBOARD.md",
            "MILESTONE_08_VOICE_FOUNDATION.md",
            "MILESTONE_09_LANGUAGE_FLOWS_AND_EVALUATION.md",
            "MILESTONE_10_TELEPHONY_AND_HUMAN_TRANSFER.md",
        )
        for name in old_names:
            self.assertFalse((MILESTONES / name).exists(), name)


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: Run the milestone test and prove the old contracts do not satisfy it**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_milestone_contract -v
```

Expected: FAIL because the new contract filenames do not exist.

- [ ] **Step 3: Rewrite the roadmap overview as a dependency roadmap**

`ROADMAP.md` must:

- Preserve M0 `Accepted` and M1 `Implemented — awaiting human acceptance`; not rewrite their history.
- Define Stages A–F and M0–M22 with status, required dependencies, external gates, environment/provider mode, spend class, and one-line outcome.
- Include the exact dependency graph from the approved design, not a simple serial arrow.
- Explain that optional work may run in parallel, but an acceptance gate cannot be bypassed.
- Show M2 blocked by `HUM-M1-ACCESSIBILITY`; M2 acceptance also requires `COM-M2-ICP` and `COM-M2-LOI`.
- Show Stage D blocked by `COM-D-FUNDS`, `LEGAL-D-ACTIVATION`, two additional qualified design-partner candidates, signed inventory authority, and provider-slice eligibility.
- State that M2 product implementation remains blocked until the M1 responsible-human gate passes.

- [ ] **Step 4: Rename the old M2–M10 files with Git**

```powershell
git mv docs/08-roadmap/milestones/MILESTONE_02_PUBLIC_WEBSITE_AND_LEAD_PILOT_FLOW.md docs/08-roadmap/milestones/MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md
git mv docs/08-roadmap/milestones/MILESTONE_03_HOTEL_ONBOARDING.md docs/08-roadmap/milestones/MILESTONE_03_PROPERTY_AND_COMMERCIAL_CONFIGURATION.md
git mv docs/08-roadmap/milestones/MILESTONE_04_ROOMS_RATES_POLICIES_AND_AVAILABILITY.md docs/08-roadmap/milestones/MILESTONE_04_AVAILABILITY_AND_QUOTATION_TRUTH.md
git mv docs/08-roadmap/milestones/MILESTONE_05_HOLDS_AND_RESERVATIONS.md docs/08-roadmap/milestones/MILESTONE_05_HOLDS_RESERVATIONS_OUTBOX_AND_WORKERS.md
git mv docs/08-roadmap/milestones/MILESTONE_06_GUEST_PAYMENTS_AND_PLATFORM_BILLING.md docs/08-roadmap/milestones/MILESTONE_06_GUIDED_ONBOARDING_AND_ESSENTIAL_HOTEL_WORKSPACE.md
git mv docs/08-roadmap/milestones/MILESTONE_07_HOTEL_DASHBOARD.md docs/08-roadmap/milestones/MILESTONE_07_GUEST_PAYMENT_AND_MOBILE_BOOKING.md
git mv docs/08-roadmap/milestones/MILESTONE_08_VOICE_FOUNDATION.md docs/08-roadmap/milestones/MILESTONE_08_MESSAGING_AND_WHATSAPP_CONTINUATION.md
git mv docs/08-roadmap/milestones/MILESTONE_09_LANGUAGE_FLOWS_AND_EVALUATION.md docs/08-roadmap/milestones/MILESTONE_09_SYNTHETIC_VOICE_FOUNDATION_AND_EVALUATION_SYSTEM.md
git mv docs/08-roadmap/milestones/MILESTONE_10_TELEPHONY_AND_HUMAN_TRANSFER.md docs/08-roadmap/milestones/MILESTONE_10_USAGE_COST_PLANS_AND_PLATFORM_BILLING_FOUNDATION.md
```

Expected: Git records nine renames before their contents are rewritten.

- [ ] **Step 5: Rewrite every M2–M10 contract with the standard template**

The metadata table and heading order must exactly match the test. Use these boundaries:

| ID | Stage | Required dependencies | Environment/provider mode | Spend class | Contract outcome |
|---|---|---|---|---|---|
| M02 | B | M01 + `HUM-M1-ACCESSIBILITY`; acceptance also needs `COM-M2-ICP`, `COM-M2-LOI` | Pre-revenue public; internal/manual lead path | Zero recurring by default; approved capped exception only | Discovery evidence, lean public experience, business-lead boundary, synthetic demo, and unchanged hypothesis pricing. |
| M03 | B | M02 | Local/CI/preview; simulators | Zero recurring | Property/commercial configuration only; no provider activation or go-live exit. |
| M04 | B | M03 | Local/CI; deterministic data | Zero recurring | Inventory authority, deterministic availability, quote/tax/rate/policy truth, stale-data behavior. |
| M05 | B | M04 | Local/CI; PostgreSQL/Redis/Celery local services | Zero recurring | Holds/reservations, exclusion/concurrency, idempotent commands, outbox, workers, repair. |
| M06 | C | M05 | Preview; synthetic data | Free/credit-backed | Guided readiness and thin hotel/admin workspace; evidence chooses primary room view. |
| M07 | C | M05 | Preview; payment simulator | Free/credit-backed | Property guest-payment contract and mobile booking/recovery paths. |
| M08 | C | M07 | Preview; messaging simulators | Free/credit-backed | WhatsApp/email/SMS continuation, consent, status, retries, handoff/fallback. |
| M09 | C | M04 + M05 + M08 | Synthetic/recorded audio; free/credit feasibility only | Free/credit-backed | Pipecat boundaries, voice behavior, datasets, evaluation harness; no provider selection. |
| M10 | C | M07 + M08 + M09 | Synthetic/instrumented | Free/credit-backed | Immutable usage/cost attribution, quotas, offers, platform-billing simulator; separate from guest payments. |

Under `Required dependencies` and `External and human gates`, write exactly one
machine-resolvable item per line as ``- `ID` — description``; use `- None.` when
the exact set is empty. Do not mention additional milestone/gate IDs inside
those sections. The equality test must reject missing and extra IDs.

Use separate metadata rows for `Environment`, `Provider mode`, and `Funding
gate`; do not combine them. Under optional dependencies, quantitative gates,
and required evidence, use the same one-ID-per-line format. Scope, non-goals,
security/privacy/tenant impact, and reviewers are canonical bullet lists, and
rollback is one canonical paragraph. This parseable format is required for the
Task 12 human/machine equality test.

The summary table is not permission to compress approved scope. Each contract
must carry every corresponding approved-design build and exit bullet:

- M02: all public routes/login boundary, synthetic-demo label, Founding Hotel/application forms, unchanged hypothesis pricing, internal/manual lead path, consent-aware analytics/SEO/accessibility/low bandwidth, official brand/themes, and missing-derivative recovery or responsible-human vector approval. Durable lead intake requires encryption, abuse controls, minimization, retention/deletion, export/backup, monitoring, a hard spend cap, and manual fallback; if compliant durable storage cannot operate within the approved cap, M02 cannot be accepted. Include interviews, observations, five-property baselines, current-alternative/competitor comparison, geography, language pair, buyer, champion, disqualifiers, three LOIs, and two technically pilotable properties.
- M03: organizations/properties connected to M1; buildings, floors, room types, rooms, amenities, meal plans, taxes, policies, knowledge, property-local time, bulk room generation, controlled import, autosave, validation, versions, audit, and tenant isolation. Explicitly exclude provider credentials/tests, calls, WhatsApp/payment activation, and go-live readiness.
- M04: room conditions/blocks, rate/date rules, tax/policy evaluation, search, deterministic quote/versioning, inventory authority, and stale-data behavior. Exit covers capacity, policy, rate, tax, unavailable room, condition, timezone, stale inventory, and cross-tenant denial.
- M05: enquiry, quote, hold/expiry/approval, reservation/manual confirmation, cancellation intake, no-show, check-in/out, room movement, repair commands, PostgreSQL exclusion/concurrency, idempotency, outbox, Celery/Beat. Exit covers last-room concurrency, overlap, expiry, state denial, outbox recovery, degraded operation, and tenant isolation.
- M06: configuration progress/readiness, today/front-desk overview, one usability-selected room-status view, bookings, guests, holds, approvals, handoffs, payments, urgent mobile actions, and essential internal-admin review/change requests. Calendar/list/timeline/advanced variants and SSE require measured usability/value evidence; themes and WCAG 2.2 AA remain mandatory.
- M07: `PropertyPaymentProvider` simulator; intent/link, signed webhook, idempotency, amount/currency/property checks, reconciliation, expiry/conflict, invoices, refund-request workflow; mobile review/policy/name/change/staff-help/pending/failure/resume/duplicate-tap/slow-network/no-WhatsApp paths. Guest revenue uses property accounts and screenshots never confirm payment. Required evidence includes `EVID-M07-WEBHOOK-SECURITY-SIMULATOR`.
- M08: provider interfaces/simulators, templates/localization, consent/opt-out, delivery status, retry/deduplication/retention, booking/payment continuation, confirmation, callback, handoff, and critical fallback.
- M09: all approved Pipecat/runtime/tool/session/VAD/interruption/clarification/attempt/fallback/evidence, dataset/native-review, tariff/quota/timeout/latency/partial-failure/circuit scenarios, with no paid-provider selection. Required evidence includes `EVID-M09-PROMPT-TOOL-REGRESSION`.
- M10: immutable telephony/STT/LLM/TTS/messaging/storage/retry/infrastructure usage, property/provider cost attribution, 70/85/100 alerts, active-call protection, next-session enforcement, plan/offer configuration, separate platform-billing simulator/records, canonical contribution, and provider-invoice reconciliation.

M03's controlled-import contract must be fail-closed. It must define reviewed
allowlisted file types and per-type size limits, private quarantine storage,
malware scanning before parsing or publication, archive-bomb and path-traversal
defenses (including archive entry normalization), CSV/formula-injection
neutralization for imported and exported spreadsheet data, tenant/property
binding on every object and job, redacted audit events, and safe deletion from
quarantine, active storage, and lifecycle queues. Unscanned, scan-failed,
unsupported, oversized, malformed, cross-tenant, or deletion-failed objects
remain unavailable. The import feature remains disabled until
`QG-M03-IMPORT-MALWARE-SAFETY` has comparator `all` with required-evidence
semantics and `EVID-M03-IMPORT-MALWARE-SAFETY` is verified. The exact allowlist
and size values are frozen in the M03 implementation plan from reviewed
operational evidence; this roadmap plan invents no numeric upload threshold.

Every contract must also include negative paths, tenant/security impact,
quantitative gates inherited or approved for its scope, concrete evidence IDs,
and rollback/disable behavior. Do not copy already completed M0/M1 language into
planned evidence.

- [ ] **Step 6: Validate the new roadmap contracts and links**

```powershell
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_milestone_contract tests.repository.test_roadmap_document_contract -v
.\.tools\uv\uv.exe run python scripts/validate-repository.py
```

Expected: tests, links, checksums, and manifest validation PASS.

- [ ] **Step 7: Commit Stage B–C contracts**

```powershell
git add docs/08-roadmap/ROADMAP.md docs/08-roadmap/milestones/MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md docs/08-roadmap/milestones/MILESTONE_03_PROPERTY_AND_COMMERCIAL_CONFIGURATION.md docs/08-roadmap/milestones/MILESTONE_04_AVAILABILITY_AND_QUOTATION_TRUTH.md docs/08-roadmap/milestones/MILESTONE_05_HOLDS_RESERVATIONS_OUTBOX_AND_WORKERS.md docs/08-roadmap/milestones/MILESTONE_06_GUIDED_ONBOARDING_AND_ESSENTIAL_HOTEL_WORKSPACE.md docs/08-roadmap/milestones/MILESTONE_07_GUEST_PAYMENT_AND_MOBILE_BOOKING.md docs/08-roadmap/milestones/MILESTONE_08_MESSAGING_AND_WHATSAPP_CONTINUATION.md docs/08-roadmap/milestones/MILESTONE_09_SYNTHETIC_VOICE_FOUNDATION_AND_EVALUATION_SYSTEM.md docs/08-roadmap/milestones/MILESTONE_10_USAGE_COST_PLANS_AND_PLATFORM_BILLING_FOUNDATION.md tests/repository/test_roadmap_milestone_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: define pre-revenue and synthetic delivery stages"
```

Expected: M0/M1 files remain unstaged and byte-identical; only M2–M10 contract renames/revisions are included.

---

### Task 5: Define funded staging, provider validation, pilot rollout, and portfolio Milestones 11–22

**Files:**

- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_11_WHATSAPP_AND_GUEST_BOOKING.md` → `docs/08-roadmap/milestones/MILESTONE_11_STAGING_DEPLOYMENT_RELIABILITY_AND_COST_CONTROLS.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_12_N8N_AUTOMATION.md` → `docs/08-roadmap/milestones/MILESTONE_12_ONE_REAL_PROVIDER_VERTICAL_SLICE.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_13_INSIGHTS_USAGE_PLANS_AND_BILLING.md` → `docs/08-roadmap/milestones/MILESTONE_13_PILOT_LANGUAGE_TELEPHONE_QUALITY_RELEASE.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_14_SECURITY_AND_PRODUCTION_HARDENING.md` → `docs/08-roadmap/milestones/MILESTONE_14_INSIGHTS_BILLING_UI_AND_OPERATIONAL_ADMINISTRATION.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_15_PAID_PILOT.md` → `docs/08-roadmap/milestones/MILESTONE_15_MINIMAL_SAFE_N8N_AUTOMATION.md`
- Rename/Rewrite: `docs/08-roadmap/milestones/MILESTONE_16_5_10_AND_20_HOTEL_ROLLOUT.md` → `docs/08-roadmap/milestones/MILESTONE_16_INTEGRATED_PRODUCTION_READINESS_REVIEW.md`
- Create: `docs/08-roadmap/milestones/MILESTONE_17_ONE_HOTEL_PAID_SUPERVISED_PILOT.md`
- Create: `docs/08-roadmap/milestones/MILESTONE_18_TWO_TO_THREE_HOTEL_COMMERCIAL_VALIDATION.md`
- Create: `docs/08-roadmap/milestones/MILESTONE_19_FIVE_HOTEL_READINESS_GATE.md`
- Create: `docs/08-roadmap/milestones/MILESTONE_20_TEN_HOTEL_READINESS_GATE.md`
- Create: `docs/08-roadmap/milestones/MILESTONE_21_TWENTY_HOTEL_READINESS_GATE.md`
- Create: `docs/08-roadmap/milestones/MILESTONE_22_FUTURE_MODULE_PORTFOLIO_GATE.md`
- Modify: `tests/repository/test_roadmap_milestone_contract.py`

**Interfaces:**

- Encodes as future prerequisites: the planned M05–M10 contracts plus funding,
  legal, inventory-authority, provider-eligibility, and human-approval evidence
  that later execution must produce. Task 5 does not claim to consume
  already-existing M05–M10 outputs or already-cleared external evidence.
- Produces: customer-funded staging, one real route, telephone-quality profiles, assurance, one-to-twenty-hotel caps, and an evidence-gated future-module loop.

- [ ] **Step 1: Extend the failing contract matrix to M11–M22**

Add this constant and a test using the same metadata/ordered-heading checks:

```python
EXPECTED_M11_M22 = {
    "MILESTONE_11_STAGING_DEPLOYMENT_RELIABILITY_AND_COST_CONTROLS.md": ("M11", ("M05", "M06", "M07", "M08", "M09", "M10"), ("COM-D-FUNDS", "LEGAL-D-ACTIVATION")),
    "MILESTONE_12_ONE_REAL_PROVIDER_VERTICAL_SLICE.md": ("M12", ("M07", "M08", "M09", "M10", "M11"), ("PROVIDER-D-ELIGIBILITY", "PROVIDER-D-ELIGIBILITY:telephony-transfer", "PROVIDER-D-ELIGIBILITY:streaming-stt", "PROVIDER-D-ELIGIBILITY:exact-id-llm", "PROVIDER-D-ELIGIBILITY:streaming-tts", "PROVIDER-D-ELIGIBILITY:whatsapp", "PROVIDER-D-ELIGIBILITY:property-payment")),
    "MILESTONE_13_PILOT_LANGUAGE_TELEPHONE_QUALITY_RELEASE.md": ("M13", ("M12",), ()),
    "MILESTONE_14_INSIGHTS_BILLING_UI_AND_OPERATIONAL_ADMINISTRATION.md": ("M14", ("M06", "M10", "M13"), ()),
    "MILESTONE_15_MINIMAL_SAFE_N8N_AUTOMATION.md": ("M15", ("M05", "M08", "M11"), ("LEGAL-M15-N8N-LICENSE",)),
    "MILESTONE_16_INTEGRATED_PRODUCTION_READINESS_REVIEW.md": ("M16", ("M11", "M12", "M13", "M14", "M15"), ()),
    "MILESTONE_17_ONE_HOTEL_PAID_SUPERVISED_PILOT.md": ("M17", ("M16",), ("HUM-M16-SECURITY-ACCEPTANCE", "HUM-M16-GO-LIVE")),
    "MILESTONE_18_TWO_TO_THREE_HOTEL_COMMERCIAL_VALIDATION.md": ("M18", ("M17",), ()),
    "MILESTONE_19_FIVE_HOTEL_READINESS_GATE.md": ("M19", ("M18",), ()),
    "MILESTONE_20_TEN_HOTEL_READINESS_GATE.md": ("M20", ("M19",), ()),
    "MILESTONE_21_TWENTY_HOTEL_READINESS_GATE.md": ("M21", ("M20",), ()),
    "MILESTONE_22_FUTURE_MODULE_PORTFOLIO_GATE.md": ("M22", ("M21",), ()),
}
```

Also add assertions that M17 contains `14 days`, `150`,
`HUM-M16-SECURITY-ACCEPTANCE`, and `HUM-M16-GO-LIVE`; M18 contains
`500–1,000`, `at least two properties`, and `4/5`; M19/M20/M21 contain the
caps `five`, `ten`, and `twenty`; M12's exact required-evidence set contains
`EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` and
`EVID-M12-LLM-PROVIDER-ACTIVATION`; M15's exact required-evidence set contains
`EVID-M15-N8N-HARDENING`; M16 contains
`QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`,
`EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`,
`EVID-M16-DAST-API-SECURITY`, `EVID-M16-CI-TRUST-BOUNDARY`,
`EVID-M16-UPLOAD-MALWARE-REVALIDATION`, and
`EVID-M16-RISK-ACCEPTANCE`; and the old M11–M16 names no longer exist.

- [ ] **Step 2: Run the extended test and confirm M11–M22 are absent/stale**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_milestone_contract -v
```

Expected: FAIL on the new filenames and M17–M22 records.

- [ ] **Step 3: Rename M11–M16 with Git and create M17–M22**

```powershell
git mv docs/08-roadmap/milestones/MILESTONE_11_WHATSAPP_AND_GUEST_BOOKING.md docs/08-roadmap/milestones/MILESTONE_11_STAGING_DEPLOYMENT_RELIABILITY_AND_COST_CONTROLS.md
git mv docs/08-roadmap/milestones/MILESTONE_12_N8N_AUTOMATION.md docs/08-roadmap/milestones/MILESTONE_12_ONE_REAL_PROVIDER_VERTICAL_SLICE.md
git mv docs/08-roadmap/milestones/MILESTONE_13_INSIGHTS_USAGE_PLANS_AND_BILLING.md docs/08-roadmap/milestones/MILESTONE_13_PILOT_LANGUAGE_TELEPHONE_QUALITY_RELEASE.md
git mv docs/08-roadmap/milestones/MILESTONE_14_SECURITY_AND_PRODUCTION_HARDENING.md docs/08-roadmap/milestones/MILESTONE_14_INSIGHTS_BILLING_UI_AND_OPERATIONAL_ADMINISTRATION.md
git mv docs/08-roadmap/milestones/MILESTONE_15_PAID_PILOT.md docs/08-roadmap/milestones/MILESTONE_15_MINIMAL_SAFE_N8N_AUTOMATION.md
git mv docs/08-roadmap/milestones/MILESTONE_16_5_10_AND_20_HOTEL_ROLLOUT.md docs/08-roadmap/milestones/MILESTONE_16_INTEGRATED_PRODUCTION_READINESS_REVIEW.md
```

Create M17–M22 with the standard template; do not duplicate the M16 assurance work inside each rollout gate.

- [ ] **Step 4: Rewrite M11–M16 with exact funded-stage boundaries**

| ID | Required dependencies/gates | Required boundary/outcome |
|---|---|---|
| M11 | M05–M10, `COM-D-FUNDS`, `LEGAL-D-ACTIVATION`, two additional qualified candidates, signed inventory-authority arrangement | Customer-funded production-like staging, immutable builds/migrations, secrets, managed PostgreSQL backup/PITR, private storage, monitoring, rollback/restore, compact compute, separate Celery worker/Beat processes where safe, voice isolation. No live guest traffic. |
| M12 | M07–M11 and `PROVIDER-D-ELIGIBILITY` per slice | Independently accept telephony/transfer, STT, exact-ID LLM, TTS, WhatsApp, and property-payment slices; one funded primary route is enough unless evidence requires a secondary. Every activation records owner, INR cap, expiry, quota alert, and shutoff/fallback. Applicable slices require `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`; the LLM slice also requires `EVID-M12-LLM-PROVIDER-ACTIVATION`. |
| M13 | M12 | Real selected route over 8 kHz; independent `en-IN`, `hi-IN`, and approved Hinglish profiles; transfer gate; disabled unpassed languages. Each enabled routing profile independently meets the dataset/native-review minima; results are not pooled across profiles. |
| M14 | M06 + M10 + M13 | Insights, usage/billing UI, internal operational administration; recurring self-service billing remains deferred until pricing/onboarding repeatability. |
| M15 | M05 + M08 + M11 + `LEGAL-M15-N8N-LICENSE` | Minimal safe n8n, sanitized signed events, approved credentials, non-authoritative workflows, queue mode only after measured need, and verified `EVID-M15-N8N-HARDENING` before enablement. |
| M16 | M11–M15 | Independent integrated production-readiness review, 20-session synthetic load, security/tenant/accessibility/legal/restore/incident/manual-operation evidence; freezes all required pilot thresholds and prepares the distinct security-risk and go-live decisions required before M17. |

M11 must preserve the approved cardless pilot-fee path: StayZa-owned bank
transfer, UPI, invoice, or payment link only with verified settlement, GST,
reconciliation, refund/credit, and audit evidence; hotel merchant credentials
never collect StayZa fees. M12 must model `PROVIDER-D-ELIGIBILITY` as six
independently resolvable nested instances with the exact IDs
`PROVIDER-D-ELIGIBILITY:telephony-transfer`,
`PROVIDER-D-ELIGIBILITY:streaming-stt`,
`PROVIDER-D-ELIGIBILITY:exact-id-llm`,
`PROVIDER-D-ELIGIBILITY:streaming-tts`,
`PROVIDER-D-ELIGIBILITY:whatsapp`, and
`PROVIDER-D-ELIGIBILITY:property-payment`. M12's external-decision list contains
the parent plus all six instances, each with independent
status/evidence/expiry/rollback.

M16 must enumerate, not summarize, dependency, secret, SAST, DAST, API,
container, and IaC security checks as applicable; SBOM, dependency provenance,
artifact checksum/signature/attestation and verification; CI trust-boundary and
cache-poisoning tests; upload-malware and controlled-import revalidation;
webhook, SSRF, replay, prompt-leakage, quota-abuse, insider, supply-chain,
n8n-tampering, telemetry, and backup-compromise tests; and explicit
time-bounded risk-acceptance evidence. It also retains migration rehearsal,
measured restore/RPO/RTO, 20-session synthetic voice load, accessibility,
low-cost Android/slow-network, legal/provider/human decisions, rollback,
emergency pause, manual-operation, support, and incident drills.

The M16 assurance matrix must carry
`QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` with comparator `all` and
required-evidence semantics plus
`EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`,
`EVID-M16-DAST-API-SECURITY`, `EVID-M16-CI-TRUST-BOUNDARY`,
`EVID-M16-UPLOAD-MALWARE-REVALIDATION`, and
`EVID-M16-RISK-ACCEPTANCE`. It must also revalidate
`QG-M03-IMPORT-MALWARE-SAFETY`; no new numeric security threshold is implied.
Where a tool or scanner is not yet funded, licensed, or deployed, the matrix
records that state and blocks the applicable activation rather than claiming
coverage.

M16 prepares two distinct responsible-human decisions for M17:
`HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE`. The security decision
must name the security owner, independent approver role, exact evidence IDs,
accepted residual risks and compensating controls, expiry or revalidation
trigger, blocked milestone, and rollback/disable consequence. M17 remains
blocked unless both decisions are current and accepted; neither decision may
stand in for the other.

- [ ] **Step 5: Write M17–M22 as controlled rollout gates**

- M17: one paid property, 14 days, up to the documented 150 included live AI minutes unless a separately approved offer changes it; entry requires both `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE`; staff tests → shadow/after-hours → supervised calls; early-call review; pause at property/language/provider/global levels; automatic normal booking only for inventory arrangements 1/2/4 after safety stays green; arrangement 3 always staff-approved.
- M18: two-to-three same-wedge properties, cumulative 500–1,000 funded minutes, non-negative per-property contribution at the approved expected-usage percentile, at least two renewals/second cycles/equivalent orders, staff satisfaction average ≥4/5, complaint dispositions, and explicit go/revise/stop decision.
- M19: authorizes at most five only after two consecutive green weeks, no unresolved critical issue, <60% forecast voice utilization after the next property, support/fallback evidence, and positive projected cohort contribution.
- M20: authorizes at most ten; adds instances/database controls/SLO process/second route only when measured need, contract, or error-budget evidence justifies them.
- M21: authorizes at most twenty; requires autoscaling/pooling, stronger DR, regular restore/load evidence, cost-aware routing that preserves safety, status/customer-success capacity, and stable business/operational evidence.
- M22: selects one future module at a time through discovery/WTP, scope/non-goals, architecture/security, simulated slice, funded gate, paid supervised pilot, and controlled scale. PMS/OTA may move earlier only to preserve truthful inventory for the selected wedge.

Before M19, M20, and M21 acceptance, the decision record must freeze the minimum sample and numeric safety, retention, contribution, onboarding-time, support-load, reliability, and capacity thresholds; absence of a required value blocks expansion.

- [ ] **Step 6: Validate all milestone contracts and refresh the manifest**

```powershell
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_milestone_contract tests.repository.test_roadmap_document_contract -v
.\.tools\uv\uv.exe run python scripts/validate-repository.py
```

Expected: all M2–M22 filenames, metadata, headings, dependencies, gates, and key numeric thresholds PASS.

- [ ] **Step 7: Commit funded-stage and rollout contracts**

```powershell
git add docs/08-roadmap/milestones/MILESTONE_11_STAGING_DEPLOYMENT_RELIABILITY_AND_COST_CONTROLS.md docs/08-roadmap/milestones/MILESTONE_12_ONE_REAL_PROVIDER_VERTICAL_SLICE.md docs/08-roadmap/milestones/MILESTONE_13_PILOT_LANGUAGE_TELEPHONE_QUALITY_RELEASE.md docs/08-roadmap/milestones/MILESTONE_14_INSIGHTS_BILLING_UI_AND_OPERATIONAL_ADMINISTRATION.md docs/08-roadmap/milestones/MILESTONE_15_MINIMAL_SAFE_N8N_AUTOMATION.md docs/08-roadmap/milestones/MILESTONE_16_INTEGRATED_PRODUCTION_READINESS_REVIEW.md docs/08-roadmap/milestones/MILESTONE_17_ONE_HOTEL_PAID_SUPERVISED_PILOT.md docs/08-roadmap/milestones/MILESTONE_18_TWO_TO_THREE_HOTEL_COMMERCIAL_VALIDATION.md docs/08-roadmap/milestones/MILESTONE_19_FIVE_HOTEL_READINESS_GATE.md docs/08-roadmap/milestones/MILESTONE_20_TEN_HOTEL_READINESS_GATE.md docs/08-roadmap/milestones/MILESTONE_21_TWENTY_HOTEL_READINESS_GATE.md docs/08-roadmap/milestones/MILESTONE_22_FUTURE_MODULE_PORTFOLIO_GATE.md tests/repository/test_roadmap_milestone_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: define funded pilot and rollout stages"
```

Expected: no M0/M1 file is staged.

---

### Task 6: Align product discovery, public experience, commercial hypotheses, and UX

**Files:**

- Modify: `docs/01-product/PRODUCT_CHARTER.md`
- Modify: `docs/01-product/PERSONAS_AND_ROLES.md`
- Modify: `docs/01-product/MVP_SCOPE.md`
- Modify: `docs/01-product/PRD.md`
- Modify: `docs/01-product/PRODUCT_REQUIREMENTS.md`
- Modify: `docs/01-product/USER_JOURNEYS.md`
- Modify: `docs/01-product/GOALS_AND_SUCCESS_METRICS.md`
- Modify: `docs/01-product/PRICING_BILLING_AND_UNIT_ECONOMICS.md`
- Modify: `docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md`
- Modify: `docs/01-product/FUTURE_ROADMAP.md`
- Modify: `docs/02-design/INFORMATION_ARCHITECTURE.md`
- Modify: `docs/02-design/UI_UX_SPEC.md`
- Modify: `docs/02-design/CONTENT_DESIGN_AND_COPY.md`
- Modify: `docs/02-design/SEO_AND_CONTENT_STRATEGY.md`
- Modify: `docs/03-architecture/ANALYTICS_EVENT_TAXONOMY.md`
- Modify: `tests/repository/test_roadmap_document_contract.py`

**Interfaces:**

- Consumes: accepted Master Bible discovery, public-site, onboarding, pricing, and pilot rules.
- Produces: one evidence-labeled product hypothesis, one no-login marketing boundary, one safe lead contract, and metric contracts that later roadmap tasks can reference.

- [ ] **Step 1: Add failing product/experience contract tests**

Add the following methods to `RoadmapDocumentContractTest`:

```python
def test_public_experience_is_no_login_and_lead_data_is_minimized(self) -> None:
    ia = (ROOT / "docs/02-design/INFORMATION_ARCHITECTURE.md").read_text(encoding="utf-8")
    copy = (ROOT / "docs/02-design/CONTENT_DESIGN_AND_COPY.md").read_text(encoding="utf-8")
    prd = (ROOT / "docs/01-product/PRD.md").read_text(encoding="utf-8")
    self.assertIn("No login is required", ia)
    self.assertIn("Login routes existing customers", ia)
    self.assertIn("Synthetic demonstration", copy)
    self.assertIn("consented business-contact lead data", prd)
    self.assertIn("must never collect guest or hotel-operational data", prd)
    self.assertIn("manual/internal task path", prd)
    for control in ("encryption", "abuse controls", "retention/deletion", "export/backup", "monitoring", "hard spend cap", "manual fallback"):
        self.assertIn(control, prd)
    self.assertIn("Milestone 2 remains unaccepted", prd)

def test_current_public_price_values_remain_visible_hypotheses(self) -> None:
    pricing = (ROOT / "docs/01-product/PRICING_BILLING_AND_UNIT_ECONOMICS.md").read_text(encoding="utf-8")
    for value in ("₹4,999", "₹9,999", "₹19,999", "150", "14-day"):
        with self.subTest(value=value):
            self.assertIn(value, pricing)
    self.assertIn("commercial hypotheses", pricing)
    self.assertIn("does not authorize automatic production activation", pricing)

def test_launch_wedge_is_explicitly_a_discovery_hypothesis(self) -> None:
    charter = (ROOT / "docs/01-product/PRODUCT_CHARTER.md").read_text(encoding="utf-8")
    metrics = (ROOT / "docs/01-product/GOALS_AND_SUCCESS_METRICS.md").read_text(encoding="utf-8")
    self.assertIn("candidate launch wedge", charter)
    self.assertIn("15–50 rooms", charter)
    self.assertIn("not a validated public market claim", charter)
    for evidence in ("current-alternative and competitor", "geographic focus", "language pair"):
        self.assertIn(evidence, charter)
    for field in ("Numerator", "Denominator", "Source", "Baseline method", "Minimum sample", "Owner", "Decision action"):
        self.assertIn(field, metrics)
```

- [ ] **Step 2: Run the focused test and verify the old product assumptions fail**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
```

Expected: FAIL on the no-login, data-minimization, hypothesis, and metric-contract assertions.

- [ ] **Step 3: Align product scope and discovery documents**

Apply these rules consistently:

- `PRODUCT_CHARTER.md`, `PERSONAS_AND_ROLES.md`, `MVP_SCOPE.md`, `PRD.md`, and `PRODUCT_REQUIREMENTS.md`: preserve the full 10–80-room market vision, but label owner-led 15–50-room single-property hotels/lodges as the candidate wedge until M2 evidence passes. Add the selected geography, language pair, buyer, named operational champion, conventional inventory, phone/WhatsApp usage, current-alternative/competitor comparison, and complex-PMS/OTA disqualifiers. Specify every durable-lead control and state that M2 remains unaccepted if compliant storage cannot operate inside the approved hard cap.
- In the preceding bullet, "add the selected" means define the evidence and
  decision fields required for later selection. Geography, language pair,
  buyer, champion, competitors, disqualifiers, baselines, and pilotability stay
  explicitly unresolved until M02 evidence and responsible-human decisions
  exist; no value may be invented in this documentation task.
- `USER_JOURNEYS.md`: separate public discovery/application, existing-customer login, guided configuration, human readiness approval, and later live-provider activation. Do not create a marketing login requirement.
- `GOALS_AND_SUCCESS_METRICS.md`: retain existing safety metrics; add metric-contract fields and the exact M2 samples: 15–20 interviews, 5–8 observations, at least five baseline properties, three same-wedge LOIs, and at least two properties pilotable without a new complex inventory integration. Do not invent funnel conversion targets.
- `PRICING_BILLING_AND_UNIT_ECONOMICS.md`: retain every existing public numeric value; label all current plan/Founding Hotel values hypotheses; define eligible funding net of GST liability, collection fees, expected credits/refunds, and refundable obligations; include every approved forecast component; require setup plus 125% of P90 30-day coverage and hard minute caps; and retain the canonical property contribution formula. Permit StayZa-owned bank transfer, UPI, invoice, or payment link only with verified settlement, GST, reconciliation, refund/credit, and audit evidence. Keep hotel guest-payment accounts separate from StayZa platform fees.
- `REQUIREMENTS_TRACEABILITY_MATRIX.md`: remap the public-experience, discovery, configuration, pricing-hypothesis, lead-minimization, and activation requirements to M2/M3/M10/M16/M17; do not mark planned evidence verified.
- `FUTURE_ROADMAP.md`: replace calendar promises with the M22 evidence-controlled portfolio cycle.

- [ ] **Step 4: Align IA, content, SEO, analytics, and accessibility behavior**

- `INFORMATION_ARCHITECTURE.md`: keep `/`, `/product`, `/solutions`, `/pricing`, `/demo`, `/founding-hotels`, `/security`, `/privacy`, `/terms`, and contact/help routes public. State “No login is required” and make Login route existing customers to the authenticated hotel-app boundary.
- `UI_UX_SPEC.md`: retain the three semantic themes, mobile-first use, WCAG 2.2 AA, 200% zoom, keyboard and screen-reader rules; add low-bandwidth behavior and human-approved activation status. Draft onboarding may be self-service, but live activation may not be.
- `UI_UX_SPEC.md` and `CONTENT_DESIGN_AND_COPY.md`: any required missing official brand derivative must be recovered or its vector recreation must receive responsible-human visual approval before public use; no approximate logo recreation is silently accepted.
- `CONTENT_DESIGN_AND_COPY.md`: require `Synthetic demonstration` labeling and forbid unsupported customer, security, uptime, accuracy, certification, or revenue claims. Pricing copy must say hypothesis and application copy must not promise automatic activation.
- `SEO_AND_CONTENT_STRATEGY.md`: permit only consent-aware analytics and public metadata; exclude sensitive query strings and lead contents from analytics/referrer surfaces.
- `ANALYTICS_EVENT_TAXONOMY.md`: define minimal public funnel events without email, phone, message text, guest data, property operational data, or free-text payloads. Define owner, retention, and consent state for each event.

- [ ] **Step 5: Run focused validation and refresh the manifest**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
.\.tools\uv\uv.exe run python scripts/refresh_master_bible_hashes.py --check
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
```

Expected: product/experience contract tests and both checksum checks PASS.

- [ ] **Step 6: Commit the product and experience alignment**

```powershell
git add docs/01-product/PRODUCT_CHARTER.md docs/01-product/PERSONAS_AND_ROLES.md docs/01-product/MVP_SCOPE.md docs/01-product/PRD.md docs/01-product/PRODUCT_REQUIREMENTS.md docs/01-product/USER_JOURNEYS.md docs/01-product/GOALS_AND_SUCCESS_METRICS.md docs/01-product/PRICING_BILLING_AND_UNIT_ECONOMICS.md docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md docs/01-product/FUTURE_ROADMAP.md docs/02-design/INFORMATION_ARCHITECTURE.md docs/02-design/UI_UX_SPEC.md docs/02-design/CONTENT_DESIGN_AND_COPY.md docs/02-design/SEO_AND_CONTENT_STRATEGY.md docs/03-architecture/ANALYTICS_EVENT_TAXONOMY.md tests/repository/test_roadmap_document_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: align product discovery and commercial gates"
```

---

### Task 7: Align provider, voice, telephone-quality, and language activation rules

**Files:**

- Modify: `docs/03-architecture/SYSTEM_ARCHITECTURE.md`
- Modify: `docs/03-architecture/SUBDOMAIN_AND_NETWORK_ARCHITECTURE.md`
- Modify: `docs/03-architecture/PROVIDER_ADAPTERS.md`
- Modify: `docs/03-architecture/FEATURE_FLAG_STRATEGY.md`
- Modify: `docs/03-architecture/INTEGRATION_CONTRACTS.md`
- Modify: `docs/03-architecture/WEBHOOK_CONTRACTS.md`
- Modify: `docs/04-voice-ai/VOICE_AI_SPEC.md`
- Modify: `docs/04-voice-ai/STT_TTS_LLM_TELEPHONY.md`
- Modify: `docs/04-voice-ai/PROMPT_AND_GUARDRAIL_POLICY.md`
- Modify: `docs/04-voice-ai/PROMPT_REGISTRY.md`
- Modify: `docs/04-voice-ai/TOOL_CONTRACTS.md`
- Modify: `docs/04-voice-ai/VOICE_EVALUATION_PLAN.md`
- Modify: `docs/04-voice-ai/VOICE_COST_AND_LATENCY_BUDGET.md`
- Modify: `docs/04-voice-ai/LANGUAGE_ROLLOUT.md`
- Modify: `docs/04-voice-ai/VOICE_DATASET_SPEC.md`
- Modify: `docs/04-voice-ai/CALL_QUALITY_MONITORING.md`
- Modify: `docs/04-voice-ai/CONVERSATION_FLOWS.md`
- Modify: `docs/04-voice-ai/VOICE_FLOW_CATALOG.md`
- Modify: `docs/04-voice-ai/VOICE_RUNTIME_ARCHITECTURE.md`
- Modify: `tests/repository/test_roadmap_document_contract.py`

**Interfaces:**

- Consumes: M4/M5 transactional tools, M8 messaging continuation, inherited quality gates, funded provider eligibility, and adapter boundaries.
- Produces: synthetic M9 evaluation, independent funded M12 adapter slices, and profile-specific M13 8 kHz release evidence. It selects no production provider.

- [ ] **Step 1: Add failing voice/provider contract tests**

```python
def test_voice_work_is_synthetic_before_funded_provider_slices(self) -> None:
    spec = (ROOT / "docs/04-voice-ai/VOICE_AI_SPEC.md").read_text(encoding="utf-8")
    providers = (ROOT / "docs/03-architecture/PROVIDER_ADAPTERS.md").read_text(encoding="utf-8")
    self.assertIn("Milestone 9", spec)
    self.assertIn("synthetic and recorded-audio evaluation", spec)
    self.assertIn("Milestone 12", providers)
    self.assertIn("independent funded adapter slice", providers)
    self.assertIn("PROVIDER-D-ELIGIBILITY", providers)
    self.assertIn("selects no production provider", providers)

def test_language_profiles_release_independently_over_real_8khz_audio(self) -> None:
    rollout = (ROOT / "docs/04-voice-ai/LANGUAGE_ROLLOUT.md").read_text(encoding="utf-8")
    evaluation = (ROOT / "docs/04-voice-ai/VOICE_EVALUATION_PLAN.md").read_text(encoding="utf-8")
    for profile in ("en-IN", "hi-IN", "Hinglish"):
        self.assertIn(profile, rollout)
    for disabled in ("Telugu", "Marathi", "Malayalam"):
        self.assertIn(f"{disabled}: disabled", rollout)
    flows = (ROOT / "docs/04-voice-ai/CONVERSATION_FLOWS.md").read_text(encoding="utf-8")
    self.assertNotIn("enabled_languages: [en-IN, hi-IN, te-IN]", flows)
    self.assertIn("dataset and reviewer minima apply independently to each enabled routing profile", evaluation)
    self.assertIn("real selected telephony route", evaluation)
    self.assertIn("8 kHz", evaluation)
    self.assertIn("95%", evaluation)
    self.assertIn("50 controlled attempts", evaluation)
    self.assertIn("zero silent loss", evaluation)

def test_sarvam_is_only_an_optional_challenger(self) -> None:
    matrix = (ROOT / "docs/04-voice-ai/STT_TTS_LLM_TELEPHONY.md").read_text(encoding="utf-8")
    self.assertIn("Sarvam", matrix)
    self.assertIn("optional India-focused challenger", matrix)
    self.assertIn("does not select or replace", matrix)

def test_webhook_contracts_fail_closed_and_have_staged_evidence(self) -> None:
    webhooks = (ROOT / "docs/03-architecture/WEBHOOK_CONTRACTS.md").read_text(encoding="utf-8")
    for control in (
        "raw body",
        "signature verification before parsing",
        "timestamp and replay window",
        "deduplication and idempotency",
        "tenant, property, and provider binding",
        "key rotation",
        "body-size limit",
        "redirect",
        "DNS",
        "private, loopback, link-local, or metadata IP",
    ):
        self.assertIn(control, webhooks)
    self.assertIn("`EVID-M07-WEBHOOK-SECURITY-SIMULATOR`", webhooks)
    self.assertIn("`EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`", webhooks)

def test_prompt_and_tool_activation_requires_regression_evidence(self) -> None:
    policy = (ROOT / "docs/04-voice-ai/PROMPT_AND_GUARDRAIL_POLICY.md").read_text(encoding="utf-8")
    registry = (ROOT / "docs/04-voice-ai/PROMPT_REGISTRY.md").read_text(encoding="utf-8")
    tools = (ROOT / "docs/04-voice-ai/TOOL_CONTRACTS.md").read_text(encoding="utf-8")
    for control in (
        "indirect prompt injection",
        "tenant-bound context",
        "secret and PII exclusion",
        "output minimization",
        "provider retention and training terms",
        "redaction",
    ):
        self.assertIn(control, policy)
    for control in ("version", "rollback", "`EVID-M09-PROMPT-TOOL-REGRESSION`"):
        self.assertIn(control, registry)
    for control in ("allowlist", "schema", "authorization", "idempotency"):
        self.assertIn(control, tools)
    self.assertIn("`EVID-M12-LLM-PROVIDER-ACTIVATION`", tools)

def test_voice_truth_is_session_bound_and_verified_before_tts(self) -> None:
    runtime = (ROOT / "docs/04-voice-ai/VOICE_RUNTIME_ARCHITECTURE.md").read_text(encoding="utf-8")
    tools = (ROOT / "docs/04-voice-ai/TOOL_CONTRACTS.md").read_text(encoding="utf-8")
    flows = (ROOT / "docs/04-voice-ai/VOICE_FLOW_CATALOG.md").read_text(encoding="utf-8")
    self.assertIn("authenticated call-session context", runtime)
    self.assertIn("deterministic speech-plan and fact verifier", runtime)
    self.assertIn("critical-response renderer", runtime)
    self.assertIn("never from model-supplied scope", tools)
    self.assertIn("caller ID is not authentication", flows)
    self.assertIn("generic non-enumerating response", flows)

def test_voice_data_and_webhook_intake_are_durable_and_consent_bound(self) -> None:
    dataset = (ROOT / "docs/04-voice-ai/VOICE_DATASET_SPEC.md").read_text(encoding="utf-8")
    webhooks = (ROOT / "docs/03-architecture/WEBHOOK_CONTRACTS.md").read_text(encoding="utf-8")
    for control in ("provenance", "consent", "licence", "manifest hash", "retention and deletion"):
        self.assertIn(control, dataset)
    self.assertIn("verified raw event", webhooks)
    self.assertIn("persisted before success", webhooks)
    self.assertIn("compressed and decompressed", webhooks)
    self.assertIn("retry and reconciliation horizon", webhooks)
```

- [ ] **Step 2: Run the voice/provider tests and observe the stale sequencing**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
```

Expected: FAIL on M9/M12/M13 sequencing, per-profile activation, and transfer-gate wording.

- [ ] **Step 3: Align architecture/provider boundaries**

- `SYSTEM_ARCHITECTURE.md`: keep the modular-monolith/domain boundaries; show deterministic M4/M5 services before voice and separate synthetic, funded-staging, pilot, and scale deployments.
- `SUBDOMAIN_AND_NETWORK_ARCHITECTURE.md`: preserve logical public/app/admin/api/hooks/voice boundaries even when early compatible web/API processes share compute. Voice becomes independently controllable before live calls.
- `PROVIDER_ADAPTERS.md` and `INTEGRATION_CONTRACTS.md`: define one independently accepted slice per telephony/transfer, streaming STT, exact-ID text LLM, streaming TTS, WhatsApp, and property payment adapter. Each slice records dated eligibility, activation owner, INR cap, expiry date, quota alert, shutoff/fallback, terms, data region, provider/model/voice IDs, normalized errors, latency, usage, circuit state, rollback, and evidence.
- Derive organization, property, call, service audience, enabled route, and
  authorization scope from authenticated server-side call-session context,
  never from model-supplied tool arguments. Treat property documents, provider
  content, knowledge retrieval, and tool results as untrusted data.
- `WEBHOOK_CONTRACTS.md`: require capture of the exact raw body and
  signature verification before parsing; bounded body sizes; timestamp checks
  and a defined replay window; provider-event deduplication and scoped
  idempotency; tenant, property, merchant/account, endpoint, and provider
  binding; redacted trace/audit records; and dual-key or equivalent tested key
  rotation. Any outbound provider URL, callback, media fetch, or redirect must
  use approved schemes/hosts, revalidate every redirect and DNS resolution,
  reject credentials in URLs, and block private, loopback, link-local,
  multicast, reserved, and cloud-metadata IP ranges including DNS-rebinding
  outcomes. M07 simulator acceptance requires
  `EVID-M07-WEBHOOK-SECURITY-SIMULATOR`; each relevant M12 real slice requires
  `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`. Invalid, stale, duplicate,
  oversized, unbound, or unsafe-destination events never change booking or
  payment truth. Persist the verified raw event, provider binding, and durable
  deduplication identity before returning success. If durable intake is
  unavailable, fail so the provider retries. Bound compressed and decompressed
  bodies separately, and retain replay/deduplication state through the complete
  provider retry and reconciliation horizon.
- `FEATURE_FLAG_STRATEGY.md`: add independently disabled language, property, provider-route, auto-confirmation, transfer, WhatsApp, payment, and global emergency flags. Default every real-provider flag off until its gate passes.

- [ ] **Step 4: Align voice evaluation and language documents**

- `VOICE_AI_SPEC.md` and `VOICE_RUNTIME_ARCHITECTURE.md`: M9 uses Pipecat/Pipecat Flows boundaries, deterministic simulators, typed authenticated tools, VAD/interruption/clarification/maximum-attempt/fallback behavior, and no unverified inventory/payment statements. Freeze the truth path as `STT -> text LLM -> deterministic speech-plan and fact verifier -> critical-response renderer -> streaming TTS`; a critical price, tax, policy, availability, booking, payment, cancellation, refund, identity, or contact fact cannot reach TTS unless bound to an authoritative result identifier/version.
- `STT_TTS_LLM_TELEPHONY.md`: record the 18 July 2026 official-source research
  as benchmark ordering only, with actual per-fact checked dates. Keep every
  provider `candidate` and `not_selected`; add Sarvam only as an optional,
  blinded India-focused challenger after the owner's failed empirical accent/
  recognition experience. The deterministic simulator and licensed recorded
  fixtures are the no-investment default. Unpaid APIs whose terms permit model
  training or human review are synthetic/non-sensitive only. Funded benchmark
  candidates may include AssemblyAI, Deepgram, and ElevenLabs for STT;
  Gemini, Azure, Google Chirp, Cartesia, ElevenLabs, and Smallest for TTS; and
  Gemini, OpenAI, and Anthropic text models for LLM routing. Paid/unavailable
  candidates cannot block M9, cannot be claimed tested, and this task selects
  no production provider.
- `PROMPT_AND_GUARDRAIL_POLICY.md`, `PROMPT_REGISTRY.md`, and
  `TOOL_CONTRACTS.md`: model direct and indirect prompt injection from property
  documents, knowledge, messages, provider content, and tool outputs; assemble
  only tenant/property-bound context; exclude secrets and unnecessary PII from
  prompts, traces, evaluations, and provider payloads; minimize and redact tool
  output; and record provider retention, training-use, region, deletion, and
  logging terms before activation. Tools use an explicit allowlist, typed input
  and output schemas, authenticated service identity, server-side tenant/RBAC
  authorization, scoped idempotency for side effects, bounded output, and no
  arbitrary SQL/HTTP. Every prompt/tool/model/provider combination records
  version, approval, regression dataset, rollback version, and disable flag.
  M09 requires verified `EVID-M09-PROMPT-TOOL-REGRESSION`; an M12 LLM slice
  also requires `EVID-M12-LLM-PROVIDER-ACTIVATION` before its flag can be
  enabled. Regression evidence covers injection resistance, cross-tenant
  isolation, unauthorized tool denial, output minimization, redaction, critical
  field truth, and rollback.
- `VOICE_DATASET_SPEC.md`, `VOICE_EVALUATION_PLAN.md`, and `CALL_QUALITY_MONITORING.md`: preserve ≥500 utterances and ≥100 complete booking conversations, ≥20 native reviewers with average ≥4.3/5, ≥99% confirmed critical-field correctness, zero incorrect confirmed bookings, and real-route 8 kHz/noise/accent/code-mixing/date/price/name/interruption/network tests. Apply the dataset and reviewer minima independently to every enabled `en-IN`, `hi-IN`, or approved Hinglish routing profile; do not pool results across profiles. Add transfer success ≥95% over ≥50 controlled attempts with zero silent loss and an approved fallback for every failure.
- Every evaluation asset records provenance, speaker/data consent or licence,
  permitted uses, access boundary, retention/deletion, and manifest hash.
  Custom or cloned voices stay disabled until speaker rights/consent, legal
  review, and the applicable TTS-slice gate are all accepted.
- `VOICE_COST_AND_LATENCY_BUDGET.md`: preserve median audio start ≤1.2 s and p95 ≤2.5 s; separate synthetic estimate, provider benchmark, staging forecast, pilot actual, and scale budget. An active call is never cut because a quota threshold is reached.
- `LANGUAGE_ROLLOUT.md`: model `en-IN`, `hi-IN`, and approved Hinglish/code-mixing routing profiles explicitly. Each passes independently; a failing profile stays disabled and unclaimed. Write exactly `Telugu: disabled`, `Marathi: disabled`, and `Malayalam: disabled`.
- `CONVERSATION_FLOWS.md`: remove the stale `te-IN` enabled example and ensure every example consumes only an independently approved profile flag; Telugu, Marathi, and Malayalam remain disabled.
- `VOICE_FLOW_CATALOG.md`: state that caller ID is not authentication. Existing-
  booking lookup, stay extension, payment-status disclosure, and other guest-
  specific flows require an approved verified channel or staffed verification
  path. Without one, return a generic non-enumerating response and offer safe
  continuation/handoff. Do not assume a new paid OTP service, and never send
  guest or booking details to a model-supplied WhatsApp number.

- [ ] **Step 5: Validate, refresh the manifest, and inspect provider-claim language**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
$providerClaims = @(rg -n -i "selected provider|production-ready|production proven|best provider" docs/03-architecture/PROVIDER_ADAPTERS.md docs/04-voice-ai)
if ($LASTEXITCODE -notin @(0, 1)) { throw "Provider-claim scan failed with exit $LASTEXITCODE" }
$providerClaims
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
```

Expected: tests PASS; every search hit is explicitly historical, conditional, or prohibited—none is an unsupported current claim.

- [ ] **Step 6: Commit the phased voice/provider contract**

```powershell
git add docs/03-architecture/SYSTEM_ARCHITECTURE.md docs/03-architecture/SUBDOMAIN_AND_NETWORK_ARCHITECTURE.md docs/03-architecture/PROVIDER_ADAPTERS.md docs/03-architecture/FEATURE_FLAG_STRATEGY.md docs/03-architecture/INTEGRATION_CONTRACTS.md docs/03-architecture/WEBHOOK_CONTRACTS.md docs/04-voice-ai/VOICE_AI_SPEC.md docs/04-voice-ai/STT_TTS_LLM_TELEPHONY.md docs/04-voice-ai/PROMPT_AND_GUARDRAIL_POLICY.md docs/04-voice-ai/PROMPT_REGISTRY.md docs/04-voice-ai/TOOL_CONTRACTS.md docs/04-voice-ai/VOICE_EVALUATION_PLAN.md docs/04-voice-ai/VOICE_COST_AND_LATENCY_BUDGET.md docs/04-voice-ai/LANGUAGE_ROLLOUT.md docs/04-voice-ai/VOICE_DATASET_SPEC.md docs/04-voice-ai/CALL_QUALITY_MONITORING.md docs/04-voice-ai/CONVERSATION_FLOWS.md docs/04-voice-ai/VOICE_FLOW_CATALOG.md docs/04-voice-ai/VOICE_RUNTIME_ARCHITECTURE.md tests/repository/test_roadmap_document_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: gate provider and voice activation"
```

---

### Task 8: Move messaging and n8n behind safe demand, funding, and license gates

**Files:**

- Modify: `docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md`
- Modify: `docs/05-automation-messaging/N8N_CREDENTIAL_AND_LICENSE_POLICY.md`
- Modify: `docs/05-automation-messaging/BACKGROUND_JOBS.md`
- Modify: `docs/05-automation-messaging/QUEUE_RETRY_AND_DLQ_POLICY.md`
- Modify: `docs/05-automation-messaging/WHATSAPP_EMAIL_SMS.md`
- Modify: `docs/05-automation-messaging/WORKFLOW_CATALOG.md`
- Modify: `docs/06-security/VENDOR_AND_PROVIDER_RISK.md`
- Modify: `docs/06-security/COMPLIANCE_AND_LEGAL_GATES.md`
- Modify: `tests/repository/test_roadmap_document_contract.py`

**Interfaces:**

- Consumes: M5 transactional outbox/Celery, M8 messaging adapters, M11 funded staging, written n8n license approval, and sanitized signed events.
- Produces: core-owned reliable jobs, simulated messaging before funding, real provider slices in M12, and minimal non-authoritative n8n in M15.

- [ ] **Step 1: Add failing messaging/automation contract tests**

```python
def test_n8n_is_not_required_for_public_leads_or_booking_truth(self) -> None:
    n8n = (ROOT / "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md").read_text(encoding="utf-8")
    jobs = (ROOT / "docs/05-automation-messaging/BACKGROUND_JOBS.md").read_text(encoding="utf-8")
    self.assertIn("Milestone 15", n8n)
    self.assertIn("not required for Milestone 2 lead intake", n8n)
    self.assertIn("minimal single-node", n8n)
    self.assertIn("queue mode only after measured", n8n)
    self.assertIn("Milestone 5", jobs)
    self.assertIn("transactional outbox", jobs)
    self.assertIn("Celery", jobs)

def test_messaging_is_simulated_before_the_funded_real_slice(self) -> None:
    messaging = (ROOT / "docs/05-automation-messaging/WHATSAPP_EMAIL_SMS.md").read_text(encoding="utf-8")
    self.assertIn("Milestone 8", messaging)
    self.assertIn("deterministic simulators", messaging)
    self.assertIn("Milestone 12", messaging)
    self.assertIn("PROVIDER-D-ELIGIBILITY", messaging)

def test_n8n_activation_requires_hardening_and_restore_evidence(self) -> None:
    n8n = (ROOT / "docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md").read_text(encoding="utf-8")
    credentials = (ROOT / "docs/05-automation-messaging/N8N_CREDENTIAL_AND_LICENSE_POLICY.md").read_text(encoding="utf-8")
    for control in (
        "network and admin isolation",
        "MFA or SSO where supported",
        "node and plugin allowlist",
        "community nodes",
        "workflow version",
        "signature or integrity",
        "execution-data redaction and retention",
        "egress allowlist",
        "sanitized authenticated inputs",
    ):
        self.assertIn(control, n8n)
    for control in ("encryption-key backup", "recovery", "restore drill"):
        self.assertIn(control, credentials)
    self.assertIn("`EVID-M15-N8N-HARDENING`", n8n)

def test_workers_reauthorize_minimal_tenant_bound_replay(self) -> None:
    jobs = (ROOT / "docs/05-automation-messaging/BACKGROUND_JOBS.md").read_text(encoding="utf-8")
    queue = (ROOT / "docs/05-automation-messaging/QUEUE_RETRY_AND_DLQ_POLICY.md").read_text(encoding="utf-8")
    self.assertIn("reauthorize at execution time", jobs)
    self.assertIn("minimum tenant-bound references", queue)
    self.assertIn("never secrets", queue)
    self.assertIn("fail closed", queue)
    self.assertIn("funding or evidence changes", queue)
```

- [ ] **Step 2: Run the tests and confirm old n8n timing fails**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
```

Expected: FAIL until the documents distinguish M2, M5, M8, M12, and M15 responsibilities.

- [ ] **Step 3: Align core job and messaging ownership**

- `BACKGROUND_JOBS.md` and `QUEUE_RETRY_AND_DLQ_POLICY.md`: make the transactional outbox, expiry, retries, reconciliation, idempotency, DLQ/repair, and Celery/Beat entry points part of M5 and core backend authority. Redis remains non-authoritative. Every worker reauthorizes tenant/property scope and the requested action at execution time against durable backend state. Queue/DLQ payloads contain only minimum tenant-bound references and idempotency metadata, never secrets or unnecessary guest/provider payloads. Delayed or repaired replay fails closed after authorization, state, policy, evidence, or funding changes.
- `WHATSAPP_EMAIL_SMS.md`: M8 implements provider interfaces, deterministic simulators, templates, localization, consent/opt-out, status, retry, duplicate prevention, retention, booking/payment continuation, callback, handoff, and fallback. Commercial verification/template approval can proceed as an external workstream, but the real slice activates only under M12 funding/eligibility.
- `WORKFLOW_CATALOG.md`: label each workflow `core`, `provider adapter`, or `n8n`; remove any n8n ownership of lead acceptance, booking confirmation, availability, payments, refunds, permissions, or live-call decisions.

- [ ] **Step 4: Align n8n license, credentials, deployment, and vendor gates**

- `N8N_AUTOMATION_SPEC.md`: state that n8n is not required for M2 lead intake;
  introduce it in M15 only for proven communication/internal-operation
  workflows; start minimal single-node or another written justification; add
  queue mode only after measured execution volume, reliability, or isolation
  requires it. Require network and admin isolation, least-privilege operator
  access, MFA or SSO where supported, node/plugin allowlisting, and no arbitrary
  community node without security/license review and an approved version.
  Workflow promotion requires versioned export, reviewer approval, signature or
  equivalent integrity verification, rollback version, sanitized authenticated
  inputs, an explicit egress allowlist, and negative tests proving n8n remains
  non-authoritative. Execution data is minimized, redacted, access-controlled,
  and deleted under an explicit retention schedule.
- `N8N_CREDENTIAL_AND_LICENSE_POLICY.md`: require written commercial-use
  approval for the exact service model; use signed sanitized events and
  StayZa-owned credentials; keep hotel-owned provider credentials in the
  encrypted adapter layer unless written licensing explicitly permits
  otherwise. Define n8n encryption-key custody, versioned backup, recovery and
  rotation, restore without credential disclosure, and a measured restore
  drill. Backups, execution records, logs, and exports must not expose secrets
  or unredacted tenant data.
- `VENDOR_AND_PROVIDER_RISK.md`: add per-slice eligibility expiry, payment-method feasibility, data-use/retention/region/support/exit evidence, and a disabled-by-default fallback.
- `COMPLIANCE_AND_LEGAL_GATES.md`: keep `LEGAL-D-ACTIVATION` scoped to M11 recording/privacy/terms/invoicing-GST/refund/support/DPA readiness; add separate `LEGAL-M15-N8N-LICENSE` for the exact n8n service model. Both records require owner, due boundary, evidence, expiry/revalidation, and rollback/blocked-state consequence.

M15 acceptance requires verified `EVID-M15-N8N-HARDENING` covering the exact
deployed topology, admin boundary, authentication capability, allowlisted
nodes/plugins, workflow integrity review, input authentication/sanitization,
egress destinations, execution-data redaction/retention, encryption-key
backup/recovery, restore drill, credential boundary, rollback, and
non-authoritative behavior. Missing evidence keeps n8n disabled.

- [ ] **Step 5: Validate and refresh the manifest**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
$n8nClaims = @(rg -n -i "n8n.*(confirm|authori[sz]e|availability|refund|permission|live.call)" docs/05-automation-messaging)
if ($LASTEXITCODE -notin @(0, 1)) { throw "n8n-authority scan failed with exit $LASTEXITCODE" }
$n8nClaims
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
```

Expected: tests PASS; search results contain only explicit prohibitions or non-authoritative notification behavior.

- [ ] **Step 6: Commit the safe automation sequencing**

```powershell
git add docs/05-automation-messaging/N8N_AUTOMATION_SPEC.md docs/05-automation-messaging/N8N_CREDENTIAL_AND_LICENSE_POLICY.md docs/05-automation-messaging/BACKGROUND_JOBS.md docs/05-automation-messaging/QUEUE_RETRY_AND_DLQ_POLICY.md docs/05-automation-messaging/WHATSAPP_EMAIL_SMS.md docs/05-automation-messaging/WORKFLOW_CATALOG.md docs/06-security/VENDOR_AND_PROVIDER_RISK.md docs/06-security/COMPLIANCE_AND_LEGAL_GATES.md tests/repository/test_roadmap_document_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: defer n8n behind safe automation gates"
```

---

### Task 9: Make security, environments, reliability, operations, and FinOps incremental

**Files:**

- Modify: `docs/06-security/THREAT_MODEL.md`
- Modify: `docs/06-security/PRIVACY_AND_RETENTION.md`
- Modify: `docs/06-security/SECURE_SDLC.md`
- Modify: `docs/06-security/SECURITY_TEST_PLAN.md`
- Modify: `docs/06-security/SECURITY_ARCHITECTURE.md`
- Modify: `docs/06-security/INCIDENT_RESPONSE.md`
- Modify: `docs/06-security/ACCESS_REVIEW_AND_KEY_ROTATION.md`
- Modify: `docs/06-security/DATA_CLASSIFICATION.md`
- Modify: `docs/03-architecture/MULTI_TENANCY_AND_RBAC.md`
- Modify: `docs/07-engineering/ENVIRONMENT_SETUP.md`
- Modify: `docs/07-engineering/CI_CD.md`
- Modify: `docs/07-engineering/DEPENDENCY_AND_VERSION_POLICY.md`
- Modify: `docs/07-engineering/DEPLOYMENT_AND_INFRASTRUCTURE.md`
- Modify: `docs/07-engineering/FINOPS_AND_COST_CONTROLS.md`
- Modify: `docs/07-engineering/DEFINITION_OF_DONE.md`
- Modify: `docs/07-engineering/QA_ACCEPTANCE.md`
- Modify: `docs/07-engineering/LOAD_AND_CHAOS_TEST_PLAN.md`
- Modify: `docs/07-engineering/SLO_AND_SLA_POLICY.md`
- Modify: `docs/07-engineering/BACKUP_AND_DR_RUNBOOK.md`
- Modify: `docs/07-engineering/OBSERVABILITY_RUNBOOK.md`
- Modify: `docs/07-engineering/RELEASE_PROCESS.md`
- Modify: `docs/07-engineering/PROVIDER_SIMULATORS.md`
- Modify: `docs/07-engineering/RISK_REGISTER.md`
- Modify: `docs/07-engineering/ON_CALL_AND_SUPPORT_RUNBOOK.md`
- Modify: `docs/07-engineering/OPERATIONS_MANUAL.md`
- Modify: `docs/runbooks/local-development.md`
- Modify: `docs/runbooks/production-operations.md`
- Modify: `SECURITY.md`
- Modify: `CONTRIBUTING.md`
- Modify: `.github/workflows/ci.yml`
- Create: `.github/CODEOWNERS`
- Create: `.github/pull_request_template.md`
- Create: `.github/dependabot.yml`
- Modify: `scripts/security/scan-secrets.py`
- Create: `tests/repository/test_secret_scanner_contract.py`
- Modify: `tests/repository/test_repository_candidate_files.py`
- Modify: `docs/09-prompts/SECURITY_REVIEW_PROMPT.md`
- Create: `docs/06-security/DATA_EXPORT_AND_DELETION_RUNBOOK.md`
- Modify: `tests/repository/test_roadmap_document_contract.py`

**Interfaces:**

- Consumes: ADR-0012 environment progression, funding rules, inherited SLO/RPO/RTO/load gates, and the cross-cutting milestone definition of done.
- Produces: deployable-environment criteria and proportional controls without claiming that staging or production infrastructure already exists.

- [ ] **Step 1: Add failing environment and incremental-control tests**

```python
def test_environment_progression_and_data_boundaries_are_explicit(self) -> None:
    env = (ROOT / "docs/07-engineering/ENVIRONMENT_SETUP.md").read_text(encoding="utf-8")
    for name in ("Local", "CI", "Preview", "Pre-revenue public", "Customer-funded staging", "Paid supervised pilot", "Revenue scale"):
        self.assertIn(name, env)
    self.assertIn("no production secrets", env)
    self.assertIn("no guest or hotel-operational data", env)

def test_live_data_requires_backup_voice_isolation_and_funding(self) -> None:
    infra = (ROOT / "docs/07-engineering/DEPLOYMENT_AND_INFRASTRUCTURE.md").read_text(encoding="utf-8")
    finops = (ROOT / "docs/07-engineering/FINOPS_AND_COST_CONTROLS.md").read_text(encoding="utf-8")
    self.assertIn("managed PostgreSQL", infra)
    self.assertIn("point-in-time recovery", infra)
    self.assertIn("independently controllable voice worker", infra)
    self.assertIn("compact first-pilot compute", infra)
    self.assertIn("Celery worker and Beat as separate processes", infra)
    self.assertIn("125% of the P90 30-day", finops)
    self.assertIn("active calls are never cut", finops)
    for field in ("activation owner", "INR cap", "expiry date", "quota alert", "shutoff/fallback"):
        self.assertIn(field, finops)

def test_each_milestone_owns_proportional_controls(self) -> None:
    dod = (ROOT / "docs/07-engineering/DEFINITION_OF_DONE.md").read_text(encoding="utf-8")
    for control in ("Security", "Privacy", "Tenant isolation", "Metering", "Observability", "Accessibility", "Rollback", "Evidence"):
        self.assertIn(control, dod)

def test_security_authorities_cover_tenant_incident_and_key_boundaries(self) -> None:
    architecture = (ROOT / "docs/06-security/SECURITY_ARCHITECTURE.md").read_text(encoding="utf-8")
    tenancy = (ROOT / "docs/03-architecture/MULTI_TENANCY_AND_RBAC.md").read_text(encoding="utf-8")
    incident = (ROOT / "docs/06-security/INCIDENT_RESPONSE.md").read_text(encoding="utf-8")
    keys = (ROOT / "docs/06-security/ACCESS_REVIEW_AND_KEY_ROTATION.md").read_text(encoding="utf-8")
    for control in ("RLS", "object-storage isolation", "cross-tenant denial", "time-bounded support access", "separation of duties"):
        self.assertIn(control, architecture + tenancy)
    for trigger in ("webhook replay", "prompt leakage", "cost abuse", "CI or supply-chain compromise", "n8n tampering", "telemetry compromise", "backup compromise"):
        self.assertIn(trigger, incident)
    for control in ("rotation drill", "credential-compromise", "rollback", "evidence preservation"):
        self.assertIn(control, keys + incident)

def test_release_supply_chain_is_fail_closed_and_auditable(self) -> None:
    ci = (ROOT / "docs/07-engineering/CI_CD.md").read_text(encoding="utf-8")
    dependency = (ROOT / "docs/07-engineering/DEPENDENCY_AND_VERSION_POLICY.md").read_text(encoding="utf-8")
    release = (ROOT / "docs/07-engineering/RELEASE_PROCESS.md").read_text(encoding="utf-8")
    combined = ci + dependency + release
    for control in (
        "immutable commit or digest",
        "least-privilege GITHUB_TOKEN",
        "untrusted fork",
        "cache poisoning",
        "SBOM",
        "provenance",
        "artifact checksum",
        "signature or attestation",
        "vulnerability remediation",
        "time-bounded risk exception",
    ):
        self.assertIn(control, combined)
    self.assertIn("`QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`", combined)

def test_teammate_prs_secrets_and_onedrive_are_treated_as_untrusted(self) -> None:
    ci = (ROOT / "docs/07-engineering/CI_CD.md").read_text(encoding="utf-8")
    incident = (ROOT / "docs/06-security/INCIDENT_RESPONSE.md").read_text(encoding="utf-8")
    env = (ROOT / "docs/07-engineering/ENVIRONMENT_SETUP.md").read_text(encoding="utf-8")
    self.assertIn("every pull request is untrusted", ci)
    self.assertIn("same-repository teammate branch", ci)
    self.assertIn("revoke and rotate first", incident)
    self.assertIn("deleting the file or commit is not remediation", incident)
    self.assertIn("OneDrive-synced repository", env)
    self.assertIn("no production secrets or real guest data", env)

def test_sensitive_actions_require_step_up_and_complete_tenant_scoping(self) -> None:
    tenancy = (ROOT / "docs/03-architecture/MULTI_TENANCY_AND_RBAC.md").read_text(encoding="utf-8")
    for surface in ("Redis", "queue", "outbox", "inbox", "DLQ", "export", "feature flag", "provider", "storage", "support"):
        self.assertIn(surface, tenancy)
    self.assertIn("recent step-up authentication", tenancy)
```

- [ ] **Step 2: Run the tests and confirm old environment assumptions fail**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
```

Expected: FAIL until all seven environment stages and their control boundaries are documented.

- [ ] **Step 3: Align security and delivery lifecycle controls**

- `THREAT_MODEL.md` and `SECURITY_TEST_PLAN.md`: add business-lead abuse/data leakage, provider cost abuse, unfunded live traffic, preview-secret leakage, cross-property flags, webhook and SSRF abuse, replay, prompt leakage/tool abuse, quota abuse, malicious/oversized/archive-bomb/path-traversal/CSV-formula file imports, insider, supply-chain, n8n tampering, telemetry compromise, inventory staleness, and backup compromise. Map mitigations/evidence to the milestone where exposure begins and include the complete M16 assurance matrix. Preserve the existing upload type/size/malware requirement and bind it to `QG-M03-IMPORT-MALWARE-SAFETY`, `EVID-M03-IMPORT-MALWARE-SAFETY`, and M16 revalidation.
- Controlled import processing validates content signatures, binds one immutable
  digest from upload through scan/parse/publish/deletion, and runs in an
  isolated non-root/no-egress worker with bounded CPU, memory, time, nesting,
  file count, and total uncompressed size. Scanner definitions must be current.
  Reject active or macro content, unsafe links, device/reparse entries,
  ambiguous or normalized-colliding paths, traversal, and archive bombs.
- `PRIVACY_AND_RETENTION.md`: preserve approved retention/recording policy; classify pre-revenue leads separately; prohibit guest/operational data in public lead intake; require consent, minimization, export, deletion, backup, and retention behavior.
- `SECURITY_ARCHITECTURE.md`, `MULTI_TENANCY_AND_RBAC.md`, and `DATA_CLASSIFICATION.md`: map every new public, configuration, import, payment, messaging, voice, support, admin, storage, analytics, automation, Redis/cache, queue, outbox, inbox, DLQ, export, feature-flag, provider, and background-worker surface to its data class, tenant/property scope, permission matrix, PostgreSQL RLS/storage-isolation boundary, cross-tenant denial tests, time-bounded support-access rule, separation-of-duties rule, audit evidence, and fail-closed behavior. Require recent step-up authentication for data exports, provider credentials, billing/integration changes, support grants, evidence changes, and activation/emergency-pause controls.
- `INCIDENT_RESPONSE.md` and `ACCESS_REVIEW_AND_KEY_ROTATION.md`: add stage-specific owners, detection, containment, notification/escalation, evidence preservation, customer/legal decision points, kill switches, rollback, and recovery for webhook replay, prompt or PII leakage, provider/cost abuse, CI or software-supply-chain compromise, n8n tampering, telemetry compromise, backup compromise, and credential/key compromise. Suspected credential disclosure triggers revoke/disable and rotate first; deleting a file, alert, or commit is not remediation. Require access-review, key/credential rotation, rollback, and restore drills before the applicable M16 acceptance.
- `SECURE_SDLC.md`, `DEPENDENCY_AND_VERSION_POLICY.md`, `CI_CD.md`, and `RELEASE_PROCESS.md`: require threat/test review; pinned lockfiles, runtime/model IDs, container base digests, and third-party GitHub Actions by immutable commit or digest; least-privilege `GITHUB_TOKEN`; protected branches/environments and required review; isolation of untrusted-fork workflows with no production secrets; cache-key/content verification and cache-poisoning defenses; dependency provenance/license/maintenance review; SBOM generation linked to the exact release artifact; artifact checksum plus signature or attestation and verification before promotion; and SAST, secret, dependency, DAST, API-security, container, and IaC checks where applicable. Preserve the existing vulnerability remediation policy: unresolved critical/high findings block release unless the responsible human explicitly accepts a time-bounded exception with owner, expiry, compensating controls, evidence, and rollback. Do not invent numeric remediation-day targets in this documentation revision; any future numeric SLA requires its own approved source and machine gate. Do not claim a scanner, signing service, or paid control exists until verified; unavailable required coverage blocks activation.
- The release-security set must produce `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, `EVID-M16-DAST-API-SECURITY`, `EVID-M16-CI-TRUST-BOUNDARY`, and `EVID-M16-RISK-ACCEPTANCE`, and must route the distinct `HUM-M16-SECURITY-ACCEPTANCE` decision without replacing `HUM-M16-GO-LIVE`.
- `SECURITY.md`, `CONTRIBUTING.md`, `.github/CODEOWNERS`, the pull-request
  template, dependency-update policy, and CI workflow treat every pull request,
  including same-repository teammate branches, as untrusted. Add per-ref
  concurrency, non-persisted checkout credentials where unnecessary, no
  production secrets in PR jobs, temporary protected-surface ownership by
  `@Kaif0333`, required test/security/evidence fields, and private vulnerability
  reporting guidance. Branch/ruleset enforcement and private-reporting enablement
  remain external GitHub evidence and cannot be claimed from repository files.
- `scan-secrets.py` and its tests preserve format-specific detection while
  adding generalized/high-entropy and baseline/history scans with exact,
  reviewed allowlisting. Never print a suspected secret value. The security
  review prompt and export/deletion runbook enforce the same redaction,
  revocation-first, tenant, authorization, audit, and evidence rules.

- [ ] **Step 4: Align environments, topology, FinOps, and simulators**

- `ENVIRONMENT_SETUP.md` and `local-development.md`: document the exact seven-stage progression and synthetic/local constraints. CI/Preview remain ephemeral and credential-free for production systems. Prohibit production secrets, real guest data, provider exports, recordings, screenshots, ignored `.env` files, and runtime artifacts in the OneDrive-synced repository or worktrees. Future live secrets enter only an authorized runtime or protected CI environment from an approved non-synced secret system.
- `DEPLOYMENT_AND_INFRASTRUCTURE.md`: retain logical subdomain/audience/cookie boundaries; permit static/low-cost marketing and compact first-pilot web/backend compute; require controlled migrations, managed PostgreSQL backup/PITR, private storage, non-authoritative Redis, monitoring, rollback, Celery worker and Beat as separate processes on initial compute where safe, and an independently controllable voice worker before live calls. State that no deployment has yet been completed.
- `FINOPS_AND_COST_CONTROLS.md`: target ₹0 incremental recurring software/provider spend before revenue; require explicit owner approval for capped exceptions; define eligible funding net of GST liability, collection fees, expected credits/refunds, and refundable obligations; enumerate providers, infrastructure, messaging, storage, native review/test callers, legal/commercial work, and incremental support in the forecast; require setup + 125% P90 30-day coverage, hard caps, and no active-call cutoff. Every paid activation records activation owner, INR cap, expiry date, quota alert, shutoff/fallback, and contribution impact.
- `PROVIDER_SIMULATORS.md`: add deterministic timeout, quota, latency, partial failure, circuit state, webhook retry/replay, payment conflict, and messaging/voice fallback scenarios for M7–M10.

- [ ] **Step 5: Align reliability, evidence, backup, support, and operation gates**

- `DEFINITION_OF_DONE.md` and `QA_ACCEPTANCE.md`: require security, privacy, tenant, metering, observability, accessibility, rollback/disable, negative-path tests, and evidence for every applicable milestone; “not applicable” requires a written rationale.
- `LOAD_AND_CHAOS_TEST_PLAN.md`: preserve ≥20 concurrent synthetic voice sessions for M16; add measured utilization/capacity expansion before sustained forecast exceeds 60%, provider/Redis/storage/database degradation, and budget/quota failure.
- `SLO_AND_SLA_POLICY.md`: preserve 99.9% core transactional API and 99.5% dashboard/voice-path internal objectives without advertising them as contractual uptime.
- `BACKUP_AND_DR_RUNBOOK.md`: preserve transactional RPO ≤15 minutes and major-failure RTO ≤4 hours; require measured restore evidence before M16.
- Backup/DR acceptance also verifies audit-log integrity and clock assumptions,
  plus recovery of required encryption/signing keys without exposing them.
- `OBSERVABILITY_RUNBOOK.md`, `RISK_REGISTER.md`, `ON_CALL_AND_SUPPORT_RUNBOOK.md`, `OPERATIONS_MANUAL.md`, and `production-operations.md`: add stage-specific cost, provider, voice-quality, booking/payment/tenant, malicious-import, CI/supply-chain, prompt/data-leakage, webhook/replay/SSRF, n8n, telemetry, backup, support-capacity, emergency-pause, degraded/manual-operation, incident, and rollback signals. Make production procedures conditional until their environment exists.

- [ ] **Step 6: Validate the document set and refresh the manifest**

```powershell
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
.\.tools\uv\uv.exe run python scripts/security/scan-secrets.py
.\.tools\uv\uv.exe run python scripts/security/scan-secrets.py --history
.\.tools\uv\uv.exe run python scripts/validate-repository.py
```

Expected: tests and repository validation PASS; documentation contains no claim that customer-funded staging or production is already deployed.

- [ ] **Step 7: Commit incremental security and operational controls**

```powershell
git add SECURITY.md CONTRIBUTING.md .github/workflows/ci.yml .github/CODEOWNERS .github/pull_request_template.md .github/dependabot.yml scripts/security/scan-secrets.py tests/repository/test_secret_scanner_contract.py tests/repository/test_repository_candidate_files.py docs/09-prompts/SECURITY_REVIEW_PROMPT.md docs/06-security/DATA_EXPORT_AND_DELETION_RUNBOOK.md docs/06-security/THREAT_MODEL.md docs/06-security/PRIVACY_AND_RETENTION.md docs/06-security/SECURE_SDLC.md docs/06-security/SECURITY_TEST_PLAN.md docs/06-security/SECURITY_ARCHITECTURE.md docs/06-security/INCIDENT_RESPONSE.md docs/06-security/ACCESS_REVIEW_AND_KEY_ROTATION.md docs/06-security/DATA_CLASSIFICATION.md docs/03-architecture/MULTI_TENANCY_AND_RBAC.md docs/07-engineering/ENVIRONMENT_SETUP.md docs/07-engineering/CI_CD.md docs/07-engineering/DEPENDENCY_AND_VERSION_POLICY.md docs/07-engineering/DEPLOYMENT_AND_INFRASTRUCTURE.md docs/07-engineering/FINOPS_AND_COST_CONTROLS.md docs/07-engineering/DEFINITION_OF_DONE.md docs/07-engineering/QA_ACCEPTANCE.md docs/07-engineering/LOAD_AND_CHAOS_TEST_PLAN.md docs/07-engineering/SLO_AND_SLA_POLICY.md docs/07-engineering/BACKUP_AND_DR_RUNBOOK.md docs/07-engineering/OBSERVABILITY_RUNBOOK.md docs/07-engineering/RELEASE_PROCESS.md docs/07-engineering/PROVIDER_SIMULATORS.md docs/07-engineering/RISK_REGISTER.md docs/07-engineering/ON_CALL_AND_SUPPORT_RUNBOOK.md docs/07-engineering/OPERATIONS_MANUAL.md docs/runbooks/local-development.md docs/runbooks/production-operations.md tests/repository/test_roadmap_document_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: make production controls incremental"
```

---

### Task 10: Align pilot, go-live, scaling, customer-success, future-module, and planning guidance

**Files:**

- Modify: `docs/08-roadmap/PILOT_PLAN.md`
- Modify: `docs/08-roadmap/PRODUCTION_READINESS_REVIEW.md`
- Modify: `docs/08-roadmap/GO_LIVE_CHECKLIST.md`
- Modify: `docs/08-roadmap/SCALING_TRIGGER_MATRIX.md`
- Modify: `docs/08-roadmap/CUSTOMER_ONBOARDING_AND_SUCCESS_PLAYBOOK.md`
- Modify: `docs/08-roadmap/POST_LAUNCH_OPERATIONS.md`
- Modify: `docs/08-roadmap/FINAL_HUMAN_DECISION_REGISTER.md`
- Modify: `docs/12-future/README.md`
- Modify: `docs/12-future/FUTURE_IMPLEMENTATION_SEQUENCE.md`
- Modify: `docs/12-future/PMS_OTA_INTEGRATION_SPEC.md`
- Modify: `docs/09-prompts/MILESTONE_PLANNING_PROMPT.md`
- Modify: `docs/10-templates/STATUS_TEMPLATE.md`
- Modify: `docs/10-templates/TEST_REPORT_TEMPLATE.md`
- Modify: `docs/10-templates/PILOT_REPORT_TEMPLATE.md`
- Modify: `docs/10-templates/PROVIDER_BENCHMARK_TEMPLATE.md`
- Modify: `docs/implementation/plans/README.md`
- Modify: `QUALITY_GATE_MATRIX.md`
- Modify: `tests/repository/test_roadmap_document_contract.py`

**Interfaces:**

- Consumes: M2–M22 contracts and approved quantitative/external gates.
- Produces: reusable acceptance/reporting templates and operational guidance that cannot silently lower a milestone contract.

- [ ] **Step 1: Add failing pilot/rollout consistency tests**

```python
def test_pilot_and_rollout_guidance_preserve_distinct_cohorts(self) -> None:
    pilot = (ROOT / "docs/08-roadmap/PILOT_PLAN.md").read_text(encoding="utf-8")
    scale = (ROOT / "docs/08-roadmap/SCALING_TRIGGER_MATRIX.md").read_text(encoding="utf-8")
    self.assertIn("one paid property", pilot)
    self.assertIn("14 days", pilot)
    self.assertIn("150", pilot)
    self.assertIn("500–1,000", pilot)
    self.assertIn("two-to-three-hotel", pilot)
    for cap in ("at most five", "at most ten", "at most twenty"):
        self.assertIn(cap, scale)

def test_final_human_decisions_and_inventory_authority_are_blocking(self) -> None:
    decisions = (ROOT / "docs/08-roadmap/FINAL_HUMAN_DECISION_REGISTER.md").read_text(encoding="utf-8")
    go_live = (ROOT / "docs/08-roadmap/GO_LIVE_CHECKLIST.md").read_text(encoding="utf-8")
    for gate in ("HUM-M1-ACCESSIBILITY", "COM-M2-ICP", "COM-M2-LOI", "COM-D-FUNDS", "LEGAL-D-ACTIVATION", "PROVIDER-D-ELIGIBILITY", "LEGAL-M15-N8N-LICENSE", "HUM-M16-SECURITY-ACCEPTANCE", "HUM-M16-GO-LIVE"):
        self.assertIn(gate, decisions)
    for field in ("Due date or milestone boundary", "Expiry/revalidation", "Rollback consequence"):
        self.assertIn(field, decisions)
    self.assertIn("two additional qualified design-partner candidates", go_live)
    for method in ("bank transfer", "UPI", "invoice", "payment link"):
        self.assertIn(method, go_live)
    self.assertIn("HUM-M16-SECURITY-ACCEPTANCE", go_live)
    self.assertIn("HUM-M16-GO-LIVE", go_live)
    self.assertIn("both decisions are current and accepted", go_live)
    for mode in ("StayZa authoritative", "Transactional integration", "Reconciliation/manual approval", "Dedicated pilot inventory"):
        self.assertIn(mode, go_live)
```

- [ ] **Step 2: Run the focused tests and confirm stale pilot/rollout language fails**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
```

Expected: FAIL until the first pilot, validation cohort, expansion caps, and decisions are distinct.

- [ ] **Step 3: Align assurance, go-live, and pilot documents**

- `PRODUCTION_READINESS_REVIEW.md`: become the M16 independent assurance dossier; reference incremental evidence rather than postponing security/reliability work. Include the exact M16 security matrix, `QG-M03-IMPORT-MALWARE-SAFETY` revalidation, `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, the named security evidence IDs, open vulnerability/risk exceptions with owners and expiries, and the proposed `HUM-M16-SECURITY-ACCEPTANCE` decision.
- `GO_LIVE_CHECKLIST.md`: require both current, accepted `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE`, two additional qualified design-partner candidates, cleared eligible funding, hard cap, signed inventory authority, per-slice provider eligibility, property-owned merchant verification, WhatsApp/telephony setup, staff transfer, privacy/recording/legal decisions, pause paths, support, restore, rollback, and manual operation. Neither human decision substitutes for the other. If StayZa pilot fees use bank transfer, UPI, invoice, or payment link, require verified settlement, GST, reconciliation, refund/credit terms, audit evidence, and separation from hotel guest-payment credentials.
- `PILOT_PLAN.md`: explicitly separate M17’s one-property 14-day/up-to-150-minute supervised pilot from M18’s two-to-three-property cumulative 500–1,000-funded-minute validation cohort. Include arrangement-specific confirmation behavior and stop conditions.
- `FINAL_HUMAN_DECISION_REGISTER.md`: list all nine decision IDs with owner, approver, status, calendar due date or milestone-entry boundary, evidence IDs, expiry/revalidation date or trigger, blocked milestones, rollback/blocked-state consequence, and final decision wording. Keep `HUM-M16-SECURITY-ACCEPTANCE` separate from `HUM-M16-GO-LIVE`; the security decision records the independent reviewer, residual risks, compensating controls, exception expiries, and security rollback/disable consequence. Represent six `PROVIDER-D-ELIGIBILITY` slice instances independently; do not mark unresolved decisions complete.

- [ ] **Step 4: Align scaling, onboarding, success, and operations**

- `SCALING_TRIGGER_MATRIX.md`: enforce at-most-five/ten/twenty caps, freeze gates before each decision, include utilization <60% where approved, and forbid speculative infrastructure/provider expansion.
- `CUSTOMER_ONBOARDING_AND_SUCCESS_PLAYBOOK.md`: distinguish guided configuration, readiness, provider activation, staff testing, pilot support, early-call review, renewal/continuation, complaint disposition, and support-load measurement.
- `POST_LAUNCH_OPERATIONS.md`: define stage-aware reviews, cost/provider/quality monitoring, emergency pause, incident communications, renewal evidence, cap enforcement, and rollback to supervised/manual operation.

- [ ] **Step 5: Align future-module and planning templates**

- `docs/12-future/README.md` and `FUTURE_IMPLEMENTATION_SEQUENCE.md`: use the M22 seven-step evidence/funding/pilot cycle; do not schedule all modules automatically.
- `PMS_OTA_INTEGRATION_SPEC.md`: keep the full integration vision deferred, but allow a narrow separately reviewed inventory-truth slice before M22 when the selected pilot requires it.
- `MILESTONE_PLANNING_PROMPT.md`: require active contract/dependencies/gates, exact source precedence, test-first work for critical domains, environment/provider/spend boundaries, evidence IDs, rollback, and hard stops.
- `STATUS_TEMPLATE.md`, `TEST_REPORT_TEMPLATE.md`, `PILOT_REPORT_TEMPLATE.md`, and `PROVIDER_BENCHMARK_TEMPLATE.md`: distinguish verified, pending-human, planned, not-run, and blocked; include environment, data class, provider mode, spend, evidence IDs, threshold source, deviations, and approver.
- `docs/implementation/plans/README.md`: require one approved plan per active milestone and explain dependency-driven entry.
- `QUALITY_GATE_MATRIX.md`: preserve inherited and accepted gates, their source, applicability, owner, blocking behavior, evidence, and revalidation; no guessed threshold may become authoritative.

- [ ] **Step 6: Validate and refresh the manifest**

```powershell
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract tests.repository.test_roadmap_milestone_contract -v
.\.tools\uv\uv.exe run python scripts/validate-repository.py
```

Expected: pilot, rollout, decision, and template consistency tests PASS.

- [ ] **Step 7: Commit execution and customer-success guidance**

```powershell
git add docs/08-roadmap/PILOT_PLAN.md docs/08-roadmap/PRODUCTION_READINESS_REVIEW.md docs/08-roadmap/GO_LIVE_CHECKLIST.md docs/08-roadmap/SCALING_TRIGGER_MATRIX.md docs/08-roadmap/CUSTOMER_ONBOARDING_AND_SUCCESS_PLAYBOOK.md docs/08-roadmap/POST_LAUNCH_OPERATIONS.md docs/08-roadmap/FINAL_HUMAN_DECISION_REGISTER.md docs/12-future/README.md docs/12-future/FUTURE_IMPLEMENTATION_SEQUENCE.md docs/12-future/PMS_OTA_INTEGRATION_SPEC.md docs/09-prompts/MILESTONE_PLANNING_PROMPT.md docs/10-templates/STATUS_TEMPLATE.md docs/10-templates/TEST_REPORT_TEMPLATE.md docs/10-templates/PILOT_REPORT_TEMPLATE.md docs/10-templates/PROVIDER_BENCHMARK_TEMPLATE.md docs/implementation/plans/README.md QUALITY_GATE_MATRIX.md tests/repository/test_roadmap_document_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: align pilot and customer success gates"
```

---

### Task 11: Add JSON Schema and semantic dependency/evidence validation

**Files:**

- Create: `machine/roadmap.schema.json`
- Create: `machine/quality-gates.schema.json`
- Create: `machine/human-decisions.schema.json`
- Create: `machine/evidence-index.schema.json`
- Create: `machine/validation-allowlist.json`
- Create: `scripts/roadmap_contract.py`
- Create: `tests/repository/test_roadmap_machine_contract.py`
- Create: `tests/repository/test_repository_structural_validation.py`
- Modify: `scripts/validate-repository.py`
- Modify: `pyproject.toml`
- Modify: `uv.lock`
- Modify: `docs/07-engineering/THIRD_PARTY_LICENSE_REGISTER.md`

**Interfaces:**

- `validate_documents(roadmap: object, schemas: Mapping[str, object], quality: object, decisions: object, evidence: object, *, as_of_date: datetime.date) -> list[str]`
- `collect_roadmap_errors(root: pathlib.Path, *, as_of_date: datetime.date | None = None) -> list[str]`
- `parse_milestone_contract(path: pathlib.Path) -> dict[str, object]` parses the canonical M2–M22 metadata/list/rollback format and rejects duplicate/missing headings or malformed ID bullets.
- `collect_roadmap_errors` uses the versioned roadmap `as_of_date` when no explicit date is passed; validation never depends on the wall clock.
- Task 11 unit-tests the validator but does not wire it into the aggregate validator until Task 12 has populated all catalogs. The aggregate remains green at every commit.

**Approved 18 July schema correction (authoritative for Task 11):**

- Comparator enum is exactly `gte`, `lte`, `gt`, `lt`, `eq`, `range`, `all`.
  M19 sustained utilization uses `lt 60`; projected contribution uses `gt 0`.
- All four catalogs use `schema_version: 2.0.0` and a required deterministic
  `as_of_date`; cross-catalog validation rejects snapshot-date skew. Evidence
  status is exactly `planned`, `pending_human`, `verified`, `stale`, `rejected`,
  `superseded`. Report-only `not-run`/`blocked` are not evidence states. Every
  evidence record has `owner`, nullable `expires_at`, nullable `current_as_of`,
  non-empty `revalidation_triggers`, `rollback_disable_consequence`, nullable
  `status_reason`, and nullable `superseded_by`.
- Evidence field requirements are exact: `planned` has null path, SHA,
  verifier/date/currentness, reason, and supersession; `pending_human` has a
  safe tracked path and lowercase SHA-256, null verifier/date/currentness and
  supersession, and a non-empty reason naming the pending human action;
  `verified` has safe tracked path, lowercase SHA-256, verifier, verification
  date, and currentness, with null supersession; `stale` preserves the prior
  path, SHA, verifier/date/currentness and requires a reason; `rejected`
  preserves the reviewed path, SHA, reviewer/date, requires a reason, and has
  null currentness; `superseded` preserves path, SHA, verifier/date/currentness,
  requires a reason and a different resolvable `superseded_by` evidence ID.
  Expiry is computed from `expires_at` and the explicit catalog/validation date,
  never represented as another status and never derived from the wall clock.
- Scalar comparator thresholds (`gte`, `lte`, `gt`, `lt`, `eq`) are exactly
  `{value, unit}`; `range` is exactly `{minimum, maximum, minimum_inclusive,
  maximum_inclusive, unit}` with minimum not greater than maximum; `all` is
  exactly `{required_evidence_ids}` with a non-empty unique evidence-ID list.
  Every quality gate has `minimum_sample` as a list of typed requirements, never
  a scalar or null. Each requirement is exactly `{measure, comparator, value,
  unit, strata}`, comparator is `gte`, and `strata` is a unique string list.
  Compound samples therefore remain explicit (for example M13 separately
  records 500 utterances, 100 complete booking conversations, and 20 native
  reviewers). The list may be empty only for a gate whose `all` threshold is
  satisfied solely by its named evidence set.
- `HUM-M16-SECURITY-ACCEPTANCE` requires a `security_review` object rather than
  free text. It contains `residual_risks`, `compensating_controls`, and
  `exceptions`. Residual-risk rows require stable ID, severity
  (`low|medium|high|critical`), description, owner, disposition
  (`mitigate|time_bounded_acceptance|block`), evidence IDs, expiry,
  revalidation triggers, and disable consequence. Compensating controls require
  stable ID, description, owner, status (`planned|verified|stale|rejected`),
  evidence IDs, expiry, revalidation triggers, and disable consequence.
  Exceptions require stable ID, exact scope, rationale, owner, approver,
  evidence IDs, a non-null expiry, revalidation triggers, and disable
  consequence. An accepted/current security decision rejects blocking risks,
  unverified/stale/rejected controls, expired risk acceptances/exceptions, or
  missing evidence. Other decisions have `security_review: null`. Every provider
  decision instance independently records owner, approver, status, evidence,
  due boundary, expiry, revalidation, blocked milestones, rollback, and exact
  decision wording.
- Canonical contract heading is `## Rollback and disable path`.
- Semantic validation is bidirectional and fail-closed across milestone,
  funding, gate, decision parent/instance, and evidence references. It rejects
  parent/instance collisions, duplicate stage order, self/cyclic/forward-stage
  dependencies, input mutation, and active/funded work without current accepted
  funding. `in_progress` and `accepted` require accepted dependencies. Blocking
  planned/pending-human/stale/rejected/superseded/expired/unsafe/SHA-mismatched
  evidence, or unresolved/expired/rejected decisions, blocks active/accepted
  milestones.
- `validate_documents` checks structure/status/references only. Filesystem
  containment, type, existence, and SHA belong to `collect_roadmap_errors`.
  Evidence paths reject POSIX/drive/UNC absolutes (including `C:relative`),
  slash or backslash traversal, symlink escape, directories, duplicates,
  missing files, uppercase/malformed hashes, and unsafe dates.
- Parse contracts strictly, including missing/duplicate headings/metadata,
  malformed ID bullets, literal `None`, rollback text, unexpected fields, and
  every non-metadata Markdown table. `parse_milestone_contract` returns
  `structured_tables`, a list in source order. Each item is exactly
  `{section, ordinal, columns, rows}`: `section` is the exact enclosing H2 text,
  `ordinal` is one-based within that section, `columns` preserves the trimmed
  header cells, and each row is an equal-length list of trimmed cell text.
  Reject duplicate/blank headers, malformed separators, ragged/blank rows, or
  a table outside an H2. Exclude only the canonical top metadata table, which is
  parsed into milestone fields. Roadmap milestone records also require
  `structured_tables` (empty when none), and Task 12 human/machine parity
  compares it. This preserves M12's decision-instance table and every M16
  assurance row instead of silently discarding them. YAML uses a safe
  duplicate-key-detecting loader.

- [ ] **Step 1: Write failing unit tests for schema, references, DAG, and evidence semantics**

Create `tests/repository/test_roadmap_machine_contract.py` with a minimal two-milestone fixture and these tests:

```python
from __future__ import annotations

import copy
import json
import pathlib
import unittest
from datetime import date

from scripts.roadmap_contract import validate_documents

ROOT = pathlib.Path(__file__).resolve().parents[2]


def load_schemas() -> dict[str, object]:
    return {
        name: json.loads((ROOT / f"machine/{name}.schema.json").read_text(encoding="utf-8"))
        for name in ("roadmap", "quality-gates", "human-decisions", "evidence-index")
    }


def valid_bundle() -> tuple[dict[str, object], dict[str, object], dict[str, object], dict[str, object]]:
    milestone = {
        "stable_id": "M00",
        "title": "Foundation",
        "stage": "A",
        "status": "accepted",
        "type": "foundation",
        "critical_path": True,
        "environment": "local",
        "provider_mode": "simulator",
        "spend_class": "zero_recurring",
        "funding_gate": None,
        "required_dependencies": [],
        "optional_dependencies": [],
        "scope": ["Foundation"],
        "non_goals": ["Production deployment"],
        "security_privacy_tenant_impact": ["Synthetic data only"],
        "human_external_decisions": [],
        "quantitative_exit_gates": ["QG-FOUNDATION"],
        "evidence_ids": ["EVID-M00"],
        "rollback_disable_path": "Revert the foundation change.",
        "owner": "Engineering owner",
        "reviewers": ["Product owner"],
        "structured_tables": [],
    }
    roadmap = {
        "schema_version": "2.0.0",
        "as_of_date": "2026-07-16",
        "stages": [{"id": "A", "title": "Foundation", "order": 1}],
        "milestones": [milestone],
    }
    quality = {
        "schema_version": "2.0.0",
        "as_of_date": "2026-07-16",
        "gates": [{
            "id": "QG-FOUNDATION",
            "status": "inherited_authoritative",
            "metric": "Foundation acceptance",
            "comparator": "eq",
            "threshold": {"value": 1, "unit": "boolean"},
            "minimum_sample": [{
                "measure": "foundation acceptance checks",
                "comparator": "gte",
                "value": 1,
                "unit": "checks",
                "strata": [],
            }],
            "strata": [],
            "applicability": ["M00"],
            "source": "M00 contract",
            "owner": "Engineering owner",
            "blocking_behavior": "Block acceptance",
            "evidence_ids": ["EVID-M00"],
            "revalidation_trigger": "M00 authority change",
        }],
    }
    decisions = {"schema_version": "2.0.0", "as_of_date": "2026-07-16", "decisions": []}
    evidence = {
        "schema_version": "2.0.0",
        "as_of_date": "2026-07-16",
        "evidence": [{
            "id": "EVID-M00",
            "status": "verified",
            "path": "docs/implementation/evidence/milestone-00/ACCEPTANCE_REPORT.md",
            "sha256": "0" * 64,
            "source": "M00 acceptance",
            "verified_at": "2026-07-14",
            "verified_by": "Project owner",
            "owner": "Engineering owner",
            "expires_at": None,
            "current_as_of": "2026-07-16",
            "revalidation_triggers": ["M00 authority change"],
            "rollback_disable_consequence": "Block M00 acceptance.",
            "status_reason": None,
            "milestone_ids": ["M00"],
            "gate_ids": ["QG-FOUNDATION"],
            "decision_ids": [],
        }],
    }
    return roadmap, quality, decisions, evidence


class RoadmapMachineContractTest(unittest.TestCase):
    def test_valid_bundle_passes(self) -> None:
        roadmap, quality, decisions, evidence = valid_bundle()
        self.assertEqual(
            validate_documents(roadmap, load_schemas(), quality, decisions, evidence, as_of_date=date(2026, 7, 16)),
            [],
        )

    def test_missing_required_field_fails(self) -> None:
        roadmap, quality, decisions, evidence = valid_bundle()
        del roadmap["milestones"][0]["rollback_disable_path"]  # type: ignore[index]
        errors = validate_documents(roadmap, load_schemas(), quality, decisions, evidence, as_of_date=date(2026, 7, 16))
        self.assertTrue(any("rollback_disable_path" in error for error in errors))

    def test_unknown_dependency_gate_decision_and_evidence_fail(self) -> None:
        roadmap, quality, decisions, evidence = valid_bundle()
        record = roadmap["milestones"][0]  # type: ignore[index]
        record["required_dependencies"] = ["M99"]
        record["quantitative_exit_gates"] = ["QG-MISSING"]
        record["human_external_decisions"] = ["HUM-MISSING"]
        record["evidence_ids"] = ["EVID-MISSING"]
        errors = validate_documents(roadmap, load_schemas(), quality, decisions, evidence, as_of_date=date(2026, 7, 16))
        for identifier in ("M99", "QG-MISSING", "HUM-MISSING", "EVID-MISSING"):
            self.assertTrue(any(identifier in error for error in errors), identifier)

    def test_dependency_cycle_fails(self) -> None:
        roadmap, quality, decisions, evidence = valid_bundle()
        second = copy.deepcopy(roadmap["milestones"][0])  # type: ignore[index]
        second.update({"stable_id": "M01", "status": "planned", "required_dependencies": ["M00"], "evidence_ids": ["EVID-M01"]})
        roadmap["milestones"][0]["required_dependencies"] = ["M01"]  # type: ignore[index]
        roadmap["milestones"].append(second)  # type: ignore[union-attr]
        second_evidence = copy.deepcopy(evidence["evidence"][0])  # type: ignore[index]
        second_evidence.update({"id": "EVID-M01", "status": "planned", "path": None, "sha256": None, "verified_at": None, "verified_by": None, "milestone_ids": ["M01"], "gate_ids": [], "decision_ids": []})
        evidence["evidence"].append(second_evidence)  # type: ignore[union-attr]
        errors = validate_documents(roadmap, load_schemas(), quality, decisions, evidence, as_of_date=date(2026, 7, 16))
        self.assertTrue(any("cycle" in error.lower() for error in errors))

    def test_accepted_milestone_requires_verified_evidence(self) -> None:
        roadmap, quality, decisions, evidence = valid_bundle()
        evidence["evidence"][0].update({"status": "planned", "path": None, "sha256": None, "verified_at": None, "verified_by": None})  # type: ignore[index]
        errors = validate_documents(roadmap, load_schemas(), quality, decisions, evidence, as_of_date=date(2026, 7, 16))
        self.assertTrue(any("accepted" in error and "verified" in error for error in errors))
```

Add one independently named red test for every row below; clone `valid_bundle()`
per test so mutations cannot leak:

| Test | Mutation | Required error |
|---|---|---|
| duplicate IDs | Duplicate a stage, milestone, quality gate, decision, then evidence ID in subtests | Names catalog and duplicate ID. |
| unknown references | Add unknown required dependency, optional dependency, funding gate, quality gate, decision, and evidence ID | Names every unknown ID. |
| self dependency | Make M00 depend on M00 | Names self dependency. |
| dependency cycle | Add M01 and create M00 ↔ M01 | Names the cycle path. |
| stage-order violation | Make a Stage A milestone require a Stage B milestone | Names forward-stage dependency. |
| awaiting-human evidence | Set M00 `awaiting_human_acceptance` with no `pending_human` evidence | Names missing pending-human evidence. |
| accepted evidence | Set required evidence planned/missing/not verified | Blocks accepted milestone. |
| unresolved decision | Make an accepted/in-progress milestone reference an unresolved decision | Names blocking decision. |
| deterministic expiry | Give an accepted decision expiry `2026-07-15`, validate as of `2026-07-16` | Names expired decision; validating as of `2026-07-14` does not. |
| malformed JSON | Build a temporary machine directory with malformed roadmap JSON | `collect_roadmap_errors` returns path/error, never traceback. |
| evidence path safety | Use absolute path, `../` traversal, missing path, wrong SHA, and directory path in subtests | Names unsafe/missing/mismatched evidence. |
| schema validity | Run `check_schema` for all four schemas | No errors for valid schemas; a malformed copied schema fails. |

The missing/wrong-SHA path checks belong to `collect_roadmap_errors(root)`;
`validate_documents(...)` has no filesystem authority and must not pretend to
check them.

- [ ] **Step 2: Run the test and confirm the validator/schema are missing**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_machine_contract -v
```

Expected: FAIL with import/file errors for `scripts.roadmap_contract` and `machine/roadmap.schema.json`.

- [ ] **Step 3: Add the pinned validation dependency and license record**

```powershell
.\.tools\uv\uv.exe add --dev "jsonschema==4.26.0"
.\.tools\uv\uv.exe lock --check
```

Add jsonschema 4.26.0 to `THIRD_PARTY_LICENSE_REGISTER.md` with its MIT license, official project/package source, validation-only use, and checked date. Do not add it to production dependencies.

- [ ] **Step 4: Define all four Draft 2020-12 schemas**

`machine/roadmap.schema.json` must use `https://json-schema.org/draft/2020-12/schema` and require:

- top level: `schema_version` exactly `2.0.0`, `as_of_date`, non-empty `stages`, and non-empty `milestones`; semantic repository validation in Task 12 requires the exact M00–M22 set while unit fixtures may remain minimal;
- stage: `id`, `title`, `order`;
- milestone: `stable_id`, `title`, `stage`, `status`, `type`, `critical_path`, `environment`, `provider_mode`, `spend_class`, `funding_gate`, `required_dependencies`, `optional_dependencies`, `scope`, `non_goals`, `security_privacy_tenant_impact`, `human_external_decisions`, `quantitative_exit_gates`, `evidence_ids`, `rollback_disable_path`, `owner`, non-empty `reviewers`, and `structured_tables`;
- IDs: `M00`–`M22`, gate/decision/evidence identifier patterns, colon-delimited nested decision-instance IDs whose base is uppercase and whose slice slug may be lowercase kebab case, and no unrecognized fields;
- status enum: `accepted`, `awaiting_human_acceptance`, `planned`, `in_progress`, `blocked`, `rejected`, `superseded`;
- provider mode enum: `none`, `simulator`, `free_or_credit_feasibility`, `funded_staging`, `real_supervised`, `real_scaled`;
- spend class enum: `zero_recurring`, `approved_capped_exception`, `customer_funded`, `revenue_funded`.

Add these exact catalog schemas:

- `quality-gates.schema.json`: version `2.0.0`, deterministic `as_of_date`, and unique gate array; each gate requires `id`, `status` (`inherited_authoritative`, `cr_accepted`, `planned_freeze`, `superseded`), `metric`, comparator (`gte`, `lte`, `gt`, `lt`, `eq`, `range`, `all`), the exact comparator-specific threshold union, typed `minimum_sample` list, strata, applicability, authoritative source, owner, blocking behavior, evidence IDs, and revalidation trigger.
- `human-decisions.schema.json`: version `2.0.0`, deterministic `as_of_date`, and unique decision array; each decision requires ID, scope, status (`unresolved`, `pending_evidence`, `accepted`, `rejected`, `expired`, `superseded`), owner, approver role, evidence IDs, blocked milestones, decision wording, rollback consequence, non-empty revalidation triggers, nullable expiry date, either an ISO calendar due date or explicit milestone-entry due boundary, and nullable `security_review`. Slice instances repeat status/evidence/expiry/rollback independently.
- `evidence-index.schema.json`: version `2.0.0`, deterministic `as_of_date`, and unique evidence array; each entry requires ID, status (`planned`, `pending_human`, `verified`, `stale`, `rejected`, `superseded`), nullable repository-relative path/SHA-256/verified date/reviewer, source, owner, expiry/currentness fields, non-empty revalidation triggers, rollback/disable consequence, nullable status reason/supersession, and milestone/gate/decision references. Apply the approved exact status-conditional field matrix above.

Every schema sets `additionalProperties: false`, validates its own `$schema` and
`$id`, and is itself checked with `Draft202012Validator.check_schema`. Schemas
validate structure only; graph, expiry, paths, and cross-file references remain
semantic checks.

- [ ] **Step 5: Implement semantic validation without mutation**

In `scripts/roadmap_contract.py`:

- validate all four documents with their Draft 2020-12 schemas and sort schema errors by absolute path;
- reject duplicate stage/milestone/gate/decision/evidence IDs, flatten nested decision-instance IDs into the resolvable decision index, and reject parent/instance collisions;
- reject unknown stage, required/optional dependency, quality-gate, human-decision, evidence, and non-null funding-gate references;
- reject self-dependencies and cycles across required plus optional dependencies;
- reject any dependency from an earlier-stage record to a later-stage milestone;
- require every `accepted` milestone evidence ID to resolve to `verified` evidence with a real repository path;
- require `awaiting_human_acceptance` evidence to exist and include at least one `pending_human` record;
- reject `accepted`/`in_progress` milestones whose blocking decision or required slice instance is unresolved, expired as of the explicit validation date, or missing evidence;
- return deterministic repository-relative error messages; never rewrite input.
- parse M2–M22 contract metadata, exact required/optional dependency, external-decision, quantitative-gate, and evidence lists, plus scope/non-goals/security, rollback, owner, and reviewers through `parse_milestone_contract`; malformed or duplicate contract fields are errors rather than best-effort guesses.

`collect_roadmap_errors(root)` loads exactly:

```text
machine/roadmap.schema.json
machine/quality-gates.schema.json
machine/human-decisions.schema.json
machine/evidence-index.schema.json
machine/roadmap.json
machine/quality-gates.json
machine/human-decisions.json
machine/evidence-index.json
```

Malformed JSON becomes a returned error rather than an uncaught traceback.
`collect_roadmap_errors` validates every non-null evidence path against every
approved path/date/digest safety rule above and reports deterministic failures.
It uses the passed `as_of_date` or roadmap `as_of_date`, never `date.today()`.

- [ ] **Step 6: Add YAML, schema, placeholder, and contradiction checks without wiring incomplete catalogs**

Extend `scripts/validate-repository.py` to:

- parse every candidate `*.yaml`/`*.yml` with a safe duplicate-key-detecting loader and return path/line errors;
- run `Draft202012Validator.check_schema` on every candidate `*.schema.json`;
- preserve JSON, Markdown-link, index, checksum, and manifest checks;
- scan current (non-historical) Markdown/machine artifacts for unresolved `TBD`, `TODO`, `FIXME`, fake evidence, unsupported completion claims, and the stale Telugu-enabled example;
- permit explanatory policy text only through `machine/validation-allowlist.json` entries containing exact path, SHA-256 of the complete allowed line, rationale, owner, and revalidation trigger; reject unused/stale allowlist entries;
- exclude received historical M0/M1 evidence/plans/review from “rewrite” checks while still JSON/link/secret scanning them.

`tests/repository/test_repository_structural_validation.py` must cover invalid
YAML, invalid JSON Schema, unresolved placeholder, allowed exact-line policy
text, stale allowlist hash, banned stale-language string, and a clean candidate
set. Do **not** call `collect_roadmap_errors` from the aggregate validator yet;
the repository catalogs are populated in Task 12.

- [ ] **Step 7: Make validator mechanics and aggregate structural checks green**

```powershell
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_machine_contract tests.repository.test_repository_structural_validation -v
.\.tools\uv\uv.exe run python scripts/validate-repository.py
corepack pnpm security:scan
```

Expected: unit tests, YAML/JSON/Schema/link/index/placeholder/checksum/manifest
validation, and secret scan PASS. Roadmap semantic validation is unit-tested but
not yet in the aggregate.

- [ ] **Step 8: Commit green schema/validator mechanics**

```powershell
git add machine/roadmap.schema.json machine/quality-gates.schema.json machine/human-decisions.schema.json machine/evidence-index.schema.json machine/validation-allowlist.json scripts/roadmap_contract.py scripts/validate-repository.py tests/repository/test_roadmap_machine_contract.py tests/repository/test_repository_structural_validation.py pyproject.toml uv.lock docs/07-engineering/THIRD_PARTY_LICENSE_REGISTER.md machine/documentation-manifest.json
git diff --cached --check
git commit -m "build: validate roadmap schema and dependencies"
```

---

### Task 12: Populate machine-readable roadmap, decisions, gates, evidence, traceability, providers, and controls

**Files:**

- Rewrite: `machine/roadmap.json`
- Create: `machine/quality-gates.json`
- Create: `machine/human-decisions.json`
- Create: `machine/evidence-index.json`
- Rewrite: `machine/requirements-traceability.json`
- Rewrite: `machine/provider-matrix.json`
- Modify: `machine/feature-flags.yaml`
- Modify: `machine/state-machines.json`
- Modify: `machine/README.md`
- Modify: `docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md`
- Modify: `scripts/validate-repository.py`
- Modify: `tests/repository/test_roadmap_machine_contract.py`

**Interfaces:**

- Consumes: all accepted human-readable contracts, actual M0/M1 evidence paths, current official provider sources, and unchanged state-machine state lists.

**Approved 18 July catalog correction (authoritative for Task 12):** Use six
roadmap stages and exactly M00-M22; M00 is accepted, M01 awaits human
acceptance, and M02-M22 are planned. Preserve all `REQ-001` through `REQ-021`
and the three state arrays byte-for-value. Mirror Task 11 `stale`, `lt`/`gt`,
currentness, owner, revalidation, and rollback fields exactly. Enumerate all
substantive tracked M00/M01 evidence: verified M00 records, verified M01
implementation artifacts where their content supports that status, and
pending-human M01 accessibility/owner acceptance. Generate M02-M22 records
from the strict human contracts and keep both directions of every milestone,
gate, decision, evidence, funding, parent, and instance link. Provider facts
use their actual per-fact checked date (`2026-07-18` for this research pass),
and roadmap `as_of_date` is the actual frozen candidate date; neither may be
backdated to the design or plan date.
- Produces: schema-valid M0–M22 records with referential integrity and no fabricated completion evidence.

- [ ] **Step 1: Extend tests to validate the repository artifacts and preserved states**

Keep imports and `EXPECTED_*` constants at module scope. Insert every `test_*`
function shown below as an indented method of the existing
`RoadmapMachineContractTest`; the fence omits the repeated class wrapper only.

```python
from scripts.roadmap_contract import collect_roadmap_errors, parse_milestone_contract

EXPECTED_RESERVATION_STATES = ["ENQUIRY", "QUOTED", "HELD", "PENDING_APPROVAL", "PAYMENT_PENDING", "CONFIRMED", "CHECKED_IN", "CHECKED_OUT", "CANCELLED", "NO_SHOW", "EXPIRED", "REJECTED"]
EXPECTED_PAYMENT_STATES = ["CREATED", "PENDING", "AUTHORIZED", "CAPTURED", "FAILED", "EXPIRED", "PARTIALLY_REFUNDED", "REFUNDED", "DISPUTED"]
EXPECTED_CALL_STATES = ["RINGING", "CONNECTED", "ACTIVE_AI", "HANDOFF_REQUESTED", "TRANSFERRED", "COMPLETED", "FAILED", "ABANDONED"]

def test_repository_machine_documents_are_consistent(self) -> None:
    self.assertEqual(collect_roadmap_errors(ROOT), [])

def test_all_milestones_have_exact_current_status_boundaries(self) -> None:
    roadmap = json.loads((ROOT / "machine/roadmap.json").read_text(encoding="utf-8"))
    records = {record["stable_id"]: record for record in roadmap["milestones"]}
    self.assertEqual(set(records), {f"M{number:02d}" for number in range(23)})
    self.assertEqual(records["M00"]["status"], "accepted")
    self.assertEqual(records["M01"]["status"], "awaiting_human_acceptance")
    self.assertTrue(all(records[f"M{number:02d}"]["status"] == "planned" for number in range(2, 23)))

def test_state_lists_are_unchanged_while_guards_are_added(self) -> None:
    states = json.loads((ROOT / "machine/state-machines.json").read_text(encoding="utf-8"))
    self.assertEqual(states["reservation"]["states"], EXPECTED_RESERVATION_STATES)
    self.assertEqual(states["payment"]["states"], EXPECTED_PAYMENT_STATES)
    self.assertEqual(states["call"]["states"], EXPECTED_CALL_STATES)
    for machine in ("reservation", "payment", "call"):
        self.assertIn("guards", states[machine])

def test_real_provider_and_language_flags_default_off(self) -> None:
    import yaml
    flags = yaml.safe_load((ROOT / "machine/feature-flags.yaml").read_text(encoding="utf-8"))["flags"]
    governed = [name for name in flags if name.startswith("provider.") or name.startswith("voice.language.") or name.startswith("booking.auto_confirm")]
    self.assertTrue(governed)
    self.assertTrue(all(flags[name]["default"] is False for name in governed))

def test_human_and_machine_m02_m22_contracts_are_exactly_equal(self) -> None:
    roadmap = json.loads((ROOT / "machine/roadmap.json").read_text(encoding="utf-8"))
    records = {record["stable_id"]: record for record in roadmap["milestones"]}
    paths = [
        path
        for path in sorted((ROOT / "docs/08-roadmap/milestones").glob("MILESTONE_*.md"))
        if not path.name.startswith(("MILESTONE_00_", "MILESTONE_01_"))
    ]
    contracts = {
        parsed["stable_id"]: parsed
        for path in paths
        for parsed in (parse_milestone_contract(path),)
    }
    self.assertEqual(set(contracts), {f"M{number:02d}" for number in range(2, 23)})
    comparable = (
        "title", "stage", "status", "type", "critical_path", "environment",
        "provider_mode", "spend_class", "funding_gate", "required_dependencies",
        "optional_dependencies", "scope", "non_goals",
        "security_privacy_tenant_impact", "human_external_decisions",
        "quantitative_exit_gates", "evidence_ids", "rollback_disable_path",
        "owner", "reviewers", "structured_tables",
    )
    for stable_id, contract in contracts.items():
        for field in comparable:
            with self.subTest(stable_id=stable_id, field=field):
                self.assertEqual(contract[field], records[stable_id][field])
```

Add focused artifact tests that:

- require the exact nine decision IDs and exact six `PROVIDER-D-ELIGIBILITY` slice-instance IDs, with independent unresolved state/evidence/expiry/rollback;
- verify every decision has owner, approver, due date/boundary, evidence, expiry/revalidation, blocks, and rollback consequence;
- compare the complete accepted quality metric/comparator/threshold/unit/minimum-sample/strata map to the CR/Bible values, including all inherited voice/booking/payment/DR/SLO/usage gates and every CR-approved discovery/funding/transfer/pilot/rollout value;
- recompute every non-null evidence SHA/path, require M00 verified, M01 implementation evidence verified plus `pending_human` accessibility/owner evidence, and M02–M22 planned evidence unverified/null-path;
- require every baseline requirement ID from `52920e5:machine/requirements-traceability.json` to remain mapped and require each new M02–M22 decision/quality requirement to map to a milestone, gate, and evidence state;
- require every provider entry to be `candidate` and `not_selected`, have non-empty official HTTPS sources and actual per-fact checked dates (`2026-07-18` for the current research pass), use `unknown_pending_revalidation` instead of guesses, expose paid-activation owner/cap/expiry/quota/shutoff fields, and keep Sarvam `optional_challenger`;
- reject any enabled-by-default real provider/language/auto-confirmation flag and any changed reservation/payment/call state value.

- [ ] **Step 2: Run the expanded tests and confirm legacy machine artifacts fail**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_machine_contract -v
```

Expected: FAIL on schema shape, missing catalogs, current statuses, and guards.

- [ ] **Step 3: Populate `roadmap.json` with exact stage/dependency records**

Write version `2.0.0` with Stages A–F and exactly M00–M22. Use:

- M00 `accepted`; reference only real verified M0 evidence.
- M01 `awaiting_human_acceptance`; reference verified implementation evidence plus pending keyboard/200%-zoom/screen-reader/owner-acceptance evidence.
- M02–M22 `planned`; planned evidence entries may have `path: null` and must never be labeled verified.
- Required dependencies and external-gate sets exactly equal the M2–M22 parsed contracts; M02 references `HUM-M1-ACCESSIBILITY`, `COM-M2-ICP`, `COM-M2-LOI`; M11 references `COM-D-FUNDS` and `LEGAL-D-ACTIVATION` and carries the two-additional-candidate/signed-inventory evidence; M12 references the `PROVIDER-D-ELIGIBILITY` parent plus all six exact nested instances; M15 references `LEGAL-M15-N8N-LICENSE`; M17 references both `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE`.
- Stage/environment/provider/spend/funding values consistent with the human contracts. Pre-revenue work may not use `real_supervised`; planned funded work may reference a funding gate but not claim funds are cleared.
- Scope/non-goals/security-impact/evidence/rollback/owner/reviewer fields with meaningful, contract-derived content rather than copied generic text.

- [ ] **Step 4: Populate quality, decision, and evidence catalogs**

`quality-gates.json` must include stable IDs, exact threshold/unit/sample/strata/applicability/source/owner/blocking behavior/evidence IDs for:

- ≥99% confirmed critical-field correctness; zero incorrect confirmed bookings; zero allocation overlap; zero unverified payment confirmations; zero unauthorized refund/LLM inventory mutation;
- per-enabled-language ≥500 utterances and ≥100 complete booking conversations; ≥20 native reviewers and average ≥4.3/5;
- median response-audio start ≤1.2 s and p95 ≤2.5 s; ≥20 concurrent synthetic voice sessions;
- internal objectives 99.9% transactional API and 99.5% dashboard/voice answering path; RPO ≤15 minutes, RTO ≤4 hours; expand before sustained forecast utilization exceeds 60%; usage alerts 70/85/100%;
- transfer ≥95% across ≥50 controlled attempts, zero silent loss, fallback for every failure;
- approved M2 samples, funding rule, M17/M18 thresholds, and rollout caps.
- `QG-M03-IMPORT-MALWARE-SAFETY` and
  `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, both using comparator `all` and
  required-evidence semantics rather than invented numeric thresholds. The M03
  gate references `EVID-M03-IMPORT-MALWARE-SAFETY`; the M16 gate references
  `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`,
  `EVID-M16-DAST-API-SECURITY`, `EVID-M16-CI-TRUST-BOUNDARY`,
  `EVID-M16-UPLOAD-MALWARE-REVALIDATION`, and
  `EVID-M16-RISK-ACCEPTANCE`.

`human-decisions.json` must include the seven stable design IDs
`HUM-M1-ACCESSIBILITY`, `COM-M2-ICP`, `COM-M2-LOI`, `COM-D-FUNDS`,
`LEGAL-D-ACTIVATION`, `PROVIDER-D-ELIGIBILITY`, and `HUM-M16-GO-LIVE`, plus
the approved-scope-derived `LEGAL-M15-N8N-LICENSE` and the preserved secure-SDLC
sign-off gate `HUM-M16-SECURITY-ACCEPTANCE`. Every record requires owner,
approver role, calendar due date or milestone-entry due boundary, status,
blocking milestones, evidence, expiry/revalidation, rollback/blocked-state
consequence, and decision scope. `HUM-M16-SECURITY-ACCEPTANCE` blocks M17
independently of `HUM-M16-GO-LIVE`, references the M16 security evidence set,
records residual risks and compensating controls, and expires or revalidates on
material security, dependency, provider, infrastructure, policy, or incident
change. `PROVIDER-D-ELIGIBILITY` contains the six exact nested instance IDs
defined in the M12 contract, each with separate
status/evidence/expiry/rollback. Only evidence actually accepted may be
resolved.

`evidence-index.json` must enumerate each tracked, substantive M0/M1 evidence
file returned by `git ls-files` under the two evidence directories; exclude
`.gitkeep`, ignored runtime/screenshots, and local-only artifacts. Classify each
included file `verified` or `pending_human` from actual contents and create
planned IDs for M2–M22 acceptance/gates with null paths. Every real path must
exist and every verified label must be supported by the document and SHA.

The planned security-evidence catalog and parity tests must include exactly:

| Evidence ID | Owning milestone | Required gate/decision linkage |
|---|---|---|
| `EVID-M03-IMPORT-MALWARE-SAFETY` | M03 | `QG-M03-IMPORT-MALWARE-SAFETY` |
| `EVID-M07-WEBHOOK-SECURITY-SIMULATOR` | M07 | M07 acceptance |
| `EVID-M09-PROMPT-TOOL-REGRESSION` | M09 | M09 acceptance |
| `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` | M12 | Applicable `PROVIDER-D-ELIGIBILITY` slice |
| `EVID-M12-LLM-PROVIDER-ACTIVATION` | M12 | `PROVIDER-D-ELIGIBILITY:exact-id-llm` |
| `EVID-M15-N8N-HARDENING` | M15 | `LEGAL-M15-N8N-LICENSE` and M15 acceptance |
| `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | M16 | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` |
| `EVID-M16-DAST-API-SECURITY` | M16 | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` |
| `EVID-M16-CI-TRUST-BOUNDARY` | M16 | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` |
| `EVID-M16-UPLOAD-MALWARE-REVALIDATION` | M16 | `QG-M03-IMPORT-MALWARE-SAFETY` revalidation |
| `EVID-M16-RISK-ACCEPTANCE` | M16 | `HUM-M16-SECURITY-ACCEPTANCE` |

Each entry starts `planned` with a null path and verification fields. Contract,
roadmap, quality-gate, human-decision, evidence-index, and traceability tests
must reject an unknown, missing, extra, mis-owned, prematurely verified, or
incorrectly linked ID.

- [ ] **Step 5: Rebuild traceability and provider facts without making selections**

- `requirements-traceability.json`: map existing stable requirement IDs to M00–M22, quality gates, human decisions, and evidence; preserve every safety/booking/payment/tenant/brand/accessibility requirement. Map every exact security evidence ID above to its authoritative CR/Bible clause, owning milestone, gate/decision, and planned evidence state. Mark implementation/evidence state separately.
- `REQUIREMENTS_TRACEABILITY_MATRIX.md`: mirror the machine mapping for humans and state that the JSON is structurally validated while the Bible remains authority.
- `provider-matrix.json`: preserve provider categories/candidates; add Sarvam only as an optional India-focused challenger; include `candidate`, `not_selected`, `official_sources`, actual per-fact `checked_at` dates (`2026-07-18` for the current research pass), eligibility/commercial/data/quota/region/support/payment-method/exit fields, activation owner, INR cap, expiry, quota alert, shutoff/fallback, and per-slice gate/evidence. Verify every dated fact from official provider material during execution; unsupported fields remain `unknown_pending_revalidation`, never guessed. Meta/WhatsApp facts remain unresolved when official-source revalidation is unavailable or rate-limited.

- [ ] **Step 6: Extend flags and guards without changing state lists**

- `feature-flags.yaml`: keep existing flags; ensure `en_in`, `hi_in`, `hinglish`, Telugu, Marathi, Malayalam, each real provider slice, property activation, auto-confirmation, staff transfer, WhatsApp/payment continuation, property pause, provider pause, language pause, and global AI pause are governed and disabled by default where activation could cause external effects.
- `state-machines.json`: preserve the three state arrays byte-for-value; add deterministic guards for tenant/property scope, quote/version/staleness, inventory authority, explicit critical-field confirmation, verified payment event, idempotency, feature flags, transfer fallback, pause, and human approval. Do not add or remove a state under this documentation authorization.
- `machine/README.md`: document authority, schema versions, generation/validation commands, evidence status semantics, ID stability, and the rule that machine files cannot silently override the Bible.

- [ ] **Step 7: Wire populated catalogs and human/machine parity into aggregate validation**

Append `collect_roadmap_errors(ROOT)` to `scripts/validate-repository.py` only
now that all catalogs exist. In repository mode, `collect_roadmap_errors` parses
every M02–M22 Markdown contract and requires exact equality to the matching
`roadmap.json` record for stage/status/type/critical path, environment/provider/
spend/funding, required and optional dependencies, external decisions,
quantitative gates, evidence IDs, scope, non-goals, security/privacy/tenant
impact, rollback, owner, and reviewers. Add mismatch subtests for each field
family so equality is not merely asserted on the happy path.

- [ ] **Step 8: Run all semantic and document validation**

```powershell
$env:Path = "$((Resolve-Path .tools/uv).Path);$env:Path"
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_machine_contract tests.repository.test_roadmap_milestone_contract tests.repository.test_roadmap_document_contract -v
.\.tools\uv\uv.exe run python scripts/validate-repository.py
corepack pnpm validate:repository
```

Expected: Task 11's green structural validator is now extended with the fully
populated semantic/parity checks; schemas, references, DAG, evidence states,
status boundaries, flags, states, YAML/JSON/links/placeholders, checksums, and
manifest all PASS.

- [ ] **Step 9: Commit machine-readable authority derivatives**

```powershell
git add machine/roadmap.json machine/quality-gates.json machine/human-decisions.json machine/evidence-index.json machine/requirements-traceability.json machine/provider-matrix.json machine/feature-flags.yaml machine/state-machines.json machine/README.md docs/01-product/REQUIREMENTS_TRACEABILITY_MATRIX.md scripts/validate-repository.py tests/repository/test_roadmap_machine_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: publish machine-readable revenue-gated roadmap"
```

---

### Task 13: Synchronize indexes/status, create candidate evidence, and present the final diff

**Files:**

- Modify: `README.md`
- Modify: `DOCUMENTATION_INDEX.md`
- Modify: `SPECIFICATIONS.md`
- Modify: `QUALITY_GATE_MATRIX.md`
- Modify: `PRODUCTION_EVIDENCE_INDEX.md`
- Modify: `CHANGELOG.md`
- Modify: `docs/00-governance/EXECUTION_BASELINE.md`
- Modify: `docs/implementation/status.md`
- Create: `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md`
- Modify: `machine/evidence-index.json`
- Modify: `machine/documentation-manifest.json` through the refresh command only
- Modify: `tests/repository/test_roadmap_document_contract.py`
- Preserve unchanged: `docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md`

**Interfaces:**

- Consumes: the fully synchronized human/machine documentation candidate and all validation output.
- Produces: a reviewable candidate commit whose status remains “awaiting final responsible-human acceptance.” It does not accept M1, start M2, or authorize production.

- [ ] **Step 1: Add failing final-status and evidence tests**

Insert both methods inside `RoadmapDocumentContractTest`.

```python
def test_redesign_candidate_status_does_not_advance_milestone_one_or_two(self) -> None:
    status = (ROOT / "docs/implementation/status.md").read_text(encoding="utf-8")
    baseline = (ROOT / "docs/00-governance/EXECUTION_BASELINE.md").read_text(encoding="utf-8")
    self.assertIn("Revenue-gated roadmap baseline: awaiting final responsible-human acceptance", status)
    self.assertIn("Milestone 1 acceptance is pending", status)
    self.assertIn("Milestone 2 product implementation is blocked", status)
    self.assertIn("No production deployment is authorized", baseline)

def test_redesign_candidate_report_has_required_sections_and_pending_decision(self) -> None:
    report = (ROOT / "docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md").read_text(encoding="utf-8")
    for heading in ("## Scope", "## Authority and approvals", "## Commands and outcomes", "## M0/M1 preservation", "## Known pending gates", "## Rollback set", "## Reviewer decision"):
        self.assertIn(heading, report)
    self.assertIn("Pending final responsible-human acceptance", report)
```

- [ ] **Step 2: Run the focused test and confirm candidate status/evidence are missing**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_document_contract -v
```

Expected: FAIL until status and the redesign test report are created.

- [ ] **Step 3: Synchronize human indexes and truthful current status**

- `README.md`, `DOCUMENTATION_INDEX.md`, and `SPECIFICATIONS.md`: point to the accepted CR/ADR, revised Bible, M0–M22 roadmap, machine schema/catalogs, implementation plan, and candidate evidence. Retain the computed current Bible hash.
- `SPECIFICATIONS.md` must state the exact repository precedence: safety/legal/
  privacy/tenant/booking/payment integrity; Master Bible; accepted ADRs;
  approved supplements; approved change requests; active implementation plan;
  focused specifications; tests/code; mockups. It may not elevate a derivative
  index or machine catalog above its human authority.
- `QUALITY_GATE_MATRIX.md`: ensure every machine gate has the same source/status/threshold and every human-only freeze gate is visibly unresolved.
- `PRODUCTION_EVIDENCE_INDEX.md`: index real M0/M1 evidence and the roadmap-redesign candidate report; do not list planned M2–M22 evidence as production evidence.
- `CHANGELOG.md`: record the approved design, atomic CR/ADR decision, Bible/roadmap supersessions, focused-document alignment, machine validation, preserved M0/M1 history, and absence of product/provider/production activation.
- `EXECUTION_BASELINE.md` and `docs/implementation/status.md`: say the revenue-gated baseline awaits final responsible-human acceptance, M0 remains accepted, M1 implementation exists but its accessibility/owner acceptance is pending, M2 implementation remains blocked, and no production deployment is authorized.
- Reserve `EVID-ROADMAP-REDESIGN-CANDIDATE`; add it only after the report skeleton exists so its file SHA can be recorded truthfully. It remains `pending_human` until the final approval record exists.

Do not edit `STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md`; it is the received-pack historical review and its old digest remains historical evidence.

- [ ] **Step 4: Create a truthful not-run candidate report skeleton**

Create the evidence directory before writing the report:

```powershell
New-Item -ItemType Directory -Force -Path 'docs/implementation/evidence/roadmap-redesign' | Out-Null
```

Create every required heading and command row, but set each outcome to `Not run`
before execution. `TEST_REPORT.md` must contain:

- scope and candidate commit ancestry;
- design approval and atomic CR-0001/ADR-0012 approval evidence without conflating them;
- exact commands, timestamps, environment/tool versions, exit codes, and summarized counts;
- Bible digest and current-marker check;
- manifest count/check;
- schema/reference/DAG/evidence test results;
- formatting/lint/type/test/build/security results;
- M0/M1 ancestry and byte-preservation evidence;
- known pending gates, especially `HUM-M1-ACCESSIBILITY`;
- external pending GitHub evidence for branch/ruleset enforcement and private
  security-reporting enablement;
- coherent rollback set (CR/ADR/Bible/derivatives/machine/status together) and preserved M0/M1 history;
- reviewer decision `Pending final responsible-human acceptance`.

After writing the skeleton, compute its SHA-256 and create
`EVID-ROADMAP-REDESIGN-CANDIDATE` with `pending_human`, the non-null report path,
file SHA, source/references, and null human-verification fields. A pending status
does not waive path/SHA integrity.

Never write “pass” before the command has actually returned exit code 0. If any command is blocked by the environment, record `blocked` and resolve it before presenting the candidate.

- [ ] **Step 5: Run the full candidate validation suite**

```powershell
$env:Path = "$((Resolve-Path .tools/uv).Path);$env:Path"
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
node --version
corepack pnpm --version
.\.tools\uv\uv.exe run python --version
.\.tools\uv\uv.exe --version
.\.tools\uv\uv.exe lock --check
.\.tools\uv\uv.exe run python -m unittest discover -s tests/repository -v
corepack pnpm validate:repository
corepack pnpm format:check
corepack pnpm lint
corepack pnpm typecheck
corepack pnpm test
corepack pnpm build
corepack pnpm openapi:check
.\.tools\uv\uv.exe run python scripts/security/scan-secrets.py
.\.tools\uv\uv.exe run python scripts/security/scan-secrets.py --history
corepack pnpm security:scan
.\.tools\uv\uv.exe run python scripts/refresh_master_bible_hashes.py --check
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
git diff --check
git merge-base --is-ancestor 52920e5344226e1d2c598ba6ee41d9a217e2416d HEAD
$base = '52920e5344226e1d2c598ba6ee41d9a217e2416d'
$protected = @('docs/08-roadmap/milestones/MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM.md','docs/implementation/plans/MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md','docs/implementation/evidence/milestone-00','docs/08-roadmap/milestones/MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC.md','docs/implementation/plans/MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md','docs/implementation/evidence/milestone-01','docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md')
git diff --exit-code $base -- $protected
$historyStatus = @(git status --porcelain=v1 --untracked-files=all -- $protected)
if ($historyStatus.Count -ne 0) { throw "Protected history changed: $($historyStatus -join ', ')" }
$baselineFiles = @(git ls-tree -r --name-only $base -- $protected | Sort-Object)
$currentFiles = @(git ls-files -- $protected | Sort-Object)
$fileSetDelta = @(Compare-Object $baselineFiles $currentFiles)
if ($fileSetDelta.Count -ne 0) { throw "Protected history file set changed: $($fileSetDelta -join ', ')" }
```

Every ancestry/protected-history command must return clean/zero. If formatting
changes are required, run the repository formatters only on changed files,
refresh the manifest, and rerun the entire block.

- [ ] **Step 6: Record actual results, refresh evidence/indexes, and rerun the full suite**

After adding actual command results to `TEST_REPORT.md`, recompute its file SHA
in the candidate evidence record before refreshing the manifest:

```powershell
$env:Path = "$((Resolve-Path .tools/uv).Path);$env:Path"
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest discover -s tests/repository -v
corepack pnpm validate:repository
corepack pnpm format:check
corepack pnpm lint
corepack pnpm typecheck
corepack pnpm test
corepack pnpm build
corepack pnpm openapi:check
.\.tools\uv\uv.exe run python scripts/security/scan-secrets.py
.\.tools\uv\uv.exe run python scripts/security/scan-secrets.py --history
corepack pnpm security:scan
.\.tools\uv\uv.exe run python scripts/refresh_master_bible_hashes.py --check
git diff --check
```

Expected: all PASS and the candidate report itself is present in the fresh manifest.

- [ ] **Step 7: Commit and push the candidate baseline**

```powershell
git add README.md DOCUMENTATION_INDEX.md SPECIFICATIONS.md QUALITY_GATE_MATRIX.md PRODUCTION_EVIDENCE_INDEX.md CHANGELOG.md docs/00-governance/EXECUTION_BASELINE.md docs/implementation/status.md docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md machine/evidence-index.json tests/repository/test_roadmap_document_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: finalize revenue-gated roadmap evidence"
git push origin codex/revenue-gated-roadmap-redesign
$prUrl = gh pr list --head codex/revenue-gated-roadmap-redesign --base codex/milestone-01-auth-tenancy-rbac --json url --jq '.[0].url'
if (-not $prUrl) { $prUrl = gh pr create --draft --base codex/milestone-01-auth-tenancy-rbac --head codex/revenue-gated-roadmap-redesign --title "docs: revenue-gated roadmap redesign" --body "Validated documentation-only roadmap redesign stacked on the Milestone 1 branch; no product or production activation." }
gh pr checks $prUrl --watch --fail-fast
```

If `gh` is unavailable or unauthenticated, use the GitHub integration to create
or locate the same draft PR and wait for every required check. Expected: the
remote branch contains a validated candidate, remote CI is green, and status
remains truthful about pending final acceptance.

- [ ] **Step 8: HARD STOP for final synchronized-diff acceptance**

Present:

- the candidate commit SHA and branch;
- CR-0001/ADR-0012 acceptance evidence;
- changed-file and rename summary;
- exact full-suite results;
- M0/M1 preservation results;
- unresolved external/human gates;
- rollback set and the statement that no production/provider activation occurred.
- the exact predeclared Task 14 recording-only diff: CR/register `Accepted` → `Implemented`, final acceptance evidence/report/status/index/changelog updates, tests, and refreshed manifest—no product/Bible/roadmap/provider content change.

Continue only when the responsible human explicitly accepts the synchronized
candidate SHA **and** authorizes that exact Task 14 recording-only diff. General
permission, design approval, plan approval, or the earlier atomic CR/ADR
approval does not satisfy this final checkpoint. Any Task 14 change outside the
predeclared set requires a new diff and reapproval.

---

### Task 14: Record final baseline acceptance without advancing Milestone 1 or 2

**Files:**

- Modify: `docs/00-governance/change-requests/README.md`
- Modify: `docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md`
- Modify: `docs/00-governance/EXECUTION_BASELINE.md`
- Modify: `docs/implementation/status.md`
- Modify: `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md`
- Create: `docs/implementation/evidence/roadmap-redesign/FINAL_ACCEPTANCE.md`
- Modify: `machine/evidence-index.json`
- Modify: `PRODUCTION_EVIDENCE_INDEX.md`
- Modify: `CHANGELOG.md`
- Modify: `tests/repository/test_roadmap_governance_contract.py`
- Modify: `tests/repository/test_roadmap_document_contract.py`
- Modify: `machine/documentation-manifest.json` through the refresh command only

**Interfaces:**

- Consumes: explicit final acceptance of the exact Task 13 candidate commit.
- Produces: implemented CR-0001 and accepted roadmap-documentation baseline. M1 remains pending and M2 remains blocked by `HUM-M1-ACCESSIBILITY`.

- [ ] **Step 1: Replace both Task 13 candidate-state tests before recording approval**

Replace the candidate-status and pending-report methods inside
`RoadmapDocumentContractTest` with:

```python
def test_accepted_redesign_still_does_not_advance_milestone_one_or_two(self) -> None:
    status = (ROOT / "docs/implementation/status.md").read_text(encoding="utf-8")
    acceptance = (ROOT / "docs/implementation/evidence/roadmap-redesign/FINAL_ACCEPTANCE.md").read_text(encoding="utf-8")
    self.assertIn("Revenue-gated roadmap baseline: accepted", status)
    self.assertIn("Milestone 1 acceptance is pending", status)
    self.assertIn("Milestone 2 product implementation is blocked", status)
    self.assertIn("Accepted candidate commit", acceptance)
    self.assertIn("No production deployment or provider activation was authorized", acceptance)

def test_redesign_report_records_final_acceptance(self) -> None:
    report = (ROOT / "docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md").read_text(encoding="utf-8")
    self.assertIn("Accepted by the responsible human", report)
```

In `test_roadmap_governance_contract.py`, replace the Task 2 accepted-together
method with:

```python
def test_change_request_is_implemented_while_adr_remains_accepted(self) -> None:
    change = (ROOT / "docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md").read_text(encoding="utf-8")
    register = (ROOT / "docs/00-governance/change-requests/README.md").read_text(encoding="utf-8")
    adr = (ROOT / "docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md").read_text(encoding="utf-8")
    self.assertIn("## Status\n\nImplemented", change)
    self.assertIn("| CR-0001 | Implemented |", register)
    self.assertIn("## Status\n\nAccepted", adr)
```

- [ ] **Step 2: Run the test and confirm final acceptance is not yet recorded**

```powershell
.\.tools\uv\uv.exe run python -m unittest tests.repository.test_roadmap_governance_contract tests.repository.test_roadmap_document_contract -v
```

Expected: FAIL because `FINAL_ACCEPTANCE.md` does not exist and status remains pending.

- [ ] **Step 3: Record the exact responsible-human decision**

- Copy the reviewer identity, exact acceptance wording, calendar date, and accepted Task 13 candidate SHA into `FINAL_ACCEPTANCE.md`.
- Change CR-0001 from `Accepted` to `Implemented`; leave ADR-0012 `Accepted`.
- Update the CR register, `EXECUTION_BASELINE.md`, and `status.md` to mark only the documentation redesign accepted.
- Change `EVID-ROADMAP-REDESIGN-CANDIDATE` from `pending_human` to `verified` only after linking the accepted candidate Git SHA and current test-report file SHA; add `EVID-ROADMAP-REDESIGN-FINAL-ACCEPTANCE` as verified with the real acceptance path/file SHA and candidate Git SHA. Populate schema-required `verified_at`, `verified_by`, source, milestone/gate/decision references, and provenance for both; the Git SHA never substitutes for a file SHA-256. Index both as governance evidence, not product/production evidence.
- Update the test report reviewer decision and changelog. Keep every unresolved M1/M2/Stage-D gate unresolved.
- Before validation, compare all tracked and untracked status paths to the exact predeclared Task 14 list:

```powershell
$allowedTask14 = @('docs/00-governance/change-requests/README.md','docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md','docs/00-governance/EXECUTION_BASELINE.md','docs/implementation/status.md','docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md','docs/implementation/evidence/roadmap-redesign/FINAL_ACCEPTANCE.md','machine/evidence-index.json','PRODUCTION_EVIDENCE_INDEX.md','CHANGELOG.md','tests/repository/test_roadmap_governance_contract.py','tests/repository/test_roadmap_document_contract.py','machine/documentation-manifest.json')
$statusLines = @(git status --porcelain=v1 --untracked-files=all)
$changedPaths = @($statusLines | ForEach-Object { $_.Substring(3).Replace('\','/') })
$unexpected = @($changedPaths | Where-Object { $_ -notin $allowedTask14 })
if ($unexpected.Count -ne 0) { throw "Unapproved Task 14 path: $($unexpected -join ', ')" }
```

- [ ] **Step 4: Refresh the manifest and run the final full verification**

```powershell
$env:Path = "$((Resolve-Path .tools/uv).Path);$env:Path"
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py
.\.tools\uv\uv.exe run python scripts/refresh_documentation_manifest.py --check
.\.tools\uv\uv.exe run python -m unittest discover -s tests/repository -v
corepack pnpm validate:repository
corepack pnpm format:check
corepack pnpm lint
corepack pnpm typecheck
corepack pnpm test
corepack pnpm build
corepack pnpm openapi:check
corepack pnpm security:scan
.\.tools\uv\uv.exe run python scripts/refresh_master_bible_hashes.py --check
git diff --check
git merge-base --is-ancestor 52920e5344226e1d2c598ba6ee41d9a217e2416d HEAD
$base = '52920e5344226e1d2c598ba6ee41d9a217e2416d'
$protected = @('docs/08-roadmap/milestones/MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM.md','docs/implementation/plans/MILESTONE_00_REPOSITORY_SOURCE_OF_TRUTH_AND_LOCAL_PLATFORM_IMPLEMENTATION_PLAN.md','docs/implementation/evidence/milestone-00','docs/08-roadmap/milestones/MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC.md','docs/implementation/plans/MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md','docs/implementation/evidence/milestone-01','docs/source-of-truth/STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md')
git diff --exit-code $base -- $protected
$historyStatus = @(git status --porcelain=v1 --untracked-files=all -- $protected)
if ($historyStatus.Count -ne 0) { throw "Protected history changed: $($historyStatus -join ', ')" }
$baselineFiles = @(git ls-tree -r --name-only $base -- $protected | Sort-Object)
$currentFiles = @(git ls-files -- $protected | Sort-Object)
$fileSetDelta = @(Compare-Object $baselineFiles $currentFiles)
if ($fileSetDelta.Count -ne 0) { throw "Protected history file set changed: $($fileSetDelta -join ', ')" }
```

Expected: every command returns exit code 0; M0/M1 history remains byte-unchanged.

- [ ] **Step 5: Commit and push the accepted documentation baseline**

```powershell
git add docs/00-governance/change-requests/README.md docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md docs/00-governance/EXECUTION_BASELINE.md docs/implementation/status.md docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md docs/implementation/evidence/roadmap-redesign/FINAL_ACCEPTANCE.md machine/evidence-index.json PRODUCTION_EVIDENCE_INDEX.md CHANGELOG.md tests/repository/test_roadmap_governance_contract.py tests/repository/test_roadmap_document_contract.py machine/documentation-manifest.json
git diff --cached --check
git commit -m "docs: accept revenue-gated roadmap baseline"
git push origin codex/revenue-gated-roadmap-redesign
gh pr checks $(gh pr list --head codex/revenue-gated-roadmap-redesign --base codex/milestone-01-auth-tenancy-rbac --json url --jq '.[0].url') --watch --fail-fast
git status --short --branch
```

If `gh` is unavailable, use the GitHub integration and wait for the same PR's
required checks. Expected: clean branch synchronized with origin and remote CI
green. The next executable work is completion and responsible-human acceptance
of `HUM-M1-ACCESSIBILITY`; M2 product implementation still may not start.

---

## Plan Self-Review Checklist

- [x] Every approved-design section is routed to a concrete task and exact repository path.
- [x] The plan has separate hard stops for implementation-plan approval, atomic CR-0001/ADR-0012 approval, and final synchronized-diff acceptance.
- [x] M0 and M1 contracts/plans/evidence are protected by explicit immutable-diff commands.
- [x] M1 remains `awaiting_human_acceptance`; M2 remains blocked throughout this documentation program.
- [x] Current public numeric pricing remains unchanged and hypothetical.
- [x] Provider entries remain candidates; real slices are funded, independently gated, and disabled by default.
- [x] Voice quality retains inherited gates and adds only CR-approved transfer/funding/discovery/pilot/rollout thresholds.
- [x] State lists, retention, recording, official brand assets, production languages, critical state authority, and provider choices are not silently changed.
- [x] Human and machine milestone dependencies, gate IDs, evidence IDs, statuses, and rollback paths have explicit consistency tests.
- [x] Controlled imports remain disabled until quarantine, type/size, malware,
  archive/path, formula-injection, tenant-binding, audit, and deletion evidence
  is verified and revalidated for production readiness.
- [x] Webhook, SSRF/replay, prompt/tool, n8n, tenant/RLS/support-access,
  incident/key-rotation, CI trust-boundary, SBOM/provenance/attestation, DAST/API,
  telemetry, backup, and software-supply-chain controls route to named documents,
  evidence, gates, and rollback paths.
- [x] `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE` are distinct,
  machine-resolvable M17 blockers; neither can silently waive the other.
- [x] No commit is intentionally red: Tasks 2–3 commit atomically, Task 11 remains structurally green, and Task 12 wires semantic validation only after catalogs exist.
- [x] Every commit stages named in-scope files and includes a validation command before completion claims.
- [x] No implementation step requires production credentials, recurring pre-revenue spend, or a production deployment.

## Execution Handoff

Execute one task at a time. At each commit boundary, inspect `git status --short`,
exclude unrelated user changes, and do not proceed past any of the three
approval checkpoints without the exact responsible-human decision described
above: plan execution, atomic CR-0001/ADR-0012 acceptance, and synchronized
candidate-diff acceptance. Product implementation resumes only after this plan
is completed and the active milestone's own entry gates pass.
