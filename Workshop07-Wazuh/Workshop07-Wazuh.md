# Workshop 7: Introduction to Wazuh – Installation and Agent Configuration

**Student:** Umar Tolibov (2461872)
**Module:** 6CS031 Cyber Threat Intelligence, Semester 1, 2026-27
**Lab environment:** Docker containers on one laptop, in place of the Azure lab (see Changes from the lab sheet).

## 1. Setup and deployment

Wazuh is an open-source security platform. The manager receives events from agents, the indexer stores alerts, and the dashboard displays them.

The stack was started from the official `wazuh-docker` project (single-node, version 4.14.11). The dashboard was opened at `https://localhost`. The Ubuntu endpoint was registered as agent `001`, named `Ubuntu_lab`.

![Endpoints Summary showing the Ubuntu agent as active](screenshots/W7_agents_registered.png)

## 2. Monitored endpoints

**Q1. Monitored endpoints**

One endpoint: `Ubuntu_lab` (agent 001). Agent 000 is the Wazuh manager itself.

| Agent ID | Name | IP address | Operating system | Status | Agent version |
|---|---|---|---|---|---|
| 000 | wazuh.manager | 127.0.0.1 | Amazon Linux 2023 (container base image) | Active | Wazuh v4.14.11 |
| 001 | Ubuntu_lab | 172.18.0.6 | Ubuntu 22.04.5 LTS | Active | Wazuh v4.14.11 |

![Details of the Ubuntu_lab agent](screenshots/W7_active_agents_details.png)

## 3. Alerts per endpoint

**Q2. Alerts per endpoint and their causes**

Rule levels run from 0 to 15. The lab sheet does not define severity bands, so the bands below are those the Wazuh dashboard uses. Counts cover the last 24 hours.

| Endpoint | Critical (15+) | High (12–14) | Medium (7–11) | Low (0–6) |
|---|---|---|---|---|
| Ubuntu_lab (001) | 0 | 0 | 173 | 416 |

**Critical and high alerts:** none were shown, so there was no cause to identify. The 173 medium alerts were not broken down by rule.

![Alert counts shown on the dashboard home page](screenshots/W7_alerts_overview.png)

## 4. Vulnerability detection

**Q3. Critical vulnerabilities and related CVEs**

| Endpoint | Critical vulnerabilities shown by Wazuh | Other severities |
|---|---|---|
| Ubuntu_lab (001) | 0 | 24 high, 24 medium and 20 unscored (68 in total) |

No critical vulnerabilities were shown, so there were no critical CVEs to research. The 68 findings come from 17 CVEs, each reported against the same four Kerberos (krb5) library packages. The manager (agent 000) returned no vulnerability results.

## 5. Other Wazuh capabilities

- **Threat hunting:** searches indexed events, as used in workshop 8.
- **File integrity monitoring:** alerts when watched files change.
- **Configuration assessment:** checks endpoints against configuration policies; no result was recorded.
- **MITRE ATT&CK mapping:** links alerts to attacker techniques.
- **Compliance views:** group alerts by frameworks such as PCI DSS, GDPR and HIPAA.

## 6. Reflection

The main practical benefit is that rule levels reduce a noisy event stream to a shorter list an analyst can act on. The 11 GB vulnerability feed took about three hours to import on a spinning disk before the first scan could run. For a real deployment, disk speed and capacity should be planned in advance.

## Changes from the lab sheet

- **No Azure lab, no Windows endpoints.** Docker containers on one laptop; the only endpoint is Ubuntu 22.04.
- **Agent name.** `Ubuntu_lab`, not the student-number format.

## References

1. Wazuh Documentation (2026) *Wazuh 4.14 Documentation*. Available at: https://documentation.wazuh.com/current/index.html.
2. MITRE Corporation (2026) *MITRE ATT&CK*. Available at: https://attack.mitre.org/.
3. NIST (no date) *National Vulnerability Database*. Available at: https://nvd.nist.gov/.
