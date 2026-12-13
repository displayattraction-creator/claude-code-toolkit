# OWASP & SDLC Security Testing Pipeline

Never run active scanners, fuzzers, or dynamic mobile instrumentation against production or third-party systems without explicit written authorization and defined scope.

## 1. Security Tools Mapped to SDLC Stages
| Stage | Focus | Verified Tools (`License`) | Safe Usage Rule |
| :--- | :--- | :--- | :--- |
| **Code** | SAST & Secrets | `Semgrep` (`LGPL`), `Gitleaks` (`MIT`), `scripts/secret_scan.py` | Safe locally offline; redact secret matches before reporting. |
| **Build** | SCA, Containers & IaC | `Trivy` (`Apache-2.0`), `OWASP Dependency-Check` | Verify lockfiles, SBOMs (CycloneDX), and base image digests. |
| **Test (API Fuzz)** | OpenAPI / GraphQL / gRPC Contracts | `Schemathesis` (`MIT`), `RESTler` (`MIT`) | **Dev/staging only** (fuzzers mutate/delete data). Test stateful workflows, 500 crashes, and BOLA/authz. |
| **Test (DAST / TLS)** | Web, Templates & TLS | `ZAP` (`Apache-2.0`), `Nuclei` (`MIT`), `SQLMap` (`GPL`), `Testssl.sh` (`LGPL`) | Require `--authorized-target` + `--scope` gates; never run unrestricted templates against prod. |
| **Mobile** | Android / iOS Static & Dynamic | `JADX` (`Apache-2.0`), `Apktool` (`Apache-2.0`), `MobSF` (`GPL`), `Frida`, `Objection` (`GPL`) | Prefer static APK/IPA decompilation first; dynamic hooking strictly on owned test devices/emulators. |
| **Practice Labs** | Controlled Skill Calibration | `OWASP crAPI` (`Apache-2.0`), `OWASP WebGoat` (`GPL`), `OWASP Juice Shop` | Run locally inside isolated Docker networks only. |

## 2. Standards & Stewardship Accuracy
- **Web & Mobile Guides:** Apply the OWASP Web Security Testing Guide (`WSTG`, `CC-BY-SA-4.0`) framework for web verification and OWASP `MASVS`/`MASTG` for mobile verification.
- **Project Stewardship:** `ZAP` (`zaproxy/zaproxy`) is independently maintained outside OWASP stewardship; `awesome-owasp-security-testing` (`MIT`) organizes OWASP projects by maturity tier (`Flagship` -> `Production` -> `Lab` -> `Incubator`).
- **License Hygiene:** Distinguish OSI-permissive tools (`MIT`, `Apache-2.0`) from copyleft (`GPL`, `LGPL`, `AGPL`) before bundling code into permissive repositories.
