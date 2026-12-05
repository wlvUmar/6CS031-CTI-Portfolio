## Workshop 3: Malware Analysis with ANY.RUN

## Task 1: Sample dbda2a0e7980e112602a69e8e0b12e1435c591b8436aacc5905bdcdca12dafdb

### Sample identification

| **Field** | **Value** |
| --- | --- |
| File type | PE32 executable (GUI), Intel 80386, 5 sections |
| MD5 | 8ea586521adddc3b3521af2b610522a8 |
| SHA1 | 68b608806f46416d6da1f06f4922d33bbd50ddbc |
| SHA256 | dbda2a0e7980e112602a69e8e0b12e1435c591b8436aacc5905bdcdca12dafdb |
| Family / verdict | AgentTesla (stealer), malicious activity |
| Analysis | ANY.RUN, Windows 10 Professional 64-bit, 13 Nov 2026 13:00 |
| Full report | https://app.any.run/tasks/7306e53f-40e0-43a0-9b04-230737cf00a5 |

### Processes

| **PID** | **Process** | **Role** |
| --- | --- | --- |
| 7544 | dbda2a0e…dafdb.exe | The sample, run manually from the Temp folder |
| 5236 | RegSvcs.exe | Started by the sample. Performs the malicious network activity |

![ANY.RUN process list for the Task 1 sample](screenshots/W3_01.png)

The MD5, SHA1 and SHA256 values are hashes of the same file, so other tools can match it by any of the three.

### Network IoCs

| **Type** | **Indicator** |
| --- | --- |
| Destination IP and port | 107.178.108.41:587 (SMTP) |
| Country | US (per ANY.RUN geolocation) |
| Hostname | mail.pgsu.co.id |
| Domain | pgsu.co.id |
| Organisation | IOFLOOD (Input Output Flood LLC) |

![ANY.RUN Indicators of Compromise list](screenshots/W3_02.png)

![ANY.RUN Connections tab: RegSvcs.exe to 107.178.108.41:587](screenshots/W3_03.png)

![ANY.RUN DNS Requests tab: mail.pgsu.co.id](screenshots/W3_04.png)

### Malware configuration

The configuration includes an SMTP login linked to sending stolen data:

| **Field** | **Value** |
| --- | --- |
| Protocol | SMTP |
| Hostname | mail.pgsu.co.id |
| Port | 587 |
| Username | Present (a pgsu.co.id mailbox address; withheld) |
| Password | Present (withheld) |

Values are from ANY.RUN output. The username and password belong to a third-party mailbox, so they are withheld here.

### File IoCs (dropped files)

| **Path** | **MD5** | **SHA256** |
| --- | --- | --- |
| C:\Users\admin\AppData\Local\Temp\bleacher | 2E8FA47BA3A9ADEA4612F911DB56D3BE | 926482CF70FAF5CFD6E6E02721AFD57D50A53FA1292DBBA17890FDDD3A1010DD |
| C:\Users\admin\AppData\Local\Temp\autA95.tmp | 8391BC2D21DBDE3A344E2B9BB4E25365 | 9C497CBB62E120A57780716999FA22CD947D1043FF7EFBC56404FAFFECF46830 |
| C:\Users\admin\AppData\Local\Temp\autAA6.tmp | 2E6466577625899589C836FC94380C6B | 79198FE50E8D9B53B4F2AE4E8B2A758FBA498E790F0D4CC2ECE842A276A1D9FB |
| C:\Users\admin\AppData\Local\Temp\Esher | 4F4427ABB5EF405A79F13ADFBF0F6F2C | 0231BE5B415A02B0056E944855D837F93AAA193E6BA07F789E81193F828734C0 |

### TTPs (MITRE ATT&CK)

