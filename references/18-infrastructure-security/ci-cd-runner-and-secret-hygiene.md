# CI/CD Runner & Pipeline Secret Hygiene

## Standards Mapping
- **OWASP Top 10:** A08:2021 Software and Data Integrity Failures / A05:2021 Security Misconfiguration
- **CWE:** CWE-78 (OS Command Injection), CWE-522 (Insufficiently Protected Credentials), CWE-829 (Inclusion of Functionality from Untrusted Control Sphere)

---

## 1. Attack Techniques and Vulnerability Classes
- **Workflow Script Injection:** Using `pull_request_target` or interpolating untrusted PR titles, branch names, or commit messages (`${{ github.event.pull_request.title }}`) directly inside `run:` shell commands.
- **Unpinned Third-Party Actions & Excessive `GITHUB_TOKEN` Permissions:** Referencing mutable tags (`@main`, `@v1`) instead of full commit SHAs or leaving `permissions: write-all` enabled.
- **Artifact, Log & State Leakage:** Uploading `.env`, `.tfstate`, or verbose debug logs containing secrets in public CI artifacts, or leaving CI consoles/runner tokens exposed.

## 2. How Vulnerabilities Occur
- Workflows execute untrusted fork PR context with repo secret access (`pull_request_target` + checking out PR head), or omit `permissions:` least-privilege blocks.

## 3. Realistic Attacker Scenarios
An external fork opens a PR with shell metacharacters in the PR title or branch name against a workflow that expands `${{ github.event.pull_request.title }}` inline inside a `bash` step.

## 4. Affected Technologies and Components
- `.github/workflows/*.yml`, GitLab CI (`.gitlab-ci.yml`), Jenkins pipelines, Terraform state backends.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Static workflow/pipeline inspection only. Review triggers (`pull_request` vs. `pull_request_target`), `permissions:`, action pinning, `${{ ... }}` interpolation inside `run:`, and artifact paths.

## 6. Expected Secure Behavior
- Never interpolate untrusted `${{ github.event.* }}` expressions directly in `run:` scripts; bind them via intermediate `env:` variables and quote safely, or avoid `pull_request_target` when executing untrusted code.
- Declare minimal top-level `permissions: { contents: read }`; pin external actions to immutable commit SHAs where policy requires; keep `.tfstate` and secrets out of public artifacts/logs.

## 7. Reliable Detection Methods
- Scan `.github/workflows/*.yml` for `pull_request_target`, missing `permissions:`, `${{ github.event.` inside `run:` blocks, `persist-credentials: true` on untrusted checkouts, and `scripts/secret_scan.py` over CI configs.

## 8. Finding Verification
- Confirm untrusted PR metadata reaches a `run:` shell block with elevated secrets or `write` token scope (`FAIL`).

## 9. Framework-Specific Remediation
- Replace `pull_request_target` with `pull_request` for untrusted builds; pass untrusted strings via `env:` instead of `${{ ... }}` shell interpolation; set `permissions: { contents: read }` and `persist-credentials: false`.

## 10. Regression Tests
Add CI lint checks verifying workflows declare explicit minimal `permissions:` and contain no unsafe `${{ github.event.` interpolation in `run:` blocks.

## 11. Post-Fix Verification
Re-inspect modified workflow YAML files and re-run pipeline validation checks.

## 12. False-Positive Possibilities
- Internal-only triggers (`push` to protected `main` or `workflow_dispatch` restricted to maintainers) using trusted commit metadata—still prefer `env:` binding for defense-in-depth.

## 13. Limitations and Untested Scenarios
- Organization-level runner isolation, OIDC cloud trust policies, and repository secret settings cannot be observed from workflow files alone (`NOT TESTED` offline).
