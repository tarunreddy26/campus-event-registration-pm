# Schedule & Gantt — CERS

The schedule blends a predictive backbone (milestones, dependencies, critical path) with Agile execution (sprints). GitHub renders the Mermaid Gantt below directly.

## Gantt chart

```mermaid
gantt
    title Campus Event Registration System — 10-Week Schedule
    dateFormat  YYYY-MM-DD
    axisFormat  %b %d

    section Initiation
    Charter & stakeholder sign-off      :done, init1, 2025-01-20, 5d
    IT/Security & hosting approval (R5)  :done, init2, 2025-01-20, 7d
    Backlog grooming & estimation        :done, init3, 2025-01-22, 4d

    section Sprint 1 — Foundation
    Auth & profiles (US-01,02)           :done, s1a, 2025-01-27, 10d
    Browse & search (US-03,04,05)        :done, s1b, 2025-01-29, 8d
    QR research spike (R1)               :done, s1c, 2025-01-27, 4d
    Sprint 1 review & retro              :milestone, m1, 2025-02-07, 0d

    section Sprint 2 — Core Registration
    Register/RSVP + waitlist (US-06,07,08):done, s2a, 2025-02-10, 10d
    Organizer event mgmt (US-09,10)      :done, s2b, 2025-02-12, 8d
    Sprint 2 review & retro              :milestone, m2, 2025-02-21, 0d

    section Sprint 3 — Attendance
    QR check-in (US-11,12)               :active, s3a, 2025-02-24, 11d
    Email notifications (US-13,14)       :active, s3b, 2025-02-26, 7d
    Sprint 3 review & retro              :milestone, m3, 2025-03-07, 0d

    section Sprint 4 — Reporting & UAT
    Reporting dashboard (US-15,16,17)    :s4a, 2025-03-10, 8d
    UAT & defect closure (US-18)         :crit, s4b, 2025-03-14, 6d
    Sprint 4 review & retro              :milestone, m4, 2025-03-21, 0d

    section Closeout
    Deploy & handoff                     :crit, c1, 2025-03-24, 4d
    Project close & sign-off             :milestone, m5, 2025-03-28, 0d
```

## Critical path & dependencies

- **Auth (US-01)** is the upstream dependency for registration, organizer tools, and attendance — scheduled first in Sprint 1.
- **QR research spike** runs in parallel in Sprint 1 to retire risk R1 *before* the dependent check-in work in Sprint 3.
- **UAT → Deploy** is on the critical path (marked `crit`); the Sprint 4 buffer exists specifically to protect it.

## Schedule control

Progress is tracked against the Gantt milestones in the weekly status report and against sprint commitment via the [burndown](../charts/sprint2-burndown.svg) and [velocity](../charts/velocity.svg) charts. The release milestone (Week 10) was held by trading scope (SMS deferral), not time.