| **Technique** | **ID** | **Evidence in the ANY.RUN report** |
| --- | --- | --- |
| User execution | T1204.002 | The sample was run manually (PID 7544) |
| Credentials from password stores | T1555 | Possible theft of email, FTP and VPN credentials |
| Application layer protocol: mail | T1071.003 | SMTP connection on port 587 to mail.pgsu.co.id |
| Exfiltration over alternative protocol | T1048 | Attempted SMTP transfer carrying stolen data |
| Remote access software | T1219 | UltraVNC and RMM tool activity detected |

### Report

The sample is an AgentTesla infostealer. It starts RegSvcs.exe (PID 5236), the .NET Services Installation Tool (Microsoft, n.d.), which the ANY.RUN report records as possibly reading saved credentials from email, FTP and VPN programs. It then connects to the SMTP server mail.pgsu.co.id on port 587 (107.178.108.41, geolocated to the US) and attempts to send stolen data through the attacker's mailbox. Port 587 is the standard mail submission port, so this traffic may look like normal email. Whether it passes simple filters was not tested.

The ANY.RUN report links activity to UltraVNC and a remote management tool, suggesting possible remote access alongside credential theft.

**Attacker's goal:** steal login details and send them out by email.

The SMTP traffic suggests credential theft, and the UltraVNC and RMM detections suggest a remote session may have been kept open.

**Indicators to block or hunt for:** 107.178.108.41, pgsu.co.id, mail.pgsu.co.id, the hashes above, and outbound SMTP from RegSvcs.exe.

## Workshop 3: Task 2 Report

### Sample 1: 61c51c7ab209978d127693a8837c3fb65f16a8315d511aa84e0b8c9129afc434

ANY.RUN analysis, run on 5 June 2026 on Windows 10 64-bit: https://app.any.run/tasks/65446ef1-c59a-4dc5-a331-82941dbf251c. Family: DCRat (remote access trojan).

#### Processes

| PID | Process | Role |
| --- | --- | --- |
| 8764 | 61c51c7a…434.exe | The sample, extracted from the zip and started manually |
| 5800 | 1.exe (Temp folder) | Dropped by Logger.exe. Runs DCRat and creates the scheduled tasks |
| 9088 / 7960 | Logger.exe / Province Hacks.exe | Dropped or started by the sample |
| 8156 | cmd.exe | Runs a batch file, pauses with PING, and reads browser cookies |
| 5884 | conhost.exe | DCRat process; reports the DCRAT mutex |

![ANY.RUN process list for Task 2 sample 1](screenshots/W3_05.png)

#### Network IoCs

| Field | Value |
| --- | --- |
| C2 hostname | 630004cm.nyashtech.top |
| C2 URL | http://630004cm.nyashtech.top/PollGeoDatalifepublic.php |
| Protocol and port | HTTP, port 80 |
| C2 IP address | Not observed (the hostname did not resolve in this run) |

#### File IoCs

| File | MD5 | SHA256 |
| --- | --- | --- |
| 1.exe (dropped by Logger.exe) | 4E2C3489EC26807D69F9171479886188 | 33466D0C92E0FB64D98B89CA503976B86CFD5400C387AEB9DD66F096B4C14CA9 |
| Log files on Desktop (for example ZEZkHHFz.log) | Not recorded | Not recorded |

Several techniques use built-in tools such as cmd.exe and PING.EXE, which are not reliable indicators on their own.

#### Persistence (scheduled tasks)

Scheduled tasks run copies of files from C:\Users\Default\Cookies\conhost.exe, C:\Windows\Registration\CRMLog\RuntimeBroker.exe, C:\Users\admin\PrintHood\spoolsv.exe, C:\Users\Public\Libraries\conhost.exe, C:\Users\All Users\USOShared\sppsvc.exe and the Temp copy of 1.exe. The task names imitate real Windows names.

#### TTPs (MITRE ATT&CK)

