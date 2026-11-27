# Scripts

- `lynis-score.py`: sanitized adaptation of the cumulative score parser used to reconcile the final audit. It reads a private log locally and prints only test IDs and numerical differences on success. File access errors can include the supplied local path; do not publish private diagnostics. No host changes.
- `audit-health.sh`: new read-only reference check based on the validation workflow. Requires Bash, systemctl, timeout and fail2ban-client; does not install, restart or reconfigure services. Returns nonzero for inactive services, failed units or failed queries. Its output can contain local service names; review it before sharing.

The original hardening scripts include environment-specific paths, write actions and potentially sensitive values. They are intentionally not bundled unreviewed. NEDEX should review individual source files and label original, adapted or newly authored code. No integrated installer is supplied. The sample scripts here were syntax-checked in the packaging environment, not executed on the target host.
