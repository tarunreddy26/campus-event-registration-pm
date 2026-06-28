# Project Charter — Campus Event Registration System (CERS)

| Field | Detail |
|-------|--------|
| **Project name** | Campus Event Registration System (CERS) |
| **Project manager** | Tarun Reddy Alla |
| **Sponsor** | Office of Student Activities (faculty advisor as Product Owner) |
| **Prepared** | 2025-01-20 |
| **Status** | Approved |
| **Methodology** | Scrum (4 × 2-week sprints) within a 10-week timeline |

## 1. Problem statement

Student organizations publish events through fragmented channels (email, social media, paper flyers) and track attendance manually via spreadsheets and sign-in sheets. As a result, organizers cannot reliably forecast turnout or report attendance, and students miss events they would have attended. There is no single, trusted place to discover campus events and register.

## 2. Project purpose & justification

Deliver a centralized web application that lets organizers create and manage events, lets students discover and register for them, and captures attendance digitally — replacing manual processes and producing reliable attendance data for organizers and administrators.

## 3. Objectives (SMART)

| # | Objective |
|---|-----------|
| O1 | Ship a working web application covering browse → register → check-in → report within the 10-week timeline. |
| O2 | Reduce organizer effort to publish an event and report attendance from ~hours to under 10 minutes. |
| O3 | Provide digital attendance capture (QR check-in) replacing paper sign-in for 100% of events created in the system. |
| O4 | Achieve zero open high-severity defects at release, validated through structured UAT. |

## 4. High-level scope

**In scope**
- Student and organizer accounts (registration, login, profiles)
- Event browsing, search, and filtering
- Event registration / RSVP with capacity limits and waitlist
- Organizer event creation and management
- QR-based check-in and attendance capture
- Email notifications (confirmation, reminder)
- Organizer/admin reporting dashboard

**Out of scope**
- Payment / ticketing for paid events
- Native mobile apps (responsive web only)
- SMS / push notifications (candidate for a later release)
- Integration with the university's central SIS/LMS

## 5. Key deliverables

1. Deployed CERS web application (browse, register, check-in, report)
2. Project-management artifact set (this repository)
3. User acceptance test results and release sign-off
4. Deployment & handoff documentation

## 6. Milestones

| Milestone | Target |
|-----------|--------|
| Charter approved & backlog ready | Week 1 |
| Sprint 1 complete — auth + browsing | Week 3 |
| Sprint 2 complete — registration + organizer mgmt | Week 5 |
| Sprint 3 complete — check-in + notifications | Week 7 |
| Sprint 4 complete — reporting + UAT | Week 9 |
| Deployment & handoff | Week 10 |

## 7. Success criteria

- All four sprint goals met; release accepted by the Product Owner.
- Objectives O1–O4 demonstrably satisfied.
- End-to-end flow (browse → register → check-in → report) works in the production environment.

## 8. Assumptions

- The 5-person team is available for the full 10 weeks at agreed capacity.
- A free-tier hosting provider (e.g., Render) is sufficient for the pilot.
- The Product Owner is available for backlog refinement and sprint reviews.

## 9. Constraints

- **Time:** Fixed 10-week academic timeline.
- **Cost:** No budget for paid services; free/student tiers only.
- **Resources:** 5 part-time team members.

## 10. High-level risks

| Risk | Initial response |
|------|------------------|
| QR/check-in library proves harder than estimated | Time-box a research spike in Sprint 1 |
| Scope creep from stakeholder requests | Strict backlog prioritization via Product Owner |
| Team member availability during exams | Buffer capacity; protect the critical path |

## 11. Project authority & sign-off

The Project Manager is authorized to plan, schedule, assign work, manage the backlog, and make scope trade-offs with Product Owner approval.

| Role | Name | Approval |
|------|------|----------|
| Sponsor / Product Owner | Office of Student Activities | ✅ Approved 2025-01-20 |
| Project Manager | Tarun Reddy Alla | ✅ |
