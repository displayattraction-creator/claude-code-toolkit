# Real-World Solutions Knowledge Base

Verified, production-oriented patterns gathered from real developer practices and cross-checked against official documentation and project tests.

## RWS-001 — Preventing Flutter/Android WebView & Main-Thread ANRs Without Duplicate Monitors
- **Problem:** Mobile WebView controllers attached across multiple widgets, unpaginated Firestore/REST feeds, debug HTTP overlays left in release builds, and 4K image decoding causing OOM kills and ANRs.
- **Verified Approach:** Centralize one `BrowserPage` + single active `WebViewController` per mounted `WebViewWidget` (`initState`/`dispose`), enforce `https://` allowlists, gate debug HTTP/perf panels strictly with `kDebugMode` / `debugImplementation`, downsample images (`memCacheWidth`/`cacheWidth`), paginate cursors, move heavy parsing to `Isolate.run`, and capture `ApplicationExitInfo` / `Choreographer` frame stalls through existing telemetry pipelines.
- **Verification:** Documented & cross-checked in [`flutter-hang-anr-and-memory-remediation.md`](../references/ui-quality/flutter-hang-anr-and-memory-remediation.md) and [`reuse-first-and-navigation-architecture.md`](../references/development-workflow/reuse-first-and-navigation-architecture.md); live Flutter app runtime remains `NOT TESTED` until executed inside target Flutter project.
- **Date Researched:** `2026-12-14`

## RWS-002 — Multi-Viewport Responsive Validation & Incremental Dev-Server QA
- **Problem:** Fixing responsive overflow only after completing an entire UI results in cascading CSS/layout regressions and DevTools emulation can mask real mobile GPU/keyboard defects.
- **Verified Approach:** Obtain Chrome/terminal permission upfront, keep one authorized dev server/browser session open, test incremental UI sections across Mobile (`320x568`..`430x932`), Tablet (`768x1024`..`1024x768`), and Desktop (`1280x720`..`1920x1080`) + DevTools console/network continuously, and report Chrome emulation separately from physical device tests.
- **Verification:** Codified in [`browser-and-device-testing-policy.md`](../references/ui-quality/browser-and-device-testing-policy.md).
- **Date Researched:** `2026-12-14`
