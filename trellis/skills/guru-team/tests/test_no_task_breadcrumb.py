"""No-task breadcrumb delivered by the real platform hooks (#948).

The hooks read `[workflow-state:no_task]` from `.trellis/workflow.md` at run
time. These tests run the repository's Claude and Codex hooks in a throwaway
repository without a Task and observe the injected text. They do not prove
that a host AI follows the text.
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
SESSION_START = REPO / ".claude/hooks/session-start.py"
SESSION_ENV = ("CLAUDE_SESSION_ID", "TRELLIS_CONTEXT_ID", "CODEX_THREAD_ID")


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
        shutil.copy2(SESSION_START, self.root / ".claude/hooks/session-start.py")
        self.env = {key: value for key, value in os.environ.items() if key not in SESSION_ENV}

    def run_hook(self, relative: str) -> str:
        payload = json.dumps({"cwd": str(self.root), "session_id": "no-task-fixture", "prompt": "fix the bug"})
        result = subprocess.run([sys.executable, str(self.root / relative)], cwd=self.root, input=payload,
                                env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def injected_body(self, platform: str) -> str:
        output = json.loads(self.run_hook(f".{platform}/hooks/inject-workflow-state.py"))
        return no_task_body(output["hookSpecificOutput"]["additionalContext"])

    def test_hooks_lead_with_mode_selector_before_any_file_edit(self) -> None:
        bodies = {platform: self.injected_body(platform) for platform in HOOKS}
        self.assertEqual(bodies["claude"], bodies["codex"])
        first_sentence = " ".join(bodies["claude"].split()).split(". ", 1)[0]
        self.assertIn("`guru-select-workflow-mode`", first_sentence)
        self.assertIn("before editing any file", first_sentence)
        self.assertIn("do not edit code directly", first_sentence)

    def test_hooks_keep_task_consent_and_existing_routes(self) -> None:
        body = " ".join(self.injected_body("claude").split())
        self.assertIn("Resume an existing Task or incomplete closeout through the sole continuation", body)
        self.assertIn("No current Task is not task-creation consent", body)
        self.assertIn("read-only, independent Git/GitHub, Issue-only and task-free requests keep their existing routes",
                      body)

    def test_session_start_phase_index_names_mode_selector(self) -> None:
        output = json.loads(self.run_hook(".claude/hooks/session-start.py"))["hookSpecificOutput"]["additionalContext"]
        rows = [line for line in output.splitlines()
                if line.startswith("| no relevant Task or incomplete closeout |")]
        self.assertEqual(len(rows), 1, output)
        self.assertIn("`guru-select-workflow-mode` before editing files", rows[0])

    def test_dogfood_workflow_matches_canonical(self) -> None:
        self.assertEqual(DOGFOOD.read_bytes(), CANONICAL.read_bytes())


if __name__ == "__main__":
    unittest.main()
