# Sprint Retrospectives — CERS

Retrospectives use **Start / Stop / Continue** plus tracked action items. Below are the consolidated notes; Sprint 3 is shown in full because it produced the release's key scope decision.

## Sprint 1 retrospective

| Continue | Stop | Start |
|----------|------|-------|
| Daily standups kept blockers visible | Pulling under-specified stories into the sprint | A **Definition of Ready** checklist before planning |
| Pairing on the auth module | — | Estimating research/unknowns as separate spikes |

**Action items**
- [x] PM: introduce Definition of Ready before Sprint 2 planning (R4 mitigation).
- [x] PM: re-plan future sprints from actual velocity (18), not the optimistic 21 (R7).

## Sprint 2 retrospective

| Continue | Stop | Start |
|----------|------|-------|
| Definition of Ready cut rework noticeably | Designing UI mid-sprint | Designer delivering screens one sprint ahead |

**Outcome:** committed 23 pts, completed 23 — clean sprint, velocity confirmed.

## Sprint 3 retrospective (full)

**Context:** QR check-in (US-12) hit the risk we'd logged (R1). The library spike from Sprint 1 helped, but integration and edge cases (duplicate scans, offline scans) ran longer than estimated. Meanwhile midterms hit team capacity (R3).

| Continue | Stop | Start |
|----------|------|-------|
| Surfacing risks at planning (R1/R3 were not surprises) | Over-committing during exam weeks | Buffering capacity in known low-availability sprints |

**Key decision — scope trade-off (documented):**
With QR integration consuming the slack, the team was tracking to either slip the release or drop a *Should*-priority item. I brought the trade-off to the Product Owner with two options:
1. Keep SMS reminders (US-19) in scope and risk the release date, or
2. **Defer SMS reminders to a post-release backlog** and protect the date.

The PO chose option 2. This is recorded as a scope change (not a slip): SMS moved to *Won't (this release)*, the release date held, and the decision is traceable from charter → backlog → this retro.

**Action items**
- [x] PM: move US-19 to deferred backlog; communicate to stakeholders in the weekly report.
- [x] QA: front-load UAT prep so Sprint 4 buffer is real (R9 mitigation).

## Sprint 4 retrospective

| Continue | Stop | Start |
|----------|------|-------|
| UAT buffer caught defects before release | — | A lightweight release-readiness checklist for future projects |

**Outcome:** 18/18 pts; zero open high-severity defects at release; PO sign-off achieved.

---

### What the retros changed (continuous improvement in practice)

1. Definition of Ready (after S1) → measurable drop in rework by S2.
2. Velocity-based planning (after S1) → S2–S4 all met commitment.
3. Capacity buffering (after S3) → no over-commitment during exams.
