# Milestone 2 acceptance report

**Evidence date:** 26 July 2026

**Candidate branch:** `codex/milestone-02-public-marketing`

**Overall state:** NOT ACCEPTED — implementation candidate pending responsible-human review

The public marketing implementation has passed its recorded local automated
and visual implementation checks. This document is an acceptance boundary, not
self-approval. It does not authorize merge, deployment, production use, or
Milestone 3.

## Candidate evidence

| Area | Candidate state |
|---|---|
| Public routes and truthful claim boundary | Local implementation checks pass for 24 approved public routes |
| Vision-board implementation QA | PASS locally; no unresolved P0, P1, or P2 implementation design defect |
| Themes and responsive layout | Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark reviewed at 1440 x 1000 desktop, with compact layout coverage at 414, 390, and 320 CSS pixels |
| Marketing component suite | PASS - 54/54 |
| Python non-integration suite | PASS - 351 passed, 41 deselected |
| Live integration suite | PASS - 41/41 |
| Browser matrix | PASS - 47 executed with 2 intentional conversion-profile skips; enabled profile PASS - 2/2 |
| Public marketing browser regression | PASS - 32/32 isolated journey contracts, including full Axe, claim, layout, and route-visual checks for all 24 approved routes |
| Sticky/motion/mobile regression | PASS locally at 1440, 414, 390, and compact 320 CSS-pixel viewports; initial hero geometry, breakpoint focus recovery, offscreen motion pausing, preserved hover transitions, non-overlapping conversation cards, and six compact route-scene layouts are covered |
| Production build | PASS - 14/14 workspace tasks and 35/35 marketing entries |
| Migration lifecycle | PASS - 2/2 |
| OpenAPI/client drift | PASS - SHA-256 `7b37ff899de1d59fa16120c026f91a51ed797589f447b2bfa1a70f670352b144` |
| Candidate secret/dependency evidence | Local current/history secret scans and JavaScript/Python advisory gates pass |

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
