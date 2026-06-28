# Risk Register — CERS

## Scoring method

**Probability (P)** and **Impact (I)** each rated 1–5. **Risk score = P × I.**

| Score | Rating | Action posture |
|-------|--------|----------------|
| 1–6 | Low | Monitor |
| 8–12 | Medium | Active mitigation, owner assigned |
| 15–25 | High | Escalate; mitigation is a priority |

Response strategies: **Avoid / Mitigate / Transfer / Accept**.

## Register

| ID | Risk | Category | P | I | Score | Strategy | Response & owner | Status |
|----|------|----------|---|---|-------|----------|------------------|--------|
| R1 | QR/check-in library harder than estimated | Technical | 4 | 4 | **16** | Mitigate | Time-boxed research spike in Sprint 1; fallback to manual check-in code. *Owner: Dev lead* | Closed (spike completed S1) |
| R2 | Scope creep from organizer feature requests | Scope | 4 | 3 | **12** | Mitigate | All requests to backlog; PO prioritizes; no mid-sprint additions. *Owner: PM* | Open (managed) |
| R3 | Team availability drops during midterms (Week 5–6) | Resource | 3 | 4 | **12** | Mitigate | Lower Sprint 3 commitment; protect critical path. *Owner: PM* | Open (managed) |
| R4 | Under-specified stories cause rework | Quality | 3 | 3 | **9** | Mitigate | Definition-of-Ready checklist before sprint planning. *Owner: PM/PO* | Open (managed) |
| R5 | IT/Security blocks chosen hosting / data handling | External | 2 | 5 | **10** | Avoid | Early review with IT in Week 1; data-privacy checklist. *Owner: PM* | Closed (approved W2) |
| R6 | Email deliverability issues (spam filtering) | Technical | 3 | 2 | **6** | Mitigate | Use reputable transactional email service; test early. *Owner: Dev* | Open (monitor) |
| R7 | Velocity unknown for a new team | Schedule | 4 | 2 | **8** | Accept/Mitigate | Treat Sprint 1 as calibration; re-plan from actual velocity. *Owner: PM* | Closed (velocity stable from S2) |
| R8 | Key developer single point of failure | Resource | 2 | 4 | **8** | Mitigate | Pair on critical modules; document as built. *Owner: PM* | Open (monitor) |
| R9 | UAT uncovers late high-severity defects | Quality | 3 | 4 | **12** | Mitigate | Continuous QA each sprint; UAT buffer in Sprint 4. *Owner: QA* | Open (managed) |

## Top risks visualized

```mermaid
quadrantChart
    title Risk Probability vs Impact
    x-axis Low Impact --> High Impact
    y-axis Low Probability --> High Probability
    quadrant-1 High — escalate
    quadrant-2 Monitor probability
    quadrant-3 Low
    quadrant-4 Monitor impact
    R1 QR library: [0.8, 0.8]
    R2 Scope creep: [0.6, 0.8]
    R3 Availability: [0.8, 0.6]
    R5 IT/Security: [1.0, 0.4]
    R9 Late defects: [0.8, 0.6]
    R6 Email: [0.4, 0.6]
```

## Risk review cadence

Risks reviewed at every sprint planning and surfaced in the weekly status report. R1 and R5 — the two highest-impact risks — were retired by the end of Sprint 1 / Week 2 through the spike and early IT engagement, which is the register working as intended: attack the high-impact risks first.
