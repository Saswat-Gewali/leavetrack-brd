# 5. Use Cases

Each use case describes one goal from section 4.2 and the interaction that achieves it.
Functional requirements in section 6 trace back to the use case IDs used here.

A leave request holds one of four statuses at all times: Pending, Approved, Rejected, or
Cancelled. In the flows below, an alternate or exception flow is numbered against the main
flow step at which it occurs, so flow 7a is a variation of main flow step 7.

## UC-1 Request Leave

**ID:** UC-1
**Name:** Request Leave
**Primary Actor:** Employee
**Goal:** Book an absence for a date range and a leave type, and send it to my manager for
a decision.

**Preconditions**

1. The Employee is signed in to LeaveTrack.
2. The Employee has an active employee record with a manager recorded against it.
3. At least one leave type with an entitlement is configured for the leave year requested.

**Main Success Flow**

1. The Employee opens the new leave request form.
2. The Employee selects a leave type from the types available to them.
3. The Employee selects a start date and an end date.
4. LeaveTrack calculates the number of days the request will consume, excluding weekends
   and public holidays.
5. LeaveTrack displays the day count and the balance that would remain if the request were
   approved.
6. The Employee adds an optional note and submits the request.
7. LeaveTrack validates the request against the remaining balance, existing requests, and
   the policy rules configured in UC-5.
8. LeaveTrack records the request with status Pending, and stamps it with the submitter and
   the submission time.
9. LeaveTrack reserves the requested days against the balance so that the same days cannot
   be committed twice, without deducting them.
10. LeaveTrack notifies the Manager that a request is waiting for a decision.
11. LeaveTrack confirms the submission and shows the request as Pending in the Employee's
    request list.

**Alternate and Exception Flows**

- **3a. End date before start date.** LeaveTrack rejects the range and asks the Employee to
  correct it. No request is created.
- **4a. Range contains no working days.** The whole range falls on weekends or public
  holidays, so the day count is zero. LeaveTrack states this and does not allow submission.
- **7a. Insufficient balance.** The day count exceeds the remaining balance for that leave
  type. LeaveTrack rejects the submission, states the days requested and the days
  remaining, and returns the Employee to the form to shorten the request or choose another
  leave type. No request is created.
- **7b. Overlapping dates.** The range overlaps a Pending or Approved request already held
  for that Employee. LeaveTrack rejects the submission and identifies the conflicting
  request. No request is created.
- **7c. Request outside policy.** The request breaks a rule configured in UC-5, for example
  a minimum notice period or a maximum number of consecutive days. LeaveTrack rejects the
  submission and states the rule that was broken. No request is created.
- **7d. Start date in the past.** LeaveTrack rejects the submission unless the leave type is
  configured to allow retrospective recording, in which case the flow continues at step 8.
- **8a. No manager recorded.** The Employee has no manager on their record, so the request
  cannot be routed. LeaveTrack does not create the request, tells the Employee to contact
  HR, and raises a notice to the HR Administrator.
- **10a. Notification not delivered.** The request remains Pending and visible in the
  Manager's queue. LeaveTrack records the failure and retries. Submission is not reversed.

**Postcondition**

A request exists with status Pending, visible to the Employee and to their Manager, with
its days reserved and not yet deducted, and an audit entry recording who submitted it and
when. On any exception flow above, no request is created and no balance is affected.

## UC-2 Approve or Reject Leave Request

**ID:** UC-2
**Name:** Approve or Reject Leave Request
**Primary Actor:** Manager
**Goal:** Decide a leave request from a member of my team, knowing the effect on the
team's coverage.

**Preconditions**

1. The Manager is signed in to LeaveTrack.
2. At least one request with status Pending exists from an Employee who reports to this
   Manager.

**Main Success Flow**

1. The Manager opens the queue of requests waiting for their decision.
2. The Manager selects a request.
3. LeaveTrack shows the requester, the leave type, the dates, the day count, the balance
   that would remain if approved, the Employee's note, and the team coverage for those
   dates as described in UC-7.
4. The Manager selects Approve.
5. LeaveTrack revalidates the request against the balance, existing requests, and policy at
   the moment of decision.
6. LeaveTrack sets the status to Approved and stamps it with the deciding Manager and the
   decision time.
7. LeaveTrack deducts the day count from the Employee's balance for that leave type.
8. LeaveTrack notifies the Employee of the decision.
9. LeaveTrack removes the request from the queue and keeps it in the Manager's history.

**Alternate and Exception Flows**

- **4a. Manager rejects the request.** The Manager selects Reject and records a reason,
  which is required. LeaveTrack sets the status to Rejected, releases the reserved days, and
  notifies the Employee with the reason. No days are deducted.
- **1a. Decision attempted by the wrong manager.** A Manager who is not the recorded manager
  of the requester does not see the request in their queue. If they reach it by a direct
  link, LeaveTrack denies access, makes no change, and records the attempt.
