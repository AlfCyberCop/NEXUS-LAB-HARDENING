#!/usr/bin/env bash
# Read-only reference; no service changes or network scans.
set -u
export LC_ALL=C
rc=0
for svc in nginx ssh rsyslog fail2ban auditd wazuh-agent usbguard; do
    if systemctl is-active --quiet "$svc"; then
        printf '%s: active\n' "$svc"
    else
        printf '%s: not active or unavailable\n' "$svc"
        rc=1
    fi
done
if command -v fail2ban-client >/dev/null; then
    timeout 10 fail2ban-client ping || rc=1
else
    rc=1
fi
if failed_units=$(systemctl --failed --no-pager --no-legend --plain); then
    if [[ -n "$failed_units" ]]; then
        printf '%s\n' "$failed_units"
        rc=1
    fi
else
    rc=1
fi
exit "$rc"
