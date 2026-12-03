# 6CS031 Cyber Threat Intelligence – Portfolio Evidence

Umar Tolibov (2461872), University of Wolverhampton, Semester 1, 2026-27.

This repository holds the practical portfolio for the module. Each workshop has its own folder containing everything for that workshop: the Word report submitted on Canvas, the Markdown copy for GitHub, screenshots, and any data, notebooks or tool files.

The all-in-one Word document, [Umar-Tolibov-2461872-6CS031-Portfolio.docx](Umar-Tolibov-2461872-6CS031-Portfolio.docx), compiles workshops 1–10 into one file.

| # | Workshop | Word (Canvas) | Markdown (GitHub) | Evidence | Status |
|---|---|---|---|---|---|
| 1 | Threat types and Shodan exposure search | [docx](Workshop01-Shodan/Umar-Tolibov-2461872-6CS031-Workshop01-Shodan.docx) | [md](Workshop01-Shodan/Workshop01-Shodan.md) | [screenshots](Workshop01-Shodan/screenshots) | Complete |
| 2 | Person of Interest investigation with Maltego | [docx](Workshop02-Maltego/Umar-Tolibov-2461872-6CS031-Workshop02-Maltego.docx) | [md](Workshop02-Maltego/Workshop02-Maltego.md) | [screenshots and graphs](Workshop02-Maltego/screenshots) | Complete |
| 3 | Malware analysis with ANY.RUN | [docx](Workshop03-ANYRUN/Umar-Tolibov-2461872-6CS031-Workshop03-ANYRUN.docx) | [md](Workshop03-ANYRUN/Workshop03-ANYRUN.md) | [screenshots](Workshop03-ANYRUN/screenshots) | Complete |
| 4 | Threat modelling with Microsoft TMT | [docx](Workshop04-ThreatModelling/Umar-Tolibov-2461872-6CS031-Workshop04-ThreatModelling.docx) | [md](Workshop04-ThreatModelling/Workshop04-ThreatModelling.md) | [TMT model and report](Workshop04-ThreatModelling/evidence) | Complete |
| 5 | Machine learning for IDS (KDD Cup 99) | [docx](Workshop05-IDS/Umar-Tolibov-2461872-6CS031-Workshop05-IDS.docx) | [md](Workshop05-IDS/Workshop05-IDS.md) | [notebooks, results, screenshots](Workshop05-IDS) | Complete |
| 6 | Dark web and the Hidden Service Protocol | [docx](Workshop06-DarkWeb/Umar-Tolibov-2461872-6CS031-Workshop06-DarkWeb.docx) + [Task 1 docx](Workshop06-DarkWeb/Umar-Tolibov-2461872-6CS031-Workshop06-Task1-Ransomware-Summary.docx) | [md](Workshop06-DarkWeb/Workshop06-DarkWeb.md) + [Task 1 md](Workshop06-DarkWeb/Workshop06-Task1-Ransomware-Summary.md) | [screenshots](Workshop06-DarkWeb/screenshots) | Complete (Task 1: group sites not reached, see report) |
| 7 | Wazuh: installation and agents | [docx](Workshop07-Wazuh/Umar-Tolibov-2461872-6CS031-Workshop07-Wazuh.docx) | [md](Workshop07-Wazuh/Workshop07-Wazuh.md) | [screenshots](Workshop07-Wazuh/screenshots) | Complete (vulnerability scan incomplete, see report) |
| 8 | Wazuh: detecting a brute-force attack | [docx](Workshop08-Wazuh/Umar-Tolibov-2461872-6CS031-Workshop08-Wazuh.docx) | [md](Workshop08-Wazuh/Workshop08-Wazuh.md) | [screenshots](Workshop08-Wazuh/screenshots) | Complete |
| 9 | Introduction to MISP: setup | [docx](Workshop09-MISP-Setup/Umar-Tolibov-2461872-6CS031-Workshop09-MISP-Setup.docx) | [md](Workshop09-MISP-Setup/Workshop09-MISP-Setup.md) | [screenshots](Workshop09-MISP-Setup/screenshots) | Complete |
| 10 | Threat intelligence sharing with MISP | [docx](Workshop10-MISP/Umar-Tolibov-2461872-6CS031-Workshop10-MISP.docx) | [md](Workshop10-MISP/Workshop10-MISP.md) | [screenshots](Workshop10-MISP/screenshots) | Complete (sample details from search results, see report) |


## Workshop summaries

- **Workshop 1 – Shodan.** Five threat types (phishing, ransomware, DDoS, botnets, MITM) defined, then exposure searches for open services.
- **Workshop 2 – Maltego.** OSINT link analysis of a person of interest, using public pages and archived copies, with personal contact details left out.
- **Workshop 3 – ANY.RUN.** Dynamic analysis of malware samples, including DCRat, with ATT&CK mapping and indicators of compromise.
- **Workshop 4 – Threat modelling.** Data flow diagram of a student and staff attendance portal linked to Canvas, analysed with STRIDE and matched to mitigations.
- **Workshop 5 – ML for IDS.** Classifiers trained on a personalised KDD Cup 99 sample, with feature-importance and RFE analysis.
- **Workshop 6 – Dark web.** The Hidden Service Protocol explained, plus the main attacks on Tor (traffic correlation, Sybil relays) and an optional ransomware-site survey (the group sites did not open, see report).
- **Workshop 7 – Wazuh install.** Wazuh server with an Ubuntu agent (in place of the Windows agents), then alerts, vulnerabilities and other dashboard modules.
- **Workshop 8 – Brute force.** Wazuh agent on Ubuntu, Nmap scan and Hydra SSH brute force from an attacker container (in place of Kali), investigated in Threat Hunting with MITRE ATT&CK mapping.
- **Workshop 9 – MISP setup.** MISP installed in Docker, then organisation and user setup, galaxies and taxonomies, and TLP tags.
- **Workshop 10 – MISP sharing.** A Cobalt Strike phishing report turned into a MISP event with MITRE and Malpedia clusters, file and network indicators, and three sample events.

## Note

All data comes from public sources or from labs run locally in isolated environments. Personal contact details are left out of the write-ups.
