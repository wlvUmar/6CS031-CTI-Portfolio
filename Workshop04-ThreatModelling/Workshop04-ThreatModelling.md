## Threat Model: Student and Staff Attendance Portal linked to Canvas VLE

### 1. System description

A web-based portal lets students and staff access the university virtual learning environment (Canvas) and an attendance database. Students view their attendance; staff record and review it. The portal signs users in through the university single sign-on, reads course data from Canvas, and stores attendance records in a database.

### 2. Data flow diagram elements

External entities: Student (browser), Staff (browser), Canvas VLE, University SSO (identity provider).

Processes: Web Portal (front end and server), Attendance Service (business logic and access checks), Authentication Handler (validates SSO tokens and Canvas launch requests).

Data stores: Attendance Database, Audit Log.

Trust boundaries: Internet (users' browsers), DMZ (web portal), and internal network (attendance service, database, audit log).

### 3. Data flows

| Flow | From | To | Protocol / data |
| --- | --- | --- | --- |
| F1 Login | Student or Staff | University SSO | HTTPS redirect, credentials |
| F2 Token | University SSO | Authentication Handler | Signed token (SSO assertion) |
| F3 Session | Web Portal | Student or Staff | HTTPS |
| F4 Launch | Canvas VLE | Web Portal | Signed LTI launch request |
| F5 Request | Web Portal | Attendance Service | Internal, user identity and request |
| F6 Query | Attendance Service | Attendance Database | SQL, attendance records |
| F7 Log | Attendance Service | Audit Log | User ID, action, timestamp |

### 4. STRIDE analysis (two mitigations per category)

The threats below were taken from the Threat Modeling Tool analysis for this model, with each one matched to a mitigation in the table.

| STRIDE category | Threat | Mitigations |
| --- | --- | --- |
| Spoofing | An attacker logs in as another student or staff member, or sends a forged Canvas launch. | 1. Require the university SSO with multi-factor authentication for staff accounts.
2. Verify the signature and timestamp on every Canvas LTI launch request before creating a session. |
| Tampering | Attendance records are changed (for example, a student is marked present) or request data is modified in transit. | 1. Enforce HTTPS (TLS 1.2 or higher) on all flows and validate every input on the server.
2. Use parameterised database queries and record every change in the audit log with the user who made it. |
| Repudiation | A staff member denies marking or changing an attendance record. | 1. Log each attendance change with user ID, time, IP address and old and new values.
2. Store the audit log in append-only storage that staff cannot edit. |
| Information disclosure | A student sees another student's attendance (for example, by changing an ID in the URL), or records leak from the database. | 1. Check object-level permissions on every request so students can only see their own records.
2. Encrypt the attendance database at rest and restrict its access to the attendance service account. |
| Denial of service | The portal is flooded at the start of a class, so attendance cannot be recorded. | 1. Apply rate limiting and a web application firewall in front of the portal.
2. Run the portal on scalable hosting and queue attendance submissions if the database slows. |
| Elevation of privilege | A student changes a role parameter to gain staff access, or the database account has more rights than needed. | 1. Enforce role-based access control on the server, not in the browser.
2. Give the attendance service a database account with only the rights it needs (no admin rights). |

### 5. Threats selected from the tool

The tool lists 52 threats for this model: 18 *Mitigation Implemented* and 34 *Not Started*. Eleven were selected, covering all six STRIDE categories. IDs are from `evidence/workshop4-tmt-report.htm`.

| STRIDE category | Threat (tool ID) | Mitigation | Status in tool |
| --- | --- | --- | --- |
| Spoofing | Spoofing the Authentication Handler Process (42) | Each SSO token and Canvas launch is checked before a session is created. | Mitigation Implemented |
| Spoofing | Spoofing the University SSO External Entity (43) | Sign-in is accepted only from the university SSO over HTTPS, and the token signature and audience are checked. | Mitigation Implemented |
| Tampering | Potential Lack of Input Validation for Authentication Handler (44) | Malformed SSO tokens and launch parameters are rejected before parsing. | Mitigation Implemented |
| Tampering | Cross Site Scripting (37) | Output is encoded and input is validated on the server. | Mitigation Implemented |
| Repudiation | Potential Data Repudiation by Authentication Handler (45) | Each login and token event is written to the audit log with user ID and time. | Mitigation Implemented |
| Repudiation | Potential Data Repudiation by Web Portal (36) | Each attendance action is written to the audit log with user ID and time. | Mitigation Implemented |
| Information disclosure | Data Flow Sniffing (46) | Traffic between the user and the Web Portal uses HTTPS. | Mitigation Implemented |
| Denial of service | Potential Process Crash or Stop for Authentication Handler (47) | If the SSO check cannot finish, access is refused and the failure is logged. | Not Started |
| Denial of service | Potential Excessive Resource Consumption for Attendance Service or Attendance Database (12) | Rate limits stop one user using all resources. | Mitigation Implemented |
| Elevation of privilege | Elevation by Changing the Execution Flow in Authentication Handler (51) | The handler runs with minimal permissions and token checks run on the server. | Not Started |
| Elevation of privilege | Elevation by Changing the Execution Flow in Web Portal (40) | The role comes from the server-side session, not a request parameter, and every route checks it. | Not Started |

The tool lists only one Information Disclosure threat (46), so no second entry is needed. The Not Started rows are planned mitigations, not implemented controls.

### 6. Threat model information

Review participants: Umar Tolibov (owner and contributor). Description: web portal that gives students and staff access to Canvas and the attendance database, with university SSO sign-in, Canvas launch requests and an audit log.

## 7. Review of the Figure 6 sample model (Canvas Threat Model)

Components in the Figure 6 sample: Staff User and Student User (external entities); User Workstation, Browser Client, External Boundary Firewall, VPN Gateway, Web Portal Server, Attendance Application, Staff AD Domain Controller and Student AD Domain Controller (processes); Attendance SQL Database (data store); Data Center Trust Border Boundary. Flows use HTTPS, IPsec, IPsec-Authenticated and IPsec Logon Request.

The tool lists 58 threats for this sample model. The mitigations below are derived from the diagram components and flows listed above.

| STRIDE category | Threat (from the diagram) | Two mitigations |
| --- | --- | --- |
| Spoofing | Staff or student credentials are used from an unmanaged workstation to reach the VPN Gateway or AD Domain Controllers. | 1. Require multi-factor authentication on VPN and AD logon.
2. Authenticate workstations with machine certificates (IPsec-Authenticated) so only managed devices connect. |
| Tampering | Requests between Browser Client, Web Portal Server and Attendance Application are altered in transit, or attendance data is changed on the SQL database. | 1. Enforce TLS 1.2 or higher with integrity checks on all HTTPS flows, and IPsec ESP with integrity on the IPsec flows.
2. Validate inputs in the Attendance Application and use database constraints and parameterised queries. |
| Repudiation | A user denies submitting or changing an attendance record, and logs from the portal, firewall and domain controllers cannot be tied to one person. | 1. Write audit logs for every attendance change with user, time and source IP, from the Attendance Application.
2. Forward firewall, VPN and domain controller logs to a central, append-only store. |
| Information disclosure | Student records are read by staff without permission, or intercepted between the Attendance Application and the SQL database. | 1. Apply object-level access checks in the Attendance Application so users see only what their role allows.
2. Encrypt the Attendance SQL Database at rest, and keep the IPsec tunnel between the application and database in place. |
| Denial of service | The External Boundary Firewall or VPN Gateway is overloaded, which blocks both staff and students. | 1. Add a redundant firewall and VPN gateway pair with automatic failover.
2. Apply rate limiting and DDoS protection at the firewall and load balancer in front of the Web Portal Server. |
| Elevation of privilege | A student account gains staff rights because the Student AD Domain Controller trusts the Staff domain, or a web user changes a role parameter. | 1. Keep the Student and Staff AD domains separate, with no trust between them unless it is required.
2. Enforce role checks on the server, and give the Attendance Application a database account with only the rights it needs. |
