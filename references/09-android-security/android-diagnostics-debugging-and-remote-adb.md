# Android Diagnostics, Profiling & Remote ADB Boundaries

## Standards Mapping
- **OWASP MASVS / MASTG:** MASVS-RESILIENCE, MASVS-STORAGE, MASVS-NETWORK, MASVS-PLATFORM
- **OWASP Web Security:** Not Applicable (Android client, Gradle build variants, and host ADB tooling)
- **OWASP API Security:** Not Applicable
- **OWASP ASVS:** Not Applicable (use OWASP MASVS/MASTG for mobile)
- **CWE:** CWE-215 (Insertion of Sensitive Information Into Debugging Code), CWE-489 (Active Debug Code), CWE-306 (Missing Authentication for Critical Function), CWE-532 (Insertion of Sensitive Information into Log File)
- **NIST SSDF:** PW.4, PW.8, RV.1
- **MITRE ATT&CK (Mobile):** T1409 (Access Stored Application Data — context), T1418 (Application Discovery)
- **Not Applicable:** AI application security standards (except explicit local agent ADB tool boundaries).

## Authoritative Sources
- OWASP MASVS (`https://mas.owasp.org/MASVS/`) — Version/Date: `NOT TESTED` (live page not fetched)
- `ChuckerTeam/chucker` (`Apache-2.0`), `square/leakcanary` (`Apache-2.0`), `google/perfetto` (`Apache-2.0`), `android/performance-samples` (`Apache-2.0`), `Genymobile/scrcpy` (`Apache-2.0`), `ef-code/android-agent-mcp` (`MIT`), `hihumanzone/opendroid_remote` (`MIT`), `WahdanZ/SpockAdb` (`Apache-2.0`), `dee2604/perfScout` (`MIT`) — sparse README/LICENSE inspection on 2026-12-14.

---

## 1. Attack Techniques and Vulnerability Classes
- **Debug Tooling & In-App Panels Shipped in Release APKs:** Adding network/heap inspectors (`Chucker` `library`, `LeakCanary`) with `implementation` instead of `debugImplementation`, or failing to strip floating Flutter in-app debug panels (`kDebugMode` gate / ring-buffer HTTP & analytics loggers), exposing full HTTP request/response bodies, `Authorization` headers, cookies, routes, or object dumps in production builds.
- **Unredacted Diagnostic Telemetry & Logs:** Capturing auth headers, session cookies, or PII inside in-app HTTP inspectors, uncaught crash breadcrumbs, post-mortem `ApplicationExitInfo` / `ProfilingManager` dumps, or unbounded `logcat` output.
- **Exposed Remote ADB & Browser Control Channels:** Leaving `adb tcpip 5555` open on shared Wi-Fi/LAN, storing persistent RSA keys across shared hosts, or granting AI/MCP device agents unrestricted package-install/shell capabilities on personal or production devices.
- **Main-Thread Diagnostics Causing ANRs:** Running synchronous frame/startup or storage metrics probes on the UI thread instead of background worker/isolate APIs, or polling tickers every frame instead of using low-overhead frame-timing callbacks (`SchedulerBinding.addTimingsCallback`) and ring buffers.

## 2. How Vulnerabilities Occur
- Teams copy `implementation(...)` snippets instead of `debugImplementation(...)` + `releaseImplementation("...library-no-op:...")` (as Chucker explicitly requires).
- Developers open wireless debugging (`adb tcpip`) during remote testing or screen-mirroring (`scrcpy`, IDE ADB plugins) and leave the port listening on untrusted subnets.
- Engineers invoke diagnostic collectors synchronously in `Application.onCreate()` or UI handlers without background dispatchers or header redaction.

## 3. Realistic Attacker Scenarios
- A malicious user or analyst extracts a production APK or uses a device notification from an accidentally bundled debug HTTP inspector to read `Authorization` / `Cookie` payloads and replay backend API sessions.
- An attacker on the same LAN connects to an exposed `adb tcpip 5555` endpoint on a test tablet and executes shell commands or dumps app private files.
- An over-privileged MCP device-control tool triggers unintended APK installs or screen actions when pointed at a non-ephemeral phone containing real user accounts.

