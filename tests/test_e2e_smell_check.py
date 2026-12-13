"""Offline unit tests for scripts/e2e_smell_check.py."""

import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import e2e_smell_check  # noqa: E402


class TestE2ESmellCheck(unittest.TestCase):
    def test_detects_e2e_smells_and_accepts_clean_spec(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            bad = root / "login.spec.ts"
            bad.write_text(
                "test.only('login', async ({ page }) => {\n"
                "  await page.goto('http://localhost:3000/login');\n"
                "  await page.waitForTimeout(2000);\n"
                "  await page.locator('/html/body/div[1]/form/input[1]').fill('a');\n"
                "});\n",
                encoding="utf-8",
            )
            good = root / "clean.spec.ts"
            good.write_text(
                "test('login', async ({ page }) => {\n"
                "  await page.goto('/login');\n"
                "  await expect(page.getByRole('button', { name: 'Sign in' })).toBeVisible();\n"
                "});\n",
                encoding="utf-8",
            )
            report = e2e_smell_check.scan_directory(root)
            self.assertEqual(report["files_scanned"], 2)
            smells = {f["smell"] for f in report["findings"]}
            self.assertEqual(
                smells,
                {"focused_test_only", "absolute_url", "hardcoded_sleep", "absolute_xpath"},
            )
            self.assertTrue(all(f["path"] == "login.spec.ts" for f in report["findings"]))


if __name__ == "__main__":
    unittest.main()
