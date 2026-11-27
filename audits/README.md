# Audit progression

| Recorded date | Lynis | Index | Raw points | Evidence |
|---|---|---:|---:|---|
| 2026-11-25 | 3.0.7 | 59 | Not available | [Baseline](../evidence/lynis-59.txt) |
| 2026-11-26 | 3.0.7 | 89 | 328/365 | [89](../evidence/lynis-89.txt) |
| 2026-11-26 | 3.0.7 | 90 | 332/365 | [90](../evidence/lynis-90.txt) |
| 2026-11-27 | 3.1.7 | 94 | 323/343 | [94](../evidence/lynis-94.txt) |
| 2026-11-27 | 3.1.7 | 95 | 326/343 | [95](../evidence/lynis-95.txt) |
| 2026-11-27 | 3.1.7 | 97 | 337/347 | [97](../evidence/lynis-97.txt) |

The final audit ran 269 tests, zero plugins and reported no security warnings. It retained 12 suggestions. Earlier 3.0.7 runs used a different plugin set. Do not interpret the 38-index-point difference as a precise increase in actual security or a like-for-like comparison.

The raw deficit is 10. A naive sum of individual partial assignments returned 12 because the firewall counters changed non-monotonically; cumulative differences reconcile to 10. See [score accounting](../evidence/score-deltas.txt). Separate mounts, USB root hub authorization, compilers, module locking and password aging were reviewed. No tests were suppressed to inflate the result.

The password aging default was adjusted after the final audit. Storage migration remains pending. No subsequent index is claimed.
