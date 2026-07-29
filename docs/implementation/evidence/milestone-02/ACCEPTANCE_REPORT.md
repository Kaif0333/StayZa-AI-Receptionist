# Milestone 2 acceptance report

**Evidence date:** 29 July 2026

**Documentation update:** 29 July 2026

**Candidate branch:** `codex/milestone-02-public-marketing`

**Overall state:** IN PROGRESS / NOT ACCEPTED — technically verified
implementation candidate pending responsible-human and commercial evidence

The public marketing implementation has passed its recorded local automated
and visual implementation checks. This document is an acceptance boundary, not
self-approval. It does not authorize merge, deployment, production use, or
Milestone 3.

## Candidate evidence

| Area | Candidate state |
|---|---|
| Public routes and truthful claim boundary | 25 candidate public routes are implemented, including factual `/company`; the current-tree focused public-marketing Playwright suite passed 38/38 |
| Page-specific editorial-media boundary | Product uses a real code-rendered synthetic StayZa operations workspace; Solutions has separate desktop/mobile Indian-hospitality art direction; Pricing, Resources, and Company use purpose-specific illustrative India-hotel media. All six v2 PNG sources have prompt/capture, dimensions, byte size, and SHA-256 provenance; `/company` remains a proposed scope amendment under `CR-0002` |
| Responsive editorial delivery | PASS locally; quality `90` is explicitly allowlisted with `[75, 90]`. DPR-1 coverage selected `w=1200` on split desktop, `w=1920` on wide desktop, and `w=640` on compact layouts. The final DPR-2 matrix selected `w=3840` desktop descriptors and `w=1080` compact descriptors while the optimizer preserved each source limit. Product is contained rather than cover-cropped, and compact disclosures sit below rather than over the visual. |
| Editorial desktop/mobile capture matrix | PASS locally - 10/10 DPR-2 captures returned HTTP 200 with no serious/critical Axe finding, browser-console error, or horizontal overflow |
| Vision-board implementation QA | PASS locally; no unresolved P0, P1, or P2 implementation design defect |
| Themes and responsive layout | Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark reviewed at 1440 x 1000 desktop, with compact layout coverage at 414, 390, and 320 CSS pixels |
| Marketing component suite | PASS - 18 files / 114 tests |
| `pnpm test` selected Python suite | PASS - 362 passed, 53 deselected |
| Frontend workspace suite within `pnpm test` | PASS |
| Root lint and strict typecheck | PASS |
| Live integration suite | PASS on current tree under pinned Node 24.18.0 - 53/53 |
| Full browser matrix | PASS on current tree - 55 passed, 2 intentionally skipped because the live public-conversion boundary is disabled |
| Public marketing browser regression | PASS on current tree - 38/38 focused Playwright checks |
| Sticky/motion/mobile regression | PASS locally at 1440, 414, 390, and compact 320 CSS-pixel viewports; initial hero geometry, breakpoint focus recovery, offscreen motion pausing, preserved hover transitions, non-overlapping conversation cards, and six compact route-scene layouts are covered |
| Direct marketing production build | PASS on current tree - clean exit with 36/36 route/page entries |
| Root Turbo production-build command | Printed 14/14 successful workspace tasks and the marketing 36/36 generation result, then remained alive and was terminated; this is not recorded as a clean command exit |
| Migration lifecycle | PASS - 2/2 |
| OpenAPI/client drift | PASS - SHA-256 `b28de9616d24a2947f3159223c891079d66725dd36e410f133a9c60e7876fdf0` |
| Candidate secret/dependency evidence | Local current/history secret scans and JavaScript/Python advisory gates pass |

The table separates current-tree automated evidence from previously recorded
baselines. Neither category closes the responsible-human, external-system,
operational, legal, field-performance, hosted-CI, or deployment gates below.
`CR-0002` also remains `Proposed`, so the candidate `/company` propagation is
not accepted source-of-truth authority.

The implementation evidence is detailed in:

- [PUBLIC_EXPERIENCE_REPORT.md](PUBLIC_EXPERIENCE_REPORT.md)
- [BRAND_ACCESSIBILITY_REPORT.md](BRAND_ACCESSIBILITY_REPORT.md)
- [PERFORMANCE_REPORT.md](PERFORMANCE_REPORT.md)
- [LEAD_SECURITY_REPORT.md](LEAD_SECURITY_REPORT.md)
- [ROLLBACK_REPORT.md](ROLLBACK_REPORT.md)
- [`design-qa.md`](../../../../design-qa.md)

## Unresolved acceptance gates

- the project owner's Milestone 1 acceptance decision has been received, but
  the separate `HUM-M1-ACCESSIBILITY` record remains open because the required
  manual keyboard, visible-focus, 200% zoom, and screen-reader observations
  have not been recorded and are not inferred from that decision;
- responsible-human public brand review and assistive-technology review,
  including 320 CSS-pixel reflow, 200% zoom, screen reader, long-content, and
  real-device checks;
- founding-hotel discovery, accepted ICP/wedge, sanitized operating baselines,
  same-wedge LOIs, and technical pilotability review;
- responsible-human legal/privacy approval and verified ownership of the
  public operating contact;
- production lead-intake keys, monitoring, backup/restore, export/deletion,
  retention, incident, spend-cap, and contact-response ownership;
- approved field Core Web Vitals and real-device/constrained-network evidence;
- exact committed-head GitHub CI and independently verified GitGuardian
  results; and
- explicit production deployment approval.

Blank, privacy-scoped interview, observation, baseline, competitor, wedge, LOI,
pilotability, and provider-feasibility instrument definitions are available under
[`docs/implementation/templates/milestone-02/`](../../templates/milestone-02/README.md).
They are blank operating templates, not evidence that any interview,
observation, baseline, signature, pilotability review, provider decision, or
commercial gate has been completed.
Every real candidate-derived working copy and derivative remains in the
approved restricted non-synced evidence system. These files do not provide
blanket field-use, privacy, or legal approval.

## Machine-record boundary

The M02 records in `machine/roadmap.json`, `machine/evidence-index.json`, and
`machine/requirements-traceability.json` remain `planned`. Their evidence paths
remain `null`, and the applicable human decisions remain unresolved. Local
candidate reports and screenshots must not be used to silently promote those
machine states.

## Reviewer decision

- **Reviewer:** Awaiting responsible human / project owner
- **Decision:** Not accepted
- **Approval date:** Not recorded
- **Milestone 1 owner decision:** Acceptance received on 29 July 2026
- **`HUM-M1-ACCESSIBILITY` evidence:** Pending manual observations
- **Brand/accessibility decision:** Pending
- **Discovery/ICP/LOI decision:** Pending
- **Legal/privacy/contact decision:** Pending
- **Lead-operations decision:** Pending
- **Field-performance decision:** Pending
- **Committed-head hosted checks:** Pending
- **Merge authorization:** Not granted
- **Production deployment authorization:** Not granted
- **Milestone 3 authorization:** Not granted
