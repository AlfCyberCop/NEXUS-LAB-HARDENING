# Troubleshooting casebook

Recorded incidents are described without publishing private logs or credentials. Some original troubleshooting records remain on the host; where a detailed fix is not present in the available material, it must be verified before adding a stronger claim.

| Case | Observation | Action / validation | Limit |
|---|---|---|---|
| TR-01 | Rsyslog/AppArmor confinement issue | Investigated profile and permissions; logging revalidated | Exact final profile requires source review |
| TR-02 | Local syslog socket incident | Investigated socket availability and recovered logging | Preserve original diagnostic before asserting root cause |
| TR-03 | Tripwire baseline changes | Controlled test and reviewed differences; baseline preserved | Final reconciliation after later hardening pending |
| TR-04 | Lynis score regression following package changes | Investigated package versions and compiler permissions; selective patching; 89 then 90 recorded | Avoid treating correlation as proof of a sole cause |
| TR-05 | Lynis signing-key fingerprint mismatch | Aborted verification and corrected key verification process | Do not publish private keyring data |
| TR-06 | Concurrent/mixed Lynis environment | Isolated 3.1.7 installation and prevented overlapping scheduled scans | Original 3.0.7 retained |
| TR-07 | USBGuard regex matched parent-hash as well as hash | Narrowed field matching; pre-validation aborted before mutation; rerun successful | No physical test |
| TR-08 | fstab ordering for /dev and descendants | Initial mount candidate failed verification; rollback; parent placed before child | Reboot validation pending |
| TR-09 | Reverse-path filtering confirmation rejected | Rolled back when expected confirmation not received; later confirmed independent SSH | Timeout rollback expiry not tested |
| TR-10 | Fail2ban socket startup race | Service reported started before socket ready; wait for ping and all jails; five tests passed | Not a packet-level block test |
| TR-11 | Ubuntu Pro portal HTTP 504 | Cancelled attachment; status showed unattached | ESM update risk remains |
| TR-12 | Score accounting mismatch | Compared cumulative point counters rather than summing partial messages | Firewall counter behavior not fully explained |

## Deep dive: Fail2ban

The initial sandbox attempt restarted the service at 02:57:20; the client failed immediately, while the server reported ready at 02:57:22. The rollback restarted the service at 02:57:30 and it became ready at 02:57:34. A later successful run waited for socket and five jail status responses, then verified rule creation/removal for each jail. Six sandbox directives were applied; exposure moved from 9.6 to 8.7. See [evidence](../evidence/fail2ban-functional.txt).

## Deep dive: Tripwire

The baseline integrity experiment introduced a file under the configuration directory. Tripwire identified one added object and one modified directory, demonstrating why deleting the test file alone does not necessarily produce a clean comparison. See [evidence](../evidence/tripwire-experiment.txt).

## Lessons
Treat systemd active status as a preliminary check, not readiness. Check operational dependencies before removing packages. Keep pre-change evidence and test rollback. Never loosen security or suppress audit checks simply to maximize a score.
