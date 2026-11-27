# Evidence register

These are curated excerpts or explicitly labelled transcriptions, not full raw logs or screenshots. Each source is named inside its file. Original logs, reports, backups and identity-bearing screenshots remain private. SHA-256 in the root manifest checks package consistency; an unsigned manifest does not authenticate the source, the original host or the truth of a claim. Source transcripts are referenced for provenance but were not independently available for this local review. Application/jail names use generic aliases, logical volume names are redacted, and USB topology is summarized.

| Evidence | Supports |
|---|---|
| [59](lynis-59.txt), [89](lynis-89.txt), [90](lynis-90.txt), [94](lynis-94.txt), [95](lynis-95.txt), [97](lynis-97.txt) | Recorded audits; versions differ |
| [Final controls](final-audit-controls.txt) | Final audit checks, including USB, kernel and mount state |
| [Score accounting](score-deltas.txt) | Net 10-point deficit |
| [Fail2ban](fail2ban-functional.txt) | Five real firewall rule insertions/removals and service checks |
| [Tripwire](tripwire-experiment.txt) | Controlled file integrity test |
| [Remote logging](remote-logging.txt) | Marker receipt and service exposure improvement |
| [GRUB](grub-validation.txt) | Static configuration validation, not boot test |
| [Phase 06](phase06-validation.txt) | Service and kernel validation |
| [USB/kernel](usb-kernel.txt) | Device enumeration and over-current messages; no physical insertion test |
| [Backup/storage](backup-storage.txt) | Logical checkpoint and partial recovery; migration pending |

## Gaps
The local server holds additional original evidence, including the intermediate scripts and full audit files. NEDEX must recover only specifically approved, sanitized excerpts; do not bulk import /root, /etc, /var/log or backups. Intermediate scores not backed by an available excerpt are omitted from the public chart. Do not publish academic reports or original photographs without separate privacy review.
