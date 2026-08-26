# 8. Assumptions, Constraints, and Dependencies

An assumption is something this document treats as true without proof. A constraint is a
limit the project must work within. A dependency is something outside the project that
LeaveTrack relies on. Each item states, in one line, what it costs Meridian if the
assumption turns out to be false or the dependency is not available.

Every item below should be given a named owner and a date for confirmation before this
document is baselined. Items marked open rest on a decision Meridian has not yet taken.

## 8.1 Assumptions

- **A-1.** Every employee has a company email account, or another notification address the
  system can reach.
  *If false:* notifications in FR-15, FR-29, and FR-48 reach nobody, requests sit unseen,
  and BO-1 and BO-2 cannot be met.
- **A-2.** Every employee has exactly one line manager recorded against them.
  *If false:* requests cannot be routed under FR-12, and team coverage under UC-7 shows an
  incomplete picture.
- **A-3.** Every employee can reach a web browser during working time, on a company or a
  personal device.
  *If false:* some employees cannot self serve, and HR must record leave on their behalf,
  which no use case in section 5 provides.
- **A-4.** HR will supply the current leave policy, entitlements, and carry over rules in
  time to configure the system before go live.
  *If false:* UC-5 cannot be completed, and the system launches with no rules to enforce.
- **A-5.** HR will supply an opening balance for every employee at go live.
  *If false:* balances are wrong from day one, and BO-3 fails at the moment the system is
  meant to become the single source of truth.
- **A-6.** One public holiday calendar applies to all employees. **Open.**
  *If false:* day counts under FR-3 are wrong for any employee at a site with different
  holidays.
- **A-7.** Leave is booked and tracked in whole days only. **Open.**
  *If false:* every day count and balance requirement in section 6 has to be restated, and
  employees cannot book a half day.
- **A-8.** All employees work Monday to Friday. **Open.**
  *If false:* FR-3 counts the wrong number of days for part time employees, and their
  balances are wrong.
- **A-9.** One leave year applies to all employees, with the same start and end date.
  *If false:* entitlement, carry over, and the year end process in UC-5 have to run more
  than once and per group.
- **A-10.** Managers will act on a request once notified, within the time BO-1 targets.
  *If false:* the system meets its requirements while turnaround stays slow, because
  LeaveTrack can notify and escalate but cannot decide.
- **A-11.** The employee population stays at approximately 500 and does not exceed 700.
  *If false:* the load figures behind NFR-1 to NFR-10 no longer hold and have to be
  retested.
- **A-12.** Sickness absence will be recorded by the employee or their manager rather than
  by HR on their behalf. **Open.**
  *If false:* a use case for recording leave on behalf of an employee is needed, and it is
  not in section 5.
- **A-13.** Meridian's existing privacy notice and lawful basis already cover the leave data
  LeaveTrack will hold.
  *If false:* the assessment in NFR-50 may not be signed, which stops go live.

## 8.2 Constraints

- **C-1.** The first release is delivered as a web application only, with no native mobile
  application, as stated in section 3.2.
  *Why it matters:* mobile users are served by the browser, so NFR-40 becomes the only
  protection for anyone booking leave from a phone.
- **C-2.** LeaveTrack must authenticate through Meridian's existing single sign on and hold
  no password store of its own, as stated in NFR-20.
  *Why it matters:* the project cannot choose its own authentication, and a gap in the
  provider becomes a gap in LeaveTrack.
- **C-3.** LeaveTrack must be live before the next leave year begins.
  *Why it matters:* a launch part way through a leave year means loading part used balances
  by hand for 500 employees, which is the error prone work the project exists to remove.
- **C-4.** The IT and Security team must approve the solution before go live, including the
  penetration test in NFR-31.
  *Why it matters:* the launch date depends on a review the project does not control, so
  the review has to be booked early.
- **C-5.** The Compliance Officer must sign the data protection impact assessment in NFR-50
  before go live.
  *Why it matters:* the same sequencing risk as C-4, on a different approver.
- **C-6.** No integration with payroll is built, as stated in section 3.2.
  *Why it matters:* leave data reaches payroll by a manual step that the payroll team must
  agree and own.
