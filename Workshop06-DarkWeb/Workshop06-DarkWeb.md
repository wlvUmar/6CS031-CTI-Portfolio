# Workshop 6 Task 2: Hidden Service Protocol and Attack Vectors in Tor

## 1. Introduction

Tor routes traffic through relays so that no observer can easily link a user to their traffic, and it supports hidden services (onion services). Problem: hidden services hide their location, but that protection depends on Tor's design and on the browser. Objective: explain how the Hidden Service Protocol (HSP) works and assess the main attacks on Tor's network and browser.

## 2. Hidden Service Protocol

The HSP lets a client and a hidden service meet inside Tor without either learning the other's IP address. Its components are:

- **Hidden service:** holds a long-term key pair. Its .onion address is derived from the public key (16 characters in v2; 56 in v3).
- **Introduction points:** relays chosen by the service, each reached over a 3-hop circuit.
- **Hidden service directories (HSDirs):** relays that store the service's signed, encrypted descriptor.
- **Rendezvous point:** a relay chosen by the client. Client and service each connect to it over a 3-hop circuit, joining them into one six-hop path.

The service publishes its descriptor, the client finds it and picks a rendezvous point, and both sides meet there. Each side only knows its own neighbours.

![Client and service meet at a rendezvous point](screenshots/W6_01.png)

Figure 1. Client and service meet at a rendezvous point over two 3-hop circuits.

## 3. Attack vectors

**Core network**

- **Traffic correlation:** an observer of both the entry and exit of a circuit can match traffic timing and volume. Murdoch and Danezis (2005) showed this is practical. It is the main limit on anonymity against a powerful observer.
- **Relay adversaries (Sybil attacks):** an attacker running many relays raises the chance of controlling both the guard and the exit. Guard relays mitigate this but cannot stop a well-resourced adversary.
- **Hidden service location:** Overlier and Syverson (2006) showed that relay-level attackers can locate hidden servers. Biryukov et al. (2013) enumerated v2 services by harvesting HSDir positions. Version 3 addresses make enumeration harder, but not impossible.
- **Website fingerprinting:** packet sizes and timing can reveal which site a user visits. This is a privacy leak, not an identity leak.

**Browser**

- **Browser exploits:** Tor Browser is built on Firefox. Exploits can run code outside Tor's protections and reveal the real IP address. The FBI's network investigative technique in the Playpen case (2015) used this method.
- **Application leaks:** add-ons, DNS requests outside Tor, and metadata in downloaded files can reveal identity. Most cases come from user behaviour.

**Mitigations:** keep the browser updated, use the "Safest" JavaScript setting, install no add-ons, and do not open downloads while online.

## 4. Discussion

Most practical attacks need either a large share of relays or a flaw in the browser or the user's habits. For CTI analysts, dark-web infrastructure is often hidden-service based, so enumeration and relay monitoring are useful collection methods. Exposed IP addresses, reused usernames and payment addresses are the most reliable pivots. Analysts should record which protections an attacker likely used before concluding from one observation.

## 5. Conclusion

The HSP hides the client and server from each other by joining two circuits at a rendezvous point. Its privacy depends on the relays and the browser. Defenders should use v3 addresses, avoid assuming Tor protects against a state-level observer, and keep the browser patched.

## References

1. Dingledine, R., Mathewson, N. and Syverson, P. (2004) Tor: The Second-Generation Onion Router. USENIX Security Symposium.
2. Murdoch, S. J. and Danezis, G. (2005) Low-cost traffic analysis of Tor. IEEE Symposium on Security and Privacy.
3. Overlier, L. and Syverson, P. (2006) Locating hidden servers. IEEE Symposium on Security and Privacy.
4. Biryukov, A., Pustogarov, I. and Weinmann, R.-P. (2013) Trawling for Tor hidden services: detection, measurement, deanonymization. IEEE Symposium on Security and Privacy.
5. The Tor Project (2024) Tor Rendezvous Specification (v3), spec.torproject.org/rend-spec-v3.
