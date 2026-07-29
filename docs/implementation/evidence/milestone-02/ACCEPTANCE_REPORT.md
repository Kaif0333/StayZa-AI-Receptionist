# Milestone 2 acceptance report

**Evidence date:** 29 July 2026

**Documentation update:** 29 July 2026

**Candidate branch:** `codex/milestone-02-public-marketing`

**Overall state:** NOT ACCEPTED — implementation candidate pending responsible-human review

The public marketing implementation has passed its recorded local automated
and visual implementation checks. This document is an acceptance boundary, not
self-approval. It does not authorize merge, deployment, production use, or
Milestone 3.

## Candidate evidence

| Area | Candidate state |
|---|---|
| Public routes and truthful claim boundary | 25 candidate public routes are implemented, including factual `/company`; the current-tree focused public-marketing Playwright suite passed 38/38 |
| Company and editorial-media boundary | `/company` states build principles, current pre-revenue position, and non-claims; generated Company, Resources, and Pricing media is illustrative and has recorded prompt/source/dimension/hash provenance; the route remains a proposed scope amendment under `CR-0002` |
| Vision-board implementation QA | PASS locally; no unresolved P0, P1, or P2 implementation design defect |
| Themes and responsive layout | Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark reviewed at 1440 x 1000 desktop, with compact layout coverage at 414, 390, and 320 CSS pixels |
| Marketing component suite | PASS - 17 files / 108 tests |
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

- Milestone 1 explicit acceptance and `HUM-M1-ACCESSIBILITY`;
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
- **Milestone 1 prerequisite:** Pending
- **Brand/accessibility decision:** Pending
- **Discovery/ICP/LOI decision:** Pending
- **Legal/privacy/contact decision:** Pending
- **Lead-operations decision:** Pending
- **Field-performance decision:** Pending
- **Committed-head hosted checks:** Pending
- **Merge authorization:** Not granted
- **Production deployment authorization:** Not granted
- **Milestone 3 authorization:** Not granted
