#!/usr/bin/env python3
"""real-talk scan_env.py 零依赖单元测试（覆盖脱敏、精简模式与 JSON 结构）。"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import scan_env


class TestScanEnv(unittest.TestCase):
    """验证本机盘点脚本的安全性与输出稳定性。"""

    def test_mcp_extraction_never_leaks_secrets(self) -> None:
        """MCP 配置解析必须严格忽略 env / headers / args 中的敏感密钥。"""
        fake_cfg = {
            "mcpServers": {
                "demo-stdio": {
                    "command": "/usr/local/bin/uvx",
                    "args": ["--token", "SUPER_SECRET_ARG_123"],
                    "env": {"OPENAI_API_KEY": "sk-live-secret-999"},
                },
                "demo-http": {
                    "url": "https://example.com/mcp",
                    "headers": {"Authorization": "Bearer TOP_SECRET_BEARER"},
                },
            }
        }
        with tempfile.TemporaryDirectory() as tmp:
            cfg_path = Path(tmp) / "mcp.json"
            cfg_path.write_text(json.dumps(fake_cfg), encoding="utf-8")
            servers = scan_env.extract_mcp_servers(cfg_path)

        serialized = json.dumps(servers)
        self.assertEqual(len(servers), 2)
        self.assertNotIn("SUPER_SECRET_ARG_123", serialized)
        self.assertNotIn("sk-live-secret-999", serialized)
        self.assertNotIn("TOP_SECRET_BEARER", serialized)
        self.assertEqual(servers[0]["name"], "demo-stdio")
        self.assertIn("stdio", servers[0]["transport"])
        self.assertEqual(servers[1]["transport"], "http/sse")

    def test_compact_vs_verbose_markdown(self) -> None:
        """默认精简模式应按 scope 折叠 Skills，verbose 模式展开明细。"""
        sample_report = {
            "system": {"os": "TestOS 1.0", "arch": "x64", "python": "3.12", "cpu_cores": 8},
            "profile_local_found": False,
            "profile_local_path": None,
            "vault": None,
            "clis": [{"name": "git", "path": "/usr/bin/git"}],
            "mcp_servers": [],
            "skills": [
                {"name": "superpowers", "scope": "global-claude", "path": "/a", "partner_note": "TDD"},
                {"name": "custom-one", "scope": "global-claude", "path": "/b", "partner_note": ""},
            ],
        }
        compact = scan_env.format_markdown(sample_report, verbose=False)
        verbose = scan_env.format_markdown(sample_report, verbose=True)

        self.assertIn("By Scope", compact)
        self.assertIn("superpowers", compact)
        self.assertNotIn("custom-one", compact)
        self.assertIn("custom-one", verbose)


if __name__ == "__main__":
    unittest.main()
