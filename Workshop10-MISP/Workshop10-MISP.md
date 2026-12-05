# Workshop 10: Threat Intelligence Sharing with MISP

**Student:** Umar Tolibov (2461872)
**Module:** 6CS031 Cyber Threat Intelligence, Semester 1, 2026-27
**Lab environment:** MISP 2.5.53 in Docker on one laptop, at `http://localhost` (see Changes from the lab sheet).

## 1. Setup

The Workshop 9 instance was used; the admin password is not recorded here.

- **Organisation:** University of Wolverhampton.
- **User:** the student account, with its role changed from *User* to **Org Admin**.
- **Taxonomies and warninglist:** TLP and its five tags are enabled. The *TLDs as known by IANA* warninglist (ID 211) is enabled, so MISP recognises top-level domains such as `.com`.

## 2. Event 1: Cobalt Strike delivered through a Sophos phishing site

The worked example is the Cyble article *Covert Delivery of Cobalt Strike Beacon via a Sophos Phishing Website* (Cyble, 2023). The event records:

- **Info:** covert delivery of a Cobalt Strike beacon via a typosquatted Sophos site.
- **Date:** 2023-09-15. **Threat level:** High. **Analysis:** Completed. **Distribution:** organisation only.
- **Tag:** `tlp:clear`, because the article is public.

Event ID 5.

![Event 5 in MISP](screenshots/W10_event1_cyble_sophos.png)

**Clusters.** Each of the article's seven MITRE ATT&CK techniques (MITRE Corporation, no date) was added as a cluster, plus Malpedia's *Cobalt Strike*:

| Technique | Cluster |
|---|---|
| T1566 Phishing | Phishing - T1566 |
| T1204 User Execution | User Execution - T1204 |
| T1059 Command and Scripting Interpreter | Command and Scripting Interpreter - T1059 |
| T1202 Indirect Command Execution | Indirect Command Execution - T1202 |
| T1036 Masquerading | Masquerading - T1036 |
| T1140 Deobfuscate/Decode Files or Information | Deobfuscate/Decode Files or Information - T1140 |
| T1095 Non-Application Layer Protocol | Non-Application Layer Protocol - T1095 |
| Cobalt Strike (malware) | Malpedia: Cobalt Strike |

**Indicators.** The hashes are grouped in a **file object**. The other indicators are event-level attributes, all marked for IDS:

| Type | Value |
|---|---|
| file object | filename `SophosInstall..exe`; MD5, SHA1 and SHA256 from the article |
| domain | `sopbos.com` (the article writes `sopbos[.]com`) |
| ip-dst | `98.71.232.223` (Cobalt Strike C2) |

## 3. Events 2 to 4: malware samples

The lab asks for three malware events from [MalwareBazaar](https://bazaar.abuse.ch/browse/) (abuse.ch, no date). A bot check blocked access to the sample pages, so the details below come from search results.

| Event | Malware | SHA256 | Network indicator | Tags |
|---|---|---|---|---|
| 6 | Cobalt Strike | `9482ba3e12b789f3228d180ec9eeb477fae73f6a1ec2bdbdcb0b0f2a907cb045` | C2 `165.154.244.221:8099` | `tlp:clear`, Malpedia: Cobalt Strike |
| 7 | AsyncRAT | `8a30ba56e557df87e4146c1367a7759b1b5fcf201af78c141b3c756987b30268` | Domain `panwalafoods.com` (from the search result) | `tlp:clear`, Malpedia: AsyncRAT |
| 9 | Remcos RAT | `8b7995dd93cc355f0a56eca0c4e7176d41f36a2573a62fa4bf62322086504379` | C2 `172.111.163.164:65070` | `tlp:clear`, Malpedia: Remcos |

The three samples come from different families: Cobalt Strike, AsyncRAT and Remcos RAT. 

![Event 6: Cobalt Strike sample (MalwareBazaar search result).](screenshots/W10_event2_cobaltstrike_sample.png)

Event 6: Cobalt Strike sample (MalwareBazaar search result).

![Event 7: AsyncRAT sample (MalwareBazaar search result).](screenshots/W10_event3_asyncrat_sample.png)

Event 7: AsyncRAT sample (MalwareBazaar search result).

![Event 9: Remcos RAT sample (MalwareBazaar search result).](screenshots/W10_event4_remcos_sample.png)

Event 9: Remcos RAT sample (MalwareBazaar search result).

## 4. Event list and dashboard

![Event list](screenshots/W10_events_list.png)

![MISP dashboard](screenshots/W10_dashboard.png)

## 5. Reflection

One report became an event with tags, clusters and indicators. The distribution setting decides who can see it in MISP, and the TLP tag tells recipients how far they may share it. The article is public, so `tlp:clear` is correct; an internal IoC list would need `tlp:amber+strict`. The file object keeps the hashes together, and clusters make the event searchable by technique. The indicators in events 6, 7 and 9 were checked only through search results and should be verified before sharing.

## Changes from the lab sheet

- **Local instance.** MISP ran on the laptop.
- **Events by API.** The events were added through MISP's API, not Freetext Import.
- **Samples.** Found through search results.
- **Known display issue.** The tag list page shows an *Internal Error* message below the table. The tags are enabled and applied.

## References

abuse.ch (no date) *MalwareBazaar*. Available at: https://bazaar.abuse.ch/browse/.

Cyble (2023) *Covert Delivery of Cobalt Strike Beacon via a Sophos Phishing Website*. Available at: https://cyble.com/blog/covert-delivery-of-cobalt-strike-beacon-via-sophos-phishing-website/.


MITRE Corporation (no date) *MITRE ATT&CK*. Available at: https://attack.mitre.org/.