- **C-7.** Leave history held in the current spreadsheets is not migrated in bulk, as stated
  in section 3.2.
  *Why it matters:* questions about leave taken before go live can only be answered from the
  old spreadsheets, which must therefore be kept and remain readable.
- **C-8.** LeaveTrack is not the system of record for employee data, and consumes it without
  editing it, as stated in section 3.2.
  *Why it matters:* a wrong manager or a missing employee can only be fixed in the source
  system, not in LeaveTrack.
- **C-9.** The first release is delivered in English only, as stated in NFR-41.
  *Why it matters:* it sets a limit that has to be revisited if Meridian adds a site where
  English is not the working language.
- **C-10.** Conformance to WCAG 2.1 level AA is mandatory, as stated in NFR-33.
  *Why it matters:* it constrains interface design from the start, and is far more expensive
  to add after the interface is built.
- **C-11.** Leave records must be retained for at least 7 leave years, as stated in NFR-42.
  *Why it matters:* records cannot be deleted on request, and storage and cost must allow
  for seven years of history.
- **C-12.** The project is funded to an agreed budget approved by the Finance Director.
  *Why it matters:* any change to the scope in section 3 needs re-approval before it can be
  built.

## 8.3 Dependencies

- **D-1.** The HR system of record, for the employee list, the reporting line, and joiners,
  leavers, and manager changes.
  *If unavailable:* LeaveTrack has no user population, cannot route a request under FR-12,
  and cannot show coverage under FR-75.
- **D-2.** The corporate single sign on provider.
  *If unavailable:* nobody can sign in, so the whole system is unusable rather than
  degraded.
- **D-3.** The email or notification service.
  *If unavailable:* requests still reach the manager's queue, but nobody is told, so
  decisions wait until a manager happens to look.
- **D-4.** The hosting platform and the team that runs it.
  *If unavailable:* the availability figures in NFR-11 to NFR-15 cannot be committed to,
  because no one owns the service they describe.
- **D-5.** The backup and restore service behind NFR-16 and NFR-17.
  *If unavailable:* the 4 hour recovery and 1 hour data loss limits in NFR-15 cannot be met.
- **D-6.** HR Administrator time to configure leave types, entitlements, and carry over
  rules before go live, and to run the year end.
  *If unavailable:* the system launches unconfigured, and no employee can submit a valid
  request.
- **D-7.** A source for the public holiday calendar, supplied and maintained by HR.
  *If unavailable:* FR-3 counts public holidays as leave, and employees are charged days
  they did not take.
- **D-8.** IT and Security team time for the design review and the penetration test in
  NFR-31.
  *If unavailable:* go live is blocked by C-4 regardless of whether the software is ready.
- **D-9.** Compliance Officer time for the data inventory in NFR-44 and the assessment in
  NFR-50.
  *If unavailable:* go live is blocked by C-5, and NFR-44 cannot be tested because there is
  nothing to test against.
- **D-10.** A payroll process, owned by the payroll team, to take leave data out of
  LeaveTrack manually.
  *If unavailable:* unpaid and statutory absence does not reach payroll, and employees are
  paid incorrectly, which is the most visible failure available to this project.
- **D-11.** Employee and manager time for the usability test in NFR-37 and for acceptance
  testing.
  *If unavailable:* NFR-37 cannot be evidenced, and the first real test of the system is go
  live itself.
- **D-12.** A test environment holding representative data for at least 500 employees.
  *If unavailable:* the performance figures in NFR-1 to NFR-10 cannot be measured before go
  live.

## 8.4 Items Awaiting a Decision

The assumptions marked open above, A-6, A-7, A-8, and A-12, exist because a decision has
not been taken. Each one changes the requirements in section 6 rather than only the wording
of this section, so each should be settled before section 6 is baselined. Two further
decisions have the same effect and are recorded here so they are not lost: whether approved
leave may be cancelled or shortened, which section 3.1 currently excludes, and what happens
to a pending request when the deciding manager is unavailable, which FR-32 escalates back
to the same manager.
