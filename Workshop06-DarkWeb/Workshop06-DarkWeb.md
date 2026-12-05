# Workshop 6 Task 2: Hidden Service Protocol and Attack Vectors in Tor

## 1. Introduction

Tor routes traffic through relays so observers cannot easily link users to their traffic (Dingledine et al., 2004), and supports hidden (onion) services whose location is concealed. This report explains how the Hidden Service Protocol (HSP) works and assesses attacks on Tor's network and browser.

## 2. Hidden Service Protocol

The HSP lets a client and a hidden service meet inside Tor without either learning the other's IP address. Its components are:

- Hidden service: holds a long-term key pair. Its .onion address is derived from the public key (16 characters in v2; 56 in v3) (The Tor Project, 2024).
- Introduction points: relays chosen by the service, each reached over a 3-hop circuit.
- Hidden service directories (HSDirs): relays that store the service's signed, encrypted descriptor.
- Rendezvous point: a relay chosen by the client. Client and service each connect to it over a 3-hop circuit, joining them into one six-hop path.

The service publishes its descriptor, the client finds it and picks a rendezvous point, and both sides meet there.

![Client and service meet at a rendezvous point](screenshots/W6_01.png)

Figure 1. Client and service meet at a rendezvous point.

## 3. Attack vectors

**Core network**

- Traffic correlation: an observer of both the entry and exit of a circuit can match traffic timing and volume. Murdoch and Danezis (2005) showed this is practical.
- Relay adversaries (Sybil attacks): an attacker running many relays raises the chance of controlling both the guard and the exit. Guard relays reduce this risk but may not stop a well-resourced adversary.
- Hidden service location: Overlier and Syverson (2006) showed that relay-level attackers can locate hidden servers. Biryukov et al. (2013) enumerated v2 services by harvesting HSDir positions. Version 3 addresses are designed to make enumeration harder (The Tor Project, 2024).
- Website fingerprinting: packet sizes and timing can reveal which site a user visits.

**Browser**

- Browser exploits can run code outside Tor's protections and reveal the real IP address. A network investigative technique used by the FBI against Playpen users in 2015 is one documented example (TechCrunch, 2016).
- Application leaks: add-ons, DNS requests outside Tor, and metadata in downloaded files can reveal identity.

**Mitigations:** keep the browser updated, use the "Safest" security level (which disables JavaScript), install no add-ons, and do not open downloads while online.

## 4. Discussion

For CTI analysts, enumeration and relay monitoring help map hidden-service infrastructure, and exposed IPs, reused usernames and payment addresses act as pivots.

## 5. Conclusion

The HSP hides each side from the other by joining two circuits at a rendezvous point. Its privacy depends on the relays and the browser. Defenders should use v3 addresses, avoid assuming Tor protects against a state-level observer, and keep the browser patched.

## References

Biryukov, A., Pustogarov, I. and Weinmann, R.-P. (2013) 'Trawling for Tor hidden services: detection, measurement, deanonymization', in *2013 IEEE Symposium on Security and Privacy*. IEEE.

Dingledine, R., Mathewson, N. and Syverson, P. (2004) 'Tor: the second-generation onion router', in *Proceedings of the 13th USENIX Security Symposium*. USENIX Association.

Murdoch, S. J. and Danezis, G. (2005) 'Low-cost traffic analysis of Tor', in *2005 IEEE Symposium on Security and Privacy*. IEEE.

Overlier, L. and Syverson, P. (2006) 'Locating hidden servers', in *2006 IEEE Symposium on Security and Privacy*. IEEE.

TechCrunch (2016) 'Federal judge rules FBI didn't have proper warrant to hack child porn site', 20 April. Available at: https://techcrunch.com/2016/04/20/federal-judge-rules-fbi-didnt-have-proper-warrant-to-hack-child-porn-site.

The Tor Project (2024) *Tor Rendezvous Specification (Version 3)*. Available at: https://spec.torproject.org/rend-spec-v3.

# Workshop 6 Task 1: Dark Web Ransomware Group Sites

Method: Tor was used to search Ahmia for "Ransomware Group Sites". The list page was opened through the .onion link from the workshop sheet. Only the list page was opened. Nothing on the group sites was downloaded, logged into or interacted with.

## 1. What the list page shows

![figure](screenshots/W6T1_01.png)

Figure 2. Ransomware group list page.

- The list names 25 groups in the visible part of the table, including Arvin Club, Babuk, Black Basta, BlackByte, CONTI, CL0P, Cuba, Hive, LockBit 2.0, Medusa, Moses Staff and Pandora.

- Most entries are marked v3 onion services. Moses Staff is marked v2, an older onion service version, and is highlighted in the table.

- Three entries (Karakurt, KelvinSecurity and Moses Staff) also link to a DEEP-WEB page. KelvinSecurity has no onion version listed.

Tor removed support for v2 onion services in 2021 (The Tor Project, 2020), so the Moses Staff v2 entry suggests that parts of the list are out of date.

## 2. Group sites visited

The list page opened on the first attempt. No group site could be reached. Attempts to open the group links returned ERR_SOCKS_CONNECTION_FAILED, although Tor reported a connection. Because the sites did not load, this report cannot describe the companies targeted, the data stolen or the attackers' motivation. The same error on every link suggests a problem with the local Tor connection or with the sites being offline, but this test does not show which.

## 3. Summary

The list shows that several ransomware groups publish victim sites on the dark web, and that most of the entries are marked v3 onion services. The group sites could not be opened in this test, so their reachability was not confirmed. These names are a starting point for CTI work, because they can be checked against group announcements and public reporting before any conclusion is drawn.

A group name is only a label, and the same name can be reused by another group, so each record should keep its source and date.

A useful next step would be to repeat the check on another day and log each attempt in a table, so the pattern of availability is documented rather than remembered.

## References

The Tor Project (2020) *Onion Service version 2 deprecation timeline*. Available at: https://blog.torproject.org/v2-deprecation-timeline/.
