# Workshop 10: Threat Intelligence Sharing with MISP

**Student:** Umar Tolibov (2461872)
**Module:** 6CS031 Cyber Threat Intelligence, Semester 1, 2026-27
**Lab environment:** MISP 2.5.53 in Docker on one laptop, at `http://localhost`. See *Changes from the lab sheet*.

## 1. Setup

The workshop 9 instance was used. The admin password is set locally and is not recorded here.

- **Organisation:** University of Wolverhampton.
- **User:** the student account, with its role changed from *User* to **Org Admin**, as the lab asks.
- **Taxonomies and warninglist:** TLP and its five tags are enabled. The *TLDs as known by IANA* warninglist (ID 211) is enabled, so MISP recognises top-level domains such as `.com`.

All events below were created by the student account, so the organisation owns them.

## 2. Event 1: Cobalt Strike delivered through a Sophos phishing site

The worked example is the Cyble article *Covert Delivery of Cobalt Strike Beacon via a Sophos Phishing Website* (15 September 2023). The event records:

- **Info:** covert delivery of a Cobalt Strike beacon via a typosquatted Sophos site.
- **Date:** 2023-09-15. **Threat level:** High. **Analysis:** Completed. **Distribution:** your organisation only.
- **Tag:** `tlp:clear`, because the article is public.

Event ID 5.

![Event 5 in MISP](screenshots/W10_event1_cyble_sophos.png)

**Clusters.** Each of the article's seven MITRE ATT&CK techniques was added as a galaxy cluster, plus Malpedia's *Cobalt Strike*:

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

**Indicators.** The hashes are grouped in a **file object**, which the lab recommends over separate attributes. The other indicators are event-level attributes, all marked for IDS:

| Type | Value |
|---|---|
| file object | filename `SophosInstall..exe`; MD5, SHA1 and SHA256 from the article |
| domain | `sopbos.com` (the article writes `sopbos[.]com`) |
| ip-dst | `98.71.232.223` (Cobalt Strike C2) |

## 3. Events 2 to 4: malware samples

The lab asks for three malware events from [MalwareBazaar](https://bazaar.abuse.ch/browse/). Its bot check blocked my browser, so the sample details below come from search results linking to each sample. I could not open the sample pages to check them.

| Event | Malware | SHA256 | Network indicator | Tags |
|---|---|---|---|---|
| 6 | Cobalt Strike | `9482ba3e12b789f3228d180ec9eeb477fae73f6a1ec2bdbdcb0b0f2a907cb045` | C2 `165.154.244.221:8099` | `tlp:clear`, Malpedia: Cobalt Strike |
| 7 | AsyncRAT | `8a30ba56e557df87e4146c1367a7759b1b5fcf201af78c141b3c756987b30268` | Domain `panwalafoods.com` (from the sample's configuration) | `tlp:clear`, Malpedia: AsyncRAT |
| 8 | Cobalt Strike | `b8da01345eaa92f4823e5c6097ec592e4e4666380ec4108a350bff0e6cd7d344` | C2 `47.242.4.97:443` | `tlp:clear`, Malpedia: Cobalt Strike |

Two of the three are Cobalt Strike, the same family as event 1. Each has a different hash and C2, but the lab asks for three different threats, so this does not fully meet the brief. The AsyncRAT sample adds a second family.

Screenshots: `screenshots/W10_event2_cobaltstrike_sample.png`, `screenshots/W10_event3_asyncrat_sample.png`, `screenshots/W10_event4_cobaltstrike_sample2.png`.

## 4. Event list and dashboard

![Event list](screenshots/W10_events_list.png)

![MISP dashboard](screenshots/W10_dashboard.png)

## 5. Reflection

Workshop 9 was configuration; this workshop showed what the platform is for. One report became an event with tags, clusters and indicators, and the TLP tag decides who may see it. Two choices mattered most. The article is public, so `tlp:clear` is correct; an internal IoC list would need `tlp:amber+strict`. Grouping the three hashes in a file object keeps them together and shows what they describe. Clusters made the event searchable by technique without retyping the descriptions, which is the point of galaxies. The hardest part was checking the samples: without the sample pages I relied on search results, and in practice I would verify each indicator before sharing it.

## Changes from the lab sheet

- **Local instance.** MISP ran on the laptop at `http://localhost`, not on an Azure server.
- **Events by API.** I added the events through MISP's API. The Freetext Import tool was not used.
- **Samples.** Found through search results, and two are Cobalt Strike, not three different families.
- **Known display issue.** The tag list page shows an *Internal Error* message below the table. The tags are enabled and work.

## References

1. Cyble (2023) *Covert Delivery of Cobalt Strike Beacon via a Sophos Phishing Website*. Available at: https://cyble.com/blog/covert-delivery-of-cobalt-strike-beacon-via-sophos-phishing-website/ (Accessed: 3 December 2026).
2. abuse.ch (no date) *MalwareBazaar*. Available at: https://bazaar.abuse.ch/browse/ (Accessed: 3 December 2026).
3. MISP Project (2026) *MISP Documentation*. Available at: https://www.misp-project.org/documentation/ (Accessed: 3 December 2026).
4. MITRE Corporation (no date) *MITRE ATT&CK*. Available at: https://attack.mitre.org/ (Accessed: 3 December 2026).
