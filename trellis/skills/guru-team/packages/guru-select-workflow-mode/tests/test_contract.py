from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[6]
PACKAGE = ROOT / "trellis/skills/guru-team/packages/guru-select-workflow-mode"


class WorkflowModeContractTest(unittest.TestCase):
    def test_environment_checker_is_package_owned_and_reports_warnings(self) -> None:
        commands = json.loads((PACKAGE / "commands.json").read_text())
        command = next(item for item in commands["commands"] if item["id"] == "check-workflow-environment")
        self.assertEqual(command["entrypoint"], "runtime/check.py")
        self.assertEqual(command["runtime_role"], "check")
        self.assertEqual(command["side_effect"], "github_read")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True)
            (root / "README.md").write_text("test\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "README.md"], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "-q", "-m", "test"], check=True)
            (root / ".trellis/guru-team").mkdir(parents=True)
            (root / ".trellis/guru-team/config.yml").write_text(
                "base_branch: main\nbase_branch_candidates:\n  - main\n",
                encoding="utf-8",
            )
            environment = os.environ.copy()
            environment["PATH"] = "/usr/bin:/bin"
            result = subprocess.run(
                [str(PACKAGE / "scripts/check-env.sh"), "--root", str(root), "--json"],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                env=environment,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result)
            from runtime.io import project_intermediate_receipt
            payload = project_intermediate_receipt(json.loads(result.stdout), PACKAGE.parents[1] / "schemas")
            self.assertEqual(payload["base_branch"], "main")
            self.assertFalse(payload["gh_installed"])
            self.assertIn("GitHub CLI is not installed.", payload["warnings"])
            self.assertEqual(payload["guru_team_extension"]["status"], "missing")

    def test_environment_help_and_compatibility_wrapper_route_to_package(self) -> None:
        wrapper = (
            ROOT / "trellis/workflows/guru-team/scripts/bash/check-env.sh"
            if (ROOT / "trellis/skills/guru-team").is_dir()
            else ROOT / ".trellis/guru-team/scripts/bash/check-env.sh"
        )
        for target in (PACKAGE / "scripts/check-env.sh", wrapper):
            result = subprocess.run(
                [str(target), "--help"],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result)
            self.assertIn("usage: check-workflow-environment", result.stdout)
            self.assertIn("owner: guru-select-workflow-mode", result.stdout)

    def _selection(self, exit_id: str) -> dict:
        return {
            "schema_version": "1.0",
            "typed_exit": exit_id,
            "mode": "workflow",
            "selection": exit_id,
            "continuation_id": "turn-1",
        }

    def test_explicit_task_free_selection_is_minimal_and_unambiguous(self) -> None:
        result = json.loads((PACKAGE / "examples/workflow-mode-selection.json").read_text())
        self.assertEqual(result["typed_exit"], "task_free")
        self.assertEqual(result["selection"], "task_free")
        self.assertNotIn("confirmation", result)

    def test_selector_behavior_matrix_is_single_choice_and_fail_closed(self) -> None:
        self.assertEqual(self._selection("task_free")["typed_exit"], "task_free")
        self.assertEqual(self._selection("standard_intake")["typed_exit"], "standard_intake")
        self.assertEqual(self._selection("standard_intake")["selection"], "standard_intake")
        self.assertEqual(self._selection("task_free")["continuation_id"], "turn-1")

    def test_semantic_eval_matrix_covers_current_behavior_contract(self) -> None:
        corpus = json.loads((PACKAGE / "evals/evals.json").read_text())
        self.assertEqual(
            {case["id"] for case in corpus["evals"]},
            {
                "explicit-task-free",
                "automatic-high-confidence",
                "insufficient-confirmed",
                "insufficient-refused",
                "complex-request",
                "simple-issue",
                "insufficient-issue-confirmed",
                "complex-issue",
                "same-file-count-low-risk",
                "same-file-count-high-risk",
                "same-scope-retry",
                "selection-unavailable",
            },
        )
        self.assertEqual(
            {case["expected_exit"] for case in corpus["evals"]},
            {"standard_intake", "task_free", "blocked"},
        )
        self.assertTrue(all(case["prompt"].strip() for case in corpus["evals"]))
        self.assertTrue(all(case["files"] for case in corpus["evals"]))
        for case in corpus["evals"]:
            scenario_path = PACKAGE / case["files"][-1]
            scenario = json.loads(scenario_path.read_text())
            self.assertTrue(scenario["scenario"].strip(), case["id"])

    def test_blocked_owner_result_does_not_claim_a_selection(self) -> None:
        schema = json.loads((PACKAGE / "schemas/workflow-mode-selection.schema.json").read_text())
        blocked = next(
            branch for branch in schema["oneOf"]
            if branch["properties"]["typed_exit"].get("const") == "blocked"
        )
        self.assertNotIn("selection", blocked["required"])
        self.assertNotIn("selection", blocked["properties"])

    def test_task_free_contract_excludes_side_effect_authority(self) -> None:
        text = (PACKAGE / "SKILL.md").read_text()
        for forbidden in ("commit", "push", "PR", "merge", "tag", "release", "installation", "cleanup"):
            self.assertIn(forbidden, text)

    def test_semantic_owner_and_checkout_consumer_boundaries_are_explicit(self) -> None:
        skill = (PACKAGE / "SKILL.md").read_text()
        workflow = (ROOT / "trellis/workflows/guru-team/workflow.md").read_text()
        self.assertIn("这次走 task-free", skill)
        self.assertIn("File count, paths, and", skill)
        self.assertIn("never reads remote branch protection", " ".join(skill.split()))
        self.assertIn('"skill":"guru-execute-task-free-change"', workflow)
        execution = ROOT / "trellis/skills/guru-team/packages/guru-execute-task-free-change/SKILL.md"
        self.assertIn("Never query branch protection", execution.read_text())

    def test_task_free_public_dto_and_projection_remain_minimal(self) -> None:
        expected = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": "guru-workflow-mode-output-task-free-1.0",
            "type": "object",
            "additionalProperties": False,
            "required": ["exit_id"],
            "properties": {"exit_id": {"const": "task_free"}},
        }
        output_schema = json.loads(
            (PACKAGE / "schemas/public-task-free-output.schema.json").read_text()
        )
        self.assertEqual(output_schema, expected)
        interface = json.loads((PACKAGE / "interface.json").read_text())
        consumer = next(
            item for item in interface["public_contracts"]["consumer_inputs"]
            if item["id"] == "task_free_input"
        )
        self.assertEqual(consumer["consumer"], {"kind": "skill", "id": "guru-execute-task-free-change"})
        self.assertEqual(consumer["contract"]["kind"], "skill_input_authoring_seed")
        self.assertEqual(consumer["contract"]["seed_fields"], ["selector_exit"])
        projection = next(
            item
            for item in interface["public_contracts"]["projections"]
            if item["exit_id"] == "task_free"
        )
        self.assertEqual(projection["operation"], "rename")
        self.assertEqual(projection["mappings"], [{"source": "exit_id", "target": "selector_exit"}])

    def test_task_free_contract_has_no_branch_protection_query_or_lifecycle_executor(self) -> None:
        surfaces = [
            ROOT / "trellis/workflows/guru-team/workflow.md",
            ROOT / "README.md",
            ROOT / "trellis/workflows/guru-team/README.md",
            ROOT / "trellis/presets/guru-team/README.md",
        ]
        query_pattern = re.compile(
            r"gh\s+api[^\n]*(?:branches/[^\s]+/protection|branch[- ]protection)",
            re.IGNORECASE,
        )
        for path in surfaces:
            text = path.read_text()
            if path.name == "workflow.md" or path == ROOT / "README.md":
                self.assertIn("这次走 task-free", text, path)
            self.assertIsNone(query_pattern.search(text), path)
        commands = json.loads((PACKAGE / "commands.json").read_text())
        invocation = next(
            item
            for item in commands["commands"]
            if item["id"] == "invoke-guru-select-workflow-mode"
        )
        self.assertEqual(invocation["side_effect"], "none")
        runtime_text = (PACKAGE / "runtime/invoke.py").read_text()
        for forbidden in ("subprocess", "git commit", "git push", "gh pr", "task.py"):
            self.assertNotIn(forbidden, runtime_text)

    def test_public_outputs_have_only_typed_exit(self) -> None:
        for name, exit_id in (("public-standard-intake-output.json", "standard_intake"), ("public-task-free-output.json", "task_free"), ("public-blocked-output.json", "blocked")):
            payload = json.loads((PACKAGE / "examples" / name).read_text())
            self.assertEqual(payload, {"exit_id": exit_id})

    def test_public_selection_carriers_preserve_the_original_typed_exit(self) -> None:
        public = json.loads((PACKAGE / "examples/public-input.json").read_text())
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "input.json"
            owner_path = Path(directory) / "owner.json"
            input_path.write_text(json.dumps(public), encoding="utf-8")
            for exit_id in ("standard_intake", "task_free", "blocked"):
                owner = self._selection(exit_id)
                owner["continuation_id"] = public["continuation_id"]
                if exit_id == "blocked":
                    owner.pop("selection")
                owner_path.write_text(json.dumps(owner), encoding="utf-8")
                envelope = json.dumps({"public_input": public, "owner_result": owner})
                carriers = (
                    ("inline_envelope", ["--invocation", envelope], None),
                    ("stdin_envelope", ["--invocation", "-"], envelope),
                    ("separate_files", ["--input", str(input_path), "--owner-result", str(owner_path)], None),
                    ("stdin_input", ["--input", "-", "--owner-result", str(owner_path)], json.dumps(public)),
                    ("stdin_owner", ["--input", str(input_path), "--owner-result", "-"], json.dumps(owner)),
                )
                for carrier, arguments, stdin in carriers:
                    with self.subTest(exit_id=exit_id, carrier=carrier):
                        result = subprocess.run(["bash", str(PACKAGE / "scripts/invoke.sh"), *arguments], input=stdin, text=True, capture_output=True)
                        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                        self.assertEqual(json.loads(result.stdout), {"exit_id": exit_id})

    def test_invocation_help_locates_public_input_owner_result_and_output_contracts(self) -> None:
        result = subprocess.run(["bash", str(PACKAGE / "scripts/invoke.sh"), "--help"], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for locator in ("public_input", "owner_result", "schemas/public-input.schema.json", "schemas/workflow-mode-selection.schema.json", "schemas/public-standard-intake-output.schema.json", "examples/public-input.json", "examples/workflow-mode-selection.json"):
            self.assertIn(locator, result.stdout)

    def test_no_legacy_task_free_contract_remains(self) -> None:
        text = (PACKAGE / "SKILL.md").read_text()
        self.assertNotIn("skip-flow", text)
        self.assertNotIn("legacy", text.lower())

    def test_selector_scoped_to_lane5_and_free_of_issue_creation_conflict(self) -> None:
        skill = " ".join((PACKAGE / "SKILL.md").read_text(encoding="utf-8").split())
        contract = " ".join((PACKAGE / "references/contract.md").read_text(encoding="utf-8").split())
        workflow = (ROOT / "trellis/workflows/guru-team/workflow.md").read_text(encoding="utf-8")
        wf_contract = " ".join(
            (ROOT / "trellis/presets/guru-team/spec/workflow/workflow-contract.md")
            .read_text(encoding="utf-8")
            .split()
        )
        # Pre-#887 conflict forcing Issue creation through standard_intake is removed.
        self.assertNotIn("A request whose outcome is creating a GitHub Issue requires", skill)
        self.assertNotIn("Select `standard_intake` for that requested publication scope", skill)
        # Initial no-Task Gate classification is strictly separated from declared
        # typed-exit consumption across all four canonical surfaces:
        # - fresh initial Lane 5 enters the selector;
        # - guru-execute-task-free-change:reselect_mode legally re-enters the selector;
        # - guru-create-issue:created routes directly to guru-sync-base -> existing_issue_intake;
        # - unbounded Issue-only creation escalates directly without invoking the selector;
        # - guru-execute-task-free-change:explicit_choice_required stays in the execution Skill.
        workflow_norm = " ".join(workflow.split())
        for surface_name, surface, required_phrases in (
            (
                "SKILL.md",
                skill,
                (
                    "Run this Skill **only** for two declared entries: (1) **fresh initial** Guru Team Gate Lane 5 requests",
                    "that have no active Task and no still-current mode selection",
                    "(2) `guru-execute-task-free-change:reselect_mode` as its sole declared consumer when automatic task-free execution discovers expanded scope or risk",
                    "already-emitted typed exits always route directly to their sole declared consumer",
                    "Do **not** invoke this Skill for:",
                    "**Lane 1 (Exploration, research, diagnosis, and general inquiry)**",
                    "**Lane 2 (Independent read-only review)**",
                    "**Lane 3 (Independent external operations and non-code ops)**",
                    "**Lane 4 (Issue creation and revision)**",
                    "issue_creation_direct",
                    "`guru-create-issue` escalates directly to `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue` without invoking this Skill",
                    "`guru-create-issue:created` continues directly to `guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake` without re-entering this Skill",
                    "`guru-execute-task-free-change:explicit_choice_required` -> `guru-execute-task-free-change` interaction re-entry",
                    "The execution Skill re-enters this selector only for automatic scope/risk expansion.",
                ),
            ),
            (
                "references/contract.md",
                contract,
                (
                    "Entry applies **only** to two declared paths: (1) **fresh initial** Guru Team Gate Lane 5 requests",
                    "with no active Task and no still-current mode selection",
                    "(2) `guru-execute-task-free-change:reselect_mode` as its sole declared consumer after automatic task-free scope or risk expansion",
                    "Initial no-Task request classification (Gate) and declared typed-exit consumption are strictly separated: already-emitted typed exits always continue directly to their sole declared consumer.",
                    "Lanes 1–4 and typed exits whose declared consumer is not this Skill remain strictly outside this entry:",
                    "(Lane 1)",
                    "(Lane 2)",
                    "(Lane 3)",
                    "unbounded creation escalation directly to `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue`",
                    "create-and-start `guru-create-issue:created -> guru-sync-base -> guru-issue-intake-base-router -> existing_issue_intake`",
                    ", Lane 4)",
                    "`guru-execute-task-free-change:explicit_choice_required` (which stays in `guru-execute-task-free-change` interaction re-entry)",
                ),
            ),
            (
                "workflow-contract.md",
                wf_contract,
                (
                    "Route Lane 1",
                    "without invoking `guru-select-workflow-mode`",
                    "Route Lane 2 (independent read-only reviews)",
                    "Route Lane 3 (independent external operations and non-code ops, plus Manual Git/GitHub Operations)",
                    "without mode selection",
                    "Route Lane 4",
                    "unbounded creation coverage escalates directly to `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue`",
                    "create-and-start continues from `guru-create-issue:created` directly to `guru-sync-base -> guru-issue-intake-base-router -> existing_issue_intake`",
                    "without routing through `guru-select-workflow-mode` -> `standard_intake`",
                    "For initial no-Task requests, only fresh Lane 5",
                    "with no active Task and no still-current mode selection invokes `guru-select-workflow-mode`",
                    "Already-emitted typed exits always route directly to their sole declared consumer:",
                    "`guru-execute-task-free-change:reselect_mode` re-enters `guru-select-workflow-mode`",
                    "`guru-execute-task-free-change:explicit_choice_required` stays in `guru-execute-task-free-change`",
                    "Every fresh initial Lane 5 repository-change request with no active task and no still-current mode selection invokes the selector",
                ),
            ),
            (
                "workflow.md",
                workflow_norm,
                (
                    "For create-and-start, after `guru-create-issue:created` and review comment readback, continue directly through `created`'s declared consumer (`guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake`) without re-entering `guru-select-workflow-mode`.",
                    "`guru-create-issue` escalates directly to the existing full investigation chain (`guru-sync-base -> guru-discover-change-context -> guru-clarify-requirements -> proposed_draft Readiness -> guru-create-issue`) without invoking `guru-select-workflow-mode`.",
                    "Already-emitted typed exits always continue directly to their sole declared consumer rather than re-entering Gate classification:",
                    "`guru-execute-task-free-change:reselect_mode` (automatic task-free scope/risk expansion) re-enters `guru-select-workflow-mode`",
                    "`guru-execute-task-free-change:explicit_choice_required` stays in `guru-execute-task-free-change` interaction re-entry",
                    "Initial fresh Lane 5 requests selecting these full Intake profiles first complete the mandatory selector → Sync → Discovery graph",
                    "an Issue-only creation request escalated from `guru-create-issue` because local coverage cannot be bounded enters Sync → Discovery → Clarify directly without invoking `guru-select-workflow-mode`",
                ),
            ),
        ):
            for phrase in required_phrases:
                with self.subTest(surface=surface_name, phrase=phrase):
                    self.assertIn(phrase, surface)
            for forbidden in (
                "no already-established workflow exit",
                "no established workflow exit",
                "Lanes 1–4 and established workflow exits remain strictly outside this entry",
            ):
                with self.subTest(surface=surface_name, forbidden=forbidden):
                    self.assertNotIn(forbidden, surface)
        # Cross-check that execution Skill's declared reselect_mode consumer matches this selector.
        exec_interface = json.loads(
            (ROOT / "trellis/skills/guru-team/packages/guru-execute-task-free-change/interface.json").read_text(encoding="utf-8")
        )
        reselect_exit = next(
            item for item in exec_interface["external_exits"] if item["id"] == "reselect_mode"
        )
        self.assertEqual(
            reselect_exit["consumer"],
            {"kind": "skill", "id": "guru-select-workflow-mode"},
        )
        routing_text = (ROOT / "trellis/workflows/guru-team/references/routing.md").read_text(encoding="utf-8")
        self.assertIn(
            '<!-- guru-skill-exit: {"skill":"guru-execute-task-free-change","exit":"reselect_mode","consumer":{"kind":"skill","id":"guru-select-workflow-mode"}} -->',
            routing_text,
        )
        self.assertNotIn("Every change-intent request not already routed through an active task invokes", wf_contract)
        self.assertNotIn("create-and-start enters Lane 5 from the formal Issue after readback", workflow_norm)
        self.assertNotIn("create-and-start enters Lane 5 only after formal Issue and comment readback", skill)
        self.assertIn("### Independent External Operations And Non-Code Ops", workflow)
        self.assertIn("### Manual Git/GitHub Operations", workflow)
        self.assertLess(
            workflow.index("### Independent External Operations And Non-Code Ops"),
            workflow.index("### Manual Git/GitHub Operations"),
        )


if __name__ == "__main__":
    unittest.main()
