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

The sample was analysed in ANY.RUN's interactive sandbox. Each hash identifies the same file in MD5, SHA1 and SHA256 form, so it can be matched in other tools.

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

The sample's configuration includes an SMTP login that it uses to send stolen data:

| **Field** | **Value** |
| --- | --- |
| Protocol | SMTP |
| Hostname | mail.pgsu.co.id |
| Port | 587 |
| Username | Present (a pgsu.co.id mailbox address; withheld) |
| Password | Present (withheld) |

These values come from the ANY.RUN configuration output. The mailbox belongs to a third party, so they are shown only as indicators.

### File IoCs (dropped files)

| **Path** | **MD5** | **SHA256** |
| --- | --- | --- |
| C:\Users\admin\AppData\Local\Temp\bleacher | 2E8FA47BA3A9ADEA4612F911DB56D3BE | 926482CF70FAF5CFD6E6E02721AFD57D50A53FA1292DBBA17890FDDD3A1010DD |
| C:\Users\admin\AppData\Local\Temp\autA95.tmp | 8391BC2D21DBDE3A344E2B9BB4E25365 | 9C497CBB62E120A57780716999FA22CD947D1043FF7EFBC56404FAFFECF46830 |
| C:\Users\admin\AppData\Local\Temp\autAA6.tmp | 2E6466577625899589C836FC94380C6B | 79198FE50E8D9B53B4F2AE4E8B2A758FBA498E790F0D4CC2ECE842A276A1D9FB |
| C:\Users\admin\AppData\Local\Temp\Esher | 4F4427ABB5EF405A79F13ADFBF0F6F2C | 0231BE5B415A02B0056E944855D837F93AAA193E6BA07F789E81193F828734C0 |

### TTPs (MITRE ATT&CK)

| **Technique** | **ID** | **Evidence in the report** |
| --- | --- | --- |
| User execution | T1204.002 | The sample was run manually (PID 7544) |
| Credentials from password stores | T1555 | Possible theft of email, FTP and VPN credentials |
| Application layer protocol: mail | T1071.003 | SMTP connection on port 587 to mail.pgsu.co.id |
| Exfiltration over alternative protocol | T1048 | Attempted SMTP transfer carrying stolen data |
| Remote access software | T1219 | UltraVNC and RMM tool activity detected |

### Report

The sample is an AgentTesla infostealer. It starts a second process, RegSvcs.exe (PID 5236), which is a legitimate Microsoft .NET utility. RegSvcs.exe reads saved credentials from email, FTP and VPN programs, then connects to the SMTP server mail.pgsu.co.id on port 587 (107.178.108.41, geolocated to the US). Stolen data is sent through the attacker's mailbox. Port 587 is the standard mail submission port, so the traffic looks like normal email and can pass simple filters. The traffic is SMTP rather than HTTP, so a network that allows outbound mail may not block it.

The sample also drops temporary files and activates UltraVNC and a remote management tool, which gives the attacker remote access in addition to the stolen credentials.

**Attacker's goal:** steal login details and personal data, then send them out by email.

The network traffic and dropped files point to one goal: collecting credentials for misuse and keeping a remote session open.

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
| C2 URL | http://630004cm.nyashtech.top/PollGeoDatalifepublic.php (from MalwareBazaar) |
| Protocol and port | HTTP, port 80 |
| C2 IP address | Not observed (the hostname did not resolve in this run) |

#### File IoCs

| File | MD5 | SHA256 |
| --- | --- | --- |
| 1.exe (dropped by Logger.exe) | 4E2C3489EC26807D69F9171479886188 | 33466D0C92E0FB64D98B89CA503976B86CFD5400C387AEB9DD66F096B4C14CA9 |
| Log files on Desktop (for example ZEZkHHFz.log) | Not recorded | Not recorded |

Several techniques use built-in tools such as cmd.exe and PING.EXE. These are normal on Windows and harder to block than unknown programs.

#### Persistence (scheduled tasks)

Scheduled tasks run copies of files from C:\Users\Default\Cookies\conhost.exe, C:\Windows\Registration\CRMLog\RuntimeBroker.exe, C:\Users\admin\PrintHood\spoolsv.exe, C:\Users\Public\Libraries\conhost.exe, C:\Users\All Users\USOShared\sppsvc.exe and the Temp copy of 1.exe. The task names copy real Windows names.

#### TTPs (MITRE ATT&CK)

| Technique | ID | Evidence |
| --- | --- | --- |
| User execution | T1204.002 | Sample started manually |
| Scheduled task | T1053.005 | Many schtasks runs with highest privileges |
| Masquerading | T1036.005 | Copies named conhost, RuntimeBroker, spoolsv, sppsvc |
| Command and scripting interpreter (batch) | T1059.003 | cmd.exe runs a .bat file |
| Time-based evasion | T1497.003 | PING.EXE delay |
| Steal web session cookie | T1539 | Reads browser cookies |
| Remote access software | T1219 | DCRat remote access trojan |

