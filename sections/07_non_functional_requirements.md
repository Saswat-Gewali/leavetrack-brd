# 7. Non Functional Requirements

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

## 7.1 Performance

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

## 7.2 Availability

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

## 7.3 Security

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

## 7.4 Usability and Accessibility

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

## 7.5 Compliance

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

## 7.6 Requirements That Could Not Be Made Measurable As Stated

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
