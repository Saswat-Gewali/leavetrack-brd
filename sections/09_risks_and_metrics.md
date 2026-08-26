# 9. Risks and Success Metrics

## 9.1 Risks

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

## 9.2 Success Metrics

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

### 9.2.1 What has to happen before these metrics can be reported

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
