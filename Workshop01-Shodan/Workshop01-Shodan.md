## Week 1: Threat types and Shodan exposure search

## Task A: Threat types and their features

### 1. Phishing

**Definition:** social engineering in which an attacker poses as a trusted party to obtain credentials or deliver malware.

**Key features:** targets people; look-alike domains and cloned login pages; often the first step of a larger attack.

**Example:** a fake "IT" email sends an employee to a cloned Microsoft 365 login, exposing their mailbox.

### 2. Ransomware

**Definition:** malware that encrypts systems and demands payment for the key; modern variants also steal data first.

**Key features:** enters via phishing, exposed remote access or unpatched software; spreads with stolen admin credentials; encrypts shares and backups.

**Example:** an invoice macro encrypts the file server share, and work stops until offline backups are restored.

### 3. Distributed Denial of Service (DDoS)

**Definition:** traffic from many sources overwhelms a target, so legitimate users cannot reach it.

**Key features:** volumetric, protocol or application-layer floods; affects availability, not data.

**Example:** spoofed UDP traffic saturates a web server's ISP link and takes the site offline; nothing is compromised.

### 4. Botnets

**Definition:** compromised devices controlled remotely through a command-and-control (C2) channel.

**Key features:** often IoT cameras or routers with default passwords (Antonakakis et al., 2017); C2 over HTTPS or DNS; rented out for DDoS and spam.

**Example:** an IP camera with its factory password beacons to a C2 domain over HTTPS.

### 5. Man-in-the-Middle (MITM)

**Definition:** an attacker secretly relays, and may alter, traffic between two parties.

**Key features:** ARP spoofing, rogue Wi-Fi, DNS poisoning or SSL stripping; captures credentials and session cookies; countered by HTTPS, certificate validation and HSTS.

**Example:** ARP spoofing on office Wi-Fi captures a laptop's session cookie, giving the attacker intranet access without a password.

## Task B: Search engines and threat maps

| **Tool** | **URL** | **What it is** | **Typical use** |
| --- | --- | --- | --- |
| Shodan | https://www.shodan.io | Internet-wide scanner and search engine that indexes service banners (Shodan, n.d.), ports and metadata of exposed devices | Attack surface mapping, exposure research, CLI and API queries |
| Censys | https://censys.io/ipv4 | Internet-wide scan dataset focused on hosts, services and TLS certificates | Certificate discovery, host enumeration, exposure research |
| ZoomEye | https://www.zoomeye.org | Cyberspace search engine for devices, web components and services (IPv4 and IPv6) | Device and web-component discovery |
| CheckPoint ThreatCloud map | https://threatmap.checkpoint.com | Live visualisation of global attack activity. It is not a device search engine. | Situational awareness and showing attack trends |
| IVRE | https://ivre.rocks | Open-source, self-hosted framework that stores and queries Nmap, Zeek and similar scan results | Managing and analysing an organisation's own network reconnaissance data |

## Shodan exposure search

### Part 2: Setup

![figure](screenshots/W1_01.png)

### Part 3: Basic searching

| Brief step | Query | Total results (Shodan) | Screenshot |
| --- | --- | --- | --- |
| Step 1 | `apache` | 14,036,776 | screenshots/W1_part3_apache.png |
| Steps 2 and 3 (combined) | `port:21 country:"GB"` | 102,915 | screenshots/W1_02.png |
| Step 4 | `apache country:"GB" port:80` | 150,083 | screenshots/W1_part3_apache_gb_port80.png |

### Part 4: Understanding results

#### Hands-on: FTP host in the United Kingdom (port 21)

| **Field** | **Value** |
| --- | --- |
| IP address | 137.66.30.203 |
| Organisation | Fly.io, Inc. |
| ISP / hosting provider | Fly.io, Inc. |

Screenshot 1: port:21 country:"GB" results.

![figure](screenshots/W1_02.png)

Screenshot 2: host detail page, port 21 open.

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
| shodan myip | Show the public IP address of the querying host | Returned the public IPv6 address of this machine |
| shodan count <query> | Number of results for a query | Working |
| shodan host 8.8.8.8 | Location, open ports and organisation of one IP | Working: Google LLC, Mountain View, open ports 53 (TCP and UDP) and 443 |
| shodan stats --facets org port:21 country:GB | Top organisations for a query | Working |

## Wrap-up and discussion

### Exposures identified

A standard search found an exposed MongoDB server, an nginx 1.18.0 service and a Modbus TCP PLC runtime. Only banners were read, and three records cannot show how common such exposures are.

### Preventing exposure

Organisations should inventory and scan their public ranges, remove unneeded internet-facing services, put management interfaces behind a VPN, change default credentials and patch.

### Ethics

Interacting with a device without authorisation may breach the Computer Misuse Act 1990 (UK); exposures should be reported to the owner or a national CERT.

## References

Antonakakis, M. et al. (2017) 'Understanding the Mirai Botnet', in *Proceedings of the 26th USENIX Security Symposium*. USENIX Association.

Computer Misuse Act 1990 (UK). Available at: https://www.legislation.gov.uk/ukpga/1990/18/contents.

Shodan (n.d.) *Search query fundamentals*. Available at: https://help.shodan.io/the-basics/search-query-fundamentals.
