# Recovery and rollback

These are operator procedures, not an automated restore script. Use the private, verified backup from the affected phase and a maintenance window. Do not blindly apply this case study to another host.

1. Preserve current logs and identify the exact change and its corresponding pre-change backup.
2. Check local console access and an independent management session before changes that could affect connectivity.
3. Validate syntax before restart or reload; for service sandboxing restore/remove only the drop-in introduced by the affected phase, then daemon-reload and restart under controlled conditions.
4. Poll real readiness (for example Fail2ban ping plus jail status), then test application and firewall behavior. Do not flush firewall rules.
5. For package changes, review the dependency plan and trusted package availability; do not restore binaries manually across incompatible versions.
6. GRUB, mount and module policies need a boot/recovery plan. Restore only verified configuration files. Module lock cannot be undone during the same boot. Do not set it simply for an audit score.
7. Storage migration: preserve originals, stop writers, verify data integrity and mounts; rollback before accepting any writes to a replacement volume or plan reconciliation explicitly. Do not run destructive disk operations from this repository.
8. For database recovery, restore the logical dump in an isolated compatible instance and validate roles, data and application behavior before production use.

## Evidence and limits
External checkpoint integrity confirmed (715 MiB, 21 internal hashes and matching outer SHA-256). Partial fstab extraction and comparison demonstrated. No complete bare-metal restore, post-GRUB boot validation or final storage migration established. Keep backups encrypted/restricted and outside Git. See [checkpoint evidence](../evidence/backup-storage.txt).
