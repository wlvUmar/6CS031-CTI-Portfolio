# 6CS031 Cyber Threat Intelligence: Practical Portfolio

Umar Tolibov (2461872) · University of Wolverhampton · 2026-27

Ten workshop write-ups. The workshops cover reconnaissance, malware analysis, threat modelling, detection, the dark web and intelligence sharing. Each report below opens directly on GitHub. The Word copies are the versions submitted on Canvas.

**Full portfolio in one file:** [Umar-Tolibov-2461872-6CS031-Portfolio.docx](Umar-Tolibov-2461872-6CS031-Portfolio.docx)

---

## Reconnaissance and OSINT

**Workshop 1: Threat types and Shodan.** Five common threat types are defined. Shodan searches then locate a UK FTP host and three exposed services: a MongoDB 2.6.3 database, an nginx 1.18.0 server and a Modbus PLC runtime.
[Report](Workshop01-Shodan/Workshop01-Shodan.md) · [Word](Workshop01-Shodan/Umar-Tolibov-2461872-6CS031-Workshop01-Shodan.docx) · [Screenshots](Workshop01-Shodan/screenshots)

**Workshop 2: Person-of-interest investigation with Maltego.** A Maltego link analysis of a public figure, built from public pages and archived copies. Personal contact details are left out.
[Report](Workshop02-Maltego/Workshop02-Maltego.md) · [Word](Workshop02-Maltego/Umar-Tolibov-2461872-6CS031-Workshop02-Maltego.docx) · [Screenshots and graphs](Workshop02-Maltego/screenshots)

## Malware and threat modelling

**Workshop 3: Malware analysis with ANY.RUN.** Three samples were run in the sandbox: an AgentTesla infostealer, a DCRat remote access trojan and a third sample. Each has its process tree, indicators of compromise and MITRE ATT&CK mapping.
[Report](Workshop03-ANYRUN/Workshop03-ANYRUN.md) · [Word](Workshop03-ANYRUN/Umar-Tolibov-2461872-6CS031-Workshop03-ANYRUN.docx) · [Screenshots](Workshop03-ANYRUN/screenshots)

**Workshop 4: Threat modelling with Microsoft TMT.** A data flow diagram of a student and staff attendance portal linked to Canvas. The tool generated 52 threats. Eleven are discussed, covering all six STRIDE categories, followed by a review of the sheet's sample model.
[Report](Workshop04-ThreatModelling/Workshop04-ThreatModelling.md) · [Word](Workshop04-ThreatModelling/Umar-Tolibov-2461872-6CS031-Workshop04-ThreatModelling.docx) · [TMT model and report](Workshop04-ThreatModelling/evidence)

## Detection and monitoring

**Workshop 5: Machine learning for intrusion detection.** Classifiers were compared on a personalised sample of KDD Cup 99, and XGBoost scored highest. Feature importance and RFE reduce the data to 15 features.
[Report](Workshop05-IDS/Workshop05-IDS.md) · [Word](Workshop05-IDS/Umar-Tolibov-2461872-6CS031-Workshop05-IDS.docx) · [Notebooks](Workshop05-IDS/notebooks) · [Results](Workshop05-IDS/results)

**Workshop 7: Wazuh installation and agents.** A Wazuh 4.14.11 stack with an Ubuntu agent. The report covers alert counts by severity, a vulnerability scan (no critical findings) and the dashboard's other modules.
[Report](Workshop07-Wazuh/Workshop07-Wazuh.md) · [Word](Workshop07-Wazuh/Umar-Tolibov-2461872-6CS031-Workshop07-Wazuh.docx) · [Screenshots](Workshop07-Wazuh/screenshots)

**Workshop 8: Detecting an SSH brute-force attack.** An Nmap scan and a Hydra attack were launched from an attacker container. Wazuh flagged the failed logins and the successful login that followed, and mapped them to ATT&CK.
[Report](Workshop08-Wazuh/Workshop08-Wazuh.md) · [Word](Workshop08-Wazuh/Umar-Tolibov-2461872-6CS031-Workshop08-Wazuh.docx) · [Screenshots](Workshop08-Wazuh/screenshots)

## Dark web

**Workshop 6: The Hidden Service Protocol.** Explains how onion services connect clients through a rendezvous point, and covers the main attacks on Tor. An optional second task surveys a list of ransomware leak sites.
[Report](Workshop06-DarkWeb/Workshop06-DarkWeb.md) · [Task 1 report](Workshop06-DarkWeb/Workshop06-Task1-Ransomware-Summary.md) · [Word](Workshop06-DarkWeb/Umar-Tolibov-2461872-6CS031-Workshop06-DarkWeb.docx) · [Task 1 Word](Workshop06-DarkWeb/Umar-Tolibov-2461872-6CS031-Workshop06-Task1-Ransomware-Summary.docx) · [Screenshots](Workshop06-DarkWeb/screenshots)

## Intelligence sharing

**Workshop 9: Setting up MISP.** MISP was installed in Docker, then the organisation, users, galaxies, taxonomies and TLP tags were configured.
[Report](Workshop09-MISP-Setup/Workshop09-MISP-Setup.md) · [Word](Workshop09-MISP-Setup/Umar-Tolibov-2461872-6CS031-Workshop09-MISP-Setup.docx) · [Screenshots](Workshop09-MISP-Setup/screenshots)

**Workshop 10: Sharing threat intelligence with MISP.** A public Cobalt Strike phishing report becomes a MISP event with ATT&CK and Malpedia clusters and file and network indicators. Three more events record samples from three malware families: Cobalt Strike, AsyncRAT and Remcos RAT.
[Report](Workshop10-MISP/Workshop10-MISP.md) · [Word](Workshop10-MISP/Umar-Tolibov-2461872-6CS031-Workshop10-MISP.docx) · [Screenshots](Workshop10-MISP/screenshots)

---

## Lab environment

The labs ran locally on one laptop instead of the university's Azure lab:

- **Wazuh 4.14.11** and **MISP 2.5.53** ran in Docker, with an Ubuntu container as the monitored endpoint and a second container as the attacker.
- **ANY.RUN** (online sandbox) was used for the malware analysis, and the **Microsoft Threat Modeling Tool** for Workshop 4.
- The Workshop 5 models were trained in Python notebooks.

The Wazuh and MISP reports (Workshops 7 to 10) each end with a *Changes from the lab sheet* section that lists how the setup differed from the brief.

## Data and ethics

All data comes from public sources or from labs run in isolated local environments. No live system was accessed without permission. Credentials found during malware analysis and personal contact details are withheld.
