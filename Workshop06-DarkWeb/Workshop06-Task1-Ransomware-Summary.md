# Workshop 6 Task 1: Dark Web Ransomware Group Sites (optional)

Method: Tor was used to search Ahmia for "Ransomware Group Sites". The list page was opened through the .onion link from the workshop sheet. Only the list page was opened. Nothing on the group sites was downloaded, logged into or interacted with.

## 1. What the list page shows

![figure](screenshots/W6T1_01.png)

Figure 1. Ransomware group list page.

- The list names 25 groups in the visible part of the table, including Arvin Club, Babuk, Black Basta, BlackByte, CONTI, CL0P, Cuba, Hive, LockBit 2.0, Medusa, Moses Staff and Pandora.

- Most entries are marked v3 onion services. Moses Staff is marked v2, an older onion service version, and is highlighted in the table.

- Three entries (Karakurt, KelvinSecurity and Moses Staff) also link to a DEEP-WEB page. KelvinSecurity has no onion version listed.

Tor removed support for v2 onion services in 2021 (Tor Project, 2020), so the Moses Staff v2 entry suggests that parts of the list are out of date.

## 2. Group sites visited

The list page opened on the first attempt. No group site could be reached. Attempts to open the group links returned ERR_SOCKS_CONNECTION_FAILED, although Tor reported a connection. Because the sites did not load, this report cannot describe the companies targeted, the data stolen or the attackers' motivation. The same error on every link suggests a problem with the local Tor connection or with the sites being offline, but this test does not show which.

## 3. Summary

The list shows that several ransomware groups publish victim sites on the dark web, and that most of the entries are marked v3 onion services. The group sites could not be opened in this test, so their reachability was not confirmed. These names are a starting point for CTI work, because they can be checked against group announcements and public reporting before any conclusion is drawn.

A group name is only a label, and the same name can be reused by another group, so each record should keep its source and date.

A useful next step would be to repeat the check on another day and log each attempt in a table, so the pattern of availability is documented rather than remembered.

## References

Tor Project (2020) *Onion Service version 2 deprecation timeline*. Available at: https://blog.torproject.org/v2-deprecation-timeline/.
