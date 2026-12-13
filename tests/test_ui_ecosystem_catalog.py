"""Offline unit tests for scripts/ui_ecosystem_catalog.py and data/ui-ecosystem-catalog.json."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import ui_ecosystem_catalog  # noqa: E402


class TestUiEcosystemCatalog(unittest.TestCase):
    def test_bundled_catalog_is_valid_and_populated(self) -> None:
        catalog_path = REPO_ROOT / "data" / "ui-ecosystem-catalog.json"
        errors = ui_ecosystem_catalog.validate_catalog(catalog_path)
        self.assertEqual(errors, [])
        data = ui_ecosystem_catalog.load_catalog(catalog_path)
        self.assertGreater(len(data["items"]), 800)

        # Verify React Bits Commons Clause license warning is preserved accurately.
        rb = [i for i in data["items"] if i["name"] == "React Bits"]
        self.assertEqual(len(rb), 1)
        self.assertIn("Commons Clause", rb[0]["license_note"])

    def test_query_filters_and_hygiene_validation(self) -> None:
        data = ui_ecosystem_catalog.load_catalog(REPO_ROOT / "data" / "ui-ecosystem-catalog.json")
        res = ui_ecosystem_catalog.query_catalog(data, category="Accessibility", free_only=True, https_only=True, limit=5)
        self.assertTrue(len(res["items"]) > 0)
        for item in res["items"]:
            self.assertTrue(item["https"])
            self.assertIn("free", item["pricing"].lower())

        with tempfile.TemporaryDirectory() as tmpdir:
            bad = Path(tmpdir) / "bad.json"
            bad.write_text(
                json.dumps(
                    {
                        "schema_version": "1.0",
                        "verification_status": "UNVERIFIED",
                        "sources": [],
                        "items": [
                            {
                                "category": "UI",
                                "name": "Tracked",
                                "url": "https://example.com/?utm_source=x",
                                "https": True,
                                "description": "Bad",
                                "pricing": "Free",
                                "license_note": "MIT",
                                "source_repo": "test",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            errors = ui_ecosystem_catalog.validate_catalog(bad)
            self.assertTrue(any("tracking query parameter" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
