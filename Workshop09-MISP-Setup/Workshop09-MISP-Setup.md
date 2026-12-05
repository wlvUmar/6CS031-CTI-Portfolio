# Workshop 9: Introduction to MISP – Setup

**Student:** Umar Tolibov (2461872)
**Module:** 6CS031 Cyber Threat Intelligence, Semester 1, 2026-27
**Lab environment:** MISP 2.5.53 in Docker on one laptop, in place of the Azure Ubuntu server (see Changes from the lab sheet).

## 1. Background

MISP (Malware Information Sharing Platform) is an open-source platform for collecting, storing and sharing threat intelligence such as indicators of compromise (MISP Project, 2026).

## 2. Docker

The check below confirms Docker Engine works:

```bash
docker run --rm hello-world
```

Result: `Hello from Docker!` (Docker Engine 26.1.5, Docker Compose 2.26.1). Docker packages each application and its dependencies in a container (Docker Inc., no date).

## 3. Downloading and starting MISP

The `misp-docker` project (MISP Project, no date) was set up as follows:

```bash
git clone https://github.com/MISP/misp-docker
cd misp-docker
cp template.env .env
docker compose build
docker compose up -d
```

Six containers started: `db`, `redis`, `misp-modules`, `misp-core`, `misp-nginx` and `mail`. Three problems occurred:

- **HTTPS without a certificate.** With `BASE_URL` set to `https://`, nginx restarted with *SSL certificate is NOT present*. `BASE_URL` was changed to `http://localhost`.
- **Slow first start.** `misp-core` took about 20 minutes to become healthy, which may reflect the download of reference data.
- **Partial first `up`.** `misp-core` and nginx were created but not started after a failed health check. A second `docker compose up -d` started them.

![MISP login page](screenshots/W9_misp_login.png)

## 4. First login and configuration

The default admin email is `admin@admin.test`. Its password was changed in `.env` before the first login and is not recorded here.

**Organisation:** *Administration → Add Organisation*. Name: **University of Wolverhampton**, with a generated UUID.

![University of Wolverhampton organisation](screenshots/W9_organisation_created.png)

**User:** *Administration → Add User*, with the student email, assigned to the organisation with the role *User*.

![The new student user in the user list](screenshots/W9_user_created.png)

**Galaxies and taxonomies:** both were updated on first start (185 taxonomies). The TLP taxonomy was enabled, and the tags `tlp:amber`, `tlp:amber+strict`, `tlp:clear`, `tlp:green` and `tlp:red` were created and enabled.

![TLP taxonomy with tags enabled](screenshots/W9_tlp_tags.png)

### 4.1 Galaxies and taxonomies

- **Taxonomies** are controlled tags that classify events, for example `tlp:amber`.
- **Galaxies** are curated knowledge clusters, such as threat actors or MITRE ATT&CK techniques.

### 4.2 TLP (Traffic Light Protocol)

TLP controls how far shared information may travel. The FIRST standard (TLP 2.0) uses these labels (FIRST, 2022):

| Label | Meaning |
|---|---|
| TLP:RED | Recipients only. |
| TLP:AMBER+STRICT | Within the recipient's organisation only. |
| TLP:AMBER | Within the organisation and its clients, on a need-to-know basis. |
| TLP:GREEN | Within the community or sector, not public. |
| TLP:CLEAR | No restriction. |

An internal IoC list would normally be `tlp:amber+strict`, because it describes the organisation's own systems.

## 5. Reflection

The first start was slow on a 7.6 GB RAM laptop, and resource use was not measured. In a real organisation I would run MISP on a dedicated HTTPS server and limit who can publish events.

## Changes from the lab sheet

- **No Ubuntu server or SSH.** MISP ran on the laptop.
- **HTTP, not HTTPS.** No certificate was available, so MISP runs at `http://localhost`.

## References

Docker Inc. (no date) *Install Docker Engine on Ubuntu*. Available at: https://docs.docker.com/engine/install/ubuntu/.

FIRST (2022) *Traffic Light Protocol (TLP) Version 2.0*. Available at: https://www.first.org/tlp/.

MISP Project (2026) *MISP Documentation*. Available at: https://www.misp-project.org/documentation/.

MISP Project (no date) *misp-docker*. Available at: https://github.com/MISP/misp-docker.
