# 6. Functional Requirements

Each requirement below is derived from a use case in section 5, including its alternate and
exception flows, and states the use case it traces to. Requirements are grouped by the use
case they were derived from. A requirement that is genuinely shared traces to more than one
use case, and the traceability matrix in section 10 records every link.

"The system" means LeaveTrack. Available balance means the remaining balance defined in
FR-36. Where a requirement states a threshold, the value is stated so that the requirement
can be tested.

## 6.1 Request Leave

- **FR-1.** The system shall present to an employee only the leave types configured as
  available to that employee for the leave year containing the requested dates.
  (traces to UC-1, UC-5)
- **FR-2.** The system shall require a leave type, a start date, and an end date on every
  leave request, and shall not accept a submission with any of the three missing.
  (traces to UC-1)
- **FR-3.** The system shall calculate the day count of a leave request as the number of
  dates in the range excluding Saturdays, Sundays, and any date held in the public holiday
  calendar. (traces to UC-1)
- **FR-4.** The system shall display the calculated day count and the balance that would
  remain for the selected leave type if the request were approved, before the employee
  submits the request. (traces to UC-1, UC-3)
- **FR-5.** The system shall allow the employee to attach an optional note of up to 500
  characters to a leave request. (traces to UC-1)
- **FR-6.** The system shall reject a leave request whose end date is earlier than its start
  date, shall state that the range is invalid, and shall not create a request.
  (traces to UC-1)
- **FR-7.** The system shall reject a leave request whose calculated day count is zero and
  shall state that the range contains no working days. (traces to UC-1)
- **FR-8.** The system shall reject a leave request that exceeds the employee's available
  balance for the selected leave type, and shall display the days requested and the days
  available. (traces to UC-1)
- **FR-9.** The system shall prevent an employee from submitting a leave request whose dates
  overlap an existing approved or pending request for that employee, and shall identify the
  conflicting request by its dates and leave type. (traces to UC-1)
- **FR-10.** The system shall reject a leave request that breaks a request rule configured
  for the leave type, and shall state the rule broken and the configured value of that rule.
  (traces to UC-1, UC-5)
- **FR-11.** The system shall reject a leave request with a start date earlier than the
  current date, unless the leave type is configured to permit retrospective recording.
  (traces to UC-1, UC-5)
- **FR-12.** The system shall not create a leave request for an employee who has no manager
  recorded against them, shall tell the employee to contact HR, and shall raise a notice to
  the HR Administrator. (traces to UC-1)
- **FR-13.** The system shall record every submitted request with the status Pending, the
  identity of the submitting employee, and the date and time of submission.
  (traces to UC-1)
- **FR-14.** The system shall reserve the day count of a pending request against the
  employee's balance so that the same days cannot be committed to a second request, and
  shall not count reserved days as taken. (traces to UC-1, UC-3, UC-4)
- **FR-15.** The system shall notify the manager recorded against the employee within 5
  minutes of a request being submitted. (traces to UC-1)
- **FR-16.** Where a notification cannot be delivered, the system shall retain the request
  and its status unchanged, shall retry delivery at least 3 times within 24 hours, and shall
  record each failed attempt. (traces to UC-1, UC-2, UC-4)
- **FR-17.** The system shall display a submitted request in the employee's own request list
  with the status Pending immediately after submission. (traces to UC-1)

## 6.2 Approve or Reject Leave Request

- **FR-18.** The system shall present to a manager a queue containing every pending request
  submitted by an employee who reports to that manager, and no request submitted by any
  other employee. (traces to UC-2)
- **FR-19.** The system shall display with each pending request the requester, the leave
  type, the start and end dates, the day count, the balance that would remain if approved,
  the employee's note, and the team coverage for the requested dates.
  (traces to UC-2, UC-7)
- **FR-20.** The system shall permit only the manager recorded against the requester to
  approve or reject that request. (traces to UC-2)
- **FR-21.** The system shall deny access to a request opened by a user who is not the
  recorded manager of the requester, shall make no change to the request, and shall record
  the attempt with the identity of the user and the date and time. (traces to UC-2)
- **FR-22.** The system shall require a rejection reason of at least 10 characters before
  recording a decision of Rejected. (traces to UC-2)
- **FR-23.** The system shall revalidate the request against the available balance, existing
  requests, and the applicable policy rules at the moment of decision, before recording an
  approval. (traces to UC-2)
- **FR-24.** The system shall block an approval where the available balance is less than the
  day count of the request, shall state the shortfall in days, and shall leave the request
  with the status Pending. (traces to UC-2)
- **FR-25.** The system shall block an approval where the dates overlap an approved request
  for the same employee, shall identify the conflicting request, and shall leave the request
  with the status Pending. (traces to UC-2)
- **FR-26.** The system shall deduct the day count from the employee's balance for the leave
  type only when the status of a request becomes Approved. (traces to UC-2, UC-3)
- **FR-27.** The system shall release the reserved days of a request when its status becomes
  Rejected or Cancelled. (traces to UC-2, UC-4)
