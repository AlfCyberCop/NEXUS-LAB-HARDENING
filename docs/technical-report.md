# Technical report — NEXUS-LAB

**Scope:** 25–27 November 2026. Physical Ubuntu 22.04 LTS server. Final recorded Lynis 3.1.7 index 97/100 (337/347), 269 tests, no reported security warnings, no failed units at final validation.

## 1. Objectives and method
The initial audit identified an operational system with exposed management and application surfaces, password-based SSH, missing host audit tooling and limited integrity assurance. A baseline of 59 was recorded with Lynis 3.0.7. Changes were staged with pre-validation, configuration backups, narrowly scoped implementation, functional tests and evidence capture. The following ten layers map to the classroom hardening exercise without reproducing the instructor's material.

| Layer | Action / evidence | Limit |
|---|---|---|
| Updates | Targeted patching, APT and unattended-upgrades review | Some updates remained; no claim fully patched |
| Baseline | Lynis audit, host and service inventory | Version change documented |
| SSH | Key-based access, login/forwarding restrictions | Avoid publishing actual access rules |
| Services | Application and daemon isolation; unnecessary services reviewed | Exposure heuristic not an exploitability score |
| Audit | Auditd and repeated Lynis audits | Scope limited to checked controls |
| Firewall | Default deny inbound, scoped management, HTTP(S) ingress | No unsafe policy change for score |
| Monitoring | Wazuh agent, Tripwire, Fail2ban, separate Suricata sensor | No full network IPS demonstration |
| Logs | Retention, remote forwarding, permissions | Marker receipt verified; not every SIEM rule |
| New baseline | Final index 97 | Not a guarantee or certification |
| Log analysis | Controlled events, incidents, score reconciliation | Evidence extracts only |

## 2. Implementation details
**Kernel and boot:** hardened sysctl values, restricted unprivileged BPF, reverse-path filtering, disabled SysRq keyboard functionality, core dump restrictions and boot authentication. GRUB configuration retained default unattended boot and protected advanced/recovery entries. Boot behavior after the changes was not tested. Module loading remains available. RPF and BPF changes require compatibility checks before reuse.

**Filesystem and permissions:** mount options for boot, runtime and device filesystems; restricted compiler executables via package statoverrides; PostgreSQL configuration permissions changed to 0640. The dedicated LVM volumes for /tmp (4 GiB), /home (10 GiB) and /var (24 GiB) were created and checked. The final offline migration is not recorded as completed. Original filesystems remained in use.

**Authentication:** SSH hardening, sudo policy and password defaults. The minimum default age became one day. A maximum of 365 days for new accounts was configured after the final audit without changing the existing administrative account. This is a policy choice, not a universal best practice; forced rotation needs a separate justification.

**Service isolation:** systemd drop-ins reduced exposure of application services, Nginx, PostgreSQL, rsyslog and Fail2ban. A Fail2ban readiness bug was resolved before five ban/unban tests. See [casebook](../troubleshooting/README.md).

**USB:** USBGuard operated with a known-device policy, default automatic authorization disabled on seven root hubs, and nine allowed entries. Root hubs remained authorized. The owner reported the physical ports did not work; no physical insertion/blocking demonstration was made. Over-current messages were observed but do not establish a hardware root cause. USBGuard software operation is distinct from physical port health.

**Detection and logging:** local audit and Wazuh telemetry, Tripwire integrity checks and rootkit scanners. A controlled Tripwire modification produced two violations, and remote logging marker receipt was verified. Five web paths returned HTTP 200 during an earlier global validation. The central Wazuh manager and Suricata were separate lab services. Do not infer complete alert or network coverage.

## 3. Verification and recovery
The final recorded Lynis run ended at 337/347 and index 97. Fail2ban five-jail tests created and removed actual firewall rules with reserved test addresses; packet-level rejection was not demonstrated. Thirteen critical services were active at the end of that phase. Nginx and sudo syntax, PostgreSQL readiness and lack of failed units were checked in the final audit. A later 715 MiB external checkpoint had 21 internal checksums and an external SHA-256 match. Extraction and comparison of fstab succeeded; a full restore was not tested.

## 4. Residual risks
Retain dynamic modules and restricted compilers for operational compatibility. Binutils is required by maintenance and rootkit detection packages; removing it to improve the score would degrade existing capability. USB hardware condition remains unresolved; do not disable recovery interfaces blindly. Remaining work includes offline LVM migration, patch review, boot validation, Tripwire reconciliation and full recovery tests. No 100/100 score is claimed.

## 5. Conclusion
The outcome is an evidence-led hardening case study. The decision to retain an index of 97 rather than sacrifice essential functions is an explicit engineering trade-off. For raw-score interpretation and selected outputs, consult the [audits](../audits/README.md) and [evidence register](../evidence/README.md). The future integrated installer is out of scope.
