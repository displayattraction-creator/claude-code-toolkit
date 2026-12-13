# Evidence Hygiene & PoC Redaction Discipline

Security reports, screenshots, terminal outputs, and HAR files must prove a finding **without leaking credentials or third-party PII**.

## 1. Two Categories of Sensitive Data
| Category | Examples | Required Handling |
| :--- | :--- | :--- |
| **Account & App Secrets** | Session cookies, `Authorization` Bearer/JWT headers, `Set-Cookie`, CSRF tokens, API keys, bot tokens | **Always redact** before saving or sharing any report or artifact. |
| **User PII** | Full names, emails, phone numbers, physical addresses, government IDs, profile photos | **Always redact** values (`<REDACTED>`); keep JSON field names/shapes to prove unauthorized exposure. |
| **Safe Diagnostic Metadata** | Correlation/trace IDs (`x-request-id`, `x-datadog-trace-id`), HTTP status/method/path, non-sensitive error codes | Keep visible to help engineers debug and reproduce. |

## 2. HAR, Log & Report Sanitization Rules
- Strip or mask `Cookie`, `Set-Cookie`, `Authorization`, `x-api-key`, and `anthropic-auth-token` headers from HTTP Archive (`.har`) exports and curl transcripts before attaching them to tickets or PRs.
- Use `python scripts/secret_scan.py --sanitize-har <input.har>` to produce a redacted copy without printing raw tokens to stdout.
- Never paste live production tokens into AI prompts, issue trackers, or test fixtures.

## 3. Post-Verification Credential Rotation
- Rotate any temporary test-account passwords, API keys, or session tokens that appeared in test captures immediately after verification closes.
- Run `python scripts/secret_scan.py <path>` before committing or making any repository public.
