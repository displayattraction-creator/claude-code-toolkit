# 09 — Android Security

Load this domain when the detected stack includes Android native (`build.gradle`, `build.gradle.kts`, `AndroidManifest.xml`, Kotlin/Java) or cross-platform mobile frameworks targeting Android (Flutter, React Native).

## Implemented Categories
- [Android Manifest, IPC & Local Storage](android-manifest-and-storage.md) — Load when reviewing `AndroidManifest.xml`, exported components, deep links, WebViews, `SharedPreferences`/SQLite, Android Keystore, or network security config.
- [Android Diagnostics, Profiling & Remote ADB Boundaries](android-diagnostics-debugging-and-remote-adb.md) — Load when reviewing `Chucker`/`LeakCanary` build-variant isolation (`debugImplementation` vs `releaseImplementation`), `kDebugMode`-gated Flutter in-app trackers, header/telemetry redaction, `ApplicationExitInfo`/`Perfetto`/ANR/jank triage, or `scrcpy`/MCP ADB boundaries (paired with [Flutter & Android Hang, ANR, Freeze & Memory Remediation](../ui-quality/flutter-hang-anr-and-memory-remediation.md)).

## Planned Categories (Not Yet Implemented)
- `android-webview-and-js-bridges.md` *(Planned)*
- `android-binary-and-tamper-checks.md` *(Planned)*
