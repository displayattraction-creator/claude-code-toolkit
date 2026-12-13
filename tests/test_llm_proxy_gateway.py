"""Offline unit tests for scripts/validate_llm_proxy.py and LLM Proxy & Gateway module."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_llm_proxy  # noqa: E402


class TestLlmProxyGateway(unittest.TestCase):
    def test_required_files_and_catalog_are_valid(self) -> None:
        self.assertEqual(validate_llm_proxy.validate_llm_proxy_files(REPO_ROOT), [])
        catalog = REPO_ROOT / "data" / "llm-provider-catalog.json"
        self.assertEqual(validate_llm_proxy.validate_provider_catalog(catalog), [])

    def test_catalog_rejects_embedded_secret_pattern(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_catalog = Path(tmpdir) / "catalog.json"
            bad_catalog.write_text(
                json.dumps(
                    {
                        "schema_version": "1.0",
                        "providers": [
                            {
                                "provider_id": "nvidia_nim",
                                "display_name": "NVIDIA NIM",
                                "transport_type": "openai_chat",
                                "auth_mode": "api_key_env",
                                "credential_env": "nvapi-" + ("abcdefghij" * 3),
                                "default_base_url": "https://integrate.api.nvidia.com/v1",
                                "capabilities": ["chat"],
                                "security_notes": ["Keep secret"],
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            errors = validate_llm_proxy.validate_provider_catalog(bad_catalog)
            self.assertEqual(len(errors), 1)
            self.assertIn("secret literal", errors[0])

    def test_anthropic_sse_contract_valid_and_invalid(self) -> None:
        valid_sse = (
            'event: message_start\ndata: {"type": "message_start"}\n\n'
            'event: content_block_start\ndata: {"index": 0, "content_block": {"type": "thinking"}}\n\n'
            'event: content_block_delta\ndata: {"index": 0, "delta": {"type": "thinking_delta", "thinking": "hmm"}}\n\n'
            'event: content_block_stop\ndata: {"index": 0}\n\n'
            'event: content_block_start\ndata: {"index": 1, "content_block": {"type": "text"}}\n\n'
            'event: content_block_delta\ndata: {"index": 1, "delta": {"type": "text_delta", "text": "ok"}}\n\n'
            'event: content_block_stop\ndata: {"index": 1}\n\n'
            'event: message_stop\ndata: {"type": "message_stop"}\n\n'
        )
        self.assertEqual(validate_llm_proxy.validate_anthropic_sse_text(valid_sse), [])

        bad_sse = (
            'event: message_start\ndata: {"type": "message_start"}\n\n'
            'event: content_block_start\ndata: {"index": 0, "content_block": {"type": "text"}}\n\n'
            'event: content_block_delta\ndata: {"index": 0, "delta": {"type": "thinking_delta", "thinking": "bad"}}\n\n'
            'event: message_stop\ndata: {"type": "message_stop"}\n\n'
        )
        errors = validate_llm_proxy.validate_anthropic_sse_text(bad_sse)
        self.assertTrue(any("expects 'text_delta'" in e for e in errors))
        self.assertTrue(any("never closed" in e for e in errors))

    def test_ast_import_boundaries_detects_violations_and_allows_facade(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "core").mkdir()
            (root / "api").mkdir()
            (root / "providers").mkdir()

            (root / "core" / "__init__.py").write_text("", encoding="utf-8")
            (root / "core" / "sse.py").write_text("import api.routes\n", encoding="utf-8")
            (root / "api" / "app.py").write_text(
                "from providers.registry import ProviderRegistry\n"
                "from providers.nvidia_nim.client import NvidiaClient\n",
                encoding="utf-8",
            )

            rules = {
                "core": {"forbidden_prefixes": ["api", "providers"]},
                "api": {
                    "forbidden_prefixes": ["providers"],
                    "allowed_submodules": ["providers.registry", "providers.base"],
                },
            }
            violations = validate_llm_proxy.check_import_boundaries(root, rules)
            self.assertEqual(len(violations), 2)
            self.assertTrue(any("core/sse.py" in v and "api.routes" in v for v in violations))
            self.assertTrue(any("api/app.py" in v and "providers.nvidia_nim.client" in v for v in violations))


if __name__ == "__main__":
    unittest.main()
