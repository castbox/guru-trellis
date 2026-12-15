"""Static regression for the canonical #434 lifecycle wording."""

from pathlib import Path
import json
import os
import unittest


WORKFLOW = Path(__file__).resolve().parents[4] / "trellis/workflows/guru-team/workflow.md"
README = Path(__file__).resolve().parents[4] / "README.md"
CONTRIBUTION = Path(__file__).resolve().parents[4] / "docs/architecture/contributions/434-task-delivery-lifecycle.md"
DISCOVERY = Path(__file__).resolve().parents[1] / "packages/guru-discover-change-context/references/contract.md"
SPEC = Path(__file__).resolve().parents[4] / "trellis/presets/guru-team/spec/workflow"
PROJECT_INDEX = Path(os.environ.get("GURU_TEST_INSTALLED_ROOT", str(Path(__file__).resolve().parents[4]))) / ".trellis/spec/workflow/workflow-contract.md"
INSTALLER_SPEC = Path(__file__).resolve().parents[4] / ".trellis/spec/preset/installer.md"
PACKAGES = Path(__file__).resolve().parents[1] / "packages"


def section(text: str, heading: str) -> str:
    return text.split(heading + "\n", 1)[1].split("\n### ", 1)[0]


class WorkflowLifecycleProseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.workflow = WORKFLOW.read_text(encoding="utf-8")
        registry = json.loads((PACKAGES.parent / "registry.json").read_text())
        active = [row for row in registry["skills"] if row["state"] == "active"]
        cls.active_count = len(active)
        cls.exit_count = sum(len(json.loads((PACKAGES.parent / row["interface"]).read_text())["external_exits"]) for row in active)
        cls.command_count = sum(
            len(json.loads((PACKAGES.parent / row["package"] / "commands.json").read_text())["commands"])
            for row in active
            if (PACKAGES.parent / row["package"] / "commands.json").exists()
        )
        routing_texts = [cls.workflow]
        for line in cls.workflow.splitlines():
            if line.startswith("<!-- guru-routing-reference:") and line.endswith("-->"):
                ref_payload = json.loads(line.removeprefix("<!-- guru-routing-reference:").removesuffix("-->").strip())
                routing_texts.append((WORKFLOW.parent / ref_payload["path"]).read_text(encoding="utf-8"))
        cls.invoke_count = sum(text.count("<!-- guru-skill-invoke:") for text in routing_texts)
        cls.workflow_exit_count = sum(text.count("<!-- guru-skill-exit:") for text in routing_texts)

    def test_external_work_item_owner_is_post_completion_closure(self) -> None:
        prose = section(self.workflow, "### External work item and closure")
        for expected in (
            "Refs-only PR payload",
            "`guru-review-task-completion` alone reviews the whole accepted scope",
            "`completed` exit enters `guru-complete-task-closure`",
            "`no_mutation`",
            "bookkeeping PR also\nhas no Issue-closing keyword",
        ):
            with self.subTest(expected=expected):
                self.assertIn(expected, prose)
        self.assertNotIn("Publication is the sole semantic owner", prose)
        self.assertNotIn("Finalizer only executes", prose)

    def test_root_readme_does_not_offer_retired_archived_review_entry(self) -> None:
        prose = README.read_text(encoding="utf-8").split("## 已归档任务复审\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("legacy-archived-review-disposition-required", prose)
        self.assertIn("pinned-old", prose)
        self.assertIn("guru-reactivate-task/SKILL.md", prose)
        self.assertNotIn("guru-merge-task-pr/SKILL.md", prose)
        self.assertNotIn("archived_review_request", prose)
        self.assertNotIn("复审成功才产生新的 `ready_for_merge`", prose)

    def test_root_readme_routes_normal_delivery_and_release_preparation(self) -> None:
        readme = README.read_text(encoding="utf-8")
        delivery = readme.split("### 规划、检查与审查能力\n", 1)[1].split("\n### 多平台一致体验", 1)[0]
        for skill in ("guru-publish-task-delivery",
                      "guru-merge-task-delivery", "guru-review-task-completion"):
            self.assertIn(skill, delivery)
        self.assertNotIn("直接交给 Finalizer", delivery)
        release = readme.split("## 仓库维护者正式发布入口\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("Publication、Merge、Completion、Closure、Finish", release)
        self.assertNotIn("Publication、Finalizer 和 Merge owners", release)

    def test_promoted_architecture_contribution_has_only_post_promotion_gates(self) -> None:
        prose = CONTRIBUTION.read_text(encoding="utf-8")
        self.assertIn("reviewed_promoted", prose)
        self.assertIn("serialized promotion has completed", prose)
        self.assertIn("post-promotion Phase 2 and committed Branch Review remain separate gates", prose)
        self.assertNotIn("serialized promotion remain open", prose)
        self.assertNotIn("before promotion.", prose)

    def test_issue_refresh_returns_to_draft_without_created_issue(self) -> None:
        route = self.workflow.split("| guru-sync-base |", 1)[1].split("\n", 1)[0]
        self.assertIn("`guru-create-issue:created` supplies the newly created exact source Issue", route)
        self.assertIn("`guru-create-issue:refresh_review` has no created Issue", route)
        creation = section(self.workflow, "#### 0.5 Issue and task creation")
        self.assertIn("`guru-create-issue:refresh_review` returns with the proposed draft", creation)
        self.assertIn("without\ninventing an Issue number", creation)

    def test_created_issue_reenters_discovery_as_live_issue(self) -> None:
        discovery = DISCOVERY.read_text(encoding="utf-8")
        self.assertIn("`guru-create-issue:created` does not use this draft\nbinding", discovery)
        self.assertIn("`issue_binding=null` and a digest of the complete live body", discovery)
        self.assertIn("creation-attempt marker", discovery)
        self.assertIn("original draft is not carried across Sync as\nsource authority", discovery)
        creation = section(self.workflow, "#### 0.5 Issue and task creation")
        self.assertIn("live created Issue as `kind=issue`", creation)

    def test_phase_and_manual_routes_do_not_reintroduce_old_chain(self) -> None:
        phase = section(self.workflow, "## Phase Index")
        manual = section(self.workflow, "### Manual Git/GitHub Operations")
        self.assertIn("Delivery cycles, Completion, Closure, Finish, Cleanup", phase)
        self.assertIn("Delivery, Completion, Closure, Finish and archive state", manual)
        self.assertIn("a separate manual operation cannot produce their results", manual)
        self.assertNotIn("Publication, Finalizer, Merge, and archive contracts", manual)

    def test_finish_handoff_runs_cleanup_outside_deletion_targets(self) -> None:
        completion = section(self.workflow, "#### 3.7 Completion, Closure and Finish")
        self.assertIn("retained checkout of the same Git common-dir", completion)
        self.assertIn("not among the sealed deletion targets", completion)
        self.assertIn("move the invocation to the retained checkout", completion)

    def test_normally_finished_original_task_reactivates_before_new_intake(self) -> None:
        no_task = self.workflow.split("[workflow-state:no_task]\n", 1)[1].split(
            "[/workflow-state:no_task]", 1
        )[0]
        self.assertLess(no_task.index("normally finished archives by source Issue"),
                        no_task.index("invoke `guru-select-workflow-mode`"))
        self.assertIn("explicit original TaskId", no_task)
        self.assertIn("invoke `guru-reactivate-task` for that archive", no_task)
        self.assertIn("ambiguous\nor conflicting identity stops at `invalid-task-state`", no_task)
        self.assertIn("old Finalizer residue is not a normally completed archive", no_task)

    def test_projected_archive_reenters_original_finish_not_reactivate(self) -> None:
        no_task = self.workflow.split("[workflow-state:no_task]\n", 1)[1].split(
            "[/workflow-state:no_task]", 1
        )[0]
        self.assertIn("An archive projected by the current Finish but not yet verified", no_task)
        self.assertIn("`guru-finish-task:finish_reentry`", no_task)
        self.assertIn("never create a replacement task", no_task)
        self.assertLess(no_task.index("an incomplete closeout, not a Reactivate candidate"),
                        no_task.index("normally finished archives by source Issue"))

    def test_installed_workflow_contract_selects_current_graph(self) -> None:
        contract = (SPEC / "workflow-contract.md").read_text(encoding="utf-8")
        current = contract.split("## Integrated Public Graph\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn(f"{self.active_count} active packages", current)
        self.assertIn("Publication -> Delivery Merge -> whole-task Completion", current)
        self.assertIn("no current production edge", current)
        self.assertNotIn("`guru-review-branch:passed -> guru-review-task-publication`", current)

    def test_session_data_contract_uses_current_identity_owners(self) -> None:
        contract = (SPEC / "data-contracts.md").read_text(encoding="utf-8")
        current = contract.split("### Task identity and session binding (#443, selected by #434)\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("TaskId-to-TaskRef resolution", current)
        self.assertIn("C3 checkout and C4 branch/ownership readers", current)
        self.assertNotIn("guru-create-task-workspace", current)

    def test_project_spec_index_routes_to_current_lifecycle(self) -> None:
        index = " ".join(PROJECT_INDEX.read_text(encoding="utf-8").split())
        self.assertIn(f"{self.active_count} active packages, {self.exit_count} package exits", index)
        self.assertIn("`guru-publish-task-delivery:delivery_prepare_publication`", index)
        self.assertIn("`guru-review-task-completion`", index)
        self.assertIn("Historical IDs and old DTOs cannot be projected", index)
        self.assertIn("Each active package", index)
        self.assertNotIn("`guru-finalize-task` is the active", index)

    def test_intake_package_spec_retains_old_workspace_as_history(self) -> None:
        contract = (SPEC / "skill-package-contract.md").read_text(encoding="utf-8")
        intake = contract.split("### Intake Activation: Current Split And Pinned-Old Snapshot\n", 1)[1].split("\n### ", 1)[0]
        self.assertIn("six-package/23-exit count and the Workspace consumer are pinned-old-only", intake)
        self.assertIn("`guru-task-intake-router`", intake)
        current = contract.split("`guru-task-intake-router` consumes the public `ready`\ntransition", 1)[1].split("\n## ", 1)[0]
        self.assertIn("`guru-create-issue`", current)
        self.assertIn("`guru-create-task`", current)
        self.assertIn("## Historical Task Workspace Package (Pinned-Old-Only)", contract)

    def test_quality_guide_selects_current_graph_and_pins_old_counts(self) -> None:
        guide = (SPEC / "quality-guidelines.md").read_text(encoding="utf-8")
        current = guide.split("## Required Checks\n", 1)[1].split(
            "### Current Delivery Publish And Closeout Checks", 1
        )[0]
        self.assertIn(f"{self.active_count} active Skills, {self.exit_count} external exits, and {self.command_count} commands", current)
        self.assertIn(f"{self.invoke_count} invokes and {self.workflow_exit_count} exits", current)
        self.assertIn("six-package/23-exit Workspace graph is pinned-old", current)
        self.assertIn("32/142/102 and 22/98 counts are pinned-old", current)
        self.assertNotIn("workspace `created` cannot be serialized", current)
        entire_guide = guide.split("## Normal Scenario Qualification Quality\n", 1)[0]
        self.assertNotIn("32-Skill/142-exit/102-command current", entire_guide)
        self.assertIn(f"{self.active_count}-Skill/{self.exit_count}-exit/{self.command_count}-command current package closure", entire_guide)

    def test_current_installer_and_quality_guidance_exclude_retired_entries(self) -> None:
        guide = (SPEC / "quality-guidelines.md").read_text(encoding="utf-8")
        intake = guide.split("When standard Intake is selected", 1)[1].split(
            "Search before editing", 1
        )[0]
        self.assertIn("The retired `prepare-task.sh` is not installed", intake)
        self.assertNotIn("compatibility-only `.trellis/guru-team/scripts/bash/prepare-task.sh", intake)
        python_gate = guide.split("## Managed Python Runtime Gate", 1)[1].split(
            "## Task Lifecycle Substrate Focused Gate (#454 C2)", 1
        )[0]
        self.assertIn("Retired `finish-work.sh` and `prepare-task.sh` must be absent", python_gate)
        self.assertNotIn("including installed `finish-work.sh`", python_gate)

        installer = INSTALLER_SPEC.read_text(encoding="utf-8")
        intake = installer.split("## Current Intake Package Activation", 1)[1].split(
            "## Branch Review Package Activation", 1
        )[0]
        self.assertIn("`guru-create-issue` and\n`guru-create-task` owners", intake)
        self.assertIn("The retired Workspace package", installer)
        self.assertNotIn("active consumer\n`guru-create-task-workspace`", intake)
        current = installer.split("## Current Delivery And Terminal Installation", 1)[1].split(
            "### Pinned-Old Finalizer Recovery", 1
        )[0]
        self.assertIn("Delivery/Completion graph", current)
        self.assertIn("## Retired Task Finalization Package Activation (pinned-old only)", installer)
        self.assertIn("The atomic current package inventory is derived from the active registry and", installer)
        self.assertIn("the current registry/interfaces by the declared package and workflow checkers", installer)
        self.assertIn("install one current Task Delivery graph", installer)
        self.assertNotIn("install only current Finalizer and Publication", installer)
        self.assertNotIn("The business Finalizer may consume this current manifest", installer)
        self.assertIn("Completion's Interface 1.7", installer)

    def test_retired_workspace_fixture_is_history_not_current_instructions(self) -> None:
        active_guide = (SPEC / "quality-guidelines.md").read_text(encoding="utf-8")
        self.assertNotIn("### Retired #389 Task Workspace Fixture (historical only)", active_guide)
        guide = (SPEC / "quality-guidelines-historical.md").read_text(encoding="utf-8")
        historical = section(guide, "### Retired #389 Task Workspace Fixture (historical only)")
        normalized = " ".join(historical.split())
        self.assertIn("complete pinned-old graph", normalized)
        self.assertIn("do not define current Intake behavior", normalized)
        self.assertIn("No old Workspace result is synthesized", historical)
        for obsolete in ("Route tests require", "source-checkout matrix must", "tests use a real remote"):
            self.assertNotIn(obsolete, historical)

    def test_active_terminal_skills_do_not_claim_future_activation(self) -> None:
        for skill in ("guru-finish-task", "guru-complete-task-closure", "guru-reactivate-task", "guru-cleanup-task-resources"):
            with self.subTest(skill=skill):
                prose = (PACKAGES / skill / "SKILL.md").read_text(encoding="utf-8")
                self.assertNotIn("not active until the separate graph activation", prose)
                self.assertNotIn("downstream Finish and workflow projection migration belong to", prose)
                self.assertNotIn("Production router activation belongs to #434", prose)
                self.assertNotIn("normal route remains owned by #434 activation", prose)


if __name__ == "__main__":
    unittest.main()
