# Workshop 8: Detecting a Brute-Force Attack with Wazuh

**Student:** Umar Tolibov (2461872)
**Module:** 6CS031 Cyber Threat Intelligence, Semester 1, 2026-27
**Lab environment:** Docker containers on one laptop, in place of the Azure lab (see Changes from the lab sheet).

## 1. Lab machines

| Machine | Role | Username | Password |
|---|---|---|---|
| Wazuh server | SIEM manager and dashboard | `admin` (dashboard) | Omitted |
| Ubuntu 22.04 container | Monitored endpoint and attack target | `student` | Omitted (lab default) |
| Ubuntu 22.04 attacker container | Hydra and Nmap, in place of Kali | Not applicable | Not applicable |

Passwords are omitted deliberately.

## 2. Installing the Wazuh agent on Ubuntu

The endpoint was registered from the dashboard's *Deploy new agent* wizard (DEB amd64, `default` group). The generated command was run, then the agent was started:

```bash
sudo systemctl daemon-reload
sudo systemctl enable wazuh-agent
sudo systemctl start wazuh-agent
```

It registered as agent 001, `Ubuntu_lab`, and showed as active.

The first Hydra run produced no SSH alerts because the agent was not reading `/var/log/auth.log`, where SSH logins are recorded. A `<localfile>` entry for that file was added to `ossec.conf`, the agent was restarted, and the attack was rerun.

![Endpoints Summary showing the Ubuntu agent](screenshots/W8_agents_dashboard.png)

## 3. Attack simulation from the attacker container

**Port scan:** `nmap -sV -O <endpoint-ip>` (`-sV` detects service versions; `-O` attempts OS detection) (Nmap Project, no date) found one open port, `22/tcp`, running OpenSSH 8.9p1 Ubuntu 3ubuntu0.18.

**Brute force:** the command was:

```bash
hydra -l student -P /usr/share/wordlists/wfuzz/others/common_pass.txt ssh://<endpoint-ip>
```

Hydra found a valid password for `student` on attempt 31 of 52 (van Hauser and Roesler, no date).

## 4. Detection in Wazuh

The events were found in *Threat hunting → Events*.

**Q1. Detection of the brute-force attack.**

The attack was detected. Rule 5763, *sshd: brute force trying to get access to the system*, and rule 5760, *sshd: authentication failed*, fired repeatedly during the burst of failed logins that preceded the successful login. Rule 40112, *Multiple authentication failures followed by a success*, fired once, when Hydra found the password. The 34 failures came from one source address in a short burst.

![Threat hunting event list showing the burst of failed SSH logins](screenshots/W8_event_list_bruteforce.png)

**Q2. Source IP of the attack and comparison with Kali Linux.**

| Field | Value |
|---|---|
| `data.srcip` (from the events) | `172.18.0.5` |
| Attacker container IP (`ip a`) | `172.18.0.5` |
| Same machine as Kali? | Not Kali: the source IP matches the attacker container (172.18.0.5), which was used in place of Kali Linux. |

![Event details showing data.srcip 172.18.0.5](screenshots/W8_event_srcip_kali.png)

**Q3. MITRE ATT&CK mapping.**

| Rule | Description | MITRE ATT&CK technique |
|---|---|---|
| 5763 | sshd: brute force trying to get access to the system | T1110 Brute Force |
| 5760 | sshd: authentication failed | T1021.004 Remote Services: SSH, T1110.001 Password Guessing |
| 40112 | Multiple authentication failures followed by a success | T1078 Valid Accounts, T1110 Brute Force |

Rule 40112 matters most because it shows the attacker moved from failed guesses to a valid login. Wazuh maps each rule to MITRE ATT&CK techniques (MITRE Corporation, 2026).

## 5. Reflection

As the first run showed, a SIEM only sees what it is set up to collect. Rule 5763 flags the pattern and 40112 confirms the outcome, so 40112 takes priority. Here the source was an internal container; in a real incident I would check whether it was internal or external.

## Changes from the lab sheet

- **No Azure or Hyper-V.** All three machines ran as Docker containers on one laptop.
- **Attacker.** Ubuntu 22.04 with Hydra and Nmap, in place of Kali Linux.
- **Agent name.** `Ubuntu_lab`, not the student-number format.
- **Username.** Hydra used `student`, the Linux user on the target, instead of a personal name.

## References

MITRE Corporation (2026) *T1110: Brute Force*, *MITRE ATT&CK*. Available at: https://attack.mitre.org/techniques/T1110/.

Nmap Project (no date) *Nmap Reference Guide*. Available at: https://nmap.org/book/man.html.

van Hauser, C. and Roesler, D. (no date) *THC-Hydra*. Available at: https://github.com/vanhauser-thc/thc-hydra.
