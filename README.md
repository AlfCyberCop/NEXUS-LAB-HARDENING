# NEXUS-LAB | Linux Security Hardening

**Real infrastructure. Real hardening. Real evidence.**

![Platform](https://img.shields.io/badge/Platform-Ubuntu%2022.04%20LTS-E95420)
![Lynis](https://img.shields.io/badge/Lynis-97%2F100-brightgreen)
![Audit](https://img.shields.io/badge/Security%20warnings-0-brightgreen)
![Focus](https://img.shields.io/badge/Focus-Purple%20Team-7C3AED)

A practical security engineering case study covering the progressive hardening of an operational Linux server, combining system administration, defensive security, detection, troubleshooting and recovery while preserving service availability.

## Results at a glance

| Metric | Initial audit | Final recorded audit |
|---|---:|---:|
| Lynis hardening index | 59/100 | **97/100** |
| Lynis version | 3.0.7 | 3.1.7 |
| Tests performed | 268 | 269 |
| Enabled plugins | 1 | 0 |
| Security warnings | — | 0 |
| Raw hardening points | — | 337/347 |
| Failed systemd units | — | 0 |

**Final recorded audit:** 27 November 2026.

```text
Lynis 3.0.7   59 ───────────────► 90
Lynis 3.1.7   94 ──► 95 ──► 97
```

The 38-point difference is a historical comparison, not a strictly like-for-like measurement: the Lynis version and plugin configuration changed during the project. A hardening index is an audit indicator, not a guarantee of security or compliance certification.

![Recorded audit progression](assets/lynis-progression.svg)

## Infrastructure

The audited host is a physical Ubuntu 22.04 LTS server with two CPU cores and 2 GB of RAM. It runs Nginx, PostgreSQL 18 and five application services. Central security monitoring and network inspection run separately in the lab.

```mermaid
flowchart TD
    A[Administrative workstation] -->|Restricted SSH| B[Ubuntu application server]
    B --> C[Nginx reverse proxy]
    C --> D[Application services]
    D --> E[PostgreSQL]
    B --> F[Local audit and integrity monitoring]
    B -->|Log forwarding and agent telemetry| G[Central security monitoring]
    H[Suricata sensor in lab VM] --> G
    B -->|Verified backup transfer| A
```

*Logical architecture. Network addresses and access details are deliberately omitted. The separate Suricata sensor does not imply full-network inline IPS coverage.*

## Security controls

| Domain | Implemented measures |
|---|---|
| Access control | SSH key authentication, restricted administrative access, root login restrictions and sudo policy |
| Network security | UFW default-deny inbound policy, restricted management access, Fail2ban with five jails |
| Host security | Kernel sysctl hardening, mount protections, GRUB authentication, restricted compiler permissions |
| Service isolation | systemd sandboxing for application services, Nginx, PostgreSQL, rsyslog and Fail2ban |
| Detection | Auditd, Wazuh agent, Tripwire file integrity monitoring, rootkit scanners |
| Logging | Local logging, retention and remote log forwarding |
| USB security | USBGuard allow policy for known devices and default denial of automatic authorization |
| Recovery | Configuration checkpoints, PostgreSQL logical dumps, SHA-256 verification and off-host backup |

## Engineering methodology

1. Establish a read-only baseline.
2. Identify the affected control, operational dependencies and expected security benefit.
3. Preserve the original configuration and record the planned change.
4. Apply the smallest justified change.
5. Validate configuration syntax, service readiness and functional behavior.
6. Roll back on failure and investigate the root cause.
7. Preserve evidence and repeat the audit.

## Selected validation results

### Fail2ban — functional firewall validation

After adding six systemd sandboxing controls, the service exposure indicator improved from **9.6 to 8.7** (lower is better).

| Jail | Firewall rule created | Rule removed |
|---|---|---|
| Application authentication | PASS | PASS |
| Nginx bot search | PASS | PASS |
| Nginx HTTP authentication | PASS | PASS |
| Recidive | PASS | PASS |
| SSH | PASS | PASS |

The tests used reserved documentation addresses and verified actual firewall rule creation and removal. End-to-end packet blocking was not tested. Thirteen critical services were confirmed active following this intervention.

### File integrity monitoring

Tripwire detected a deliberately created test file and the associated directory metadata change. The experiment demonstrated detection of controlled filesystem modifications rather than merely confirming that the package was installed.

### Logging and service recovery

Remote log reception was verified with controlled markers before and after rsyslog hardening. A Fail2ban startup race was identified through service timestamps and corrected by checking socket and jail readiness before functional tests.

### Backup and recovery

- PostgreSQL logical export and configuration/application archive completed.
- All 21 internal backup checksums validated.
- A 715 MiB checkpoint transferred to a separate workstation and verified with SHA-256.
- Recovery of the archived filesystem table was tested against the original configuration.

The checkpoint is not a full disk image; complete bare-metal recovery has not yet been demonstrated.

## Residual risks and design decisions

- **USB:** the USBGuard authorization policy was verified in software. The owner reports that the physical ports are not working; no physical insertion/blocking demonstration was performed. Kernel over-current messages were observed, but the hardware fault was not independently diagnosed.
- **Storage:** dedicated LVM volumes for temporary data, user data and variable data were prepared. Final offline migration and boot validation remain pending.
- **Kernel:** dynamic module loading remains enabled to preserve operational flexibility.
- **Toolchain:** compiler permissions were restricted. Binutils remains necessary for security and maintenance utilities.
- **Password policy:** a default maximum password age for new accounts was configured after the final recorded audit; its score impact is not yet verified.
- **Maintenance:** additional updates, full recovery testing and further service isolation remain follow-up work.

The project deliberately stops at the last verified score of **97/100** rather than sacrificing operational capabilities to pursue a perfect metric.

## Repository scope

This repository documents the hardening case study. The planned NEXUS Security Suite (Hardener, Auditor and Sentinela) is a separate future development effort, not an existing integrated product.

Only reviewed, sanitized configuration examples, scripts and evidence should be committed. Raw system logs, full backups, private keys, credentials, activation codes and sensitive infrastructure details are excluded.

## Project owner

**AlfCyberCop** — Linux administration, security engineering and Purple Team lab research.

## Explore the case study

- [Technical report (public edition)](reports/NEXUS-LAB-Hardening-Public.pdf)
- [Detailed engineering report](docs/technical-report.md)
- [Audit progression and score accounting](audits/README.md)
- [Architecture](architecture/README.md)
- [Evidence index and provenance](evidence/README.md)
- [Troubleshooting casebook](troubleshooting/README.md)
- [Recovery procedures](rollback/README.md)
- [Reviewed scripts and configuration examples](scripts/README.md)
- [Change history](CHANGELOG.md)
