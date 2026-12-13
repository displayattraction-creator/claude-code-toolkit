# Technical Decisions & Evidence Log

Verified solution comparisons and technical architecture rationale recorded under `AI_MANDATORY_RESEARCH_POLICY.md`.

## RES-001 — Python 3.9+ Stdlib-Only CLI Architecture
- **Context:** Offline repository validators, stack discovery, and security scanners must execute reliably across developer laptops and GitHub Actions without dependency failures or supply-chain exposure.
- **Evaluated Options:** Third-party PyPI packages (`rich`, `pyyaml`, `jsonschema`) vs. pure Python 3.9+ standard library.
- **Decision:** Standardize every validator under `scripts/` on Python 3.9+ stdlib only (`argparse`, `json`, `pathlib`, `re`, `ast`, `subprocess`, `unittest`).
- **Evidence:** Confirmed passing across Python `3.9` and `3.12` in `.github/workflows/validate.yml` (`ubuntu-24.04` / `ubuntu-latest`).

## RES-002 — Root License Inspection Over README Badges
- **Context:** Evaluating third-party tools for inclusion in an `Apache-2.0` public engineering toolkit.
- **Decision:** Inspect exact root license manifests directly (`LICENSE`, `COPYING`, `LICENSE.md`, `LICENSE-BSL.txt`) via `--no-checkout` git object reads before marking `osi_permissive`.
- **Evidence:** Directly prevented misclassifying `Sentry` / `Sentry Relay` (`FSL-1.1`), `WebPageTest` (`PolyForm-Shield-1.0.0`), `Arjun` / `Responsively App` (`AGPL-3.0`), `libheif` (`LGPL-3.0`), and `Artillery` Azure modules (`BSL-1.1`).

## RES-003 — Self-Contained Markdown Playbooks + Privacy-First Diagnostics
- **Context:** Keeping engineering guides immediately usable by coding agents without external link dependencies while preventing release telemetry leaks.
- **Decision:** Distill concrete invariants (`kDebugMode` stripping, `debugImplementation` vs `releaseImplementation`, `Isolate.run`, cursor pagination, bounded `adb logcat -d -t 500`, off-webroot `0700` DB backups) directly into `.md` modules.
