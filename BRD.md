# LeaveTrack Business Requirements Document

**Employee Leave Management System for Meridian Corp**

| | |
| --- | --- |
| Document | Business Requirements Document |
| System | LeaveTrack |
| Organisation | Meridian Corp, approximately 500 employees |
| Version | 0.1 |
| Date | 2026-08-26 |
| Status | Draft, not baselined |
| Author | Saswat Gewali |
| Sponsor | HR Director |

This document states what the business needs from LeaveTrack and why. It contains no
application design and no database design. Section 0.4 records the approvals required
before it is baselined, and section 8.4 lists the decisions still open.

## Contents

- [0. Document Control](#0-document-control)
- [1. Executive Summary](#1-executive-summary)
- [2. Business Objectives](#2-business-objectives)
- [3. Scope](#3-scope)
- [4. Stakeholders and Actors](#4-stakeholders-and-actors)
- [5. Use Cases](#5-use-cases)
- [6. Functional Requirements](#6-functional-requirements)
- [7. Non Functional Requirements](#7-non-functional-requirements)
- [8. Assumptions, Constraints, and Dependencies](#8-assumptions-constraints-and-dependencies)
- [9. Risks and Success Metrics](#9-risks-and-success-metrics)
- [10. Traceability Matrix](#10-traceability-matrix)
- [11. Glossary](#11-glossary)

## 0. Document Control

### 0.1 Document Purpose

This document states the business requirements for LeaveTrack, the Employee Leave
Management System proposed for Meridian Corp. It describes what the business needs and why.
It does not specify a technical design, and it contains no application or database design.

### 0.2 Version History

| Version | Date | Author | Summary of change |
| --- | --- | --- | --- |
| 0.1 | 2026-08-26 | Saswat Gewali | First draft. Sections 1 to 10 drafted from the business context supplied by HR. Open decisions recorded in section 8.4. |

### 0.3 Status

This document is a draft. It is not baselined, and the requirements in sections 6 and 7 may
change until the open items in section 8.4 are decided and the approvals in section 0.4 are
given.

### 0.4 Approvals

The document is baselined when every approver below has signed. No approval has yet been
sought.

| Role | Name | Approval | Date |
| --- | --- | --- | --- |
| HR Director, project sponsor | To be confirmed | Pending | |
| Finance Director | To be confirmed | Pending | |
| IT and Security lead | To be confirmed | Pending | |
| Compliance Officer | To be confirmed | Pending | |
| HR Administrator, process owner | To be confirmed | Pending | |

### 0.5 Distribution

This document is issued to the stakeholders listed in section 4.1, and to the delivery team
appointed to build LeaveTrack.

### 0.6 Change Control

Once this document is baselined, a change to the scope in section 3, to a requirement in
section 6 or 7, or to the go live date in constraint C-3, requires the agreement of the HR
Director as sponsor. A change that alters cost also requires the agreement of the Finance
Director. Every accepted change is recorded as a new version in section 0.2, and the
traceability matrix in section 10 is regenerated.

### 0.7 Related Documents

The following are referred to by this document and are held outside it: Meridian Corp's
leave policy, the privacy notice and data inventory held by the Compliance Officer, and the
security standards held by the IT and Security team.

## 1. Executive Summary

LeaveTrack is a proposed Employee Leave Management System for Meridian Corp, a company of
approximately 500 employees. It replaces the spreadsheets and email threads that Meridian
uses today to record and approve employee leave.

The current process is unreliable. Requests sent by email are missed or forgotten, so
employees are left waiting and managers approve absence after it has already started.
Leave balances held in spreadsheets are edited by hand, so employees and HR frequently
disagree on how much leave remains. Managers cannot see who else in their team is already
booked off, so they approve requests without knowing whether the team will be covered.

LeaveTrack gives Meridian one system for all three activities. Employees submit requests,
see their current balance, track request status, and cancel requests that are still
pending. Managers review their team's requests in a single queue and view team coverage
before they decide. HR Administrators configure leave policies and entitlements, maintain
the public holiday calendar, adjust balances, and run reports.

The value to Meridian is faster decisions, leave balances that are calculated rather than
disputed, coverage visibility before absence is approved, and a complete audit record of
every request and decision.

## 2. Business Objectives

### 2.1 Business Problem

Meridian Corp manages employee leave using spreadsheets and email. There is no single
system of record, and this creates three recurring problems.

**Requests get lost.** An employee emails a leave request to their manager. If the manager
is travelling, on leave themselves, or simply working through a full inbox, the request is
not actioned. There is no queue, no reminder, and no status the employee can check, so the
employee has to chase the request by email or in person. Some absence is taken before it
has been formally approved, and some approvals are given verbally and never recorded.

**Leave balances are disputed.** Entitlements and balances are held in spreadsheets that
are updated manually by HR after an approval reaches them. Updates are missed, carried
over incorrectly at year end, or overwritten when several people edit the same file.
Employees keep their own informal count, and when the two figures disagree there is no
authoritative record to settle it. HR spends time reconstructing history from old emails.

**Managers have no visibility into team coverage.** A manager approving a request cannot
see who else in the team is already booked off on those dates. Coverage gaps are
discovered on the day the absence starts, not at the point of approval.

The combined effect is administrative rework for HR, delay and uncertainty for employees,
decisions made without information by managers, and no reliable audit trail of who
approved what and when.

### 2.2 Business Objectives

The following objectives define what LeaveTrack must achieve for Meridian Corp. Each one
states a measure so that success can be assessed after the system goes live.

**BO-1. Reduce leave request turnaround time.** Reduce the median time from request
submission to a manager decision from the current several working days to under one
working hour, measured from the timestamps recorded by the system.

**BO-2. Eliminate lost requests.** Ensure that 100 percent of submitted leave requests
carry a system recorded status of Pending, Approved, Rejected, or Cancelled at all times,
and that no request remains in Pending status for more than two working days without an
escalation notice being raised to the manager.

**BO-3. Establish a single source of truth for leave balances.** Provide one system
calculated balance per employee per leave type, derived from entitlement, approved leave,
and carry over, so that the number of balance disputes raised with HR falls to zero within
one leave year of go live.

**BO-4. Give managers coverage visibility at the point of decision.** Ensure that 100
percent of pending requests presented to a manager display the approved absence of the
rest of that manager's team for the requested dates, before the manager submits a
decision.

**BO-5. Remove manual HR handling from routine leave administration.** Achieve, within one
leave year of go live, that at least 95 percent of leave requests complete from submission
to final decision with no HR Administrator action recorded against them, and that manual
balance corrections fall to no more than 10 per leave year across the organisation. Both
figures are counted directly from LeaveTrack, which records every balance adjustment with
the HR Administrator who made it and the reason given, so the outcome can be checked from
system reports rather than from an effort estimate.

**BO-6. Provide a complete and auditable leave record.** Ensure that 100 percent of leave
requests hold a retrievable history of who submitted the request, who decided it, the
decision, and the date and time of each event, retained for at least seven leave years.

## 3. Scope

This section defines what the LeaveTrack project will deliver in its first release, and
what it will not. Anything not listed as in scope is out of scope, whether or not it
appears in the exclusion list below. Changes to this scope are handled through the change
control process recorded in section 00, Document Control.

### 3.1 In Scope

**Employee leave requests.** Employees submit a leave request for a date range and a leave
type, see the number of days the request will consume before they submit it, view the
status of every request they have raised, and cancel a request that is still pending.

**Manager approvals.** Managers see the pending requests raised by the employees who
report to them in a single queue, approve or reject each request, and record a reason for
a rejection. Approved and rejected requests remain visible in the manager's history.

**Team coverage visibility.** When a manager opens a pending request, LeaveTrack shows the
approved absence of the rest of that manager's team across the requested dates, so the
manager can judge coverage before deciding.

**Leave balance tracking.** LeaveTrack calculates and displays a current balance for each
employee for each leave type, derived from the employee's entitlement, approved leave, and
any carry over or manual adjustment. The balance is the single source of truth for the
organisation.

**Leave policy and entitlement configuration.** HR Administrators define the leave types
Meridian offers, the entitlement rules that apply to each one, and the carry over rules
that apply at the end of a leave year.

**Public holiday calendar.** HR Administrators maintain the list of public holidays.
Public holidays are excluded from the day count of a leave request.

**Balance adjustments.** HR Administrators adjust an employee balance where a correction
is required, and every adjustment records who made it, when, and the reason given.

**Reporting.** HR Administrators run reports on leave taken, leave booked, remaining
balances, and outstanding requests, and export the results for use outside the system.

**Notifications.** LeaveTrack notifies a manager when a request needs a decision, and
notifies an employee when their request is approved, rejected, or cancelled.

**Audit history.** Every request holds a retrievable record of who submitted it, who
decided it, the decision, and the date and time of each event.

**Access by role.** The system distinguishes Employee, Manager, and HR Administrator, and
each role sees only the data its role permits.

**Delivery channel.** LeaveTrack is delivered as a web application, usable on a desktop
browser and on the browser of a current mobile device.

### 3.2 Out of Scope

The following are excluded from this project. Each is listed because a reader could
reasonably assume it is included.

- **Payroll integration.** LeaveTrack will not post leave data to Meridian's payroll
  system. Payroll remains a separate manual step, and unpaid leave is not calculated here.
- **Statutory pay calculation.** LeaveTrack will not calculate statutory sick pay, parental
  pay, or any other payment attached to an absence. It records absence, not money.
- **Performance reviews.** Appraisals, objectives, and review cycles are a different HR
  process and are not part of a leave system.
- **Recruitment.** Vacancies, applicants, and onboarding are outside the leave process and
  are handled elsewhere.
- **Shift scheduling and rostering.** LeaveTrack records who is absent. It does not build
  work schedules or assign shifts to cover an absence.
- **Time and attendance.** Clock in and clock out, worked hours, overtime, and timesheets
  are not captured. LeaveTrack records planned and taken absence only.
- **Native mobile applications.** The first release is web only. A responsive web
  interface serves mobile users, and no iOS or Android application will be built.
- **Employee record management.** LeaveTrack is not the system of record for employee
  details, job titles, or the reporting line. It consumes that data, and it is not edited
  here.
- **Absence case management.** Return to work interviews, occupational health referrals,
  and long term sickness case handling are an HR process outside this system.
- **Expense and business travel requests.** These are separate approval workflows and are
  not covered by the leave request process.
- **Historical data migration.** Balances and requests held in the current spreadsheets
  will not be migrated in bulk. Opening balances are loaded at go live, and history stays
  in the existing spreadsheets.
- **Multi country statutory leave rules.** The first release supports the leave policies
  Meridian operates for its own workforce. Country specific statutory entitlement engines
  are not built.

## 4. Stakeholders and Actors

### 4.1 Stakeholders

A stakeholder is any person or group with an interest in LeaveTrack, whether or not they
use the system. The Uses column states whether the stakeholder signs in to LeaveTrack. The
stakeholders who do are described in detail as actors in section 4.2.

| Stakeholder | Role in the organisation | Main interest in LeaveTrack | Uses the system |
| --- | --- | --- | --- |
| Employees | The approximately 500 people employed by Meridian Corp | Book leave quickly, see a balance they can trust, and know where a request stands without chasing it | Yes, as Employee |
| Line managers | Employees who have direct reports and decide their team's leave | Decide requests in one place, see team coverage before approving, and avoid discovering an absence on the day it starts | Yes, as Manager |
| HR administrators | The HR staff who own leave policy and records day to day | Configure policy once and let the system apply it, stop correcting spreadsheets, and answer balance questions from a single record | Yes, as HR Administrator |
| HR Director | Executive owner of the HR function, and project sponsor | Owns the business case and the objectives in section 2, approves scope and priorities, and is accountable for the benefits after go live | No, receives reports |
| Finance Director | Executive owner of the budget | Funds the project, so cares about total cost, the cost of running the system per year, and evidence that the savings claimed in section 2 are real | No, receives reports |
| IT and Security team | Owns Meridian's systems, infrastructure, and security standards | Must approve the solution before it goes live, covering authentication, access control, hosting, supportability, and the integration that supplies employee data | No, administers the platform |
| Compliance Officer | Owns data protection and records compliance | Leave records include absence data, so cares about lawful basis, who can see what, how long records are retained, and how a data subject request is answered | No, audits the system |
| Payroll team | Processes the monthly payroll | Depends on leave data for unpaid and statutory absence, and needs to know how that data reaches payroll while integration stays out of scope | No, receives reports |

### 4.2 Actors

An actor is a role that interacts with LeaveTrack directly. This is a narrower group than
the stakeholders in section 4.1: the Finance Director, the Compliance Officer, and the
Payroll team all have a strong interest in LeaveTrack, but none of them signs in to it, so
none of them is an actor. LeaveTrack has three actors.

A person can hold more than one role. A line manager is also an employee, so a manager
requests their own leave as an Employee and that request is decided by their own manager.

The goals listed for each actor state what the actor is trying to achieve. Each goal
becomes a use case in section 5.

#### 4.2.1 Employee

Any member of Meridian Corp staff who is entitled to leave and books it for themselves.

Goals:

- Submit a leave request for a date range and a leave type.
- See how many days a request will consume before submitting it.
- See how many days of each leave type I have left.
- Check the status of a request I have already submitted.
- Cancel a request that is still pending.
- See the public holidays that apply to me.

#### 4.2.2 Manager

An employee who has direct reports and decides the leave requests those reports submit.

Goals:

- See all requests from my team that are waiting for my decision.
- See who else in my team is already booked off across the requested dates.
- Approve a request from a member of my team.
- Reject a request from a member of my team and record the reason.
- Review the leave my team has already booked and taken.

#### 4.2.3 HR Administrator

A member of the HR team who owns leave policy, entitlements, and leave records for the
whole organisation.

Goals:

- Configure the leave types Meridian offers.
- Configure the annual leave entitlement and the rules that apply to each leave type.
- Configure the carry over rules that apply at the end of a leave year.
- Maintain the public holiday calendar.
- Adjust an employee balance and record the reason for the adjustment.
- Run reports on leave taken, leave booked, remaining balances, and outstanding requests.
- Export a report for use outside LeaveTrack.

## 5. Use Cases

Each use case describes one goal from section 4.2 and the interaction that achieves it.
Functional requirements in section 6 trace back to the use case IDs used here.

A leave request holds one of four statuses at all times: Pending, Approved, Rejected, or
Cancelled. In the flows below, an alternate or exception flow is numbered against the main
flow step at which it occurs, so flow 7a is a variation of main flow step 7.

### UC-1 Request Leave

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

### UC-2 Approve or Reject Leave Request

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

### UC-3 View Leave Balance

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

### UC-4 Cancel a Pending Leave Request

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

### UC-5 Configure Leave Policy and Entitlements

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

### UC-6 Run Leave Reports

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

### UC-7 View Team Coverage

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

## 6. Functional Requirements

Each requirement below is derived from a use case in section 5, including its alternate and
exception flows, and states the use case it traces to. Requirements are grouped by the use
case they were derived from. A requirement that is genuinely shared traces to more than one
use case, and the traceability matrix in section 10 records every link.

"The system" means LeaveTrack. Available balance means the remaining balance defined in
FR-36. Where a requirement states a threshold, the value is stated so that the requirement
can be tested.

### 6.1 Request Leave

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

### 6.2 Approve or Reject Leave Request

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

### 6.3 View Leave Balance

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

### 6.4 Cancel a Pending Leave Request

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

### 6.5 Configure Leave Policy and Entitlements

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

### 6.6 Run Leave Reports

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

### 6.7 View Team Coverage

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

### 6.8 Requirements Shared Across Use Cases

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

## 7. Non Functional Requirements

Each requirement below is tagged with its category and states a figure that can be measured
after delivery. Where a requirement refers to normal load, that means up to 200 concurrent
signed in users against a population of approximately 500 employees. Where it refers to
peak load, that means 200 concurrent users with 500 leave requests submitted in one hour,
which is the pattern expected at the end of a leave year.

Response time is measured at the server, from receipt of the request to the last byte of
the response, unless the requirement states otherwise. Business hours means 08:00 to 18:00
Monday to Friday, excluding public holidays held in the calendar.

Section 7.6 lists the requirements that could not be made measurable as stated, and what is
needed to make each one testable.

### 7.1 Performance

- **NFR-1.** *(Performance)* The system shall display an employee's leave dashboard within
  2 seconds for 95 percent of requests and within 4 seconds for 99 percent of requests,
  under normal load.
- **NFR-2.** *(Performance)* The system shall display an employee's leave balance,
  including the entries that produce it, within 2 seconds for 95 percent of requests under
  normal load.
- **NFR-3.** *(Performance)* The system shall validate and confirm a submitted leave
  request within 3 seconds for 95 percent of submissions under normal load.
- **NFR-4.** *(Performance)* The system shall display a manager's pending request queue
  containing up to 50 requests within 2 seconds for 95 percent of requests under normal
  load.
- **NFR-5.** *(Performance)* The system shall display the team coverage view for a team of
  up to 30 direct reports across a 12 month range within 3 seconds for 95 percent of
  requests under normal load.
- **NFR-6.** *(Performance)* The system shall produce an on screen report covering up to 12
  months of leave data for 500 employees within 10 seconds for 95 percent of runs under
  normal load.
- **NFR-7.** *(Performance)* The system shall make a report export of up to 50,000 rows
  available for download within 60 seconds of the export being requested.
- **NFR-8.** *(Performance)* The system shall meet the response times in NFR-1 to NFR-5 at
  peak load, with no response time exceeding twice the stated 95 percent figure.
- **NFR-9.** *(Performance)* The system shall dispatch a notification within 60 seconds of
  the triggering event for 95 percent of notifications, and within 5 minutes for 100
  percent, measured from the time the event is recorded.
- **NFR-10.** *(Performance)* The system shall support the addition of 200 employees, a 40
  percent increase on the current population, without any change to the response times in
  NFR-1 to NFR-6.

### 7.2 Availability

- **NFR-11.** *(Availability)* The system shall be available at least 99.5 percent of
  business hours, measured over each calendar month, which allows no more than 1 hour 6
  minutes of unplanned unavailability in a month of 220 business hours.
- **NFR-12.** *(Availability)* The system shall be available at least 99.0 percent of the
  hours outside business hours, measured over each calendar month.
- **NFR-13.** *(Availability)* The system shall be subject to no more than one planned
  maintenance window per calendar month, each window shall be no longer than 4 hours, and
  every window shall fall outside business hours.
- **NFR-14.** *(Availability)* Meridian Corp shall be given at least 5 working days notice
  of a planned maintenance window, and no planned maintenance shall take place in the last
  10 working days of a leave year.
- **NFR-15.** *(Availability)* The system shall be restored to service within 4 hours of a
  failure being declared, with no more than 1 hour of committed data lost.
- **NFR-16.** *(Availability)* The system shall be backed up at least once every 24 hours,
  and each backup shall be retained for at least 35 days.
- **NFR-17.** *(Availability)* A restore from backup shall be tested at least twice per
  calendar year, and the result of each test shall be recorded, including the time taken to
  restore.
- **NFR-18.** *(Availability)* The system shall lose no leave request, decision, or balance
  adjustment that it has confirmed to a user, including across a failover, which shall be
  demonstrated by a failover test before go live.

### 7.3 Security

- **NFR-19.** *(Security)* The system shall require every user to be authenticated before
  any leave data is displayed, and shall grant no access to any function without an
  authenticated session.
- **NFR-20.** *(Security)* The system shall authenticate users through Meridian Corp's
  corporate identity provider using single sign on, and shall hold no password of its own.
- **NFR-21.** *(Security)* The system shall permit an employee to view and act on their own
  leave records only, which shall be demonstrated by a test in which an employee attempts to
  read another employee's request, balance, and history, and is refused in every case.
- **NFR-22.** *(Security)* The system shall permit a manager to view the leave records of
  their own direct reports and of themselves only, and shall refuse access to the records of
  any employee who does not report to them.
- **NFR-23.** *(Security)* The system shall permit an HR Administrator to view the leave
  records of all employees, and to change policy, entitlements, and balances.
- **NFR-24.** *(Security)* The system shall record every refused access attempt with the
  identity of the user, the record sought, and the date and time, and shall retain that
  record for at least 12 months.
- **NFR-25.** *(Security)* The system shall end an idle session after 30 minutes and shall
  require the user to authenticate again before any further action.
- **NFR-26.** *(Security)* The system shall write an audit entry for every leave decision,
  status change, policy change, and balance adjustment, containing the identity of the
  actor, the values before and after, and the date and time.
- **NFR-27.** *(Security)* The audit trail shall be append only. No user, including an HR
  Administrator or a system administrator, shall be able to amend or delete an audit entry
  through any interface the system provides.
- **NFR-28.** *(Security)* The audit trail shall be tamper evident, and the system shall
  provide a verification function that detects any alteration of a stored entry. The
  requirement is met when a pre go live test detects 100 percent of 10 deliberate
  alterations made directly to stored audit data.
- **NFR-29.** *(Security)* The system shall retain audit entries for leave decisions for at
  least 7 leave years, so that a disputed decision can be evidenced.
- **NFR-30.** *(Security)* The system shall encrypt all data in transit using TLS 1.2 or
  later, and shall encrypt all stored leave and personal data using AES 256 or an equivalent
  approved by the IT and Security team.
- **NFR-31.** *(Security)* The system shall pass a penetration test carried out before go
  live, and no finding rated high or critical shall remain open at go live.
- **NFR-32.** *(Security)* The system shall produce a report of every user and the role
  assigned to them, so that the IT and Security team can review role assignments at least
  once per quarter.

### 7.4 Usability and Accessibility

- **NFR-33.** *(Usability)* The system shall conform to WCAG 2.1 level AA, confirmed by an
  accessibility audit before go live, with no issue rated critical or serious left open at
  go live.
- **NFR-34.** *(Usability)* Every function available to an Employee or a Manager shall be
  operable using a keyboard alone, without a mouse or trackpad.
- **NFR-35.** *(Usability)* The system shall allow an employee to submit a leave request in
  no more than 5 steps from the dashboard, counting each screen or dialogue the employee
  must complete as one step.
- **NFR-36.** *(Usability)* The system shall display the employee's remaining balance for
  each leave type on the first screen shown after sign in, without any further navigation.
- **NFR-37.** *(Usability)* At least 90 percent of participants in a pre go live usability
  test of at least 10 employees who have not used the system before shall submit a valid
  leave request without assistance and without consulting documentation.
- **NFR-38.** *(Usability)* Every message shown when the system refuses an action shall
  state what was refused and what the user can do next, and shall not display a code or
  identifier as its only content. Conformance is measured by a review of every message
  before go live.
- **NFR-39.** *(Usability)* The system shall function on the current version and the
  previous version of Chrome, Edge, Safari, and Firefox.
- **NFR-40.** *(Usability)* The system shall present every Employee and Manager function
  usably at screen widths from 320 pixels to 1920 pixels, with no horizontal scrolling
  required at any width in that range.
- **NFR-41.** *(Usability)* The system shall present all screens and messages in English in
  the first release.

### 7.5 Compliance

- **NFR-42.** *(Compliance)* The system shall retain leave records and their audit entries
  for at least 7 leave years from the end of the leave year they belong to.
- **NFR-43.** *(Compliance)* The system shall delete or anonymise leave records that have
  passed the retention period in NFR-42 within 90 days of that period ending, and shall
  record what was deleted or anonymised and when.
- **NFR-44.** *(Compliance)* The system shall hold only the personal data listed in the data
  inventory agreed with the Compliance Officer, and an audit before go live shall find no
  personal data field held outside that inventory.
- **NFR-45.** *(Compliance)* The system shall allow an HR Administrator to produce every
  leave record held for a named employee, in a readable file, within 5 working days of a
  data subject access request being raised.
- **NFR-46.** *(Compliance)* The system shall allow a leave record shown to be incorrect to
  be corrected through a balance adjustment or a decision reversal, with the correction and
  its reason recorded, and shall not allow the original entry to be erased.
- **NFR-47.** *(Compliance)* The system shall store all leave and personal data within the
  jurisdiction agreed with the Compliance Officer, and the storage location shall be stated
  in the system documentation.
- **NFR-48.** *(Compliance)* The system shall restrict the reason recorded against an
  absence to the employee, the employee's manager, and HR Administrators, so that health
  related information is not visible to any other user.
- **NFR-49.** *(Compliance)* The system shall record every export of leave data with the
  identity of the person who produced it, the parameters used, and the date and time, and
  shall retain that record for at least 12 months.
- **NFR-50.** *(Compliance)* A data protection impact assessment shall be completed and
  signed by the Compliance Officer before go live.
- **NFR-51.** *(Compliance)* The system shall be capable of producing, on request, a list of
  every user who accessed a named employee's leave records in a stated period.

### 7.6 Requirements That Could Not Be Made Measurable As Stated

Each item below was raised as a requirement but cannot be tested in the words originally
used. The proposed measure states what would make it testable, and what is needed to settle
it.

| Requirement as raised | Why it is not testable | Proposed measurable form |
| --- | --- | --- |
| Personal data shall be handled in line with the company privacy policy | The policy is not a test. A tester cannot pass or fail a system against it. | Split into NFR-44, NFR-45, NFR-47, and NFR-50, which name an inventory, a response time, a storage location, and a signed assessment. Needs the Compliance Officer to supply the data inventory. |
| The system shall be user friendly | No pass or fail condition | Replaced by NFR-35, NFR-36, and NFR-37, which count steps and measure a task success rate in a test with real employees |
| The system shall be secure | No pass or fail condition | Replaced by NFR-19 to NFR-32, each of which names a control and a test |
| The audit trail shall be tamper proof | Nothing can be proven tamper proof by a test | Restated as tamper evident in NFR-27 and NFR-28, which are tested by attempting alterations and confirming detection |
| The system shall be supportable | No measure, and no owner named | Suggested measure: a named support owner, a mean time to restore of 4 hours as in NFR-15, and handover documentation accepted by the IT and Security team before go live. Not written as a requirement because Meridian has not stated who will support the system. |
| The system shall be fast at year end | Year end load is asserted, not known | Written as NFR-8 using an assumed peak of 200 concurrent users and 500 requests per hour. The figure needs confirmation from HR against the last two leave year ends. |

Three requirements in this section rest on decisions Meridian has not yet taken, and each
should be confirmed before this section is baselined. NFR-20 assumes single sign on through
an existing corporate identity provider. NFR-47 assumes an agreed storage jurisdiction.
NFR-48 assumes that a reason is recorded against an absence at all, which no functional
requirement in section 6 currently creates.

## 8. Assumptions, Constraints, and Dependencies

An assumption is something this document treats as true without proof. A constraint is a
limit the project must work within. A dependency is something outside the project that
LeaveTrack relies on. Each item states, in one line, what it costs Meridian if the
assumption turns out to be false or the dependency is not available.

Every item below should be given a named owner and a date for confirmation before this
document is baselined. Items marked open rest on a decision Meridian has not yet taken.

### 8.1 Assumptions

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

### 8.2 Constraints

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

### 8.3 Dependencies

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

### 8.4 Items Awaiting a Decision

The assumptions marked open above, A-6, A-7, A-8, and A-12, exist because a decision has
not been taken. Each one changes the requirements in section 6 rather than only the wording
of this section, so each should be settled before section 6 is baselined. Two further
decisions have the same effect and are recorded here so they are not lost: whether approved
leave may be cancelled or shortened, which section 3.1 currently excludes, and what happens
to a pending request when the deciding manager is unavailable, which FR-32 escalates back
to the same manager.

## 9. Risks and Success Metrics

### 9.1 Risks

Likelihood and impact are rated low, medium, or high. Impact is judged against the business
objectives in section 2 and the go live date in C-3. Each risk names the role that owns it,
taken from the stakeholders in section 4.1, because a risk with no owner is not managed.

| ID | Risk | Likelihood | Impact | Owner | Mitigation |
| --- | --- | --- | --- | --- | --- |
| R-1 | Opening balances loaded at go live are inaccurate, because they come from spreadsheets that were already disputed | High | High | HR Administrator | Reconcile every employee balance against the spreadsheet and the approval emails before go live, publish an opening balance statement to each employee, and run a 4 week window in which an employee can challenge their opening figure. Corrections use the balance adjustment with a recorded reason. |
| R-2 | Adoption is low because managers keep approving leave by email and employees keep asking them to | High | High | HR Director | Sponsor mandate that email requests are returned unactioned from go live, a single queue that makes the system route easier than email, escalation notices under FR-32, and monthly tracking against SM-4 for the first two quarters. |
| R-3 | The single sign on integration slips, and nobody can sign in | Medium | High | IT and Security team | Build the integration first rather than last, agree the interface with the provider in writing before build starts, and hold a working end to end sign in in a test environment at least 6 weeks before go live. |
| R-4 | Leave policy rules turn out to be more complex than assumed, for example part time patterns, half days, or more than one holiday calendar | High | High | HR Director | Run a policy workshop with HR to write down every rule before design is fixed, close the open assumptions A-6, A-7, A-8, and A-12 by a dated deadline, and treat anything found later as a change under C-12. |
| R-5 | The employee data feed is incomplete or stale, so employees have no manager or the wrong one | Medium | High | IT and Security team | Audit the data before go live and fix gaps in the source system, rely on FR-12 to refuse a request that cannot be routed, and send HR a weekly exception report of employees with no manager recorded. |
| R-6 | Requests stall because the deciding manager is away and nothing routes past them | High | Medium | HR Director | Decide the delegate or escalation rule before build, since FR-32 currently escalates to the same absent manager, and give HR Administrators the ability to reassign a pending request as an interim measure. |
| R-7 | Payroll misses unpaid or statutory absence because no integration is built | Medium | High | Payroll team | Agree and document the manual process before go live, including a named owner and a monthly cut off date, and provide a standing report under UC-6 that payroll runs on that date. |
| R-8 | The security review or the data protection assessment is not finished in time, and blocks go live | Medium | High | Compliance Officer | Book both reviews at project start rather than before launch, supply the data inventory early, and schedule the penetration test with enough time to fix a high or critical finding. |
| R-9 | Launch slips past the start of the next leave year | Medium | High | HR Director | Protect the date by holding scope to section 3, releasing the core of UC-1 to UC-4 first if needed, and setting a decision deadline for every open item in section 8.4. |
| R-10 | The year end carry over runs for the first time on real data and goes wrong | Medium | High | HR Administrator | Add the year end close as a use case, test it against a copy of real data before the first year end, and reconcile a sample of 50 employees by hand after the first run. |
| R-11 | Performance at the year end peak is worse than the figures in NFR-8 | Low | Medium | IT and Security team | Load test against a representative data set of at least 500 employees under D-12, using the last two year ends to confirm the peak assumed in A-11. |
| R-12 | Employees without regular access to a browser cannot self serve | Medium | Medium | HR Director | Confirm how many employees this affects before build, and if the number is material, add a use case for HR or a manager to record leave on their behalf. |
| R-13 | Balance disputes continue because leave taken before go live stays in spreadsheets | Medium | Medium | HR Administrator | Keep the spreadsheets readable after go live, state in the opening balance statement what the figure includes, and record any pre go live correction as an adjustment with a reason. |
| R-14 | Scope grows during build, most likely towards payroll integration, a mobile app, or absence case management | Medium | Medium | Finance Director | Point every request at the exclusions in section 3.2, and require re approval under C-12 before any of them is built. |
| R-15 | Accessibility work is left until the pre go live audit and proves expensive to retrofit | Low | Medium | HR Director | Audit against WCAG 2.1 AA at design and again at the halfway point, not only before go live as NFR-33 requires. |

### 9.2 Success Metrics

Each metric states a target, the date by which it should be met, and where the figure comes
from. Go live is written as month 0. Every metric traces to a business objective in section
2, and the HR Director reports against this table at 1 month, 3 months, 6 months, and 12
months after go live.

| ID | Metric | Target and date | Source of the figure | Traces to |
| --- | --- | --- | --- | --- |
| SM-1 | Time from submission to a manager decision | 90 percent of requests decided within 1 working hour, by month 3 | LeaveTrack submission and decision timestamps | BO-1 |
| SM-2 | Slowest decisions, so that the average does not hide them | 99 percent of requests decided within 1 working day, by month 3 | LeaveTrack timestamps | BO-1 |
| SM-3 | Requests submitted through LeaveTrack rather than by email | At least 85 percent by month 2, and 100 percent by month 4 | LeaveTrack request count, compared with a count of leave emails sampled by HR over one week in each month | BO-2 |
| SM-4 | Requests left without a decision | No request holds Pending for more than 2 working days without an escalation notice being raised, every month from month 1 | LeaveTrack outstanding requests report | BO-2 |
| SM-5 | Requests with a recorded status | 100 percent of submitted requests hold one of the four statuses at all times, every month | LeaveTrack report, reconciled against a sample of 50 requests each quarter | BO-2 |
| SM-6 | Balance disputes escalated to HR | Zero disputes in the first full quarter after the opening balance challenge window closes | HR record of disputes raised, which HR starts keeping at go live | BO-3 |
| SM-7 | Manual balance corrections | No more than 10 corrections across the organisation per leave year, from the first full leave year | LeaveTrack balance adjustment records, counting only adjustments recorded as corrections | BO-5 |
| SM-8 | Requests completed without HR involvement | At least 95 percent of requests complete from submission to decision with no HR Administrator action recorded, by month 6 | LeaveTrack request and adjustment records | BO-5 |
| SM-9 | Coverage shown at the point of decision | 100 percent of decision screens display team coverage, confirmed at go live and re confirmed in a sample of 20 decisions each quarter | Acceptance test result, then quarterly sample | BO-4 |
| SM-10 | Managers who say they can judge coverage before deciding | At least 80 percent agree, in a survey at month 3 with a response rate of at least 60 percent of managers | Survey run by HR | BO-4 |
| SM-11 | Requests with a complete audit history | 100 percent of a sample of 50 requests per quarter show submitter, decider, decision, and the date and time of each event | Quarterly audit sample by the HR Administrator | BO-6 |
| SM-12 | Employees able to self serve without help | At least 90 percent of employees submit at least one request in the first 3 months without contacting HR for help | LeaveTrack request records, compared with HR help queries logged from go live | BO-5 |
| SM-13 | Availability during business hours | At least 99.5 percent every calendar month, from month 1 | Hosting platform availability report | NFR-11 |

#### 9.2.1 What has to happen before these metrics can be reported

Three of the metrics above need something to exist that does not exist today, and each
should be set up before go live rather than after.

- **A baseline for SM-1 and SM-2.** Meridian does not know its current turnaround time,
  because email holds no reliable timestamps for it. HR should sample 30 leave requests
  handled by email over 4 weeks before go live and record how long each one took, so the
  improvement can be stated rather than asserted.
- **A dispute log for SM-6.** Balance disputes are raised today by email and in person, and
  none are counted. HR should record every dispute from go live, and ideally for the 4 weeks
  before it, so that zero means something.
- **A help query log for SM-12.** The same applies to the queries HR answers about leave.
  Without a log started at go live, SM-12 cannot be reported at month 3.

SM-1 sets a firmer target than BO-1, which asks for a median of under one working hour.
Meeting SM-1 therefore meets BO-1, and SM-2 exists so that a small number of very slow
decisions cannot hide behind a good median.

## 10. Traceability Matrix

This matrix is built from the trace tags recorded in section 6. Nothing in it is
inferred. A requirement that traces to more than one use case appears against every
use case it names, so the totals in table 10.1 add up to more than the number of
requirements.

The matrix reads in both directions. Table 10.1 answers the question of which
requirements deliver a use case. Table 10.2 answers the question of why a given
requirement exists.

### 10.1 Use Cases to Functional Requirements

| Use Case ID | Use Case Name | Functional Requirements | Count |
| --- | --- | --- | --- |
| UC-1 | Request Leave | FR-1, FR-2, FR-3, FR-4, FR-5, FR-6, FR-7, FR-8, FR-9, FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-16, FR-17, FR-84, FR-85, FR-86, FR-87, FR-88 | 22 |
| UC-2 | Approve or Reject Leave Request | FR-16, FR-18, FR-19, FR-20, FR-21, FR-22, FR-23, FR-24, FR-25, FR-26, FR-27, FR-28, FR-29, FR-30, FR-31, FR-32, FR-33, FR-34, FR-50, FR-78, FR-84, FR-85, FR-86, FR-87, FR-88 | 25 |
| UC-3 | View Leave Balance | FR-4, FR-14, FR-26, FR-35, FR-36, FR-37, FR-38, FR-39, FR-40, FR-41, FR-42, FR-43, FR-84, FR-85 | 14 |
| UC-4 | Cancel a Pending Leave Request | FR-14, FR-16, FR-27, FR-33, FR-44, FR-45, FR-46, FR-47, FR-48, FR-49, FR-50, FR-51, FR-84, FR-85, FR-86, FR-87, FR-88 | 17 |
| UC-5 | Configure Leave Policy and Entitlements | FR-1, FR-10, FR-11, FR-38, FR-40, FR-52, FR-53, FR-54, FR-55, FR-56, FR-57, FR-58, FR-59, FR-60, FR-61, FR-62, FR-63, FR-64, FR-65, FR-84, FR-85, FR-88 | 22 |
| UC-6 | Run Leave Reports | FR-66, FR-67, FR-68, FR-69, FR-70, FR-71, FR-72, FR-73, FR-74, FR-84, FR-85, FR-88 | 12 |
| UC-7 | View Team Coverage | FR-19, FR-31, FR-75, FR-76, FR-77, FR-78, FR-79, FR-80, FR-81, FR-82, FR-83, FR-84, FR-85 | 13 |

### 10.2 Functional Requirements to Use Cases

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

### 10.3 Coverage Summary

- Use cases defined in section 5: 7, from UC-1 to UC-7.
- Functional requirements defined in section 6: 88, from FR-1 to FR-88.
- Requirements with no trace tag: none.
- Use cases with no requirement tracing to them: none.
- Requirements tracing to more than one use case: 20, being FR-1, FR-4, FR-10, FR-11, FR-14, FR-16, FR-19, FR-26, FR-27, FR-31, FR-33, FR-38, FR-40, FR-50, FR-78, FR-84, FR-85, FR-86, FR-87, FR-88.

Every requirement in section 6 traces to at least one use case, and every use case in
section 5 is delivered by at least one requirement, so the two sections are
consistent with each other as they stand today. This matrix must be rebuilt whenever
a requirement or a use case is added, removed, or renumbered.

## 11. Glossary

| Term | Definition |
| --- | --- |
| Accrual | The building up of leave entitlement over time, for example a share of the annual entitlement earned each month worked. Meridian's rules are configured under UC-5. |
| Actor | A role that interacts with LeaveTrack directly. LeaveTrack has three: Employee, Manager, and HR Administrator. Compare with stakeholder. |
| Adjustment | A manual correction to an employee's leave balance, made by an HR Administrator and recorded with a reason. |
| Approved | The status of a request a manager has agreed. Days are deducted from the balance at this point. |
| Available balance | The days an employee may still commit for a leave type, calculated by FR-36. |
| Balance | See leave balance. |
| BO | The identifier prefix for a business objective in section 2, for example BO-1. |
| BRD | Business Requirements Document. This document. |
| Cancelled | The status of a pending request the employee withdrew before it was decided. |
| Carry over | Days of unused entitlement moved from one leave year into the next, within a limit and with an expiry date set by HR. |
| Coverage | How many members of a team are present or absent across a set of dates. Shown to a manager at the point of decision under UC-7. |
| Day count | The number of days a leave request consumes, calculated by excluding weekends and public holidays from the requested range. |
| DPIA | Data protection impact assessment. An assessment of the privacy risk of holding leave data, required before go live by NFR-50. |
| Entitlement | The number of days of a leave type an employee is granted for a leave year, before any leave is taken. |
| Escalation notice | A notice raised by the system when a request has waited too long for a decision, defined by FR-32. |
| FR | The identifier prefix for a functional requirement in section 6, for example FR-1. |
| Go live | The date LeaveTrack is first used by Meridian Corp for real leave. Written as month 0 in section 9.2. |
| HR Administrator | The actor who configures leave policy and entitlements, maintains public holidays, adjusts balances, and runs reports. |
| Leave balance | The days of a leave type an employee has left, held by LeaveTrack and treated as the single source of truth. |
| Leave type | A category of leave configured by HR, for example annual leave or sick leave, each with its own entitlement and rules. |
| Leave year | The 12 month period entitlement and carry over are calculated against. Its start and end dates are set by HR. |
| Manager | The actor who decides the leave requests of their direct reports. A manager is also an employee for their own leave. |
| NFR | The identifier prefix for a non functional requirement in section 7, for example NFR-1. |
| Pending | The status of a request that has been submitted and not yet decided. |
| Public holiday | A date held in the public holiday calendar, which is not counted against a leave request. |
| Rejected | The status of a request a manager has refused, recorded with a reason. |
| Reserved days | The days of a pending request, held against the balance so they cannot be committed twice, and not yet deducted. |
| Retrospective recording | Submitting a request for dates that have already passed, permitted only for leave types configured to allow it. |
| Single source of truth | The one record the organisation treats as correct. For leave balances, that record is LeaveTrack. |
| SM | The identifier prefix for a success metric in section 9.2, for example SM-1. |
| SSO | Single sign on. Signing in to LeaveTrack using the credentials Meridian already issues, required by NFR-20. |
| Stakeholder | Any person or group with an interest in LeaveTrack, whether or not they use it. Compare with actor. |
| Traceability matrix | The table in section 10 that maps each functional requirement to the use case it supports, and back. |
| UC | The identifier prefix for a use case in section 5, for example UC-1. |
| Use case | A description of one goal an actor has, and the interaction that achieves it, including what happens when it goes wrong. |
| WCAG 2.1 AA | The accessibility standard LeaveTrack must conform to, required by NFR-33. |
| Working day | A day that is not a Saturday, a Sunday, or a public holiday. |
