# 10. Traceability Matrix

This matrix is built from the trace tags recorded in section 6. Nothing in it is
inferred. A requirement that traces to more than one use case appears against every
use case it names, so the totals in table 10.1 add up to more than the number of
requirements.

The matrix reads in both directions. Table 10.1 answers the question of which
requirements deliver a use case. Table 10.2 answers the question of why a given
requirement exists.

## 10.1 Use Cases to Functional Requirements

| Use Case ID | Use Case Name | Functional Requirements | Count |
| --- | --- | --- | --- |
| UC-1 | Request Leave | FR-1, FR-2, FR-3, FR-4, FR-5, FR-6, FR-7, FR-8, FR-9, FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-16, FR-17, FR-84, FR-85, FR-86, FR-87, FR-88 | 22 |
| UC-2 | Approve or Reject Leave Request | FR-16, FR-18, FR-19, FR-20, FR-21, FR-22, FR-23, FR-24, FR-25, FR-26, FR-27, FR-28, FR-29, FR-30, FR-31, FR-32, FR-33, FR-34, FR-50, FR-78, FR-84, FR-85, FR-86, FR-87, FR-88 | 25 |
| UC-3 | View Leave Balance | FR-4, FR-14, FR-26, FR-35, FR-36, FR-37, FR-38, FR-39, FR-40, FR-41, FR-42, FR-43, FR-84, FR-85 | 14 |
| UC-4 | Cancel a Pending Leave Request | FR-14, FR-16, FR-27, FR-33, FR-44, FR-45, FR-46, FR-47, FR-48, FR-49, FR-50, FR-51, FR-84, FR-85, FR-86, FR-87, FR-88 | 17 |
| UC-5 | Configure Leave Policy and Entitlements | FR-1, FR-10, FR-11, FR-38, FR-40, FR-52, FR-53, FR-54, FR-55, FR-56, FR-57, FR-58, FR-59, FR-60, FR-61, FR-62, FR-63, FR-64, FR-65, FR-84, FR-85, FR-88 | 22 |
| UC-6 | Run Leave Reports | FR-66, FR-67, FR-68, FR-69, FR-70, FR-71, FR-72, FR-73, FR-74, FR-84, FR-85, FR-88 | 12 |
| UC-7 | View Team Coverage | FR-19, FR-31, FR-75, FR-76, FR-77, FR-78, FR-79, FR-80, FR-81, FR-82, FR-83, FR-84, FR-85 | 13 |

## 10.2 Functional Requirements to Use Cases

| Functional Requirement | Traces to |
| --- | --- |
| FR-1 | UC-1, UC-5 |
| FR-2 | UC-1 |
| FR-3 | UC-1 |
| FR-4 | UC-1, UC-3 |
| FR-5 | UC-1 |
| FR-6 | UC-1 |
| FR-7 | UC-1 |
| FR-8 | UC-1 |
| FR-9 | UC-1 |
| FR-10 | UC-1, UC-5 |
| FR-11 | UC-1, UC-5 |
| FR-12 | UC-1 |
| FR-13 | UC-1 |
| FR-14 | UC-1, UC-3, UC-4 |
| FR-15 | UC-1 |
| FR-16 | UC-1, UC-2, UC-4 |
| FR-17 | UC-1 |
| FR-18 | UC-2 |
| FR-19 | UC-2, UC-7 |
| FR-20 | UC-2 |
| FR-21 | UC-2 |
| FR-22 | UC-2 |
| FR-23 | UC-2 |
| FR-24 | UC-2 |
| FR-25 | UC-2 |
| FR-26 | UC-2, UC-3 |
| FR-27 | UC-2, UC-4 |
| FR-28 | UC-2 |
| FR-29 | UC-2 |
| FR-30 | UC-2 |
| FR-31 | UC-2, UC-7 |
| FR-32 | UC-2 |
| FR-33 | UC-2, UC-4 |
| FR-34 | UC-2 |
| FR-35 | UC-3 |
| FR-36 | UC-3 |
| FR-37 | UC-3 |
| FR-38 | UC-3, UC-5 |
| FR-39 | UC-3 |
| FR-40 | UC-3, UC-5 |
| FR-41 | UC-3 |
| FR-42 | UC-3 |
| FR-43 | UC-3 |
| FR-44 | UC-4 |
| FR-45 | UC-4 |
| FR-46 | UC-4 |
| FR-47 | UC-4 |
| FR-48 | UC-4 |
| FR-49 | UC-4 |
| FR-50 | UC-2, UC-4 |
| FR-51 | UC-4 |
| FR-52 | UC-5 |
| FR-53 | UC-5 |
| FR-54 | UC-5 |
| FR-55 | UC-5 |
| FR-56 | UC-5 |
| FR-57 | UC-5 |
| FR-58 | UC-5 |
| FR-59 | UC-5 |
| FR-60 | UC-5 |
| FR-61 | UC-5 |
| FR-62 | UC-5 |
| FR-63 | UC-5 |
| FR-64 | UC-5 |
| FR-65 | UC-5 |
| FR-66 | UC-6 |
| FR-67 | UC-6 |
| FR-68 | UC-6 |
| FR-69 | UC-6 |
| FR-70 | UC-6 |
| FR-71 | UC-6 |
| FR-72 | UC-6 |
| FR-73 | UC-6 |
| FR-74 | UC-6 |
| FR-75 | UC-7 |
| FR-76 | UC-7 |
| FR-77 | UC-7 |
| FR-78 | UC-2, UC-7 |
| FR-79 | UC-7 |
| FR-80 | UC-7 |
| FR-81 | UC-7 |
| FR-82 | UC-7 |
| FR-83 | UC-7 |
| FR-84 | UC-1, UC-2, UC-3, UC-4, UC-5, UC-6, UC-7 |
| FR-85 | UC-1, UC-2, UC-3, UC-4, UC-5, UC-6, UC-7 |
| FR-86 | UC-1, UC-2, UC-4 |
| FR-87 | UC-1, UC-2, UC-4 |
| FR-88 | UC-1, UC-2, UC-4, UC-5, UC-6 |

## 10.3 Coverage Summary

- Use cases defined in section 5: 7, from UC-1 to UC-7.
- Functional requirements defined in section 6: 88, from FR-1 to FR-88.
- Requirements with no trace tag: none.
- Use cases with no requirement tracing to them: none.
- Requirements tracing to more than one use case: 20, being FR-1, FR-4, FR-10, FR-11, FR-14, FR-16, FR-19, FR-26, FR-27, FR-31, FR-33, FR-38, FR-40, FR-50, FR-78, FR-84, FR-85, FR-86, FR-87, FR-88.

Every requirement in section 6 traces to at least one use case, and every use case in
section 5 is delivered by at least one requirement, so the two sections are
consistent with each other as they stand today. This matrix must be rebuilt whenever
a requirement or a use case is added, removed, or renumbered.
