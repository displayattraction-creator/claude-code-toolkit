# Verified Sources Registry

Record only primary sources actually inspected during tasks, with observed scope, verification date, and honest boundaries (`NOT TESTED` for unverified live aspects).

| Source | Type | Verified Scope (Date: `2026-12-14`) | Unverified / `NOT TESTED` Boundary |
| :--- | :--- | :--- | :--- |
| Local `claude-code-toolkit` repository (`SKILL.md`, `scripts/`, `tests/`, `.github/workflows/validate.yml`) | Internal Source & CI | Verified offline unit test suite, link checker, structure/symlink hygiene, and GitHub Actions workflow (`Run #1 Success`). | Runtime behavior on third-party target projects depends on host tools and explicit user scope. |
| GitHub sparse `--no-checkout` repository audits | Upstream Root Manifests & READMEs | Verified exact reachability, active upstream canonical URLs, and root `LICENSE`/`COPYING` files prior to documentation. | Live package execution, benchmark timings, and proprietary SaaS pricing tiers remain `NOT TESTED`. |
| Pub.dev package references (`app_diagnostics`, `performance_guard`, `flutter_debug_tracker`) | Grounded Search Summaries | Verified package capabilities (`ApplicationExitInfo`/`ProfilingManager`, `Choreographer`/RunLoop stall callbacks, `SchedulerBinding.addTimingsCallback` ring buffers). | Live pub.dev compilation inside an external Flutter project workspace remains `NOT TESTED`. |
