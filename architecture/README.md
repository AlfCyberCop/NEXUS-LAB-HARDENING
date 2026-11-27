# Logical architecture

```mermaid
flowchart LR
    Admin[Administrative workstation] -->|SSH restricted to trusted network| Host[Ubuntu physical host]
    Clients[Application clients] --> Gateway[Perimeter router]
    Gateway --> Proxy[Nginx HTTPS reverse proxy]
    Proxy --> Apps[Five application services]
    Apps --> DB[PostgreSQL 18]
    Host --- Proxy
    Host --- FIM[Tripwire / Auditd / Wazuh agent]
    Host -->|Remote logging| Collector[Central security monitoring VM]
    FIM --> Collector
    Sensor[Suricata lab sensor] --> Collector
    Host -->|Verified checkpoint| Admin
```

Logical roles, not a physical network diagram. The audited server is a physical machine (2 CPU cores, 2 GB RAM), not the central Wazuh manager. The lab sensor is separate and full inline IPS coverage is not demonstrated. No live IP addresses, private management ports, hostnames, serial numbers or private DNS names are intentionally published.

## Trust boundaries
- Management is restricted to trusted local networks; public web services have separate ingress rules.
- Application backends communicate through controlled interfaces; database access remains restricted.
- Log collection provides separate evidence retention; no claim that every event became a SIEM alert.
- Off-host backups protect against loss of the audited host, but full disaster recovery is not yet tested.
- Future VPN, central share, Proxmox and integrated security suite are not part of this completed case study.
