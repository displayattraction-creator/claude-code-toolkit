# Error History Log

Verified record of real execution failures, root causes, and concrete prevention rules captured during repository development. **Never store secrets, tokens, or speculative causes here.**

---

## ERR-001 — Windows `git clone` Fails When `env` Strips SystemRoot / SSL Variables
- **Task ID:** Batch Integration Pipeline
- **Error Description:** `subprocess.run(["git", "clone", ...], env={"GIT_TERMINAL_PROMPT": "0"})` failed with DNS/SSL resolution errors on Windows.
- **Root Cause:** Passing a partial `env` dict stripped `%SystemRoot%`, `%TEMP%`, and OpenSSL/Schannels environment variables needed by Git on Windows.
- **Detection Method:** Sparse repository probe runner stderr.
- **Incorrect Approach:** Replacing the full process environment dictionary with a single key.
- **Correct Solution:** Inherit the parent environment (`env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}`).
- **Prevention Rule:** Always merge `{**os.environ, ...}` when customizing child process environment variables on Windows.
- **Verification:** Subsequent batch clone probes completed with exit code `0`.

---

## ERR-002 — Sparse Checkout Crashed on Repos Containing Non-Windows Filenames
- **Task ID:** Performance & Media Tooling Batch (`imgproxy`, `ClickHouse`)
- **Error Description:** `git clone --sparse` exited non-zero (`error: invalid path '...'`) before extracting root `LICENSE` and `README.md`.
- **Root Cause:** Remote repositories contained `testdata/` paths with characters illegal in Windows filenames (`:`, `?`, `*`), causing checkout to fail even in sparse mode.
- **Detection Method:** Probe error inspection in `summary.json`.
- **Incorrect Approach:** Marking reachable active repositories (`imgproxy`, `ClickHouse`) as `UNAVAILABLE_OR_NOT_FOUND` without inspecting stderr.
- **Correct Solution:** Clone with `--no-checkout` and inspect root files directly from Git tree objects (`git show HEAD:LICENSE`, `git show HEAD:README.md`).
- **Prevention Rule:** Always check stderr causes before marking repos unavailable, and use `--no-checkout` + `git show` for cross-platform metadata inspection.
- **Verification:** `imgproxy` (`Apache-2.0`) and `ClickHouse` (`Apache-2.0`) verified cleanly.

---

## ERR-003 — Unit Test Synthetic Token Literals Flagged by Secret Scanner
- **Task ID:** Security Catalog & Audit Validation Tests
- **Error Description:** Literal test strings matching `ghp_...` / `nvapi-...` in `tests/` triggered `scripts/secret_scan.py` findings.
- **Root Cause:** Regex scanners match complete token prefixes inside test fixture source files too.
- **Detection Method:** `python scripts/secret_scan.py .`
- **Incorrect Approach:** Writing contiguous fake API key prefixes in Python test assertions.
- **Correct Solution:** Construct synthetic test tokens in Python via string concatenation (`"ghp_" + "A" * 20`) or verified harmless placeholders.
- **Prevention Rule:** Never place contiguous vendor secret prefixes verbatim inside fixture strings; build synthetic negative test inputs dynamically and re-run `secret_scan.py .`.
- **Verification:** `python scripts/secret_scan.py .` reported zero secret findings across newly added test files.
