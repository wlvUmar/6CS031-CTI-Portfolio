# Workshop 6 Task 1: Dark Web Ransomware Group Sites (optional)

Method: Brave browser connected through Tor, Ahmia search for "Ransomware Group Sites", then the list page reached through the .onion link from the workshop sheet (screenshot below). I opened the list page only. I did not download, log into or interact with anything on the group sites, and entered no details on any site.

## 1. What the list page shows

![figure](screenshots/W6T1_01.png)

Figure 1. Ransomware group list page (screenshot, saved as screenshots/task1-ransomware-group-list.png).

- The list names about 27 groups in the visible part of the table, including Arvin Club, Babuk, Black Basta, BlackByte, CONTI, CL0P, Cuba, Hive, LockBit 2.0, Medusa, Moses Staff and Pandora.

- Most entries are marked v3 onion services. Moses Staff is marked v2, which is an older and less secure onion version, and is highlighted in the table.

- Several entries (Karakurt, KelvinSecurity, Moses Staff, LV BLOG) also link to a DEEP-WEB page. KelvinSecurity has no onion version listed.

- The page also lists cryptocurrency donation addresses. I have not reproduced them.

Most entries use v3 addresses, which are longer and use stronger cryptography than the v2 addresses that Tor has retired. The mix shows that some groups still run older infrastructure.

## 2. Group sites visited

The list page opened on the first attempt, which shows the directory was reachable while the victim sites were not. No group site could be opened, so the brief's requirement to explore at least three group sites is not met. Attempts to open the group links from the list returned ERR_SOCKS_CONNECTION_FAILED, even though Tor reported a connection. Because the sites did not load, I cannot report on the companies targeted, the data stolen or the attackers' motivation from the sites themselves. The same error on every link suggests the problem was the local Tor connection or sites being offline, rather than any single site; this test does not show which.

## 3. Summary

The list confirms that a large number of ransomware groups publish victim sites on the dark web, and that most of these are reachable only as v3 onion services. The sites I tried were unreachable. This is common: leak sites often go offline, move address or are blocked. The information that could be collected from the list page is limited to the group names and page structure above. Those names are a useful starting point for CTI work, because they can be checked against group announcements and public reporting before any conclusion is drawn.

Any claim about these groups in a report should name the source of each detail and state that the sites themselves were not viewed.

A group name is only a label, and the same name can be reused by another group, so each record should keep its source and date.

A useful next step would be to repeat the check on another day and log each attempt in a table, so the pattern of availability is documented rather than remembered.

Each claim in this summary comes from the list page itself.

## 4. Notes for the tutor

The group sites did not open on repeated attempts. The summary above is based only on the list page, and I have not invented victim or motivation details.