## 4. Affected Technologies and Components
- Android Gradle build variants (`debugImplementation` vs `releaseImplementation`, ProGuard/R8 rules).
- In-app inspection & telemetry SDKs (`Chucker`, `LeakCanary`, `Firebase Crashlytics/Performance`, `PerfScout`, `Sentry`).
- Tracing, UI benchmarking, and ANR profiling (`Perfetto`, Android Macrobenchmark & Baseline Profiles, `Maestro`, `android-performance-skills`).
- Host/browser ADB mirroring & MCP control (`scrcpy`, `android-agent-mcp`, `opendroid_remote`, `Screen-Remote`, `SpockAdb`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Owned test/emulator builds or dedicated lab devices with synthetic test accounts only; never attach personal phones or real customer credentials to remote/MCP ADB harnesses.
- **Network & ADB Hygiene:** Prefer USB/WebUSB or localhost SSH/VPN tunnels; keep `adb tcpip` disabled on untrusted networks and revoke unauthorized ADB RSA keys after lab sessions.
- **Release Variant Check:** Build release artifacts (`assembleRelease` / `bundleRelease`) and verify no `chucker` HTTP UI or `leakcanary` heap analyzer classes ship in release DEX/manifest.

## 6. Expected Secure Behavior
- `Chucker` uses `debugImplementation "com.github.chuckerteam.chucker:library:..."` paired with `releaseImplementation "com.github.chuckerteam.chucker:library-no-op:..."`, and configures `redactHeaders("Authorization", "Auth-Token", "Cookie", "Bearer")`.
- `LeakCanary` uses `debugImplementation` only.
- Synchronous metric collectors (`PerfScout`, `StrictMode`, disk/startup probes) execute off the main thread (`@WorkerThread` / IO dispatcher).
- Local MCP/ADB bridges (`android-agent-mcp`, `SpockAdb`) enforce explicit target device selection, bounded `logcat`, path-restricted APK installs, and operator confirmation for state-changing actions.

## 7. Reliable Detection Methods
- Inspect `build.gradle` / `build.gradle.kts` for `implementation(.*chucker.*)` or `implementation(.*leakcanary.*)` (non-debug scope).
- Search Gradle/Kotlin sources for `ChuckerInterceptor` calls lacking `.redactHeaders(...)` or `redactHeader(...)`.
- Audit CI/device-lab scripts for `adb tcpip 5555` or non-loopback port bindings for remote mirroring tools.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence:** Finding `implementation` on `chucker:library` or `leakcanary-android` in `build.gradle(.kts)` is *verified build-config evidence*; runtime header exposure requires inspecting captured debug requests in an authorized debug build.

## 9. Framework-Specific Remediation
- **Android Gradle (`build.gradle.kts`):** Isolate debug inspectors (`debugImplementation` for Chucker/LeakCanary, `releaseImplementation` for `library-no-op`), and redact auth headers in `ChuckerInterceptor.Builder`.
- **Android Tracing & ANR Prevention:** Move heavy initialization/metrics off main thread using Macrobenchmark + Baseline Profiles, triage main-thread stalls with Perfetto traces and `android-performance-skills` playbooks, and gate `StrictMode` to debug/dogfood builds.
- **Remote ADB / MCP Harness:** Use `opendroid_remote` over local WebUSB, `scrcpy` over USB/tunneled localhost, and restrict MCP ADB tools to dedicated lab devices with no real user accounts.

## 10. Regression Tests
- Add a Gradle dependency check or CI release-APK verification step failing builds if `leakcanary` or active `chucker` UI classes appear outside `debug` configurations.

## 11. Post-Fix Verification
- Inspect release dependency tree (`./gradlew app:dependencies --configuration releaseRuntimeClasspath`) to confirm `library-no-op` and absence of `leakcanary`.

## 12. False-Positive Possibilities
- Internal QA/dogfood `.aab`/`.apk` distribution intentionally built with diagnostics under NDA/auth gates and excluded from Google Play production tracks.

## 13. Limitations and Untested Scenarios
- Live Android device profiling (`Perfetto`, `Macrobenchmark`, `scrcpy`, `android-agent-mcp`) and APK binary decompilation are `NOT TESTED` in this workstation snapshot.