- **FR-28.** The system shall record every decision with the identity of the deciding
  manager, the decision, the rejection reason where the decision is Rejected, and the date
  and time of the decision. (traces to UC-2)
- **FR-29.** The system shall notify the employee of a decision within 5 minutes of it being
  recorded, and shall include the rejection reason where the decision is Rejected.
  (traces to UC-2)
- **FR-30.** The system shall record only the first decision submitted for a request, and
  shall refuse any later decision on that request while displaying the decision already
  recorded. (traces to UC-2)
- **FR-31.** The system shall display a warning to the manager where the number of the
  manager's direct reports with approved absence on any requested day reaches the coverage
  threshold configured for that team, and the warning shall not prevent a decision being
  recorded. (traces to UC-2, UC-7)
- **FR-32.** The system shall raise an escalation notice to the manager where a request has
  held the status Pending for more than 2 working days, and shall record the notice against
  the request. (traces to UC-2)
- **FR-33.** The system shall display a cancelled request with the status Cancelled and
  shall offer no approve or reject action for it. (traces to UC-2, UC-4)
- **FR-34.** The system shall remove a decided request from the manager's pending queue and
  shall retain it in the manager's request history. (traces to UC-2)

## 6.3 View Leave Balance

- **FR-35.** The system shall display, for each leave type the employee is entitled to, the
  entitlement, the days carried over, the days taken, the days approved and not yet taken,
  the days reserved against pending requests, the total of manual adjustments, and the
  remaining balance. (traces to UC-3)
- **FR-36.** The system shall calculate the remaining balance for a leave type as the
  entitlement, plus days carried over, plus or minus manual adjustments, minus days taken,
  minus days approved and not yet taken, minus days reserved against pending requests.
  (traces to UC-3)
- **FR-37.** The system shall display, for a selected leave type, each individual entry that
  produces the balance, with its date, the type of entry, and the request or adjustment it
  came from. (traces to UC-3)
- **FR-38.** The system shall display every manual adjustment as a separate entry showing
  the date, the reason recorded, and the HR Administrator who made it.
  (traces to UC-3, UC-5)
- **FR-39.** Where no entitlement is configured for the employee for the leave year being
  viewed, the system shall state that the entitlement is not yet available and shall not
  display a balance of zero. (traces to UC-3)
- **FR-40.** Where an entitlement is calculated in proportion to the employee's start date,
  the system shall display the calculated entitlement and the date from which it applies.
  (traces to UC-3, UC-5)
- **FR-41.** The system shall allow an employee to view their balance for a past or future
  leave year, and shall label a future leave year as provisional until its entitlement is
  confirmed. (traces to UC-3)
- **FR-42.** Where a balance cannot be calculated, the system shall state that the balance
  is unavailable and shall display no partial figure. (traces to UC-3)
- **FR-43.** The system shall permit an employee to view only their own leave balance.
  (traces to UC-3)

## 6.4 Cancel a Pending Leave Request

- **FR-44.** The system shall offer a cancel action only for a request that holds the status
  Pending and belongs to the signed in employee. (traces to UC-4)
- **FR-45.** The system shall require the employee to confirm a cancellation before it is
  recorded. (traces to UC-4)
- **FR-46.** The system shall set the status of a cancelled request to Cancelled and shall
  record the identity of the employee and the date and time of the cancellation.
  (traces to UC-4)
- **FR-47.** The system shall release the reserved days of a cancelled request back to the
  available balance, and shall deduct no days for that request. (traces to UC-4)
- **FR-48.** The system shall remove a cancelled request from the manager's pending queue
  and shall notify the manager within 5 minutes of the cancellation. (traces to UC-4)
- **FR-49.** The system shall refuse a cancellation for a request that holds the status
  Approved, and shall display the current status of the request. (traces to UC-4)
- **FR-50.** Where a decision is recorded before a cancellation is confirmed, the system
  shall refuse the cancellation and shall display the decision that was recorded.
  (traces to UC-4, UC-2)
- **FR-51.** Where a cancellation cannot be recorded, the system shall leave the request
  with the status Pending, shall state that the cancellation did not complete, and shall
  release no days. (traces to UC-4)

## 6.5 Configure Leave Policy and Entitlements

- **FR-52.** The system shall permit only an HR Administrator to create or amend leave
  types, entitlements, carry over rules, and request rules. (traces to UC-5)
- **FR-53.** The system shall allow a leave type to be configured with a name, whether it
  draws from an entitlement, whether it requires manager approval, and whether it may be
  recorded retrospectively. (traces to UC-5)
- **FR-54.** The system shall allow an entitlement to be set in days for a leave year, for
  all employees or for a named group of employees. (traces to UC-5)
- **FR-55.** The system shall allow carry over rules to be set for a leave type, covering
  the maximum number of days that may be carried into the next leave year and the date on
  which carried days expire. (traces to UC-5)
- **FR-56.** The system shall allow request rules to be set for a leave type, covering the
  minimum notice period in days and the maximum number of consecutive days that may be
  requested. (traces to UC-5)
- **FR-57.** The system shall require an effective date on every policy change.
  (traces to UC-5)
