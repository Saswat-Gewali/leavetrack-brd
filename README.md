# LeaveTrack Business Requirements Document

This repository holds the Business Requirements Document (BRD) for **LeaveTrack**, a
proposed Employee Leave Management System for **Meridian Corp**, a company of approximately
500 employees.

Meridian tracks leave today in spreadsheets and email. Requests get lost, leave balances are
disputed, and managers have no visibility into team coverage. This document states what
LeaveTrack must do about that, and why.

This is a requirements repository, not an application. It contains no application code and
no database design. Meridian Corp is a fictional company, and the document is a worked
example of a professional BRD.

**Status:** version 0.1, draft, not baselined. The decisions still open are listed in
section 8.4, and the approvals required are listed in section 0.4.

## Sections

Each section is a separate file in `sections/`, and all of them are assembled in order into
`BRD.md`.

| Section | File |
| --- | --- |
| 0. Document Control | [sections/00_document_control.md](sections/00_document_control.md) |
| 1. Executive Summary | [sections/01_executive_summary.md](sections/01_executive_summary.md) |
| 2. Business Objectives | [sections/02_business_objectives.md](sections/02_business_objectives.md) |
| 3. Scope | [sections/03_scope.md](sections/03_scope.md) |
| 4. Stakeholders and Actors | [sections/04_stakeholders_actors.md](sections/04_stakeholders_actors.md) |
| 5. Use Cases | [sections/05_use_cases.md](sections/05_use_cases.md) |
| 6. Functional Requirements | [sections/06_functional_requirements.md](sections/06_functional_requirements.md) |
| 7. Non Functional Requirements | [sections/07_non_functional_requirements.md](sections/07_non_functional_requirements.md) |
| 8. Assumptions, Constraints, and Dependencies | [sections/08_assumptions_constraints_dependencies.md](sections/08_assumptions_constraints_dependencies.md) |
| 9. Risks and Success Metrics | [sections/09_risks_and_metrics.md](sections/09_risks_and_metrics.md) |
| 10. Traceability Matrix | [sections/10_traceability_matrix.md](sections/10_traceability_matrix.md) |
| 11. Glossary | [sections/11_glossary.md](sections/11_glossary.md) |

## Repository layout

| Path | What it is |
| --- | --- |
| `sections/` | The source of truth. Edit these files. |
| `BRD.md` | All twelve sections assembled into one document, with a title page and contents. Generated. |
| `BRD.docx` | The Word version, for circulation and sign off. Generated. |
| `export_to_word.py` | Converts `BRD.md` into `BRD.docx` using python-docx. |
| `requirements.txt` | The one Python dependency, python-docx. |
| `CLAUDE.md` | The working brief: purpose, actors, id conventions, and writing rules. |

## Producing the Word version

From the repository root, in a virtual environment so nothing is installed globally:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python export_to_word.py
deactivate
```

If PowerShell blocks activation, call the interpreter directly instead:
`.\.venv\Scripts\python.exe export_to_word.py`.

`BRD.md` is assembled from the files in `sections/` in numeric order. Edit a section file,
reassemble `BRD.md`, then rerun the export.

## Conventions

These are set out in full in `CLAUDE.md` and are applied throughout the document.

- Use cases are `UC-1` upward. Functional requirements are `FR-1` upward, each tagged with
  the use case it supports, for example `(traces to UC-1)`. Non functional requirements are
  `NFR-1` upward, each tagged with a category: Performance, Security, Availability,
  Usability, or Compliance.
- Business objectives are `BO-n`, assumptions `A-n`, constraints `C-n`, dependencies `D-n`,
  risks `R-n`, and success metrics `SM-n`.
- Requirements use the word "shall", and every requirement is written to be testable. Vague
  words are replaced with measurable statements.
- Every functional requirement traces to a use case. Section 10 holds the matrix, generated
  from the trace tags rather than maintained by hand.
- The document uses no em dashes and no en dashes.

## How this document was produced

The document was written with **Claude Code** acting as a requirements partner: drafting
each section from the business context, deriving requirements from the use case flows,
running consistency and traceability checks across the sections, and reporting gaps for a
human to decide. The judgement calls, the numbers that still need confirming, and the
approval of the result remain with the author and the stakeholders named in section 4.1.