| Technique | ID | Evidence |
| --- | --- | --- |
| User execution | T1204.002 | Sample started manually |
| Scheduled task | T1053.005 | Many schtasks runs with highest privileges |
| Masquerading | T1036.005 | Copies named conhost, RuntimeBroker, spoolsv, sppsvc |
| Command and scripting interpreter (batch) | T1059.003 | cmd.exe runs a .bat file |
| Time-based evasion | T1497.003 | PING.EXE delay |
| Steal web session cookie | T1539 | Reads browser cookies |
| Application layer protocol: web protocols | T1071.001 | DCRat C2 over HTTP to 630004cm.nyashtech.top |

Several copies in different locations suggest that removing the running process alone may not be enough.

**Attacker's goal:** remote access and data theft. The run shows DCRat reading browser cookies; the scheduled tasks would keep it running after restarts.

### Sample 2: 960d09b9aad1a3ddcca61ba912ffdd0b

ANY.RUN analysis, run on 6 October 2025 on Windows 10 64-bit: https://app.any.run/tasks/f95ca6c1-312f-4bb3-9dca-59d3ada8246a. Family: SFUZUAN backdoor (Suricata detection, mutex SFUZUAN).

#### Processes

| PID | Process | Role |
| --- | --- | --- |
| 2368 | fcc7ff10…daa9.exe (Desktop) | The sample. Drops and starts its service copy |
| 7068 | fcc7ff10…daa9.exe | Starts itself and changes proxy settings |
| 7256 | C:\Windows\SysWOW64\4356f0a | Dropped copy. Runs as a Windows service (SYSTEM) and makes the resolver and web requests |
| 2428 | svchost.exe (Dnscache) | Shown in the run's process list; not analysed |

![ANY.RUN process list for Task 2 sample 2](screenshots/W3_06.png)

#### Network IoCs

| Field | Value |
| --- | --- |
| C2 domains | spi1.tyui54345.xyz, spi2.zxcv56745.xyz, spi3.tyui54345.xyz, 0d78fe00f48f2148.tyui54345.xyz |
| Download domains | down.nugong.asia, down.xy58.top |
| Protocol | HTTPS, and DNS lookups through the resolver APIs of dns.alidns.com, 223.5.5.5 and 223.6.6.6 over HTTP and HTTPS |
| C2 IP and port | Not identified in the ANY.RUN report |

#### System IoCs

| Item | Value |
| --- | --- |
| Sample SHA256 | fcc7ff10fc50b010a8bc94089cd99bf9d0253002ecba6804c4b9ed084036daa9 |
| Dropped service file C:\Windows\SysWOW64\4356f0a | MD5 74CDB21A9F3D8A901212106BA04419F1; SHA256 6F392E463D7BE62849F51EBA211C7431032084B0C50B6985D4962F04B8C84DEE |
| Mutex | SFUZUAN |
| Registry | HKCU Internet Settings ZoneMap: ProxyBypass, IntranetName and UNCAsIntranet set to 1; AutoDetect set to 0 |

#### TTPs (MITRE ATT&CK)

| Technique | ID | Evidence |
| --- | --- | --- |
| Create or modify system process: Windows service | T1543.003 | The dropped copy runs as a service under SYSTEM |
| Modify registry | T1112 | Proxy and zone settings changed in HKCU |
| Application layer protocol: web protocols | T1071.001 | HTTPS C2, and resolver API lookups over HTTP and HTTPS |
| Protocol tunnelling / encrypted DNS | T1572 | DNS queries sent over HTTP and HTTPS to a public resolver API |

The run shows the backdoor installing itself as a service and changing proxy settings, which may keep it running and affect browser traffic.

**Attacker's goal:** persistent remote access. The ANY.RUN report shows no follow-on files from the download domains, so that activity is unconfirmed.

## References

Microsoft (n.d.) *Regsvcs.exe (.NET Services Installation Tool)*. Available at: https://learn.microsoft.com/en-us/dotnet/framework/tools/regsvcs-exe-net-services-installation-tool.
