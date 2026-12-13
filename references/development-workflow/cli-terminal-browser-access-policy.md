# Mandatory CLI, Terminal & Browser Access Policy

> **Primary Objective:** Request bounded, project-level access to Terminal/CLI, Dev Server, Google Chrome, DevTools, and Android ADB/Emulator *before* UI/UX, responsive, debugging, performance, or runtime troubleshooting tasks — enabling live reproduction, root-cause diagnosis, minimal fixes, and verified retesting instead of source-only guessing.

*(Pair with [`references/ui-quality/browser-and-device-testing-policy.md`](../ui-quality/browser-and-device-testing-policy.md) for the full Mobile/Tablet/Desktop viewport matrix.)*

---

## 1. Request Access Upfront (Never Assume Permission)

When required runtime access is not yet authorized in the session, explain *why* each capability is needed (Project Terminal/CLI, Dev Server, Chrome, DevTools, Browser Automation, Build/Test Commands, Logs, Screenshots, and Android ADB/Emulator where applicable) and ask the user directly:

```text
इस task को सही तरीके से पूरा करने के लिए मुझे आपके development environment का access चाहिए।

कृपया निम्नलिखित access की अनुमति दें:

1. Project Terminal / CLI – project चलाने, commands execute करने और errors ठीक करने के लिए।
2. Google Chrome – वास्तविक browser में UI और responsive layout जाँचने के लिए।
3. Browser DevTools – console errors, network failures और performance issues देखने के लिए।
4. Android ADB / Emulator – Android app को install, run और debug करने के लिए, यदि यह task लागू होता है।

मैं पहले existing project और code की जाँच करूँगा, फिर Markdown implementation plan बनाऊँगा। उसके बाद application चलाकर वास्तविक errors reproduce करूँगा, आवश्यक corrections करूँगा और browser/device पर दोबारा testing करूँगा।

मैं existing working code को बिना जरूरत rewrite नहीं करूँगा और destructive commands या production changes के लिए पहले आपकी अनुमति लूँगा।
```

Never claim access has been granted until the tool or permission is genuinely available.

---

## 2. Windows Environment & CLI Self-Diagnostics

- **Windows Tooling:** Recommend **Google Chrome** for browser testing, check Chrome availability first, use PowerShell or the project's configured terminal, inspect existing Node.js/Flutter/Python runtimes, reuse installed tools, and never install new system software or alter global settings without explicit user approval.
- **Safe Self-Diagnostics (Authorized):** Verify actual working directory (never assume cwd == project root), inspect manifests/config, runtime versions, dev/build/test scripts, available browser automation, env var **names** (never print `.env` secrets), and `git status` without overwriting uncommitted user edits.

---

## 3. Start, Inspect & Direct Fix-Verify Loop

1. Locate the project's canonical dev command (never launch duplicate dev servers if one is already running, and never kill unrelated user processes).
2. Confirm readiness, obtain the local dev URL, open it in Chrome, and record reproducible console errors, failed network calls, and responsive issues across Mobile/Tablet/Desktop (actual app, not isolated static snippets).
3. For each defect: trace exact root cause -> inspect existing reusable code -> apply minimal fix -> reload/hot-reload -> repeat the interaction in browser -> confirm console & layout clean -> run regression tests. Never stop at "suggesting a fix" when authorized tools can fix and verify it.

---

## 4. Android ADB & Device Access Boundaries

When working on Android apps, request ADB permission first (explaining device IDs, authorized test builds, bounded logs, performance profiling, and UI tests). Once permitted:
```bash
adb devices
adb shell getprop ro.product.model
adb shell getprop ro.build.version.release
adb logcat -d -t 500
```
- **Hard Boundaries:** Never read personal files, messages, credentials, or unrelated apps; never clear app data (`pm clear`) or uninstall user apps without explicit approval; redact tokens/PII before saving logs.

---

## 5. Safe Terminal Execution, Access Fallback & Final Report

- **Pre-Command Safety Check:** Verify working directory, file-mutation scope, secret non-exposure, and zero production side effects before running commands. Require explicit approval under [`docs/approval-policy.md`](../../docs/approval-policy.md) for data deletion, prod DB changes, destructive migrations, uninstalls, config resets, prod deployments, permission edits, or system-level installs.
- **Access Failure Handling:** If terminal, browser, or device access is unavailable, report the exact missing capability and purpose clearly, proceed with safe static inspection where helpful, and mark unexecuted runtime checks `NOT TESTED` / `BLOCKED`.
- **Execution Loop:** `Request Access` → `Inspect Environment & Project` → `Create Markdown Plan` → `Run App & Chrome` → `Reproduce Defects` → `Fix Minimally` → `Reload & Retest` → `Run Regression` → `Save Lessons` → `Report Verified Results`.
- **Verification Report Fields:** CLI tools used, exact commands run, dev server status, browser/pages inspected, device/emulator used, errors discovered, files modified, fixes applied, tests passed/not executed, and remaining issues.
