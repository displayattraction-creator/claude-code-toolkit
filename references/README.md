# Security Reference Modules

## Organization & Selection
- `references/` uses a **domain index plus category-level files** hierarchy across the **18 security domains**.
- During an audit, each category file is loaded **only when relevant to the detected stack** to preserve context window space.
- Cross-cutting **data loading, network use, and cost analysis** is documented in `docs/architecture.md` and applied across Domains `02`, `03`, `04`, `08`, `11`, `12`, and `14`.

## Implemented Domains & Categories (Phase 3 Complete + Phase 4, Batches 1–4 Complete)

### Phase 3 (Complete — 9 Core Domains, 35 Categories)
- **[01 — Backend Security](01-backend-security/README.md)** (6): `injection.md`, `ssrf.md`, `insecure-deserialization.md`, `race-conditions.md`, `error-handling-logging.md`, `ssti-and-xxe.md`
- **[02 — Database Security](02-database-security/README.md)** (4): `sql-injection.md`, `nosql-injection.md`, `least-privilege-roles.md`, `encryption-and-backups.md`
- **[04 — API Security](04-api-security/README.md)** (6): `bola-idor.md`, `broken-function-level-authorization.md`, `rate-limiting-and-dos.md`, `mass-assignment.md`, `cors-and-headers.md`, `graphql-grpc-and-http-smuggling.md`
- **[05 — Authentication Security](05-authentication-security/README.md)** (5): `password-authentication.md`, `oauth-oidc.md`, `mfa-and-recovery.md`, `brute-force-protection.md`, `saml-and-sso-security.md`
- **[06 — Authorization and Access Control](06-authorization-access-control/README.md)** (4): `rbac-abac.md`, `privilege-escalation.md`, `multi-tenant-isolation.md`, `default-deny-middleware.md`
- **[08 — Frontend Security](08-frontend-security/README.md)** (4): `xss.md`, `csrf-and-headers.md`, `client-side-storage-and-secrets.md`, `third-party-scripts-and-sri.md`
- **[11 — File Upload Security](11-file-upload-security/README.md)** (4): `file-upload-validation.md`, `archive-and-media-processing.md`, `presigned-url-security.md`, `media-content-moderation.md`
- **[14 — Privacy and Data Protection](14-privacy-data-protection/README.md)** (3): `pii-and-logging.md`, `encryption-and-key-management.md`, `data-retention-and-deletion.md`
- **[16 — Session and Token Security](16-session-token-security/README.md)** (3): `jwt-and-cookies.md`, `refresh-token-rotation.md`, `session-revocation-and-concurrency.md`

### Phase 4, Batches 1–4 (Complete — 9 Specialized Domains, 11 Categories)
- **[03 — Firebase Security](03-firebase-security/README.md)** (3): `firestore-and-rtdb-rules.md`, `firebase-auth-and-functions.md`, `firebase-app-check-and-cost.md`
- **[07 — Payment and Wallet Security](07-payment-wallet-security/README.md)** (1): `payment-and-webhook-integrity.md`
- **[09 — Android Security](09-android-security/README.md)** (2): `android-manifest-and-storage.md`, `android-diagnostics-debugging-and-remote-adb.md`
- **[10 — iOS Security](10-ios-security/README.md)** (1): `ios-keychain-and-ats.md`
- **[12 — Server and Cloud Security](12-server-cloud-security/README.md)** (2): `cdn-and-media-delivery.md`, `external-surface-and-dns-hygiene.md`
- **[13 — Dependency and Supply Chain Security](13-dependency-supply-chain/README.md)** (1): `dependency-and-lockfile-security.md`
- **[15 — AI Application Security](15-ai-application-security/README.md)** (1): `prompt-injection-and-tool-abuse.md`
- **[17 — Business Logic Security](17-business-logic-security/README.md)** (1): `workflow-and-state-abuse.md`
- **[18 — Infrastructure Security](18-infrastructure-security/README.md)** (4): `containers-and-iac.md`, `kubernetes-and-runtime-isolation.md`, `ci-cd-runner-and-secret-hygiene.md`, `self-hosted-paas-proxy-and-observability.md`

