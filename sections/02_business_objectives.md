# 2. Business Objectives

## 2.1 Business Problem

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

## 2.2 Business Objectives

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
