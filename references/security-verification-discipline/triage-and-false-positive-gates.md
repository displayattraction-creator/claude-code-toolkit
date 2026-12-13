# Triage & False-Positive Verification Gates

Never report a suspected weakness as a verified vulnerability (`FAIL`) without passing reproducibility, scope, and concrete-impact gates.

## 1. Engagement Mode Confirmation
Match finding criteria to the authorized scope before reporting:
- **AppSec Code Review / Audit:** Report both verified code/config weaknesses (with file/line evidence) and runtime-verified findings, marking runtime-unverified paths `NOT TESTED`.
- **Authorized Pentest / Bug Bounty:** Require concrete, reproducible impact within explicit scope—avoid elevating missing best-practice headers or theoretical issues without impact.

## 2. The 7-Question Verification Gate
Evaluate every candidate finding in order; if a required gate fails, downgrade to `FALSE POSITIVE`, `PARTIAL`, or `NOT TESTED`:
1. **Concrete Reproduction:** Can the exact authorized step (code path or local/staging HTTP request) be written down reproducibly?
2. **Accepted Impact:** Does the behavior cross a real security boundary (auth bypass, cross-tenant data access, injection, privilege escalation, secret exposure)?
3. **In-Scope Root Cause:** Is the root cause inside the audited codebase/asset rather than an unrelated third-party service?
4. **Realistic Preconditions:** Does exploitation avoid requiring already-compromised admin credentials or physical device access?
5. **Not Intended Behavior:** Is this not an intentionally public endpoint, documented feature, or accepted risk?
6. **Concrete Proof Beyond "Technically Possible":**
   - IDOR: Show another synthetic tenant's data leaked—not merely a `200 OK` status code echoing the requested ID.
   - SSRF: Confirm an actual outbound connection in a controlled local sink—not merely a reflected URL in an error message.
   - SQLi/Injection: Show query structure/sink reachability or controlled lab proof—not generic `500` errors.
   - XSS: Confirm unescaped execution context—not HTML-encoded reflection.
7. **Non-Informational Check:** Separate informational/hygiene observations (`WARNING`) from verified exploitable vulnerabilities (`FAIL`).

## 3. Six Hardened-Lab Discipline Rules
1. **Body-Diff Rule:** Compare response bodies byte-by-byte, not just HTTP status codes (e.g., two `401` JSON responses with `"invalid_user"` vs. `"invalid_password"` still reveal a user-enumeration oracle).
2. **OOB-or-It-Didn't-Happen Gate:** Echoing `?url=http://...` in an error message is reflection, not SSRF, unless verified outbound request telemetry is observed in an authorized test sink.
3. **Marker & Context Discipline:** Reflected markers inside HTML-escaped output or non-executable JSON strings do not establish XSS; inspect the exact DOM/encoding context.
4. **Server-Policy vs. State Rule:** Validation errors on disallowed file extensions or formats (`400`/`403`) reflect server input policy, not an internal file-existence oracle.
5. **Pre-Severity Gate:** A `200 OK` response returning `"viewed_user_id": 1` without exposing privileged fields or PII is a benign confirmation, not an IDOR.
6. **Statistical Sampling for Timing Leaks:** Never report timing side channels from single-request latency variance; require controlled multi-sample comparison on local/authorized targets.
