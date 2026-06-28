# Weekly Status Report (Sample) — CERS

> Representative weekly report sent to the sponsor and faculty advisor. One was issued every Friday; this is the Week 7 report (end of Sprint 3), chosen because it shows a risk materializing and a scope decision being communicated transparently.

---

**Project:** Campus Event Registration System (CERS)
**Report date:** Week 7 (end of Sprint 3)
**Prepared by:** Tarun Reddy Alla, Project Manager
**Overall health:** 🟡 **Amber** (mitigation in progress; release date protected)

## 1. Summary

Sprint 3 delivered QR check-in and confirmation/reminder emails. QR integration ran long (a pre-identified risk), so — with Product Owner approval — SMS reminders were deferred to a post-release backlog to protect the release date. The end-to-end flow (browse → register → check-in) now works in staging.

## 2. Progress this week

- ✅ US-11 QR code generation
- ✅ US-12 QR scan & attendance logging
- ✅ US-13 confirmation email
- ✅ US-14 reminder email
- 21 of 22 committed points completed (1 pt carried QR research overrun).

## 3. Schedule

| Milestone | Status |
|-----------|--------|
| Sprint 3 complete (check-in + notifications) | ✅ On time |
| Sprint 4 (reporting + UAT) | ▶️ Starting on schedule |
| Release & handoff (Week 10) | 🟢 On track |

## 4. RAG by dimension

| Dimension | Status | Note |
|-----------|--------|------|
| Scope | 🟡 | SMS reminders deferred (PO-approved trade-off) |
| Schedule | 🟢 | Release date held |
| Quality | 🟢 | No high-severity defects open |
| Budget | 🟢 | Free-tier only; no cost |

## 5. Risks & blockers

| Risk/Issue | Status | Action |
|-----------|--------|--------|
| R1 QR library effort | Realized & contained | Integrated; 1 pt overrun absorbed |
| R3 Exam-week availability | Active | Sprint 4 capacity buffered |
| R9 Late UAT defects | Mitigating | QA front-loading UAT prep |

## 6. Decisions made

- **Deferred SMS reminders (US-19)** to post-release to protect the Week-10 release date. Approved by Product Owner.

## 7. Next week (Sprint 4)

- Build organizer reporting dashboard (registered vs attended, CSV export).
- Run UAT with two organizer testers; close high-severity defects.
- Prepare deployment & handoff documentation.

## 8. Help needed

- 30 minutes of two organizers' time for UAT in Week 9 — **requested from sponsor.**
