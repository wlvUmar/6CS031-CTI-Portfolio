# Workshop 9: Introduction to MISP – Setup

**Student:** Umar Tolibov (2461872)
**Module:** 6CS031 Cyber Threat Intelligence, Semester 1, 2026-27
**Lab environment:** MISP 2.5.53 in Docker on one laptop, in place of the Azure Ubuntu server. See *Changes from the lab sheet*.

## 1. Background

MISP (Malware Information Sharing Platform) is an open-source platform for collecting, storing and sharing threat intelligence. It holds indicators of compromise (IoCs), malware samples and attack patterns, and shares them in a structured form.

## 2. Docker

Docker Engine was already installed for the Wazuh labs. The check below confirms it works:

```bash
docker run --rm hello-world
```

Result: `Hello from Docker!` (Docker Engine 26.1.5, Docker Compose 2.26.1). Docker runs each application in a container, which bundles its code, libraries and settings.

## 3. Downloading and starting MISP

The `misp-docker` project was cloned, `.env` was created from the template, and the services were built and started:

```bash
git clone https://github.com/MISP/misp-docker
cd misp-docker
cp template.env .env
docker compose build
docker compose up -d
```

Six containers started: `db`, `redis`, `misp-modules`, `misp-core`, `misp-nginx` and `mail`. Three problems came up:

- **HTTPS without a certificate.** With `BASE_URL` set to `https://`, nginx restarted with *SSL certificate is NOT present*. I changed `BASE_URL` to `http://localhost`.
- **Slow first start.** `misp-core` took about 20 minutes to become healthy, because it downloads its reference data on first start.
- **Partial first `up`.** `misp-core` and nginx were created but not started, because `up` stopped at a failed health check. A second `docker compose up -d` started them.

Screenshot: `screenshots/W9_misp_login.png`.

![MISP login page](screenshots/W9_misp_login.png)

## 4. First login and configuration

The default admin email is `admin@admin.test`. Its password is set through `ADMIN_PASSWORD` in `.env`, so I set a new password there before the first login. It is not recorded in this report.

**Organisation:** *Administration → Add Organisation*. Name: **University of Wolverhampton**, with a generated UUID and a description. Listed as organisation ID 2.

![University of Wolverhampton organisation](screenshots/W9_organisation_created.png)

**User:** *Administration → Add User*, with the student email address, assigned to the organisation with the role *User*.

![The new student user in the user list](screenshots/W9_user_created.png)

**Galaxies and taxonomies:** both were updated during the first start (185 taxonomies). The TLP taxonomy was enabled, and the tags `tlp:amber`, `tlp:amber+strict`, `tlp:clear`, `tlp:green` and `tlp:red` were created and enabled.

![TLP taxonomy with tags enabled](screenshots/W9_tlp_tags.png)

### 4.1 Galaxies and taxonomies

- **Taxonomies** are controlled tags that classify events, for example `tlp:amber`.
- **Galaxies** are curated knowledge clusters, such as threat actors or MITRE ATT&CK techniques.

### 4.2 TLP (Traffic Light Protocol)

TLP controls how far shared information may travel. The FIRST standard (TLP 2.0) uses these labels:

| Label | Meaning |
|---|---|
| TLP:RED | Recipients only. |
| TLP:AMBER+STRICT | Within the recipient's organisation only. |
| TLP:AMBER | Within the organisation and with partners who need to act. |
| TLP:GREEN | Within the community or sector, not public. |
| TLP:CLEAR | No restriction. |

An internal IoC list should be `tlp:amber+strict`, because it describes our own systems and should stay inside the organisation.

## 5. Reflection

The install took a few commands, but the first start and the address settings took most of the time. On a laptop with 7.6 GB of RAM, MISP's background workers competed with other programs. In a real organisation I would run MISP on a dedicated server with HTTPS, change every default password, and limit who can publish events. TLP labels only work when people follow them, so training matters as much as the software. Keeping the instance patched and backed up matters just as much.

## Changes from the lab sheet

- **No Ubuntu server or SSH.** MISP ran on the laptop, so the SSH steps were not needed.
- **HTTP, not HTTPS.** No certificate was available, so MISP runs at `http://localhost`.
- **Admin password.** Set in `.env` before first login.

## References

1. MISP Project (2026) *MISP Documentation*. Available at: https://www.misp-project.org/documentation/ (Accessed: 3 December 2026).
2. MISP Project (no date) *misp-docker*. Available at: https://github.com/MISP/misp-docker (Accessed: 3 December 2026).
3. FIRST (2022) *Traffic Light Protocol (TLP) Version 2.0*. Available at: https://www.first.org/tlp/ (Accessed: 3 December 2026).
4. Docker Inc. (no date) *Install Docker Engine on Ubuntu*. Available at: https://docs.docker.com/engine/install/ubuntu/ (Accessed: 3 December 2026).
