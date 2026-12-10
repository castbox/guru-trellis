"""No-task guidance delivered by the real platform hooks (#948).

Claude and Codex deliver the per-turn breadcrumb. Claude and Cursor deliver
the Phase Index at SessionStart. The assertions observe the injected guidance.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
CANONICAL = REPO / "trellis/workflows/guru-team/workflow.md"
DOGFOOD = REPO / ".trellis/workflow.md"
HOOKS = {
    "claude": REPO / ".claude/hooks/inject-workflow-state.py",
    "codex": REPO / ".codex/hooks/inject-workflow-state.py",
}
SESSION_START_PLATFORMS = ("claude", "cursor")
HOST_HOOK_ENV = {
    "CLAUDE_ENV_FILE",
    "CLAUDE_SESSION_ID",
    "CODEX_THREAD_ID",
    "TRELLIS_CONTEXT_ID",
    "TRELLIS_DISABLE_HOOKS",
    "TRELLIS_HOOKS",
}


def no_task_body(additional_context: str) -> str:
    block = additional_context.split("<workflow-state>\n", 1)[1].split("\n</workflow-state>", 1)[0]
    header, body = block.split("\n", 1)
    assert header == "Status: no_task", header
    return body


class NoTaskBreadcrumbTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        subprocess.run(["git", "init", "-qb", "main"], cwd=self.root, check=True)
        shutil.copytree(REPO / ".trellis/scripts", self.root / ".trellis/scripts",
                        ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy2(CANONICAL, self.root / ".trellis/workflow.md")
        for platform, source in HOOKS.items():
            target = self.root / f".{platform}/hooks" / source.name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        for platform in SESSION_START_PLATFORMS:
            relative = Path(f".{platform}/hooks/session-start.py")
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(REPO / relative, target)
        # Run hooks for this fixture even when invoked from a host Agent session.
        self.env = {
            key: value
            for key, value in os.environ.items()
            if key not in HOST_HOOK_ENV and not key.endswith(("_PROJECT_DIR", "_NON_INTERACTIVE"))
        }

    def run_hook(self, relative: str) -> str:
        payload = json.dumps({"cwd": str(self.root), "session_id": "no-task-fixture", "prompt": "fix the bug"})
        result = subprocess.run([sys.executable, str(self.root / relative)], cwd=self.root, input=payload,
                                env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.strip(), f"{relative} produced no hook output")
        return result.stdout

    def injected_body(self, platform: str) -> str:
        output = json.loads(self.run_hook(f".{platform}/hooks/inject-workflow-state.py"))
        return no_task_body(output["hookSpecificOutput"]["additionalContext"])

    def test_hooks_lead_with_conditional_mode_selection(self) -> None:
        workflow = CANONICAL.read_text(encoding="utf-8")
        expected = workflow.split("[workflow-state:no_task]\n", 1)[1].split("[/workflow-state:no_task]", 1)[0].strip()
        for platform in HOOKS:
            with self.subTest(platform=platform):
                self.assertEqual(self.injected_body(platform), expected)
        gate_instruction, selector_instruction, _ = " ".join(expected.split()).split(". ", 2)
        self.assertEqual(gate_instruction, "Load the Guru Team Gate in `.trellis/workflow.md`")
        self.assertIn("If the Gate routes a new change to mode selection", selector_instruction)
        self.assertIn("`guru-select-workflow-mode`", selector_instruction)
        self.assertIn("before clarifying requirements, planning, or editing files", selector_instruction)

    def test_hooks_keep_task_consent_and_existing_routes(self) -> None:
        body = " ".join(self.injected_body("claude").split())
        self.assertIn("Use the sole continuation to resume an existing Task or recover incomplete closeout", body)
        self.assertIn("Reuse a still-current task-free selection when resuming work in the same scope", body)
        self.assertIn("No current Task is not task-creation consent", body)
        self.assertIn("Follow the existing routes for read-only, independent Git/GitHub, and Issue-only requests", body)

    def test_session_start_separates_new_changes_from_closeout(self) -> None:
        for platform in SESSION_START_PLATFORMS:
            with self.subTest(platform=platform):
                result = json.loads(self.run_hook(f".{platform}/hooks/session-start.py"))
                lines = result["hookSpecificOutput"]["additionalContext"].splitlines()
                no_task_rows = [line for line in lines if line.startswith("| No current Task |")]
                closeout_rows = [line for line in lines if line.startswith("| ") and "incomplete closeout |" in line]
                self.assertEqual(len(no_task_rows), 1)
                self.assertIn("For a new change that needs mode selection", no_task_rows[0])
                self.assertIn("`guru-select-workflow-mode` before clarifying requirements, planning, or editing files", no_task_rows[0])
                self.assertEqual(closeout_rows, ["| Existing Task to resume or incomplete closeout | Use the sole continuation. |"])

    def test_dogfood_workflow_matches_canonical(self) -> None:
        self.assertEqual(DOGFOOD.read_bytes(), CANONICAL.read_bytes())


if __name__ == "__main__":
    unittest.main()
