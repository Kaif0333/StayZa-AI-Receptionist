# Milestone 2 acceptance report

**Evidence date:** 1 August 2026

**Documentation update:** 11 August 2026

**Merged baseline:** PR `#18` at `b2931df`

**Premium candidate branch:** `codex/premium-marketing-motion-polish`

**Overall state:** IN PROGRESS / NOT ACCEPTED — technically verified
implementation candidate pending responsible-human and commercial evidence

The public marketing implementation has passed its recorded local automated
and visual implementation checks. This document is an acceptance boundary, not
self-approval. The project owner separately authorized repository integration
and the current pre-revenue Vercel showcase; neither decision accepts
Milestone 2, authorizes hotel production use, or starts Milestone 3.

## Candidate evidence

| Area | Candidate state |
|---|---|
| Secondary market/operations/voice/regulatory research | COMPLETE for the 11 August 2026 public-source cut; creates provisional hypotheses and requirements only. It adds zero interviews, observations, baselines, LOIs, or pilotable properties and does not close `COM-M2-ICP` or `COM-M2-LOI` |
| Public routes and truthful claim boundary | 25 candidate public routes are implemented, including factual `/company`; the current-tree focused public-marketing Playwright suite passed 38/38 |
| Page-specific editorial-media boundary | Product uses a real code-rendered synthetic StayZa operations workspace; Solutions has separate desktop/mobile Indian-hospitality art direction; Pricing, Resources, and Company use purpose-specific illustrative India-hotel media. All six v2 PNG sources have prompt/capture, dimensions, byte size, and SHA-256 provenance; the current factual `/company` scope is accepted under `CR-0002` |
| Responsive editorial delivery | PASS locally; quality `90` is explicitly allowlisted with `[75, 90]`. DPR-1 coverage selected `w=1200` on split desktop, `w=1920` on wide desktop, and `w=640` on compact layouts. The final DPR-2 matrix selected `w=3840` desktop descriptors and `w=1080` compact descriptors while the optimizer preserved each source limit. Product is contained rather than cover-cropped, and compact disclosures sit below rather than over the visual. |
| Editorial desktop/mobile capture matrix | PASS locally - 10/10 DPR-2 captures returned HTTP 200 with no serious/critical Axe finding, browser-console error, or horizontal overflow |
| Vision-board implementation QA | PASS locally; no unresolved P0, P1, or P2 implementation design defect |
| Themes and responsive layout | Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark reviewed at 1440 x 1000 desktop, with compact layout coverage at 414, 390, and 320 CSS pixels |
| Marketing component suite | PASS - 21 files / 128 tests |
| `pnpm test` selected Python suite | PASS - 363 passed, 53 deselected |
| Frontend workspace suite within `pnpm test` | PASS |
| Root lint and strict typecheck | PASS |
| Live integration suite | PASS on current tree under pinned Node 24.18.0 - 53/53 |
| Full browser matrix | PASS on current tree - 55 passed, 2 intentionally skipped because the live public-conversion boundary is disabled |
| Public marketing browser regression | PASS on current tree - 38/38 focused Playwright checks |
| Sticky/motion/mobile regression | PASS locally at 1440, 414, 390, and compact 320 CSS-pixel viewports; flat-hero transform invariance, downstream spatial-scroll progression without snapping, initial hero geometry, breakpoint focus recovery, offscreen motion pausing, preserved hover transitions, media-first compact reflow, non-overlapping normal-flow conversation cards, and six compact route-scene layouts are covered |
| Premium interaction architecture | Semantic kinetic H1 treatment, signal rail, ordered authority stories, shallow native CSS 3D scroll and pointer depth on selected downstream visuals, a deliberately flat homepage hero, primary-CTA magnetic feedback, and full/lite/reduced profiles are implemented without a new animation runtime or changed claim boundary |
| Direct marketing production build | PASS on current tree - clean exit with 36/36 route/page entries |
| Root Turbo production-build command | PASS on the premium candidate - clean exit with 14/14 successful workspace tasks and marketing 36/36 |
| Migration lifecycle | PASS - 2/2 |
| OpenAPI/client drift | PASS - SHA-256 `b28de9616d24a2947f3159223c891079d66725dd36e410f133a9c60e7876fdf0` |
| Candidate secret/dependency evidence | Local current/history secret scans and JavaScript/Python advisory gates pass |

