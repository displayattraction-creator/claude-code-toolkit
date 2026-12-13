from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import ai_platforms_catalog  # noqa: E402


class TestAiPlatformsCatalog(unittest.TestCase):
    def test_bundled_catalog_valid_and_covers_all_12_categories(self) -> None:
        catalog_path = REPO_ROOT / "data" / "ai-platforms-catalog.json"
        self.assertEqual(ai_platforms_catalog.validate_catalog(catalog_path), [])
        data = ai_platforms_catalog.load_catalog(catalog_path)
        self.assertEqual(len(data["categories"]), 12)
        self.assertGreaterEqual(len(data["entries"]), 118)

        by_url = {e["url"]: e for e in data["entries"]}
        self.assertIn("https://chatgpt.com/", by_url)
        self.assertIn("ai_image_generation", by_url["https://chatgpt.com/"]["categories"])
        self.assertEqual(by_url["https://chatgpt.com/"]["live_reachability"], "NOT_TESTED")
        self.assertIn("https://notebooklm.google.com/", by_url)
        self.assertIn("https://framer.com/", by_url)
        self.assertIn("https://www.udio.com/", by_url)

    def test_query_filters_and_validation_rejects_unsafe_entries(self) -> None:
        data = ai_platforms_catalog.load_catalog(REPO_ROOT / "data" / "ai-platforms-catalog.json")
        research = ai_platforms_catalog.query_catalog(
            data, category="ai_research_and_planning", browser_consultable_only=True, limit=50
        )
        names = {item["name"] for item in research}
        self.assertIn("NotebookLM", names)
        self.assertIn("Perplexity", names)
        self.assertNotIn("Tavily", names)

        bad_payload = json.loads(json.dumps(data))
        bad_payload["entries"][0]["url"] = "http://insecure.example.com/?utm_source=test"
        bad_payload["entries"][0]["role_summary"] = "Leaked " + "ghp_" + "A" * 20
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tmp:
            json.dump(bad_payload, tmp)
            tmp_path = Path(tmp.name)
        try:
            errors = ai_platforms_catalog.validate_catalog(tmp_path)
            self.assertTrue(any("non-HTTPS" in err for err in errors))
            self.assertTrue(any("query/fragment" in err for err in errors))
            self.assertTrue(any("secret pattern" in err for err in errors))
        finally:
            tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
