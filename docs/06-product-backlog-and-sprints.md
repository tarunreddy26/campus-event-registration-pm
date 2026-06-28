# Product Backlog & Sprint Plan — CERS

## Estimation & prioritization

- **Story points** via Fibonacci (1, 2, 3, 5, 8) using planning poker.
- **Priority** via MoSCoW (Must / Should / Could / Won't-for-now).
- Velocity calibrated in Sprint 1, then planning is driven by **actual** velocity.

## Product backlog

Full machine-readable version: [`data/product-backlog.csv`](../data/product-backlog.csv).

| ID | Epic | User story | Pts | Priority | Sprint |
|----|------|------------|-----|----------|--------|
| US-01 | Auth | As a student, I can sign up and log in so I can register for events | 5 | Must | 1 |
| US-02 | Auth | As a user, I have a profile and role (student/organizer/admin) | 3 | Must | 1 |
| US-03 | Discovery | As a student, I can browse a list of upcoming events | 5 | Must | 1 |
| US-04 | Discovery | As a student, I can view an event's detail page | 3 | Must | 1 |
| US-05 | Discovery | As a student, I can search and filter events by date/category | 5 | Should | 1 |
| US-06 | Registration | As a student, I can register/RSVP for an event | 5 | Must | 2 |
| US-07 | Registration | As a student, I can cancel my registration | 2 | Must | 2 |
| US-08 | Registration | As an organizer, registration respects capacity + waitlist | 8 | Must | 2 |
| US-09 | Organizer | As an organizer, I can create and edit an event | 5 | Must | 2 |
| US-10 | Organizer | As an organizer, I can view who registered | 3 | Should | 2 |
| US-11 | Attendance | As an organizer, each registration has a QR code | 5 | Must | 3 |
| US-12 | Attendance | As an organizer, I can scan a QR to mark attendance | 8 | Must | 3 |
| US-13 | Notifications | As a student, I get a confirmation email on registration | 3 | Must | 3 |
| US-14 | Notifications | As a student, I get a reminder email before the event | 3 | Should | 3 |
| US-15 | Reporting | As an organizer, I see a dashboard of my events | 5 | Should | 4 |
| US-16 | Reporting | As an organizer, I see registered vs attended and export CSV | 5 | Must | 4 |
| US-17 | Reporting | As an admin, I see campus-wide turnout stats | 3 | Could | 4 |
| US-18 | Quality | UAT pass + high-severity defect closure | 5 | Must | 4 |
| US-19 | Notifications | As a student, I get an SMS reminder | 5 | Won't (this release) | — |

## Sprint plan

| Sprint | Dates | Goal | Committed pts | Stories |
|--------|-------|------|---------------|---------|
| **Sprint 1 — Foundation** | Wk 2–3 | Users can sign in and browse/search events | 21 | US-01…US-05 |
| **Sprint 2 — Core Registration** | Wk 4–5 | Students register (with capacity); organizers manage events | 23 | US-06…US-10 |
| **Sprint 3 — Attendance** | Wk 6–7 | QR check-in works; confirmation/reminder emails sent | 22 | US-11…US-14 |
| **Sprint 4 — Reporting & UAT** | Wk 8–9 | Reporting dashboard + release-ready via UAT | 18 | US-15…US-18 |

## Velocity

| Sprint | Committed | Completed |
|--------|-----------|-----------|
| Sprint 1 | 21 | 18 |
| Sprint 2 | 23 | 23 |
| Sprint 3 | 22 | 21 |
| Sprint 4 | 18 | 18 |

See [`charts/velocity.svg`](../charts/velocity.svg). Sprint 1 under-delivered (new-team calibration, risk R7); from Sprint 2 the team stabilized at **~23 pts/sprint**, and planning was adjusted to match. Sprint 3 carried one point of QR research overrun (risk R1).

## Definition of Ready (introduced after Sprint 1)

A story is *ready* when it has: a clear user-value statement, acceptance criteria, a point estimate, no unresolved dependencies, and design notes where UI is involved.

## Definition of Done

Code reviewed and merged · acceptance criteria met · QA-tested · no open high-severity defects · deployed to the staging environment · demoable.
