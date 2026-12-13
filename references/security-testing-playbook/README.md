# Security Testing, Fuzzing & OWASP Pipeline Playbook

A cross-cutting reference mapping authorized security tools, schema-driven API fuzzers, OWASP standards, and local practice labs across the software delivery lifecycle.

## When to Load
- Selecting or sequencing SAST, secret scanning, SCA/IaC, TLS, mobile, or DAST/API-fuzzing tools against **explicitly authorized** local or staging targets.
- Designing property-based/stateful API fuzzing (`Schemathesis`, `RESTler`) or safe practice-lab validation (`OWASP crAPI`, `WebGoat`, `Juice Shop`).

## Reference Modules
- [OWASP & SDLC Security Testing Pipeline](owasp-and-fuzzing-pipeline.md) — Stage-by-stage tool selection, API contract fuzzing rules, mobile analysis workflow, and verified OWASP maturity/stewardship notes.
- [Secret Scanning, Baselines & Push Protection](secret-scanning-and-push-protection.md) — Layered pre-commit (`detect-secrets` baseline, `gitleaks`, `git-secrets`), push protection, CI scanning, and rotation response.
- [Authorized URL Recon, Parameter Discovery & Web DAST](url-recon-dast-and-authorized-scanning.md) — Authorization boundaries, `Katana`/`httpx`/`ParamSpider`/`Arjun` surface discovery, targeted `Dalfox`/`OpenRedireX`/`Web-vuln-scanner` probing, and `AGPL-3.0`/`NONE`/supply-chain hygiene.
- [Multi-Platform CLI Security Audit & Operations Runbook](cli-security-audit-commands.md) — Safe read-only vs. approval-required terminal commands across Ubuntu VPS, Node.js, Python, Docker, Android ADB, Windows PowerShell, Gitleaks/Semgrep/Trivy/OSV-Scanner, ZAP baseline, and off-webroot DB backups.

## Supporting Assets
- Verified Tooling Directory: [`data/engineering-tooling-catalog.json`](../../data/engineering-tooling-catalog.json) (query with `python scripts/engineering_tooling_catalog.py --pillar security`)
- Safe Scanner Orchestrator: [`scripts/run_scanners.py`](../../scripts/run_scanners.py)