The scheduled tasks copy the malware into several locations under legitimate-sounding names, so removing the running process alone is not enough.

**Attacker's goal:** remote access and data theft. DCRat gives control of the machine and steals browser cookies, and the scheduled tasks keep it running after restarts.

### Sample 2: 960d09b9aad1a3ddcca61ba912ffdd0b

ANY.RUN analysis, run on 6 October 2025 on Windows 10 64-bit: https://app.any.run/tasks/f95ca6c1-312f-4bb3-9dca-59d3ada8246a. Family: SFUZUAN backdoor (Suricata detection, mutex SFUZUAN).

#### Processes

| PID | Process | Role |
| --- | --- | --- |
| 2368 | fcc7ff10…daa9.exe (Desktop) | The sample. Drops and starts its service copy |
| 7068 | fcc7ff10…daa9.exe | Starts itself and changes proxy settings |
| 7256 | C:\Windows\SysWOW64\4356f0a | Dropped copy. Runs as a Windows service (SYSTEM) and makes the DNS and HTTPS requests |
| 2428 | svchost.exe (Dnscache) | Shown in the run's process list; not analysed |

![ANY.RUN process list for Task 2 sample 2](screenshots/W3_06.png)

#### Network IoCs

| Field | Value |
| --- | --- |
| C2 domains | spi1.tyui54345.xyz, spi2.zxcv56745.xyz, spi3.tyui54345.xyz, 0d78fe00f48f2148.tyui54345.xyz |
| Download domains | down.nugong.asia, down.xy58.top |
| Protocol | HTTPS, and DNS-over-HTTPS (dns.alidns.com, 223.5.5.5, 223.6.6.6) |
| C2 IP and port | Not identified in the report |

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
| Application layer protocol: web protocols | T1071.001 | HTTPS C2 and DNS-over-HTTPS lookups |
| Protocol tunnelling / encrypted DNS | T1572 | DNS queries sent over HTTPS |

The ANY.RUN run shows the backdoor installing itself as a service and changing proxy settings, which keeps it running and affects the user's browser traffic.

**Attacker's goal:** persistent remote access. The follow-on files pulled from the download domains are not shown in the report, so that activity is unconfirmed.

## Workshop 3: Task 2 Threat Intelligence (Public Sources)

Public sources confirm the family and hashes, but they do not show runtime behaviour, so this section is kept separate from the ANY.RUN analysis.

### Sample 1: 61c51c7ab209978d127693a8837c3fb65f16a8315d511aa84e0b8c9129afc434

| Field | Value |
| --- | --- |
| Source | MalwareBazaar: https://bazaar.abuse.ch/sample/61c51c7ab209978d127693a8837c3fb65f16a8315d511aa84e0b8c9129afc434 |
| Malware family | DCRat (signature DCRat, tags DCRat, exe) |
| Verdict | Malicious. 15 vendor detections. |
| File name | 61C51C7AB209978D127693A8837C3FB65F16A8315D511.exe |
| File type and size | Windows executable (PE), 7,536,640 bytes |
| MD5 | 5446af14bfb2bf63ec1b409a0752f2bb |
| SHA1 | 2d0ed53f2bab261a09e50e35b95f896ddf6dd688 |
| SHA256 | 61c51c7ab209978d127693a8837c3fb65f16a8315d511aa84e0b8c9129afc434 |
| SHA3-384 | 46c449f1f67334046fe76bcbad120afbe7dcbe13896b40dfc801fc4699f94d57d087853117cd6fc81b447aac91dec281 |
| imphash | d59a4a699610169663a929d37c90be43 |
| C2 | http://630004cm.nyashtech.top/PollGeoDatalifepublic.php |
| First seen | 2024-05-05 08:15:09 UTC |
| Downloads / uploads | 411 downloads, 1 upload. Origin country NL. |
| Packer | .NET Reactor (YARA: INDICATOR_EXE_Packed_DotNetReactor) |
| Other YARA hits | BitcoinAddress, PE_Potentially_Signed_Digital_Certificate |
| Capabilities (static) | Starts shell commands, creates processes and files, uses temp and system directories |
| Similar samples | 240 on MalwareBazaar (Threatray) |

Runtime behaviour, process names and TTPs come from the ANY.RUN analysis above, not from public sources.

### Sample 2: 960d09b9aad1a3ddcca61ba912ffdd0b

No MalwareBazaar record or other public source was found for this hash. The threat intelligence check for sample 2 therefore relies entirely on the ANY.RUN run, which limits how strongly it can be linked to a known group or family.