The table separates current-tree automated evidence from previously recorded
baselines. Neither category closes the responsible-human, external-system,
operational, legal, field-performance, or product-release gates below.
`CR-0002` is `Accepted`, not `Implemented`; its current factual `/company`
scope is active while final synchronized-diff acceptance remains separate.

The implementation evidence is detailed in:

- [PUBLIC_EXPERIENCE_REPORT.md](PUBLIC_EXPERIENCE_REPORT.md)
- [BRAND_ACCESSIBILITY_REPORT.md](BRAND_ACCESSIBILITY_REPORT.md)
- [PERFORMANCE_REPORT.md](PERFORMANCE_REPORT.md)
- [LEAD_SECURITY_REPORT.md](LEAD_SECURITY_REPORT.md)
- [ROLLBACK_REPORT.md](ROLLBACK_REPORT.md)
- [FIELDWORK_READINESS_REPORT.md](FIELDWORK_READINESS_REPORT.md)
- [SECONDARY_RESEARCH_REPORT_2026-08-11.md](SECONDARY_RESEARCH_REPORT_2026-08-11.md)
- [MILESTONE_03_PROVISIONAL_INPUTS_2026-08-11.md](MILESTONE_03_PROVISIONAL_INPUTS_2026-08-11.md)
- [`design-qa.md`](../../../../design-qa.md)

## Unresolved acceptance gates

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
- exact committed-head GitHub CI and independently verified secret-scanning
  results for the candidate ultimately used for Milestone 2 acceptance.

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

- **Reviewer:** Project owner / responsible human
- **Decision:** Not accepted
- **Approval date:** Not recorded
- **Milestone 1 owner decision:** Accepted on 29 July 2026
- **`HUM-M1-ACCESSIBILITY` evidence:** Accepted by direct responsible-human test-and-accept attestation for tested tree `7109425dc341c6e6ce3e3057ebe8809080961902`
- **Brand/accessibility decision:** Pending
- **Discovery/ICP/LOI decision:** Pending
- **Legal/privacy/contact decision:** Pending
- **Lead-operations decision:** Pending
- **Field-performance decision:** Pending
- **CR-0002 decision:** Accepted on 29 July 2026 for the current factual
  `/company` scope; final synchronized-diff acceptance remains pending
- **Committed-head hosted checks:** PRs `#17`, `#18`, and `#19` and the later
  authentication-readiness work are integrated at synchronized `main` commit
  `4afa383de3c8b0ea8cb5b6fe5e480965a87feda1`; GitHub Actions run
  `31309695765` passed all four jobs on that exact commit. Independent external
  secret-scanning evidence remains a separate Milestone 2 acceptance input.
- **Merge authorization:** Granted on 29 July 2026 for the exact PR `#17` then
  PR `#18` sequence recorded in `CR-0003`; this is not Milestone 2 acceptance
- **Public showcase deployment authorization:** Granted and executed for the
  pre-revenue marketing site only; no hotel operations, provider activation,
  lead intake, or production product use is authorized
- **Milestone 3 authorization:** Full implementation and acceptance not
  granted; implemented CR-0004 activates only its bounded synthetic preparation
  authority through 11 November 2026 or an earlier revalidation trigger
- **Secondary-research decision:** Complete as non-gate-closing public-source
  research; field sample remains zero
- **CR-0004 decision:** Accepted by the project owner on 11 August 2026 with
  exact wording `i accept everything begin milestone 3`, then implemented on
  13 August 2026 after separate acceptance of validated candidate
  `7341734e…2526f6`; this authorizes planning only until a bounded plan is reviewed
