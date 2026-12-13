"""Offline unit tests for scripts/engineering_tooling_catalog.py and data/engineering-tooling-catalog.json."""

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import engineering_tooling_catalog  # noqa: E402


class TestEngineeringToolingCatalog(unittest.TestCase):
    def test_bundled_catalog_valid_and_honest_statuses(self) -> None:
        catalog_path = REPO_ROOT / "data" / "engineering-tooling-catalog.json"
        self.assertEqual(engineering_tooling_catalog.validate_catalog(catalog_path), [])
        data = engineering_tooling_catalog.load_catalog(catalog_path)
        self.assertGreaterEqual(len(data["entries"]), 317)

        # Verify Sentry is flagged non-OSI and unavailable/deprecated entries are marked honestly.
        by_name = {e["name"]: e for e in data["entries"]}
        self.assertFalse(by_name["Sentry"]["osi_permissive"])
        self.assertIn("FSL", by_name["Sentry"]["license"])
        self.assertEqual(by_name["OWASP MAS"]["repo_status"], "UNAVAILABLE_OR_NOT_FOUND")
        self.assertEqual(by_name["OWASP MASTG (Successor to OWASP/mas)"]["repo_status"], "VERIFIED_REFERENCE")
        self.assertIn("DEPRECATED", by_name["Olm"]["description"])
        self.assertFalse(by_name["TruffleHog"]["osi_permissive"])
        self.assertTrue(by_name["libsodium"]["osi_permissive"])
        self.assertEqual(by_name["IndexNow Protocol"]["repo_status"], "UNAVAILABLE_OR_NOT_FOUND")
        self.assertEqual(by_name["Google ARTEMIS"]["pillar"], "mobile_and_autonomous_qa")
        self.assertIn("accessibility", by_name["Ally.js"]["description"])
        self.assertEqual(by_name["Get MCP Ads (GitHub Org)"]["repo_status"], "ORG_URL_ONLY")
        self.assertFalse(by_name["Meta Marketing Business SDK"]["osi_permissive"])
        self.assertFalse(by_name["Remotion"]["osi_permissive"])
        self.assertTrue(by_name["MoviePy"]["osi_permissive"])
        self.assertTrue(by_name["MuseTalk"]["osi_permissive"])
        self.assertFalse(by_name["HunyuanVideo"]["osi_permissive"])
        self.assertFalse(by_name["Directus"]["osi_permissive"])
        self.assertFalse(by_name["Redis"]["osi_permissive"])
        self.assertTrue(by_name["Portainer"]["osi_permissive"])
        self.assertEqual(by_name["Chucker"]["pillar"], "android_diagnostics_and_performance")
        self.assertTrue(by_name["Chucker"]["osi_permissive"])
        self.assertTrue(by_name["Perfetto"]["osi_permissive"])
        self.assertFalse(by_name["Arjun"]["osi_permissive"])
        self.assertEqual(by_name["Arjun"]["license"], "AGPL-3.0")
        self.assertTrue(by_name["Dalfox"]["osi_permissive"])
        self.assertEqual(by_name["NucleiFuzzer"]["license"], "NONE")
        self.assertEqual(by_name["Burp Suite Extensions (PortSwigger)"]["repo_status"], "ORG_URL_ONLY")
        self.assertFalse(by_name["WebPageTest (Catchpoint Official)"]["osi_permissive"])
        self.assertIn("PolyForm", by_name["WebPageTest (Catchpoint Official)"]["license"])
        self.assertEqual(by_name["OWASP Dependency-Check (Official)"]["repo_status"], "VERIFIED_REPO")
        self.assertTrue(by_name["ClickHouse"]["osi_permissive"])
        self.assertFalse(by_name["Responsively App"]["osi_permissive"])
        self.assertFalse(by_name["Artillery"]["osi_permissive"])
        self.assertFalse(by_name["libheif"]["osi_permissive"])
        self.assertEqual(by_name["pgbench (GitHub Org/Short URL)"]["repo_status"], "ORG_URL_ONLY")
        self.assertEqual(by_name["go_router (flutter/packages)"]["license"], "BSD-3-Clause")
        self.assertTrue(by_name["Riverpod"]["osi_permissive"])
        self.assertTrue(by_name["JSLint"]["osi_permissive"])
        self.assertEqual(by_name["JSLint"]["license"], "Unlicense")
        self.assertEqual(by_name["SonarQube (Submitted sonar-source/sonarqube)"]["repo_status"], "UNAVAILABLE_OR_NOT_FOUND")

    def test_query_filters(self) -> None:
        data = engineering_tooling_catalog.load_catalog(REPO_ROOT / "data" / "engineering-tooling-catalog.json")
        res = engineering_tooling_catalog.query_catalog(
            data,
            pillar="security",
            osi_permissive_only=True,
            verified_only=True,
            limit=30,
        )
        self.assertTrue(len(res) >= 8)
        for item in res:
            self.assertEqual(item["pillar"], "security")
            self.assertTrue(item["osi_permissive"])


if __name__ == "__main__":
    unittest.main()
