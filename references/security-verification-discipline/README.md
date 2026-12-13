# Security Verification Discipline & Evidence Hygiene

A cross-cutting verification standard distilled from bug-bounty triage discipline and hardened-lab validation methodologies (attribution: `Claude-BugHunter-archive`, MIT License), adapted for safe, authorized AppSec audits and code reviews.

## When to Load
Load these references before reporting any security finding or attaching PoC evidence:
- [Triage & False-Positive Gates](triage-and-false-positive-gates.md) — Mode confirmation, the 7-Question Verification Gate, and 6 Hardened-Lab Discipline Rules to eliminate false positives (`NOT TESTED` / `FALSE POSITIVE` vs. verified `FAIL`).
- [Evidence Hygiene & Redaction](evidence-hygiene-and-redaction.md) — Masking session cookies, API keys, and third-party PII in reports, screenshots, logs, and HAR captures, plus post-test credential rotation.

## Supporting Tooling
- Stdlib-only Redacted Secret Scanner & HAR Sanitizer: [`scripts/secret_scan.py`](../../scripts/secret_scan.py)
