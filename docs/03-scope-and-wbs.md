# Scope Statement & Work Breakdown Structure — CERS

## Scope statement

CERS delivers a responsive web application enabling event **discovery, registration, attendance capture, and reporting** for a university campus. The product scope is decomposed below into a Work Breakdown Structure (WBS). Each lowest-level element (work package) maps to one or more product-backlog items in [`06-product-backlog-and-sprints.md`](06-product-backlog-and-sprints.md).

## Work Breakdown Structure (WBS)

```mermaid
graph TD
    A[1.0 Campus Event Registration System] --> B[1.1 Project Management]
    A --> C[1.2 Accounts & Auth]
    A --> D[1.3 Event Discovery]
    A --> E[1.4 Registration]
    A --> F[1.5 Organizer Tools]
    A --> G[1.6 Attendance]
    A --> H[1.7 Notifications]
    A --> I[1.8 Reporting]
    A --> J[1.9 Deployment & Handoff]

    B --> B1[1.1.1 Charter & planning]
    B --> B2[1.1.2 Sprint ceremonies]
    B --> B3[1.1.3 Risk & status reporting]

    C --> C1[1.2.1 Sign-up / login]
    C --> C2[1.2.2 User profiles]
    C --> C3[1.2.3 Roles: student / organizer / admin]

    D --> D1[1.3.1 Event list & detail]
    D --> D2[1.3.2 Search & filters]

    E --> E1[1.4.1 Register / RSVP]
    E --> E2[1.4.2 Capacity limits & waitlist]
    E --> E3[1.4.3 Cancel registration]

    F --> F1[1.5.1 Create / edit event]
    F --> F2[1.5.2 Manage registrations]

    G --> G1[1.6.1 QR generation]
    G --> G2[1.6.2 Check-in scan & attendance log]

    H --> H1[1.7.1 Confirmation email]
    H --> H2[1.7.2 Reminder email]

    I --> I1[1.8.1 Organizer dashboard]
    I --> I2[1.8.2 Attendance & turnout reports]

    J --> J1[1.9.1 Deploy to hosting]
    J --> J2[1.9.2 UAT & sign-off]
    J --> J3[1.9.3 Handoff docs]
```

## WBS dictionary (selected work packages)

| WBS ID | Work package | Deliverable | Acceptance criteria |
|--------|--------------|-------------|---------------------|
| 1.2.1 | Sign-up / login | Auth flow | User can register, verify, and log in; invalid credentials handled |
| 1.3.2 | Search & filters | Searchable event list | Filter by date, category, organization; results paginated |
| 1.4.2 | Capacity limits & waitlist | Capped registration | Registration blocked at capacity; waitlist auto-promotes on cancel |
| 1.6.2 | Check-in scan & attendance | Attendance log | Scanning a valid QR marks attendance once; duplicates rejected |
| 1.8.2 | Attendance & turnout reports | Report view/export | Organizer sees registered vs attended; export to CSV |
| 1.9.2 | UAT & sign-off | Signed UAT results | All high-severity defects closed; PO sign-off recorded |

## Scope control

- New requests are logged as backlog items and prioritized by the Product Owner — **never** silently added to an in-flight sprint.
- A change that affects the release date requires an explicit Product Owner trade-off decision (see Sprint 3 retro, where SMS notifications were deferred).
