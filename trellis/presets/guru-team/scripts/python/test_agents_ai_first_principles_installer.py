"""Installer tests for the managed AGENTS.md AI-first principles block."""

from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

import apply_guru_team_trellis_preset as preset


class AgentsAiFirstPrinciplesInstallerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        (self.repo / ".trellis").mkdir()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_missing_agents_file_is_created(self) -> None:
        payload = preset.ensure_agents_ai_first_principles(self.repo)

        self.assertEqual(payload["action"], "installed")
        self.assertEqual(payload["path"], "AGENTS.md")
        text = (self.repo / "AGENTS.md").read_text(encoding="utf-8")
        self.assertEqual(text, preset.AGENTS_AI_FIRST_BLOCK)
        for principle in (
            "AI-first，不模拟人类审批流",
            "只保留不可重新推导且有直接 consumer 的最小结果",
            "任何阶段都不持久化用户授权信息或授权过程",
            "Digest 不是 workflow authority",
            "交互只服务真实选择和副作用",
            "语义门禁与持久化解耦",
        ):
            self.assertIn(principle, text)

    def test_existing_content_is_preserved_and_reapply_is_idempotent(self) -> None:
        path = self.repo / "AGENTS.md"
        original = b"# Local instructions\r\n\r\nKeep this byte-for-byte.\r\n"
        path.write_bytes(original)

        first = preset.ensure_agents_ai_first_principles(self.repo)
        first_bytes = path.read_bytes()
        second = preset.ensure_agents_ai_first_principles(self.repo)

        self.assertEqual(first["action"], "updated")
        self.assertEqual(second["action"], "unchanged")
        self.assertTrue(first_bytes.startswith(original))
        self.assertEqual(path.read_bytes(), first_bytes)
        self.assertEqual(first_bytes.count(preset.AGENTS_AI_FIRST_START_MARKER.encode()), 1)
        self.assertEqual(first_bytes.count(preset.AGENTS_AI_FIRST_END_MARKER.encode()), 1)

    def test_single_old_block_is_refreshed_without_touching_surrounding_bytes(self) -> None:
        path = self.repo / "AGENTS.md"
        prefix = b"# Local prefix\r\n"
        suffix = b"Local suffix remains.\r\n"
        old_block = (
            f"{preset.AGENTS_AI_FIRST_START_MARKER}\nold principles\n"
            f"{preset.AGENTS_AI_FIRST_END_MARKER}\n"
        ).encode("utf-8")
        path.write_bytes(prefix + old_block + suffix)

        payload = preset.ensure_agents_ai_first_principles(self.repo)

        self.assertEqual(payload["action"], "updated")
        self.assertEqual(path.read_bytes(), prefix + preset.AGENTS_AI_FIRST_BLOCK.encode("utf-8") + suffix)

    def test_malformed_or_duplicate_markers_fail_closed(self) -> None:
        path = self.repo / "AGENTS.md"
        cases = (
            f"{preset.AGENTS_AI_FIRST_START_MARKER}\nmissing end\n",
            (
                f"{preset.AGENTS_AI_FIRST_START_MARKER}\n"
                f"{preset.AGENTS_AI_FIRST_START_MARKER}\n"
                f"{preset.AGENTS_AI_FIRST_END_MARKER}\n"
            ),
            f"prefix {preset.AGENTS_AI_FIRST_START_MARKER}\n{preset.AGENTS_AI_FIRST_END_MARKER}\n",
            f"{preset.AGENTS_AI_FIRST_END_MARKER}\n{preset.AGENTS_AI_FIRST_START_MARKER}\n",
        )
        for content in cases:
            with self.subTest(content=content):
                original = content.encode("utf-8")
                path.write_bytes(original)
                with self.assertRaises(SystemExit):
                    preset.ensure_agents_ai_first_principles(self.repo)
                self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
