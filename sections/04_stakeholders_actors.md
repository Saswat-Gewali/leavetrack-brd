# 4. Stakeholders and Actors

## 4.1 Stakeholders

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

## 4.2 Actors

An actor is a role that interacts with LeaveTrack directly. This is a narrower group than
the stakeholders in section 4.1: the Finance Director, the Compliance Officer, and the
Payroll team all have a strong interest in LeaveTrack, but none of them signs in to it, so
none of them is an actor. LeaveTrack has three actors.

A person can hold more than one role. A line manager is also an employee, so a manager
requests their own leave as an Employee and that request is decided by their own manager.

The goals listed for each actor state what the actor is trying to achieve. Each goal
becomes a use case in section 5.

### 4.2.1 Employee

Any member of Meridian Corp staff who is entitled to leave and books it for themselves.

Goals:

- Submit a leave request for a date range and a leave type.
- See how many days a request will consume before submitting it.
- See how many days of each leave type I have left.
- Check the status of a request I have already submitted.
- Cancel a request that is still pending.
- See the public holidays that apply to me.

### 4.2.2 Manager

An employee who has direct reports and decides the leave requests those reports submit.

Goals:

- See all requests from my team that are waiting for my decision.
- See who else in my team is already booked off across the requested dates.
- Approve a request from a member of my team.
- Reject a request from a member of my team and record the reason.
- Review the leave my team has already booked and taken.

### 4.2.3 HR Administrator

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
