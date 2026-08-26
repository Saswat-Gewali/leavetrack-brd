# CLAUDE.md

## Project purpose

We are writing a professional Business Requirements Document (BRD) for LeaveTrack, a new
Employee Leave Management System for a fictional mid sized company, Meridian Corp
(about 500 employees). This is a requirements document, not application code.

## Business context

Meridian currently tracks leave in spreadsheets and email. Problems: requests get lost,
leave balances are disputed, and managers have no visibility into team coverage.
LeaveTrack will fix this.

## Actors

- **Employee**: requests leave, views balance and request status, cancels a pending request.
- **Manager**: approves or rejects their team's requests, views team coverage.
- **HR Administrator**: configures leave policies and entitlements, manages public holidays,
  adjusts balances, runs reports.

## Document structure

Each section is a separate file in `sections/`:

| File | Section |
| --- | --- |
| `00_document_control.md` | Document control |
| `01_executive_summary.md` | Executive summary |
| `02_business_objectives.md` | Business objectives |
| `03_scope.md` | Scope |
| `04_stakeholders_actors.md` | Stakeholders and actors |
| `05_use_cases.md` | Use cases |
| `06_functional_requirements.md` | Functional requirements |
| `07_non_functional_requirements.md` | Non functional requirements |
| `08_assumptions_constraints_dependencies.md` | Assumptions, constraints, dependencies |
| `09_risks_and_metrics.md` | Risks and success metrics |
| `10_traceability_matrix.md` | Traceability matrix |
| `11_glossary.md` | Glossary |

## ID conventions

- **Use cases**: UC-1, UC-2, ...
- **Functional requirements**: FR-1, FR-2, ... Each one is tagged with the use case it
  supports, for example `(traces to UC-1)`.
- **Non functional requirements**: NFR-1, NFR-2, ... Each one is tagged with a category:
  Performance, Security, Availability, Usability, or Compliance.

## Writing rules

- Requirements use the word 'shall' for firm requirements.
- Every requirement must be TESTABLE. Replace vague words (fast, easy, secure,
  user friendly) with measurable statements.
- Every functional requirement must trace to a use case.
- Plain, professional English a non technical sponsor can read.
- Do NOT use em dashes or en dashes anywhere. Use commas, or the word 'to' for ranges.

## Do not

- Do not invent actors, use cases, or scope beyond the business context above without
  flagging it to me first.
- Do not write any application or database code; this is a BRD.
