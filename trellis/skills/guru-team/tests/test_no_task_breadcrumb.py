"""No-task guidance delivered by the real platform hooks (#948, #1010, #1043).

Claude, Codex, and Antigravity deliver the per-turn breadcrumb. Claude, Cursor,
Codex, and Antigravity deliver the Phase Index at SessionStart. The assertions
observe the injected guidance.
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
    "agents": REPO / ".agents/hooks/inject-workflow-state.py",
}
SESSION_START_PLATFORMS = ("claude", "cursor", "codex", "agents")
HOST_HOOK_ENV = {
    "CLAUDE_ENV_FILE",
    "CLAUDE_SESSION_ID",
    "CODEX_THREAD_ID",
    "TRELLIS_CONTEXT_ID",
    "TRELLIS_DISABLE_HOOKS",
    "TRELLIS_HOOKS",
}


def extract_context(output: dict, platform: str) -> str:
    if platform == "agents":
        return output["injectSteps"][0]["systemMessage"]["systemMessage"]
    if platform == "cursor":
        return output["additional_context"]
    return output["hookSpecificOutput"]["additionalContext"]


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
        return no_task_body(extract_context(output, platform))

    def assert_issue_routes(self, guidance: str) -> None:
        self.assertIn(
            "Lane 2: before read-only Issue review (#编号 or URL), load "
            "`guru-clarify-requirements` (explicit readiness: `guru-review-change-request`) "
            "and shared `issue-content.md`.",
            guidance,
        )
        self.assertIn(
            "Lane 4: for creation (建单) load `guru-create-issue`, for title/body edits "
            "including direct review-and-edit load `guru-clarify-requirements`.",
            guidance,
        )
        self.assertIn(
            "Never draft or run `gh issue create` / `gh issue edit` before loading "
            "the corresponding Skill and shared `issue-content.md`.",
            guidance,
        )

    def test_hooks_lead_with_five_lane_routing_and_lane5_only_mode_selection(self) -> None:
        workflow = CANONICAL.read_text(encoding="utf-8")
        expected = workflow.split("[workflow-state:no_task]\n", 1)[1].split("[/workflow-state:no_task]", 1)[0].strip()
        for platform in HOOKS:
            with self.subTest(platform=platform):
                body = self.injected_body(platform)
                self.assertEqual(body, expected)
                self.assert_issue_routes(" ".join(body.split()))
        normalized = " ".join(expected.split())
        self.assertTrue(normalized.startswith("Load the Guru Team Gate in `.trellis/workflow.md`"))
        self.assertIn("supersedes any generic `<task-status>` prompt to ask about creating a Trellis task", normalized)
        self.assertIn("Proceed directly without `guru-select-workflow-mode` for Lane 1", normalized)
        self.assertIn("Lane 2 (independent read-only review)", normalized)
        self.assertIn("Lane 3 (independent external operations and non-code ops, including Manual Git/GitHub Operations)", normalized)
        self.assertIn("Lane 4 (Issue creation/revision)", normalized)
        self.assertIn("Invoke `guru-select-workflow-mode` for fresh initial Lane 5 (committed repository change delivery with no active Task and no still-current mode selection", normalized)
        self.assertIn("route already-emitted typed exits directly to their sole declared consumer (`guru-create-issue:created` -> `guru-sync-base`, `guru-execute-task-free-change:reselect_mode` -> `guru-select-workflow-mode`, `guru-execute-task-free-change:explicit_choice_required` -> `guru-execute-task-free-change`)", normalized)
        self.assertNotIn("no established workflow exit", normalized)
        self.assertIn("before clarifying requirements, planning, or editing files", normalized)
        self.assertIn("never auto-launch `standard_intake` on a brief directional reply after exploration", normalized)

    def test_hooks_keep_task_consent_and_continuation_routes(self) -> None:
        body = " ".join(self.injected_body("claude").split())
        self.assertIn("Use the sole continuation to resume an existing Task or recover incomplete closeout", body)
        self.assertIn("Reuse a still-current task-free selection when resuming work in the same scope", body)
        self.assertIn("No current Task is not task-creation consent", body)

    def test_session_start_separates_five_lanes_and_narrows_writing_preread(self) -> None:
        for platform in SESSION_START_PLATFORMS:
            with self.subTest(platform=platform):
                result = json.loads(self.run_hook(f".{platform}/hooks/session-start.py"))
                context = extract_context(result, platform)
                lines = context.splitlines()
                no_task_rows = [line for line in lines if line.startswith("| No current Task |")]
                closeout_rows = [line for line in lines if line.startswith("| ") and "incomplete closeout |" in line]
                self.assertEqual(len(no_task_rows), 1)
                row = no_task_rows[0]
                self.assert_issue_routes(row)
                self.assertIn("five-lane routing", row)
                self.assertIn("superseding any generic `<task-status>` prompt", row)
                self.assertIn("proceed directly without `guru-select-workflow-mode` for Lane 1 (exploration/research/diagnosis/whole-repo scan/Q&A)", row)
                self.assertIn("Lane 2 (standalone review)", row)
                self.assertIn("Lane 3 (independent external ops & non-code ops / manual Git/GitHub)", row)
                self.assertIn("Lane 4 (Issue creation/revision, including direct `created -> Sync -> existing_issue_intake` and unbounded creation escalation)", row)
                self.assertIn("invoke `guru-select-workflow-mode` for fresh initial Lane 5 (committed repository change delivery with no active Task and no still-current mode selection)", row)
                self.assertIn("Already-emitted typed exits always continue directly to their sole declared consumer (e.g., `guru-create-issue:created` -> `guru-sync-base`, `guru-execute-task-free-change:reselect_mode` -> `guru-select-workflow-mode`, `guru-execute-task-free-change:explicit_choice_required` -> `guru-execute-task-free-change`).", row)
                self.assertNotIn("no established workflow exit", row)
                self.assertIn("before clarifying requirements, planning, or editing files", row)
                self.assertEqual(closeout_rows, ["| Existing Task to resume or incomplete closeout | Use the sole continuation. |"])
                self.assertIn("Before substantive engineering output", context)
                self.assertIn("Purely transactional short Q&A", context)

    def test_dogfood_workflow_matches_canonical(self) -> None:
        self.assertEqual(DOGFOOD.read_bytes(), CANONICAL.read_bytes())


if __name__ == "__main__":
    unittest.main()
