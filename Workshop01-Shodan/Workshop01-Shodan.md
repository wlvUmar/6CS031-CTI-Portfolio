## Week 1: Threat types and Shodan exposure search

## Task A: Threat types and their features

Five threat types were selected: phishing, ransomware, DDoS, botnets and man-in-the-middle (MITM).

### 1. Phishing

**Definition:** a social-engineering attack in which the attacker impersonates a trusted party to get credentials, a malicious attachment or a visit to a malicious site.

**Key features:** it targets people, uses look-alike domains and cloned login pages, and is often the first step of a larger attack.

**Example:** an employee receives an email from "IT" asking them to verify their Microsoft 365 login. They enter their credentials on a fake page, and the attacker reads their corporate email.

### 2. Ransomware

**Definition:** malware that encrypts files or systems and demands payment for the decryption key. Modern variants also steal data first.

**Key features:** it encrypts shared drives and reachable backups; it enters through phishing, exposed remote access or unpatched software; and it spreads using stolen administrator credentials.

**Example:** a malicious invoice macro runs on a workstation, the malware maps the file server share and encrypts it, and the business stops until systems are restored from offline backups.

### 3. Distributed Denial of Service (DDoS)

**Definition:** traffic from many sources overwhelms a target's bandwidth or capacity, so legitimate users cannot reach the service.

**Key features:** volumetric, protocol or application-layer floods; it affects availability, not data; mitigated by scrubbing services and CDNs.

**Example:** spoofed UDP traffic saturates the ISP link of a public web server, so the company website and ordering system become unreachable, even though no system is compromised.

### 4. Botnets

**Definition:** a network of compromised devices controlled remotely through a command-and-control (C2) channel.

**Key features:** infected devices are often IoT cameras or routers with default passwords; the C2 may use HTTPS or DNS; botnets are rented out for DDoS and spam; and infections are often silent.

**Example:** an IP camera on the internal network, still using its factory password, beacons to a C2 domain over HTTPS. The firewall logs outbound connections to unknown external addresses.

### 5. Man-in-the-Middle (MITM)

**Definition:** an attacker secretly relays and may alter communication between two parties who think they are talking directly.

**Key features:** it uses ARP spoofing, rogue Wi-Fi, DNS poisoning or SSL stripping; it can capture credentials and session cookies; and HTTPS, certificate validation and HSTS are the main defences.

**Example:** on shared office Wi-Fi, an attacker performs ARP spoofing against a laptop and captures a session cookie, then uses it to reach the intranet without a password.

## Task B: Search engines and threat maps

| **Tool** | **URL** | **What it is** | **Typical use** |
| --- | --- | --- | --- |
| Shodan | https://www.shodan.io | Internet-wide scanner and search engine that indexes service banners, ports and metadata of exposed devices | Attack surface mapping, exposure research, CLI and API queries |
| Censys | https://censys.io/ipv4 | Internet-wide scan dataset focused on hosts, services and TLS certificates | Certificate discovery, host enumeration, exposure research |
| ZoomEye | https://www.zoomeye.org | Cyberspace search engine for devices, web components and services (IPv4 and IPv6) | Device and web-component discovery |
| CheckPoint ThreatCloud map | https://threatmap.checkpoint.com | Live visualisation of global attack activity. It is not a device search engine. | Situational awareness and showing attack trends |
| IVRE | https://ivre.rocks | Open-source, self-hosted framework that stores and queries Nmap, Zeek and similar scan results | Managing and analysing your own network recon data |

## Shodan exposure search

### Part 2: Setup

![figure](screenshots/W1_01.png)

### Part 3: Basic searching

| Brief step | Query | Total results (Shodan) | Screenshot |
| --- | --- | --- | --- |
| Step 1 | `apache` | 14,036,776 | screenshots/W1_part3_apache.png |
| Step 2 | `port:21` | Not recorded | Not captured |
| Step 3 | `port:21 country:"GB"` | 102,915 | screenshots/W1_02.png |
| Step 4 | `apache country:"GB" port:80` | 150,083 | screenshots/W1_part3_apache_gb_port80.png |

Counts are as shown on the day of capture.

### Part 4: Understanding results

#### Hands-on: FTP host in the United Kingdom (port 21)

| **Field** | **Value** |
| --- | --- |
| IP address | 137.66.30.203 |
| Organisation | Fly.io, Inc. |
| ISP / hosting provider | Fly.io, Inc. |

Screenshot 1: search results for port:21 country:"GB".

![figure](screenshots/W1_02.png)

Screenshot 2: host detail page showing the organisation and ISP, with port 21 open.

![figure](screenshots/W1_03.png)

### Part 5: Using filters

| **Filter** | **Meaning** | **Results** |
| --- | --- | --- |
| ftp port:21 org:"Amazon" country:"US" | Combined filters | 345 |

### Part 6: Identifying exposed devices (ethically)

#### Record 1: Exposed database

| **Field** | **Value** |
| --- | --- |
| IP | 36.134.177.77 |
| Organisation | China Mobile Communications Group Co., Ltd |
| Software | MongoDB 2.6.3 |

#### Record 2: Unsecured service

| **Field** | **Value** |
| --- | --- |
| IP | 20.165.138.29 |
| Organisation / ISP | Microsoft Corporation |
| Software | nginx 1.18.0 |

#### Record 3: Industrial control system

| **Field** | **Value** |
| --- | --- |
| IP | 14.142.238.203 |
| Organisation / ISP | Tata Communications Limited |
| Software | Fastwel CPM713 MODBUS TCP PLC Runtime 2.69.23953 |

### Shodan command-line interface (optional task)

| **Command** | **Purpose** | **Result on this account** |
| --- | --- | --- |
| shodan info | Show account details and credits | 0 query credits, 0 scan credits |
| shodan myip | Show your public IP address | Returned the public IPv6 address of this machine |
| shodan count <query> | Number of results for a query | Working |
| shodan host 8.8.8.8 | Location, open ports and organisation of one IP | Working: Google LLC, Mountain View, open ports 53 (TCP and UDP) and 443 |
| shodan stats --facets org port:21 country:GB | Top organisations for a query | Working |

## Wrap-up and discussion

### Exposures that surprised me

Many industrial control systems, open databases and default-password cameras are reachable from the internet, mostly through default settings. The three records above show this: an exposed MongoDB database, an unsecured nginx service, and a PLC runtime answering Modbus TCP requests. None of them needed an attack to find, only a search.

### Preventing exposure

Keep an asset inventory and scan your own public ranges. Remove unneeded internet-facing services, put management interfaces behind a VPN, change default credentials, patch, and segment networks.

### Ethics

Reading public banners is legal in many places, but accessing a system without authorisation can breach the UK Computer Misuse Act. Report exposures to the owner or a CERT and do not connect.

## Reference

https://help.shodan.io/the-basics/search-query-fundamentals

Shodan Dorks

Shodan API documentation
