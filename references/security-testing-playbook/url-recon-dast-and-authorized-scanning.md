# Authorized URL Recon, Parameter Discovery & Web DAST

A practical, authorization-first reference for sequencing URL discovery, parameter mining, active non-destructive web probing, and CI SARIF integration without crossing legal, rate-limit, or licensing boundaries.

## 1. Strict Authorization & Scope Boundaries
- **Explicit Written Scope Only:** Never run crawlers (`Katana`), HTTP probers (`httpx`), parameter fuzzers (`Arjun`, `ParamSpider`), or active DAST probes (`Dalfox`, `OpenRedireX`, `Web-vuln-scanner`, `Nuclei`, `NucleiFuzzer`, `OWASP ZAP`, `SQLMap`) against external hosts without documented owner authorization and strict hostname/regex scope rules.
- **Avoid Shared Infrastructure Impact:** Configure global request budgets, explicit rate limits, non-destructive flags (detection-only probes, never `DROP`/`DELETE`, database dumps, or stress/DoS sweeps), and exclude logout/billing/state-mutating endpoints.
- **Passive vs. Active Separation:** Keep passive/archive mining (`ParamSpider`, `OWASP Hunting` methodology notes) cleanly separated from active network requests (`httpx`, `Katana`, `Dalfox`).

## 2. Sequenced URL & Parameter Testing Workflow
1. **Methodology Baseline (`OWASP Hunting`, `OWASP WSTG`):** Review non-executable category playbooks (e.g., SQLi, SSTI, XXE, IDOR, Open Redirect, XSS across 65 vulnerability classes) before crafting checks.
2. **Surface & Route Enumeration (`Katana`, `httpx`):**
   - Crawl owned staging URLs (`Katana` standard or headless SPA mode, OpenAPI/Swagger parsing, regex scope filters) to collect canonical routes and JS endpoints.
   - Deduplicate and probe live HTTP services with `httpx` (`retryablehttp`) to confirm status codes, technology stack, and HTTPS redirects before sending heavy fuzzing traffic.
3. **Parameter & Historical Surface Discovery (`Arjun`, `ParamSpider`):**
   - Enumerate undocumented query/JSON parameters on staging endpoints with `Arjun`, and inspect archival query surfaces with `ParamSpider`.
4. **Targeted Non-Destructive Verification (`Dalfox`, `OpenRedireX`, `Web-vuln-scanner`, `OWASP ZAP`, `Nuclei`, `SQLMap`):**
   - Run narrow, evidence-only probes: `Dalfox` for reflected/DOM XSS with AST verification, `OpenRedireX` on candidate redirect parameters, `Web-vuln-scanner` (`30` OWASP Top 10 checks + SARIF output), or `Nuclei` / `OWASP ZAP` against staging/local containers.
   - Treat wrapper aggregators (`NucleiFuzzer`) cautiously: audit upstream tool binaries and avoid unthrottled shotgun chaining against production environments.

## 3. Supply-Chain, License & Operational Guardrails
- **Verify Official Release Channels:** Download scanner binaries only from official repository releases or signed package managers (`Dalfox` maintainers explicitly warn against fake download mirrors distributing malware; inspect `PortSwigger` Burp extensions individually before installing untrusted `.bapp`/JAR code).
- **Copyleft & Unlicensed Tool Hygiene:**
  - `Arjun` is licensed under **AGPL-3.0** (`osi_permissive: false`): safe as an external CLI/dev scanner, do **not** vendor or link it into proprietary web services.
  - `NucleiFuzzer` currently lacks a root `LICENSE` file (`NONE`, `osi_permissive: false`): review script contents statically and treat as custom-audited CLI orchestration rather than redistributable code.
- **Evidence Sanitization Before Reporting:** Strip `Cookie`, `Authorization`, session tokens, and synthetic secrets from exported SARIF/JSON/HTML scanner reports (`scripts/secret_scan.py`) prior to storing artifacts.
