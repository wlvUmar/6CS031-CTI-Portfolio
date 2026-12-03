# Workshop 7: Introduction to Wazuh – Installation and Agent Configuration

**Student:** Umar Tolibov (2461872)
**Module:** 6CS031 Cyber Threat Intelligence, Semester 1, 2026-27
**Lab environment:** Docker containers on one laptop, in place of the Azure lab. See *Changes from the lab sheet*.

## 1. Setup and deployment

Wazuh is an open-source security platform. The manager receives events from agents, the indexer stores alerts, and the dashboard displays them.

The stack was started from the official `wazuh-docker` project (single-node, version 4.14.11). The dashboard was opened at `https://localhost`. The Ubuntu endpoint was registered as agent `001`, named `Ubuntu_lab`.

![Endpoints Summary showing the Ubuntu agent as active](screenshots/W7_agents_registered.png)

## 2. Monitored endpoints

**Q1. How many endpoints are being monitored on the dashboard?**

One endpoint: `Ubuntu_lab` (agent 001). Agent 000 is the Wazuh manager itself.

| Agent ID | Name | IP address | Operating system | Status | Agent version |
|---|---|---|---|---|---|
| 000 | wazuh.manager | 127.0.0.1 | Amazon Linux 2023 (container base image) | Active | Wazuh v4.14.11 |
| 001 | Ubuntu_lab | 172.18.0.6 | Ubuntu 22.04.5 LTS | Active | Wazuh v4.14.11 |

![Details of the Ubuntu_lab agent](screenshots/W7_active_agents_details.png)

## 3. Alerts per endpoint

**Q2. How many critical, high and medium alerts are shown for each endpoint? What caused each critical and high alert?**

Rule levels run from 0 to 15. The bands below (critical 15+, high 12–14, medium 7–11, low 0–6) are a common grouping, not one set by the lab sheet. Counts are for the last 24 hours.

| Endpoint | Critical (15+) | High (12–14) | Medium (7–11) | Low (0–6) |
|---|---|---|---|---|
| Ubuntu_lab (001) | 0 | 1 | 96 | 175 |

**Cause of the high alert:** rule 40112, *Multiple authentication failures followed by a success* (level 12), from the brute-force test in workshop 8. Most medium alerts are SSH failures from the same test, plus routine session and agent events.

![Alert counts shown on the dashboard home page](screenshots/W7_alerts_overview.png)

## 4. Vulnerability detection

**Q3. How many critical vulnerabilities are shown for each endpoint? Research the CVEs behind each one.**

| Endpoint | Critical vulnerabilities shown by Wazuh | Reason |
|---|---|---|
| Ubuntu_lab (001) | 0 | The vulnerability scanner had not finished building its database, so it had no records at the time of writing. |

Wazuh matches installed packages against an 11 GB CVE feed. On this laptop the feed filled the disk, and the scanner still had no results after a restart.

As a manual check, I compared two CVEs from Ubuntu's security notices with the installed packages:

| Package | Installed version | CVE (from notice) | Fixed in Ubuntu 22.04 | Patched? |
|---|---|---|---|---|
| openssh-server | 1:8.9p1-3ubuntu0.18 | CVE-2026-59995: sftp could write downloaded files to unintended locations | 1:8.9p1-3ubuntu0.16 ([USN-8533-1](https://ubuntu.com/security/notices/USN-8533-1)) | Yes |
| curl / libcurl4 | 7.81.0-1ubuntu1.30 | CVE-2026-18924: HTTP/2 Server Push streams could crash curl or allow code execution | 7.81.0-1ubuntu1.29 ([USN-8820-1](https://ubuntu.com/security/notices/USN-8820-1)) | Yes |

Both installed versions are newer than the fixed versions, so both CVEs appear patched. The notices give no CVSS scores, so I have not labelled them critical. Ubuntu back-ports fixes without changing the upstream version, so the notice's fixed-version list is the reliable check.

![Ubuntu security notice for OpenSSH, with CVE-2026-59995 visible](screenshots/W7_cve_openssh_notice.png)

![Ubuntu security notice for curl, with CVE-2026-18924 visible](screenshots/W7_cve_curl_notice.png)

## 5. Other Wazuh capabilities

- **Threat hunting:** searches indexed events, as used in workshop 8.
- **File integrity monitoring:** alerts when watched files change.
- **Configuration assessment:** the CIS Ubuntu 22.04 check scored 50%.
- **MITRE ATT&CK mapping:** links alerts to attacker techniques.
- **Compliance views:** group alerts by frameworks such as PCI DSS, GDPR and HIPAA.

## 6. Reflection

Wazuh turns raw logs into prioritised alerts: an agent sends events, rules score them, and the dashboard shows them. Rule levels separate a noisy stream from a short list an analyst can act on, which is the real value of the tool. Setup was slower than the lab suggested. The 11 GB vulnerability database filled the disk and kept the scanner busy, so I could not get Wazuh's CVE results in time. Checking the packages by hand showed that the version number alone does not prove a fix on Ubuntu, because fixes are back-ported into the same upstream version. For a real deployment I would plan disk and memory first, and confirm the vulnerability feed has finished before trusting its results.

## Changes from the lab sheet

- **No Azure lab, no Windows endpoints.** Docker containers on one laptop; the only endpoint is Ubuntu 22.04.
- **Agent name.** `Ubuntu_lab`, not the student-number format.

## References

1. Wazuh Documentation (2026) *Wazuh 4.14 Documentation*. Available at: https://documentation.wazuh.com/current/index.html (Accessed: 3 December 2026).
2. MITRE Corporation (2026) *MITRE ATT&CK*. Available at: https://attack.mitre.org/ (Accessed: 3 December 2026).
3. NIST (no date) *National Vulnerability Database*. Available at: https://nvd.nist.gov/ (Accessed: 3 December 2026).
4. Canonical (2026) *USN-8533-1: OpenSSH vulnerabilities*. Available at: https://ubuntu.com/security/notices/USN-8533-1 (Accessed: 3 December 2026).
5. Canonical (2026) *USN-8820-1: curl vulnerabilities*. Available at: https://ubuntu.com/security/notices/USN-8820-1 (Accessed: 3 December 2026).