- **FR-58.** The system shall display, before a policy change is saved, the number of
  employees affected and the value that changes for them. (traces to UC-5)
- **FR-59.** The system shall apply a policy change to requests submitted on or after its
  effective date, and shall not recalculate a request that has already been decided.
  (traces to UC-5)
- **FR-60.** The system shall refuse to save a policy change that conflicts with another
  rule for the same leave type, and shall state the conflict. (traces to UC-5)
- **FR-61.** Where a reduced entitlement is lower than the days already approved for one or
  more employees, the system shall list those employees, shall require explicit
  confirmation before saving, and shall not revoke approved leave. (traces to UC-5)
- **FR-62.** The system shall require confirmation before saving a policy change whose
  effective date is earlier than the current date. (traces to UC-5)
- **FR-63.** The system shall prevent the deletion of a leave type against which any request
  is recorded, and shall allow that leave type to be deactivated so that its history remains
  readable and no new request can use it. (traces to UC-5)
- **FR-64.** The system shall refuse a save where the configuration has been changed by
  another HR Administrator since it was opened, and shall display the change recorded in the
  meantime. (traces to UC-5)
- **FR-65.** The system shall record every policy change with the identity of the HR
  Administrator, the date and time, the previous values, and the new values, and shall
  retain the previous version of the policy. (traces to UC-5)

## 6.6 Run Leave Reports

- **FR-66.** The system shall provide reports on leave taken, leave booked, remaining
  balances, and outstanding requests. (traces to UC-6)
- **FR-67.** The system shall allow a report to be filtered by leave year, date range, team
  or department, leave type, and individual employee. (traces to UC-6)
- **FR-68.** The system shall display with every report the parameters used to produce it
  and the date and time it was produced. (traces to UC-6)
- **FR-69.** Where no records match the parameters, the system shall return an empty result,
  shall restate the parameters used, and shall not present the result as an error.
  (traces to UC-6)
- **FR-70.** The system shall display report results in pages, and an export shall contain
  the complete result set for the parameters used rather than the page displayed.
  (traces to UC-6)
- **FR-71.** The system shall export report results in a comma separated values file that
  opens in standard spreadsheet software. (traces to UC-6)
- **FR-72.** Where an export cannot be produced, the system shall state that the export
  failed, shall offer a retry, and shall not provide a partial file. (traces to UC-6)
- **FR-73.** The system shall refuse a report request that covers data the requester is not
  permitted to see, shall produce no report, and shall record the attempt.
  (traces to UC-6)
- **FR-74.** The system shall record every report run with the identity of the person who
  ran it, the report selected, the parameters used, and the date and time.
  (traces to UC-6)

## 6.7 View Team Coverage

- **FR-75.** The system shall display, for a selected date range, each direct report of the
  manager together with their approved absence and their pending requests, shown so that
  approved absence and pending requests can be told apart. (traces to UC-7)
- **FR-76.** The system shall display the number of the manager's direct reports who are
  absent on each day of the selected range. (traces to UC-7)
- **FR-77.** The system shall mark Saturdays, Sundays, and dates held in the public holiday
  calendar as non working days in the coverage view. (traces to UC-7)
- **FR-78.** The system shall default the coverage date range to the dates of the request
  when the coverage view is opened from a pending request. (traces to UC-7, UC-2)
- **FR-79.** The system shall require a date range of no more than one leave year in the
  coverage view, and shall ask the manager to narrow a longer range. (traces to UC-7)
- **FR-80.** Where no direct report is absent in the selected range, the system shall state
  that no team member is absent across those dates. (traces to UC-7)
- **FR-81.** Where the manager has no direct report recorded against them, the system shall
  state that no team is recorded and shall display no coverage. (traces to UC-7)
- **FR-82.** Where the employee data that defines the team cannot be confirmed as current,
  the system shall display a warning that the coverage shown may be incomplete.
  (traces to UC-7)
- **FR-83.** The system shall restrict the coverage view to the direct reports of the
  signed in manager. (traces to UC-7)

## 6.8 Requirements Shared Across Use Cases

- **FR-84.** The system shall require a user to be authenticated before any leave data is
  displayed or any leave record is created or changed.
  (traces to UC-1, UC-2, UC-3, UC-4, UC-5, UC-6, UC-7)
- **FR-85.** The system shall support the roles Employee, Manager, and HR Administrator, and
  shall permit each function only to the role named in the requirement for that function.
  (traces to UC-1, UC-2, UC-3, UC-4, UC-5, UC-6, UC-7)
- **FR-86.** The system shall hold every leave request in exactly one of the statuses
  Pending, Approved, Rejected, or Cancelled at all times.
  (traces to UC-1, UC-2, UC-4)
- **FR-87.** The system shall record an audit entry for every change of request status,
  showing the identity of the person who made the change, the status before and after, and
  the date and time, and shall retain that entry for at least 7 leave years.
  (traces to UC-1, UC-2, UC-4)
- **FR-88.** The system shall record and display every date and time in a single timezone
  stated to the user. (traces to UC-1, UC-2, UC-4, UC-5, UC-6)
