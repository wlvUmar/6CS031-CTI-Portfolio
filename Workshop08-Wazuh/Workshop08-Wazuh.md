# Workshop 8: Detecting a Brute-Force Attack with Wazuh

**Student:** Umar Tolibov (2461872)
**Module:** 6CS031 Cyber Threat Intelligence, Semester 1, 2026-27
**Lab environment:** Docker containers on one laptop, in place of the Azure lab. See *Changes from the lab sheet*.

## 1. Lab machines

| Machine | Role | Username | Password |
|---|---|---|---|
| Wazuh server | SIEM manager and dashboard | `admin` (dashboard) | Omitted |
| Ubuntu 22.04 container | Monitored endpoint and attack target | `student` | Omitted (lab default) |
| Ubuntu 22.04 attacker container | Hydra and Nmap, in place of Kali | Not applicable | Not applicable |

Passwords are left out on purpose. They are lab defaults and should not appear in a shared document.

## 2. Installing the Wazuh agent on Ubuntu

The endpoint was registered from the dashboard's *Deploy new agent* wizard (DEB amd64, `default` group). The generated command was run on the endpoint, then the agent was started:

```bash
sudo systemctl daemon-reload
sudo systemctl enable wazuh-agent
sudo systemctl start wazuh-agent
```

It registered as agent 001, `Ubuntu_lab`, and showed as active.

The first Hydra run produced no SSH alerts. The agent was not reading `/var/log/auth.log`, where SSH logins are recorded. I added a `<localfile>` entry for that file to `ossec.conf`, restarted the agent and reran the attack. The rerun produced the alerts in section 4, which confirmed the fix.

![Endpoints Summary showing the Ubuntu agent](screenshots/W8_agents_dashboard.png)

## 3. Attack simulation from the attacker container

**Port scan:** `nmap -sV -O <endpoint-ip>` (`-sV` detects service versions; `-O` tries to identify the operating system from how the host responds) found one open port, `22/tcp`, running OpenSSH 8.9p1 Ubuntu 3ubuntu0.18. The other 999 ports were closed. Version details matter because they show which known vulnerabilities could apply to the service.

**Brute force:** the command was:

```bash
hydra -l student -P /usr/share/wordlists/wfuzz/others/common_pass.txt ssh://<endpoint-ip>
```

Hydra found a valid password for `student` on attempt 31 of 52: `password`. The valid password was 31st in a 52-entry list, so about 60 per cent of the candidates were tried.

## 4. Detection in Wazuh

The events were found in *Threat hunting → Events*, filtered to the Ubuntu agent.

**Q1. Can you spot the brute-force attack?**

Yes. Rule 5763, *sshd: brute force trying to get access to the system*, and rule 5760, *sshd: authentication failed*, fired 34 times. Rule 40112, *Multiple authentication failures followed by a success*, fired once, when Hydra found the password. The 34 failures came from one source address in a short burst, which is the pattern that separates brute force from ordinary mistyped passwords.

![Threat hunting event list showing the burst of failed SSH logins](screenshots/W8_event_list_bruteforce.png)

**Q2. What is the source IP of the attack? Is it your Kali Linux machine?**

| Field | Value |
|---|---|
| `data.srcip` (from the events) | `172.18.0.5` |
| Attacker container IP (`ip a`) | `172.18.0.5` |
| Same machine as Kali? | No. The attacker container is a stand-in for Kali. |

![Event details showing data.srcip 172.18.0.5](screenshots/W8_event_srcip_kali.png)

**Q3. Which MITRE ATT&CK techniques is the attack mapped to?**

| Rule | Description | MITRE ATT&CK technique |
|---|---|---|
| 5763 | sshd: brute force trying to get access to the system | T1110 Brute Force |
| 5760 | sshd: authentication failed | T1021.004 Remote Services: SSH, T1110.001 Password Guessing |
| 40112 | Multiple authentication failures followed by a success | T1078 Valid Accounts, T1110 Brute Force |

Rule 40112 matters most: it shows the attacker went from failed guesses to a valid login.

## 5. Reflection

The attack appeared in Wazuh within minutes. The first run showed nothing, because the agent was not reading the SSH log, so a SIEM only sees what it is set up to collect. Rule 5763 flags the pattern and 40112 confirms the outcome, so 40112 should be prioritised. Rule 40112 was the most useful alert, because it shows the attack worked. The source address was an internal container. In a real incident I would first check whether an address is internal or external, and whether a VPN or proxy sits between the two.

## Changes from the lab sheet

- **No Azure or Hyper-V.** The Wazuh server, target and attacker all ran as Docker containers on one laptop.
- **Attacker.** Ubuntu 22.04 with Hydra and Nmap, in place of Kali Linux. Same tools and wordlist.
- **Agent name.** `Ubuntu_lab`, not the student-number format in the lab sheet.
- **Username.** Hydra used `student`, the Linux user on the target, instead of a personal name.

## References

1. MITRE Corporation (2026) *T1110: Brute Force*, *MITRE ATT&CK*. Available at: https://attack.mitre.org/techniques/T1110/ (Accessed: 3 December 2026).
2. Wazuh Documentation (2026) *Wazuh 4.14 Documentation*. Available at: https://documentation.wazuh.com/current/index.html (Accessed: 3 December 2026).
3. van Hauser, C. and Roesler, D. (no date) *THC-Hydra*. Available at: https://github.com/vanhauser-thc/thc-hydra (Accessed: 3 December 2026).
4. Nmap Project (no date) *Nmap Reference Guide*. Available at: https://nmap.org/book/man.html (Accessed: 3 December 2026).
