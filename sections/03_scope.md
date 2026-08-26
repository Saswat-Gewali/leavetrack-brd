# 3. Scope

This section defines what the LeaveTrack project will deliver in its first release, and
what it will not. Anything not listed as in scope is out of scope, whether or not it
appears in the exclusion list below. Changes to this scope are handled through the change
control process recorded in section 00, Document Control.

## 3.1 In Scope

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

## 3.2 Out of Scope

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