## Cross-Cutting Reference Standards
- **[UI Quality & Consistency Standard](ui-quality/README.md)** (12 files + `checklists/ui-quality.md`, `scripts/e2e_smell_check.py`) — Load when creating or modifying user-facing web or mobile UIs (`browser-and-device-testing-policy.md`), or eliminating Flutter/Android hangs, ANRs, freezes, and memory leaks (`flutter-hang-anr-and-memory-remediation.md`).
- **[Autonomous Development Workflow](development-workflow/README.md)** (13 topic/reference files plus the README index (14 Markdown files total) + `scripts/setup_repository.py`, `data/agent-capability-registry.json`, `scripts/agent_capability_registry.py`, `data/skill-playbooks.json`, `scripts/skill_playbook_registry.py`, `templates/development-plan.md`, `templates/project-context.md`, `templates/project-memory-pack.md`, `templates/reusable-skill.md`, `templates/setup-plan.md`, `templates/setup-report.md`) — Load when framing tasks, setting up future repositories (`"Setup this repository."`), declaring host capabilities, requesting bounded Terminal/Chrome/DevTools/ADB access (`cli-terminal-browser-access-policy.md`), creating draft playbooks, researching repos/categories, enforcing token-efficient codebase memory & reuse-first navigation/WebView policies (`efficient-workflows-and-learning.md`, `reuse-first-and-navigation-architecture.md`), or managing free/OSS/external/media assets.
- **[Search Visibility, SEO, ASO & Legal/Trust](seo-visibility/README.md)** (7 files + `scripts/seo_audit.py`, `templates/seo-report.md`) — Load for SEO/GEO/AEO/AIO/SXO, ASO, Open Graph/Schema.org/Webmaster APIs, or legal/trust-page requests.
- **[Universal App Store & Billing Integration](app-store-billing/README.md)** (11 files + `data/billing-provider-registry.json`, `templates/billing-integration-plan.md`, `templates/billing-integration-report.md`) — Load for app-store, IAP, subscription, virtual-currency, billing-backend, and separate-account integrations.
- **[Universal API, Client, Token & Database Security](api-client-database-security/README.md)** (6 files + `checklists/api-client-database-security.md`, `templates/api-security-assessment.md`) — Load for end-to-end client-to-backend-to-database trust boundaries, BOLA/IDOR, token/session, and DB/Firebase exposure reviews.
- **[Universal Product Architect (UPA)](universal-product-architect/README.md)** (6 topic files + `README.md` + `examples/` + `templates/project-blueprint.md`, `scripts/validate_upa.py`, `scripts/validate_mermaid.py`) — Load when designing a new product blueprint, UI/UX page/screen structure, folder tree, database schema, or cost-aware tech stack.
- **[UI Reliability Engineer (UIRE)](ui-reliability-engineer/README.md)** (5 topic files + `README.md` + `templates/reliability-audit.md`, `scripts/validate_uire.py`) — Load when building or auditing buttons, double-click protection, granular loading, API race conditions, forms, auth/OTP, uploads, payments, or accessibility.
- **[Human-Centered UI & Design System Engineer (HCUI)](human-centered-ui-engineer/README.md)** (7 topic files + `README.md` + `templates/design-system-template.md`, `data/ui-ecosystem-catalog.json`, `scripts/ui_ecosystem_catalog.py`, `scripts/validate_hcui.py`) — Load when designing user-centered UIs, OKLCH/semantic color tokens, contrast-first palettes, icon pipelines, React/Tailwind/shadcn composition, strict gradient discipline, or WCAG 2.2 accessibility.
- **[Autonomous Research & Browser Intelligence Engineer (ARBIE)](autonomous-research-browser-intelligence/README.md)** (4 topic files + `README.md` + `templates/asset-manifest-template.json`, `data/ai-platforms-catalog.json`, `scripts/ai_platforms_catalog.py`, `scripts/validate_arbie.py`) — Load when evaluating research needs, discovering licensed images, consulting any of the 12 categorized external AI platform groups via authorized browser, or optimizing research tokens.
- **[LLM Proxy, Multi-Provider Routing & Gateway Engineering](llm-proxy-gateway/README.md)** (4 topic files + `README.md` + `data/llm-provider-catalog.json`, `checklists/llm-proxy-security.md`, `templates/llm-gateway-architecture.md`, `scripts/validate_llm_proxy.py`) — Load when designing, auditing, or securing Anthropic-compatible LLM proxies, multi-provider routers, SSE/thinking/tool parsers, AST layer boundaries, or remote CLI gateways.
- **[Public APIs & MCP Servers Discovery](public-apis-discovery/README.md)** (1 topic file + `README.md` + `data/public-apis-catalog.json`, `scripts/public_apis_catalog.py`) — Load when discovering or vetting free/public REST APIs or community MCP servers offline without loading large catalogs into context.
- **[Security Verification Discipline & Evidence Hygiene](security-verification-discipline/README.md)** (2 topic files + `README.md` + `scripts/secret_scan.py`) — Load before finalizing findings (`7-Question Gate`, `Body-Diff`/`OOB`/`Pre-Severity` false-positive elimination) or sanitizing PoC artifacts/HAR files.
- **[Agent Harness Hardening, MCP Review & Context Loop](agent-harness-security/README.md)** (3 topic files + `README.md` + `scripts/mcp_and_skill_audit.py`) — Load when hardening AI agent sandboxes, reviewing `.mcp.json` package pins statically, scanning for hidden Unicode injection, or running iterative retrieval and 6-phase verification loops.
- **[Security Testing, Fuzzing & OWASP Pipeline Playbook](security-testing-playbook/README.md)** (4 topic files + `README.md` + `data/engineering-tooling-catalog.json`, `scripts/engineering_tooling_catalog.py`) — Load when mapping SAST, secret scanning/push protection, SCA, multi-platform CLI audit commands (`cli-security-audit-commands.md`), authorized URL/parameter discovery (`Katana`, `httpx`, `Arjun`, `Dalfox`), API fuzzing (`Schemathesis`, `RESTler`), mobile, and OWASP WSTG/MASTG/lab tools to authorized SDLC stages.
- **[Notifications, Text Moderation & E2EE Messaging](notifications-and-moderation/README.md)** (2 topic files + `README.md`) — Load when building or auditing push notifications (`Web Push` VAPID, `FCM`, `OneSignal`, `Novu`, `ntfy`), toast UIs, text/toxicity moderation pipelines, or E2EE cryptography (`libsodium`, `MLS`, `matrix-rust-sdk`, `libsignal`, `libolm` deprecation).
- **[Ads, Paid Media & Marketing Analytics MCP Security](ads-and-marketing-mcp/README.md)** (1 topic file + `README.md`) — Load when integrating or auditing Google/Meta/TikTok/LinkedIn Ads MCP servers, GA4/Marketing APIs, paused-by-default spend guards, and OAuth/PII isolation.

## Remaining Backlog (Not Yet Implemented)
- Planned secondary categories in Phase 4 domains (`07`, `09`, `10`, `12`, `13`, `15`, `17`, `18`) as needed.

## 13 Required Elements per Category
Every category reference file documents:
1. Attack techniques and vulnerability classes
2. How vulnerabilities occur
3. Realistic attacker scenarios
4. Affected technologies and components
5. Safe, authorized testing procedures
6. Expected secure behavior
7. Reliable detection methods
8. Finding verification
9. Framework-specific remediation
10. Regression tests
11. Post-fix verification
12. False-positive possibilities
13. Limitations and untested scenarios
