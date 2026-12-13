# Secret Scanning, Baselines & Push Protection

Multi-layer defense to stop credentials from entering commits, catch leaks in CI, and rotate exposed keys rapidly.

## 1. Four-Layer Secret Prevention Pipeline
1. **Local Pre-Commit Gate:**
   - Run `gitleaks protect --staged` (`MIT`), `git-secrets` (`Apache-2.0`), or `detect-secrets` (`Apache-2.0`) with a reviewed `.secrets.baseline` so legacy false positives are tracked explicitly while *new* secrets fail commits immediately.
2. **Remote Push Protection:**
   - Enable GitHub Push Protection (managed via repository settings / `gh` CLI) to block pushes containing recognized provider tokens before they reach shared history.
3. **CI / Repo & Container Scanning:**
   - Run `gitleaks`, `trivy fs --scanners secret` (`Apache-2.0`), `ggshield` (`MIT`), or `scripts/secret_scan.py` (offline stdlib redacted scanner) across code, IaC, and container layers.
4. **Incident Response & Rotation:**
   - **History rewriting alone is insufficient:** Once a secret touches a public remote or CI log, assume compromise—**revoke and rotate immediately**, then purge from git history if required.

## 2. Redaction & Safe Verification Rules
- Never echo raw matched secrets to stdout, CI logs, or issue comments (always mask, e.g., `AKIA...<REDACTED>`).
- Treat tools that verify secrets live (`TruffleHog`, `AGPL`) as active network operations requiring explicit authorization and scope—never probe third-party endpoints silently.
- Query all 12 cataloged secret-scanning repositories offline with `python scripts/engineering_tooling_catalog.py --pillar secret_scanning`.
