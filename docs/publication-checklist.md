# NEDEX publication checklist

1. Confirmed repository: https://github.com/AlfCyberCop/NEXUS-LAB-HARDENING.git (without a leading hyphen). Confirm default branch, local repository status, and write permissions. Do not rename or create a duplicate without approval.
2. Work in `E:\NEXUS-LAB-HARDENING`. If it already contains a Git repository, inspect and preserve existing changes. If not, initialize locally and fetch the verified remote; inspect its tree before integrating history while preserving local files. Keep temporary material inside the project folder. Never delete an existing directory to make cloning work.
3. Verify `SHA256SUMS` against the extracted package before any edits. Review the text and PDF; do not trust the manifest as proof of original logs.
4. Check `git status`, `git diff`, ignored/untracked files and full staged content. Search for private keys, credentials, tokens, password hashes, personal identifiers, real addresses, backup files, internal domains and private paths. Inspect PDF metadata and text. Scan with a local secret scanner if available; never transmit raw secrets to external tools.
5. Run `python -m py_compile scripts/lynis-score.py` and `bash -n scripts/audit-health.sh` where supported. Do not run the sample health script on an unauthorized host. Validate relative links and Mermaid rendering.
6. Stage only the reviewed files by explicit path; do not use `git add .` on a directory containing private source material. Present proposed commits and scan results to the owner. Wait for explicit push approval.
7. After approval, push normally to the verified remote and check public rendering. No force push. Configure topics and pin the repository only if requested.

Suggested commits: `docs: publish verified hardening case study`, `docs: add curated audit and validation evidence`, `chore: add reviewed reference scripts and publication policy`.

No license is selected; owner must decide before granting reuse rights. Do not invent licensing or upload third-party teaching material.
