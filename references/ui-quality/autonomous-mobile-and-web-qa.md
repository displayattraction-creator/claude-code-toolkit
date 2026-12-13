# Autonomous Mobile & Web QA Agents

Operational and security guardrails for using AI-driven mobile and browser testing agents (`Google ARTEMIS` `Apache-2.0`, `Mobilerun` `MIT`, `Astra` `Apache-2.0`, `QA-Core` `MIT`, `Appium` `Apache-2.0`, `Detox` `MIT`).

## 1. Multimodal Device & Browser Execution Patterns
- **Hybrid Element + Visual Targeting:** Prefer accessibility/resource-ID element trees first for determinism, falling back to visual coordinate grounding only for custom-rendered canvases or WebViews.
- **Structured Diagnostic Capture:** Collect device `logcat`/console logs, network errors, and failure-only screenshots so test reports contain concrete reproduction evidence without leaking session tokens.
- **MCP Device Servers:** Review mobile-control MCP servers (`ARTEMIS`, `Mobilerun`) with `references/agent-harness-security/mcp-dependency-and-supply-chain-review.md` before enabling them.

## 2. Mandatory Device, Account & Data Isolation
- **Dedicated Test Devices & Emulators Only:** Never connect personal phones, personal Google/Apple accounts, or production customer accounts to an autonomous AI device agent.
- **Sandbox Credentials & OTP Flows:** Use disposable staging test accounts and isolated test mailboxes; never store live production passwords inside agent prompts or shared memory.
- **Human Approval Before External Side Effects:** Disable real payments, live SMS/email outreach, and public store submissions during autonomous QA runs.

Query cataloged mobile/AI QA repositories offline via:
```bash
python scripts/engineering_tooling_catalog.py --pillar mobile_and_autonomous_qa --osi-permissive-only
```
