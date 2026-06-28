# Agile Delivery — Campus Event Registration System

> **Project management case study.** End-to-end Agile delivery of a Campus Event Registration System (CERS), managed using Scrum. This repository contains the real project-management artifacts I produced as **Project Manager / Scrum Master**: charter, stakeholder register, scope & WBS, risk register, communication plan, product backlog, sprint plan, schedule (Gantt), burndown/velocity charts, status reporting, and a sprint retrospective.

**Role:** Project Manager / Scrum Master
**Methodology:** Scrum (4 × 2-week sprints) with supporting predictive artifacts (charter, WBS, Gantt, risk register)
**Team:** 5 people — 1 PM, 2 developers, 1 UI/UX designer, 1 QA analyst
**Timeline:** 10 weeks (1-week initiation → 4 sprints → 1-week closeout)
**Tools:** Jira / Trello (backlog & boards), Notion (docs & wiki), Gantt, Slack (comms)

---

## The project in one paragraph

Campus student organizations had no central way to publish events or track attendance — registrations lived across email, spreadsheets, and paper sign-in sheets, so organizers couldn't predict turnout and students missed events. **CERS** is a web application where organizers create and manage events, students browse and register, and attendance is captured via QR check-in, with a reporting dashboard for organizers and admins. My job was not to write the application — it was to **plan it, scope it, schedule it, de-risk it, and run the team that delivered it.**

---

## Artifact index

| # | Artifact | What it demonstrates |
|---|----------|----------------------|
| 1 | [Project Charter](docs/01-project-charter.md) | Authorizing the project; objectives, scope boundaries, success criteria |
| 2 | [Stakeholder Register](docs/02-stakeholder-register.md) | Stakeholder identification, influence/interest analysis, engagement strategy |
| 3 | [Scope Statement & WBS](docs/03-scope-and-wbs.md) | Decomposing scope into a Work Breakdown Structure + WBS dictionary |
| 4 | [Risk Register](docs/04-risk-register.md) | Qualitative risk analysis (P×I scoring) and response planning |
| 5 | [Communication Plan](docs/05-communication-plan.md) | Who needs what information, how often, through which channel |
| 6 | [Product Backlog & Sprint Plan](docs/06-product-backlog-and-sprints.md) | User stories, story points, prioritization, sprint goals, velocity |
| 7 | [Schedule / Gantt Chart](docs/07-schedule-gantt.md) | Milestones and dependencies across the 10-week timeline |
| 8 | [Sprint Retrospective](docs/08-sprint-retrospective.md) | Continuous improvement: Start / Stop / Continue + action items |
| 9 | [Status Report (sample)](docs/09-status-report.md) | Stakeholder-facing weekly status, RAG health, risks/blockers |

**Data & charts**

- [`data/product-backlog.csv`](data/product-backlog.csv) — full product backlog
- [`data/sprint2-burndown.csv`](data/sprint2-burndown.csv) — Sprint 2 burndown data
- [`data/release-burndown.csv`](data/release-burndown.csv) — release burndown across sprints
- [`charts/sprint2-burndown.svg`](charts/sprint2-burndown.svg) — Sprint 2 burndown chart
- [`charts/release-burndown.svg`](charts/release-burndown.svg) — release burndown chart
- [`charts/velocity.svg`](charts/velocity.svg) — team velocity by sprint

---

## Schedule at a glance

```mermaid
gantt
    title Campus Event Registration System — Delivery Schedule
    dateFormat  YYYY-MM-DD
    axisFormat  %b %d

    section Initiation
    Charter & stakeholder sign-off      :done, init1, 2025-01-20, 5d
    Backlog grooming & estimation       :done, init2, 2025-01-22, 4d

    section Sprint 1 — Foundation
    Auth & user profiles                :done, s1a, 2025-01-27, 10d
    Event browsing & search             :done, s1b, 2025-01-29, 8d
    Sprint 1 review & retro             :milestone, m1, 2025-02-07, 0d

    section Sprint 2 — Core Registration
    Event registration / RSVP           :done, s2a, 2025-02-10, 10d
    Organizer event management          :done, s2b, 2025-02-12, 8d
    Sprint 2 review & retro             :milestone, m2, 2025-02-21, 0d

    section Sprint 3 — Attendance
    QR check-in & attendance            :active, s3a, 2025-02-24, 10d
    Notifications (email)               :active, s3b, 2025-02-26, 7d
    Sprint 3 review & retro             :milestone, m3, 2025-03-07, 0d

    section Sprint 4 — Reporting & UAT
    Admin & reporting dashboard         :s4a, 2025-03-10, 8d
    UAT & bug fixes                     :s4b, 2025-03-14, 6d
    Sprint 4 review & retro             :milestone, m4, 2025-03-21, 0d

    section Closeout
    Deployment & handoff                :c1, 2025-03-24, 4d
```

---

## Outcomes

- Delivered all four sprint goals on schedule across a 10-week timeline.
- Stabilized team velocity at **~23 story points/sprint** after Sprint 1 (see [velocity chart](charts/velocity.svg)).
- Cut scope proactively at the Sprint 3 boundary (deferred SMS notifications) to protect the release date — a documented, stakeholder-approved trade-off rather than a slip.
- Zero high-severity defects open at release after structured UAT.

## What I'd do differently

- Estimate spikes (unknowns like QR libraries) separately from delivery stories — Sprint 3 absorbed hidden research time.
- Introduce a definition-of-ready checklist earlier; Sprint 1 carried two under-specified stories that caused churn.

---

*This is a portfolio/case-study artifact set demonstrating project-management practice. Names, dates, and metrics are representative of a semester team build and can be adapted to a specific engagement.*
