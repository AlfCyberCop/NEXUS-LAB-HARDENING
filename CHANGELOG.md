# Change history

## 2026-11-25 — baseline
- Initial read-only inventory and Lynis 3.0.7 index 59.
- Review of SSH, firewall, service exposure and host auditing.

## 2026-11-26 — defense in depth
- Host auditing, file integrity monitoring, application/service isolation and logging improvements.
- PostgreSQL, Nginx and application validation; remote log marker tests.
- Selective package maintenance and compiler permission review. Recorded Lynis scores 89 and 90.

## 2026-11-27 — final measured state
- Isolated Lynis 3.1.7 (94, 95, 97); original scanner retained.
- PostgreSQL permission corrections, debsums scheduling, GRUB, USBGuard, mount and sysctl controls.
- Fail2ban readiness fix and five firewall rule creation/removal tests.
- Final audit 97/100, 337/347, zero reported security warnings.
- Post-audit: LVM volumes prepared, checkpoint transferred and SHA-256 verified, partial recovery test, password aging default updated. No final migration or later audit claimed.

## Public package
- Curated evidence and reference configurations. This is not the integrated NEXUS Security Suite installer.
