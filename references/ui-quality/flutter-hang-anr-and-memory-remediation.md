# Flutter & Android Hang, ANR, Freeze & Memory Remediation Playbook

A self-contained, root-cause-first engineering plan for eliminating UI freezes, frame jank, OOM kills, and Android ANRs across Flutter, Android, and Firebase applications — while **reusing** existing telemetry and **never masking hangs with fake loading spinners or forced app restarts**.

> **Core Discipline:** Diagnose first, fix root causes second, verify third — in **profile** (`flutter run --profile`) and **release** builds on physical devices, never relying on debug-mode timings. Never include tokens, passwords, session cookies, or private user content in crash or performance uploads.

---

## 1. Extracted Diagnostic & Telemetry Engineering Patterns

### A. Offline Frame, CPU & Memory Profiling (DevTools & Perfetto Principles)
- **Frame Time Budgets:** Keep UI thread + Raster thread frame times strictly under budget (`<= 16.6ms` for `60Hz`, `<= 8.3ms` for `120Hz`). Never measure frame budgets on Debug builds (JIT + asserts skew timings).
- **Shader & Raster Cost Elimination:** Isolate animated widgets with `RepaintBoundary`; replace heavy full-subtree `Opacity` animations with `FadeTransition` / direct color alpha; avoid expensive `saveLayer()` calls (`Clip.antiAliasWithSaveLayer` or redundant shadows) inside scrolling lists.
- **Heap Diff Leak Verification:** Push and pop target routes 5–10 times in Profile mode, take before/after heap snapshots, and inspect retained `State`, `RenderObject`, `ImageInfo`, `WebViewController`, or `StreamSubscription` instances that fail to GC.
- **Native Thread Stalls (Perfetto / LeakCanary Concepts):** Trace binder IPC blocks, disk I/O, or native plugin calls blocking the Android `main`/UI thread, and keep native heap leak detectors strictly inside `debugImplementation` builds so zero leak-dump hooks ship in production APKs.

### B. Surviving Process Deaths & Missed ANRs (`ApplicationExitInfo`, `ProfilingManager`, `MetricKit`)
- Standard Dart/Java uncaught-exception handlers miss out-of-memory kills (`REASON_LOW_MEMORY`), system ANRs (`REASON_ANR`), user force-stops, and iOS watchdog terminations because the process is killed externally.
- **Startup Post-Mortem Recovery Pattern:** On subsequent app launch (Android 11+ / API 30+, falling back gracefully to no-op on unsupported OS levels), read unconsumed historical process exit records once per launch (`takeNewExitReasons`), filter out benign updates/user closes (`!exit.isAppProblem`), extract anonymized memory-at-death + ANR trace summaries, and forward to the existing Crashlytics/Sentry reporter. On Android 15+, attach system triggers for heap/CPU/trace snapshots on ANR or OOM.

### C. On-Device Freeze & Dropped-Frame Interception (`Choreographer` / RunLoop Monitoring)
- **Main-Thread Stall Hook:** Monitor main-thread RunLoop responsiveness (iOS) and `Choreographer` dropped-frame streaks / ANR windows (Android) using configurable stall thresholds (e.g., `>= 2000ms` stall warning), capturing thread stack traces *at the instant* a freeze occurs and routing them into the **single existing** telemetry pipeline rather than adding a parallel reporting SDK.

### D. Low-Overhead In-App Debug Trackers & Strict Release Isolation
- **Ring-Buffer Performance Pattern:** To observe live FPS, UI/raster charts, RSS memory, HTTP calls, logs, and Firebase events without introducing profiler jank, hook `SchedulerBinding.instance.addTimingsCallback` rather than spawning a continuous `Ticker`, sample memory at coarse `>= 1s` intervals, and store logs/network traces inside **fixed-capacity ring buffers** to prevent diagnostic memory growth.
- **Mandatory Production Strip Rule:** Any floating in-app debug overlay or HTTP/analytics traffic inspector must be compiled/gated strictly under `kDebugMode` (or non-store QA flavors) and stripped from release builds so request headers, cookies, tokens, and internal routes never leak.

---