- **2a. Request already cancelled.** The Employee cancelled the request under UC-4 before
  the Manager opened it. LeaveTrack shows the status as Cancelled and offers no decision.
- **3a. Coverage below the configured threshold.** The number of team members already absent
  on any requested day reaches the threshold configured for that team. LeaveTrack shows a
  warning alongside the request. The warning is advisory and does not block the decision.
- **5a. Balance no longer sufficient.** The balance changed after submission, through an HR
  adjustment or another approval. LeaveTrack blocks the approval, states the shortfall, and
  leaves the request Pending for the Manager to reject or refer to HR.
- **5b. Dates now overlap an approved request.** LeaveTrack blocks the approval, identifies
  the conflicting request, and leaves this request Pending.
- **6a. Two decisions at the same time.** Where two decisions are submitted for one request,
  the first recorded decision stands. LeaveTrack tells the second decider the request is
  already decided and shows the recorded decision.
- **9a. No decision within two working days.** LeaveTrack raises an escalation notice to the
  Manager. The request stays Pending and the notice is recorded against it.

**Postcondition**

The request holds status Approved or Rejected, with the deciding Manager, the decision
time, and any rejection reason recorded. Days are deducted from the balance on approval
only, and reserved days are released on rejection.

## UC-3 View Leave Balance

**ID:** UC-3
**Name:** View Leave Balance
**Primary Actor:** Employee
**Goal:** See how many days of each leave type I have left, and understand how that figure
was reached.

**Preconditions**

1. The Employee is signed in to LeaveTrack.
2. An entitlement is configured for the Employee for the leave year being viewed.

**Main Success Flow**

1. The Employee opens the leave balance view.
2. LeaveTrack lists each leave type the Employee is entitled to for the current leave year.
3. For each leave type, LeaveTrack shows the entitlement, days carried over, days taken,
   days approved but not yet taken, days reserved against pending requests, any manual
   adjustments, and the remaining balance.
4. The Employee selects a leave type to see the individual entries that produce the
   balance, each with its date and source.

**Alternate and Exception Flows**

- **2a. No entitlement configured.** The leave year has no entitlement configured for this
  Employee. LeaveTrack states that the entitlement is not yet available and directs the
  Employee to HR, rather than showing a balance of zero.
- **2b. Employee joined during the leave year.** Where entitlement is calculated in
  proportion to the start date, LeaveTrack shows the calculated figure and the date it runs
  from.
- **3a. Balance includes a manual adjustment.** The adjustment is listed as its own entry
  with its date and the reason recorded by the HR Administrator under UC-5.
- **1a. Employee views another leave year.** The Employee selects a past or future leave
  year. A future year is labelled provisional until its entitlement is confirmed.
- **3b. Balance cannot be calculated.** Where a figure cannot be produced, LeaveTrack states
  that the balance is unavailable and shows no partial figure, so that an incomplete number
  is never mistaken for the balance.

**Postcondition**

No leave data is changed. The Employee has seen the balance held by the system, which is
the single source of truth for the organisation.

## UC-4 Cancel a Pending Leave Request

**ID:** UC-4
**Name:** Cancel a Pending Leave Request
**Primary Actor:** Employee
**Goal:** Withdraw a request I no longer need, before it has been decided.

**Preconditions**

1. The Employee is signed in to LeaveTrack.
2. The Employee holds a request with status Pending.

**Main Success Flow**

1. The Employee opens their list of requests.
2. The Employee selects a request with status Pending.
3. The Employee selects Cancel.
4. LeaveTrack asks the Employee to confirm.
5. The Employee confirms.
6. LeaveTrack sets the status to Cancelled and stamps it with the Employee and the time.
7. LeaveTrack releases the reserved days back to the available balance.
8. LeaveTrack removes the request from the Manager's queue and notifies the Manager.

**Alternate and Exception Flows**

- **2a. Request is already approved.** Approved leave cannot be cancelled in this release.
  LeaveTrack shows the status as Approved and directs the Employee to their Manager or HR.
- **3a. Manager decides while the Employee is cancelling.** The decision recorded first
  stands. LeaveTrack tells the Employee the request has been decided and shows the decision.
- **5a. Employee does not confirm.** The request stays Pending and nothing is changed.
- **6a. Cancellation cannot be recorded.** LeaveTrack leaves the request Pending, states
  that the cancellation did not complete, and releases no days.

**Postcondition**

The request holds status Cancelled, its reserved days are available again, no days have
been deducted, and an audit entry records who cancelled it and when.

## UC-5 Configure Leave Policy and Entitlements

**ID:** UC-5
**Name:** Configure Leave Policy and Entitlements
**Primary Actor:** HR Administrator
**Goal:** Set the leave types, entitlements, and rules that LeaveTrack applies, so that
policy is enforced by the system rather than by hand.

**Preconditions**

1. The HR Administrator is signed in to LeaveTrack.
2. The leave year the change applies to is defined.

