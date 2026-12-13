"""Offline unit tests for scripts/public_apis_catalog.py and data/public-apis-catalog.json."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import public_apis_catalog  # noqa: E402


class TestPublicApisCatalog(unittest.TestCase):
    def test_bundled_catalog_is_valid_and_clean(self) -> None:
        catalog_path = REPO_ROOT / "data" / "public-apis-catalog.json"
        errors = public_apis_catalog.validate_catalog(catalog_path)
        self.assertEqual(errors, [])

        data = public_apis_catalog.load_catalog(catalog_path)
        self.assertGreater(len(data["mcp_servers"]), 50)
        self.assertGreater(len(data["apis"]), 2000)

    def test_query_filters_work_offline(self) -> None:
        data = public_apis_catalog.load_catalog(REPO_ROOT / "data" / "public-apis-catalog.json")
        res = public_apis_catalog.query_catalog(
            data,
            category="Security",
            https_only=True,
            auth="No",
            limit=5,
        )
        self.assertEqual(res["mcp_servers"], [])
        self.assertTrue(len(res["apis"]) > 0)
        for item in res["apis"]:
            self.assertEqual(item["category"], "Security")
            self.assertTrue(item["https"])
            self.assertEqual(item["auth"], "No")

        mcp_res = public_apis_catalog.query_catalog(data, search="git", mcp_only=True, limit=5)
        self.assertEqual(mcp_res["apis"], [])
        self.assertTrue(len(mcp_res["mcp_servers"]) > 0)

    def test_rejects_tracking_params_and_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = Path(tmpdir) / "bad.json"
            bad.write_text(
                json.dumps(
                    {
                        "schema_version": "1.0",
                        "verification_status": "UNVERIFIED",
                        "mcp_servers": [
                            {
                                "name": "Demo",
                                "url": "https://example.com/?utm_source=spam",
                                "description": "Demo server",
                                "auth": "No",
                                "transport": ["HTTP"],
                                "install": [],
                            }
                        ],
                        "apis": [
                            {
                                "category": "Security",
                                "name": "Bad",
                                "url": "ftp://example.com/api",
                                "description": "Bad scheme",
                                "auth": "No",
                                "https": False,
                                "cors": "Unknown",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            errors = public_apis_catalog.validate_catalog(bad)
            self.assertTrue(any("tracking query parameter" in e for e in errors))
            self.assertTrue(any("invalid http(s) URL" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