## 2. Phase 1 — Full Project Audit (No Duplicate Systems)
Inspect the target codebase end-to-end before writing fixes:
1. Map all screens, routes, controllers, providers (`Riverpod`/`Provider`/`Bloc`), and shared singletons.
2. Audit API clients, Firebase `.snapshots()` listeners, local DB reads/writes, and background isolates/workers.
3. Find synchronous blocking operations on the UI isolate or Android main thread (`jsonDecode`, `readAsBytesSync`, `SharedPreferences`, regex over huge HTML, synchronous cryptography).
4. Locate expensive widget rebuild triggers (`setState()` near root widgets, unwatched whole-object provider reads, missing `const`, unbounded `Column`/`ListView(children: ...)` without lazy builders).
5. Audit memory lifecycle: unmanaged `StreamSubscription`s, `Timer`s, `ScrollController`s, `AnimationController`s, `TextEditingController`s, `VideoPlayerController`s, `WebViewController`s, and full-res decoded images.
6. Audit high-traffic modules (Browser/WebView tabs, feeds, live rooms, notifications, chat).

---

## 3. Phase 2 — Root-Cause Analysis Requirements
For every discovered hang, jank, freeze, or leak, record:
- **Exact File & Method**
- **Root Mechanism:** e.g., duplicate Firestore `.snapshots()` subscription registered on every rebuild, multi-MB JSON parsed on UI isolate, missing `cacheWidth`/`memCacheWidth` decoding 4K bitmaps into low-RAM heap, unthrottled upload/retry loop, or undisposed `WebViewController`.

---

## 4. Phase 3 — Targeted Root-Cause Fixes
1. **Isolate & Async Offload:** Move heavy JSON decoding (`Isolate.run`), HTML/DOM sanitization, hashing, and media compression off the main isolate; eliminate sync file/network I/O from UI callbacks.
2. **Pagination & Image Downsampling:** Use lazy `ListView.builder` / `SliverList`, cursor pagination (`limit` + `startAfterDocument`), and decode-time image resizing (`cacheWidth` / `cacheHeight` / `memCacheWidth` matching display DPR).
3. **Lifecycle & Listener Discipline:** Cancel all timers/subscriptions and dispose every controller in `dispose()`; hoist Firebase stream listeners into long-lived providers/repositories instead of registering inside `build()`; dispose/pause inactive video players and off-screen heavy views cleanly.
4. **Rebuild & Network Control:** Split large stateful widgets into `const` leaf widgets + granular `select(...)` state watches; debounce search/button spam; set explicit HTTP timeouts + cancellation tokens on route pop; cap concurrent downloads/uploads; bound retries with exponential backoff + jitter (no infinite retry storms).
5. **Central Browser & Low-Memory Resilience:** Reuse one central Browser/WebView page preserving valid navigation state without sharing one active `WebViewController` across simultaneous widgets; implement `WidgetsBindingObserver.didHaveMemoryPressure()` to clear non-critical bitmap/memory caches cleanly under Android RAM pressure.

---

## 5. Phase 4 & Phase 5 — Telemetry Integration & Physical Device Verification
- **Integrate Into Existing Monitoring Only:** Emit sanitized UI frame time, raster frame time, RSS memory, CPU utilization, API duration/error rate, cold-start duration, route transition duration, ANR rate, and crash-free session rate to existing Crashlytics / Performance / Sentry telemetry (with `beforeSend` scrubbing stripping tokens, cookies, and PII).
- **Physical Device Stress Matrix (Profile & Release Builds):**
  - Low-RAM entry Android, mid-range Android, and high-spec Android devices
  - Slow (3G), flaky packet-loss, offline, and low-storage states
  - Repeated rapid navigation push/pop, long infinite scrolling, multi-megapixel image grids, video playback switches, background/foreground resumes, and concurrent chat + live-room notifications.

---

## 6. Phase 6 — Automated Regression Protection & Mandatory Final Report
- Add widget/integration tests and automated UI flows (`integration_test` / `flutter drive --profile` frame-timing assertions + declarative mobile UI E2E flows) asserting zero frame-budget regressions, listener cleanup, and bounded memory growth.
- Never delete app features just to hide slow code, and never declare completion until root causes pass verification.

**Required 9-Section Performance Final Report:**
1. Issues discovered (file + method)
2. Root cause of each issue
3. Files changed
4. Fixes implemented
5. Memory and CPU before/after metrics
6. UI & raster frame-time before/after metrics (profile/release builds)
7. ANR and crash test results (including post-mortem exit checks)
8. Low-end Android device & network stress results
9. Remaining issues and unmeasured checks (`NOT TESTED`)
