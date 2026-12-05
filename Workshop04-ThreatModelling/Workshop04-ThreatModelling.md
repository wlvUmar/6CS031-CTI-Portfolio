## Threat Model: Student and Staff Attendance Portal linked to Canvas VLE

### 1. System description

A web-based portal lets students and staff reach Canvas and an attendance database. Students view attendance; staff record and review it. Users sign in through university single sign-on, and the portal reads course data from Canvas.

### 2. Data flow diagram elements

External entities: Student (browser), Staff (browser), Canvas VLE, University SSO (identity provider).

Processes: Web Portal (front end and server), Attendance Service (business logic and access checks), Authentication Handler (validates SSO tokens and Canvas launch requests).

Data stores: Attendance Database, Audit Log.

Trust boundaries: the internet (users' browsers) and the internal network (attendance service, database, audit log). The web portal sits between them.

### 3. Data flows

| Flow | From | To | Protocol / data |
| --- | --- | --- | --- |
| F1 Login | Student or Staff | University SSO | HTTPS redirect, credentials |
| F2 Token | University SSO | Authentication Handler | Signed token (SSO assertion) |
| F3 Session | Student or Staff | Web Portal | HTTPS |
| F4 Launch | Canvas VLE | Web Portal | Signed LTI launch request |
| F5 Request | Web Portal | Attendance Service | Internal, user identity and request |
| F6 Query | Attendance Service | Attendance Database | SQL, attendance records |
| F7 Log | Attendance Service | Audit Log | User ID, action, timestamp |

### 4. STRIDE analysis

Section 5 lists the matching threats from the tool.

| STRIDE category | Threat | Mitigations |
| --- | --- | --- |
| Spoofing | An attacker logs in as another student or staff member, or sends a forged Canvas launch. | 1. Require the university SSO with multi-factor authentication for staff accounts.<br>2. Verify the signature and timestamp on every Canvas LTI launch request before creating a session. |
| Tampering | Attendance records are changed (for example, a student is marked present) or request data is modified in transit. | 1. Enforce HTTPS (TLS 1.2 or higher) on all flows and validate every input on the server.<br>2. Use parameterised database queries and record every change in the audit log with the user who made it. |
| Repudiation | A staff member denies marking or changing an attendance record. | 1. Log each attendance change with user ID, time, IP address and old and new values.<br>2. Store the audit log in append-only storage that staff cannot edit. |
| Information disclosure | A student sees another student's attendance (for example, by changing an ID in the URL), or records leak from the database. | 1. Check object-level permissions on every request so students can only see their own records.<br>2. Encrypt the attendance database at rest and restrict its access to the attendance service account. |
| Denial of service | The portal is flooded at the start of a class, so attendance cannot be recorded. | 1. Apply rate limiting and a web application firewall in front of the portal.<br>2. Run the portal on scalable hosting and queue attendance submissions if the database slows. |
| Elevation of privilege | A student changes a role parameter to gain staff access, or the database account has more rights than needed. | 1. Enforce role-based access control on the server, not in the browser.<br>2. Give the attendance service a database account with only the rights it needs (no admin rights). |

### 5. Threats selected from the tool

The tool lists 52 threats: 18 *Mitigation Implemented* and 34 *Not Started*. Eleven were selected, covering all six STRIDE categories. IDs are from `evidence/workshop4-tmt-report.htm`.

| STRIDE category | Threat (tool ID) | Mitigation | Status in tool |
| --- | --- | --- | --- |
| Spoofing | Spoofing the Authentication Handler Process (42) | The Authentication Handler is registered with University SSO and identified by its TLS certificate, so the SSO releases tokens only to the genuine handler. | Mitigation Implemented |
| Spoofing | Spoofing the University SSO External Entity (43) | University SSO is authenticated to the Authentication Handler with mutual TLS and a pre-registered trust certificate, so only the genuine SSO can send tokens. The handler accepts tokens only from that trusted issuer and checks their signature, so an attacker cannot impersonate the SSO. | Mitigation Implemented |
| Tampering | Potential Lack of Input Validation for Authentication Handler (44) | The portal checks and cleans user input before using it, so unexpected or malicious input is rejected. | Mitigation Implemented |
| Tampering | Cross Site Scripting (37) | The portal checks and cleans user input before using it, so unexpected or malicious input is rejected. | Mitigation Implemented |
| Repudiation | Potential Data Repudiation by Authentication Handler (45) | The portal logs user actions with the user and time, so a user cannot later deny an action that was recorded. | Mitigation Implemented |
| Repudiation | Potential Data Repudiation by Web Portal (36) | The portal logs user actions with the user and time, so a user cannot later deny an action that was recorded. | Mitigation Implemented |
| Information disclosure | Data Flow Sniffing (46) | The SSO token is sent to the Authentication Handler over TLS, so it is encrypted in transit and cannot be read by someone watching the traffic. | Mitigation Implemented |
| Denial of service | Potential Process Crash or Stop for Authentication Handler (47) | No mitigation is recorded in the tool. Planned: if the SSO check cannot finish, access is refused and the failure is logged. | Not Started |
| Denial of service | Potential Excessive Resource Consumption for Attendance Service or Attendance Database (12) | The portal limits how many requests one user can send in a set time, so one user cannot consume all the resources. | Mitigation Implemented |
| Elevation of privilege | Elevation by Changing the Execution Flow in Authentication Handler (51) | No mitigation is recorded in the tool. Planned: the handler runs with minimal permissions, and token checks run on the server. | Not Started |
| Elevation of privilege | Elevation by Changing the Execution Flow in Web Portal (40) | No mitigation is recorded in the tool. Planned: the role comes from the server-side session, not a request parameter, and every route checks it. | Not Started |

Information Disclosure has only one tool threat (46). Not Started rows show planned mitigations, not implemented controls.

### 6. Threat model information

Review participants: Umar Tolibov (owner and contributor). Description: web portal for students and staff access to Canvas and the attendance database, with SSO sign-in, Canvas launch requests and an audit log.
### 7. Review of the Figure 6 sample model

Figure 6 components: Staff User and Student User (external entities); User Workstation, Browser Client, External Boundary Firewall, VPN Gateway, Web Portal Server, Attendance Application, Staff AD Domain Controller and Student AD Domain Controller (processes); Attendance SQL Database (data store); Data Center Trust Border Boundary. Flows use HTTPS, IPsec, IPsec-Authenticated and IPsec Logon Request.

The 58 tool-generated threats for Figure 6 were not available, so the threats and mitigations below are derived from the diagram.

| STRIDE category | Threat (from the diagram) | Mitigation |
| --- | --- | --- |
| Spoofing | Stolen staff or student credentials are used to log on to the VPN Gateway or AD Domain Controllers. | Require multi-factor authentication on VPN and AD logon. |
| Spoofing | An unmanaged workstation connects to the VPN Gateway in place of a managed device. | Authenticate workstations with machine certificates (IPsec-Authenticated) so only managed devices connect. |
| Tampering | Requests between Browser Client, Web Portal Server and Attendance Application are altered in transit. | Enforce TLS 1.2 or higher with integrity checks on all HTTPS flows, and IPsec ESP with integrity on the IPsec flows. |
| Tampering | Attendance data is changed on the Attendance SQL Database through malicious input. | Validate inputs in the Attendance Application and use database constraints and parameterised queries. |
| Repudiation | A user denies submitting or changing an attendance record. | Write audit logs for every attendance change with user, time and source IP, from the Attendance Application. |
| Repudiation | Logs from the portal, firewall and domain controllers are altered or cannot be tied to one person. | Forward firewall, VPN and domain controller logs to a central, append-only store. |
| Information disclosure | Student records are read by staff without permission. | Apply object-level access checks in the Attendance Application so users see only what their role allows. |
| Information disclosure | Student records are intercepted between the Attendance Application and the SQL database, or read from its storage. | Encrypt the Attendance SQL Database at rest, and keep the IPsec tunnel between the application and database in place. |
| Denial of service | The External Boundary Firewall or VPN Gateway fails or is overloaded, which blocks both staff and students. | Add a redundant firewall and VPN gateway pair with automatic failover. |
| Denial of service | The Web Portal Server is flooded with requests. | Apply rate limiting and DDoS protection at the firewall and load balancer in front of the Web Portal Server. |
| Elevation of privilege | A student account gains staff rights because the Student AD Domain Controller trusts the Staff domain. | Keep the Student and Staff AD domains separate, with no trust between them unless it is required. |
| Elevation of privilege | A web user changes a role parameter to gain staff access to the Attendance Application. | Enforce role checks on the server, and give the Attendance Application a database account with only the rights it needs. |
