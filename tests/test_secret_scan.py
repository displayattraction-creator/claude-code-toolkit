"""Offline unit tests for scripts/secret_scan.py (redacted secret scanning & HAR sanitization)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import secret_scan  # noqa: E402


class TestSecretScan(unittest.TestCase):
    def test_detects_patterns_and_redacts_output(self) -> None:
        # Construct synthetic tokens dynamically so test files contain no literal secret patterns.
        fake_aws = "AKIA" + "0123456789ABCDEF"
        fake_gh = "ghp_" + ("A1b2C3d4E5f6" * 3)
        fake_nim = "nvapi-" + ("Z9y8X7w6" * 3)
        sample = f"aws={fake_aws}\ngh={fake_gh}\nnim={fake_nim}\n"

        findings = list(secret_scan.scan_text(sample, source="sample.env"))
        patterns = {f["pattern"] for f in findings}
        self.assertIn("AWS_ACCESS_KEY", patterns)
        self.assertIn("GH_PAT_CLASSIC", patterns)
        self.assertIn("NVIDIA_NIM_KEY", patterns)

        serialized = json.dumps(findings)
        self.assertNotIn(fake_aws, serialized)
        self.assertNotIn(fake_gh, serialized)
        self.assertNotIn(fake_nim, serialized)
        self.assertTrue(all("<REDACTED:len=" in f["redacted_preview"] for f in findings))

    def test_scan_path_skips_symlinks_and_ignored_dirs(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            ignored = root / "node_modules"
            ignored.mkdir()
            (ignored / "leak.txt").write_text("ghp_" + ("x" * 36), encoding="utf-8")

            clean = root / "app.py"
            clean.write_text("print('ok')\n", encoding="utf-8")

            findings = secret_scan.scan_path(root)
            self.assertEqual(findings, [])

    def test_sanitize_har_redacts_sensitive_headers_and_cookies(self) -> None:
        har = {
            "log": {
                "entries": [
                    {
                        "request": {
                            "headers": [
                                {"name": "Authorization", "value": "Bearer super_secret_token_value"},
                                {"name": "Cookie", "value": "session=xyz123"},
                                {"name": "X-Request-Id", "value": "req-42"},
                            ],
                            "cookies": [{"name": "session", "value": "xyz123"}],
                        },
                        "response": {
                            "headers": [{"name": "Set-Cookie", "value": "session=abc999; HttpOnly"}],
                            "cookies": [{"name": "session", "value": "abc999"}],
                        },
                    }
                ]
            }
        }
        sanitized = secret_scan.sanitize_har_payload(har)
        req_headers = {h["name"]: h["value"] for h in sanitized["log"]["entries"][0]["request"]["headers"]}
        resp_headers = {h["name"]: h["value"] for h in sanitized["log"]["entries"][0]["response"]["headers"]}
        self.assertEqual(req_headers["Authorization"], "<REDACTED>")
        self.assertEqual(req_headers["Cookie"], "<REDACTED>")
        self.assertEqual(req_headers["X-Request-Id"], "req-42")
        self.assertEqual(resp_headers["Set-Cookie"], "<REDACTED>")
        self.assertEqual(sanitized["log"]["entries"][0]["request"]["cookies"][0]["value"], "<REDACTED>")


if __name__ == "__main__":
    unittest.main()
