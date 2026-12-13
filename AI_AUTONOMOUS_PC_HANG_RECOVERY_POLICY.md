# AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md

## AI AUTONOMOUS PC PERFORMANCE & HANG RECOVERY POLICY

**Priority:** Mandatory whenever the host workstation becomes sluggish, memory-constrained (`16GB` RAM/VRAM pressure with Unreal Engine, Chrome, Flutter, or AI tools), disk-full, or unresponsive during development.  
**Core Safety Principle:** **Automation must never override data safety.** Priority order: `1. Protect user data` -> `2. Protect OS & installed apps` -> `3. Preserve active dev work` -> `4. Recover responsiveness` -> `5. Verify real measurable improvement`.

---

## 1. Performance Degradation & Resource Diagnostics

Inspect CPU, RAM, disk I/O, free storage, GPU/VRAM pressure, running processes, temp bloat, and dev servers/builds (Unreal Engine, Flutter, Chrome, IDEs) before acting. Warning indicators include sustained `>85%` RAM, `>90%` CPU, `100%` disk queue, low free disk, VRAM saturation, unresponsive windows, or repeated crashes. **Never assume high usage equals an unnecessary process.**

Read-only PowerShell diagnostics (safe to execute cleanly):
```powershell
Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize, FreePhysicalMemory
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 15 ProcessName, Id, CPU, WorkingSet64
Get-PSDrive -PSProvider FileSystem
Get-CimInstance Win32_LogicalDisk | Select-Object DeviceID, Size, FreeSpace

# Check user and Windows temp sizes before cleaning
foreach ($path in @($env:TEMP, "$env:WINDIR\Temp")) {
    if (Test-Path $path) {
        $bytes = (Get-ChildItem $path -File -Recurse -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
        [PSCustomObject]@{ Path = $path; SizeMB = [math]::Round(($bytes / 1MB), 2) }
    }
}
```

---

## 2. Background Process Classification (Strict Permission Gates)

Classify processes accurately before proposing any action:
- **Category A — Protected:** Windows system processes, antivirus/security services, drivers, running databases, and active system services. **Never terminate automatically.**
- **Category B — User Work:** Web browsers, IDEs/editors, Unreal Engine, Flutter tools, terminals, local dev servers, active builds. **Never terminate without explicit user approval.**
- **Category C — Potentially Unnecessary:** Verified duplicate processes, abandoned temp test servers, clearly orphaned dev workers. Verify ownership/impact first and **ask approval before force-terminating**. Never run blanket kills across all `node`, `python`, `java`, browser, or Unreal processes.

---

## 3. Safe Cleanup vs. Approval-Required Operations

### Safe Low-Risk Cleanup (Only After Confirming Targets Are Unused & Skipping Locked Files)
- **User Temp Files:** Remove unlocked disposable files inside verified `$env:TEMP` or explicitly temporary app logs (`Get-ChildItem $env:TEMP -Force -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue`), skipping locked files cleanly. Never wipe whole app folders, browser profiles/passwords/cookies/downloads, or unknown large files, and never run recursive deletes against unverified paths.
- **Browser / App Cache:** Only disposable cache files — never browser profiles, saved logins, cookies, sessions, or user downloads.

### Always Require Explicit User Approval Before Executing
- Emptying the Recycle Bin (inspect approximate size/contents first and note permanent deletion)
- Forcefully terminating any running process or stopping Windows services
- Clearing large regenerable dev caches (`Flutter` build cache, `Gradle` cache, `npm` cache, `Unreal Engine Derived Data Cache`, shader caches — warn about long rebuild times!)
- Deleting files in Downloads/Desktop or app-data directories
- Editing Registry, startup apps, OS settings, disk/OS repair tools, uninstalling software, or rebooting/shutting down

---

## 4. Recovery Workflow, Verification & Root-Cause Stop Rule

1. Detect slowdown -> capture baseline CPU/RAM/Disk/GPU stats & top processes.
2. Check if active compiles, downloads, or DB tasks are running.
3. Measure disposable temp sizes -> run approved safe temp cleanup (skipping locked files).
4. Re-measure free RAM, disk space, CPU/disk pressure, OS responsiveness, and active dev tool health (never claim memory was freed simply because a command ran; stop immediately if responsiveness worsens).
5. **Do Not Loop Cleanup Blindly:** If sluggishness persists from insufficient physical RAM (`16GB` ceiling under Unreal + Chrome), an app memory leak, thermal throttling, or failing SSD hardware, report the root cause rather than repeating deletions.

Log verified checks and outcomes cleanly in [`Documentation/PC_PERFORMANCE_RECOVERY_LOG.md`](Documentation/PC_PERFORMANCE_RECOVERY_LOG.md) without storing passwords, cookies, tokens, or private user data.