**Main Success Flow**

1. The HR Administrator opens leave policy configuration.
2. The HR Administrator creates a leave type, or selects an existing one, and sets whether
   it draws from an entitlement, whether it requires approval, and whether it may be
   recorded retrospectively.
3. The HR Administrator sets the entitlement in days for the leave year, for all employees
   or for a named group.
4. The HR Administrator sets the carry over rules, covering the maximum days that may be
   carried into the next leave year and the date carried days expire.
5. The HR Administrator sets the request rules for the leave type, for example a minimum
   notice period and a maximum number of consecutive days.
6. The HR Administrator sets the date the change takes effect.
7. LeaveTrack shows how many employees the change affects and what changes for them.
8. The HR Administrator confirms and saves.
9. LeaveTrack records the change with the HR Administrator, the time, and the previous
   values, and applies the new rules to requests submitted on or after the effective date.

**Alternate and Exception Flows**

- **2a. Leave type is no longer used.** A leave type that holds history cannot be deleted.
  The HR Administrator deactivates it instead, so that past records stay readable and no new
  request can use it.
- **3a. Reduced entitlement conflicts with approved leave.** The new entitlement is lower
  than the days already approved for some employees. LeaveTrack lists those employees and
  requires explicit confirmation. Approved leave is not revoked, and the affected balances
  are flagged for correction by a balance adjustment.
- **5a. Rules conflict.** A rule contradicts another rule, for example carry over days
  greater than the entitlement. LeaveTrack rejects the save and states the conflict.
- **6a. Effective date in the past.** LeaveTrack requires confirmation and does not
  recalculate requests that have already been decided.
- **8a. Another HR Administrator saved first.** LeaveTrack blocks the save, shows the change
  recorded in the meantime, and asks the HR Administrator to review before saving again.

**Postcondition**

The policy is in force from its effective date, the previous version is retained, and the
change is attributable to the HR Administrator who made it.

## UC-6 Run Leave Reports

**ID:** UC-6
**Name:** Run Leave Reports
**Primary Actor:** HR Administrator
**Goal:** Produce leave information for the organisation, and take it out of LeaveTrack for
use elsewhere.

**Preconditions**

1. The HR Administrator is signed in to LeaveTrack.

**Main Success Flow**

1. The HR Administrator opens reporting.
2. The HR Administrator selects a report: leave taken, leave booked, remaining balances, or
   outstanding requests.
3. The HR Administrator sets the parameters, which may include the leave year, a date
   range, a team or department, a leave type, and an individual employee.
4. The HR Administrator runs the report.
5. LeaveTrack displays the results with the parameters used and the time the report was
   produced.
6. The HR Administrator exports the results to a file.
7. LeaveTrack records who ran which report, with which parameters, and when.

**Alternate and Exception Flows**

- **4a. No records match.** LeaveTrack returns an empty result, restates the parameters, and
  makes clear that the report ran successfully and found nothing.
- **5a. Large result set.** LeaveTrack displays the results in pages. The export contains
  the full result set, not only the displayed page.
- **6a. Export cannot be produced.** LeaveTrack states that the export failed and offers a
  retry. No partial file is provided.
- **3a. Parameters reach data outside the actor's permission.** LeaveTrack denies the
  request, produces no report, and records the attempt.

**Postcondition**

No leave data is changed. A report has been produced and, where exported, a file exists
outside LeaveTrack. The report run is recorded for audit.

## UC-7 View Team Coverage

**ID:** UC-7
**Name:** View Team Coverage
**Primary Actor:** Manager
**Goal:** See who in my team is already absent across a set of dates, so that I decide
requests knowing whether the team is covered.

**Preconditions**

1. The Manager is signed in to LeaveTrack.
2. The Manager has at least one direct report recorded against them.

**Main Success Flow**

1. The Manager opens the team coverage view, or opens a pending request under UC-2.
2. The Manager selects a date range. When the view is opened from a request, the range
   defaults to the dates of that request.
3. LeaveTrack shows each direct report across the range, with approved absence and pending
   requests shown distinctly from one another.
4. LeaveTrack shows the number of team members absent on each day, and marks weekends and
   public holidays as non working days.
5. The Manager reads the coverage and, where the view was opened from a request, returns to
   the decision in UC-2.

**Alternate and Exception Flows**

- **2a. Range longer than one leave year.** LeaveTrack asks the Manager to narrow the range
  before showing coverage.
- **3a. No absence in the range.** LeaveTrack states that no team member is absent across
  those dates.
- **2b. Manager has no direct reports.** LeaveTrack states that no team is recorded against
  the Manager and shows no coverage.
- **3b. Team list may be incomplete.** Where the employee data that defines the team cannot
  be confirmed as current, LeaveTrack shows a warning that coverage may be incomplete, so
  that a decision is not made on a partial team.

**Postcondition**

No leave data is changed. The Manager has seen team coverage for the range, at the point
where a decision is made.
