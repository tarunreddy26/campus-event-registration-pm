# Stakeholder Register — CERS

## Stakeholder list & analysis

Influence/Interest rated **High / Medium / Low**. Engagement strategy follows the classic power–interest grid (Manage Closely / Keep Satisfied / Keep Informed / Monitor).

| ID | Stakeholder | Role / interest | Influence | Interest | Engagement strategy |
|----|-------------|-----------------|-----------|----------|---------------------|
| S1 | Office of Student Activities (Sponsor / Product Owner) | Funds & authorizes; owns backlog priority | High | High | **Manage closely** — sprint reviews, backlog refinement, sign-offs |
| S2 | Student organization leaders (organizers) | Primary users who create/manage events | Medium | High | **Keep informed & involve** — demos, UAT participation |
| S3 | Students (attendees) | End users who browse & register | Low | High | **Keep informed** — usability testing, release comms |
| S4 | Development team (2 devs) | Build the product | Medium | High | **Manage closely** — daily standups, sprint planning |
| S5 | UI/UX designer | Designs flows & screens | Medium | Medium | **Involve** — design reviews each sprint |
| S6 | QA analyst | Validates quality, runs UAT | Medium | High | **Manage closely** — test planning, acceptance criteria |
| S7 | University IT / Security | Approves hosting & data handling | High | Low | **Keep satisfied** — early review, data-privacy checklist |
| S8 | Faculty advisor (PM course) | Academic oversight | Medium | Medium | **Keep satisfied** — milestone check-ins |

## Power–Interest grid

```mermaid
quadrantChart
    title Stakeholder Power vs Interest
    x-axis Low Interest --> High Interest
    y-axis Low Influence --> High Influence
    quadrant-1 Manage Closely
    quadrant-2 Keep Satisfied
    quadrant-3 Monitor
    quadrant-4 Keep Informed
    Sponsor / PO: [0.9, 0.92]
    IT / Security: [0.2, 0.85]
    Faculty advisor: [0.55, 0.55]
    Dev team: [0.85, 0.6]
    QA analyst: [0.8, 0.55]
    Designer: [0.55, 0.5]
    Organizers: [0.85, 0.45]
    Students: [0.8, 0.2]
```

## Engagement notes

- **Sponsor/PO** is the single decision-maker for scope trade-offs; all change requests route through them.
- **IT/Security** has high influence but low day-to-day interest — engaged early to avoid a late hosting/data blocker (a documented risk, R5).
- **Organizers** are the highest-value user voice; two were recruited as UAT testers in Sprint 4.
