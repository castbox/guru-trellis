"""Publication entry behavior using the real store and a stateful remote port."""
from __future__ import annotations

from contextlib import redirect_stdout
import io
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

PACKAGE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("publication_fixture", PACKAGE / "tests/test_early_draft.py")
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
git_remote_head = fixture.owner.remote_head


class PublicationEntryTests(unittest.TestCase):
    setUp = fixture.EarlyDraftPublication.setUp
    github = fixture.EarlyDraftPublication.github
    mutate = fixture.EarlyDraftPublication.mutate
    provider_reads = fixture.EarlyDraftPublication.provider_reads

    def bare_origin(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        remote = Path(directory.name) / "github.com/example/repo.git"
        self.f.git("init", "--bare", "-q", str(remote))
        self.f.git("remote", "add", "origin", str(remote))

        def run(root, argv, **kwargs):
            if argv[:2] == ["git", "push"]:
                # Publish to Git first, then notify the GitHub substitute (or lose the response).
                subprocess.run(argv, cwd=root, capture_output=True, check=True)
            return self.mutate(root, argv, **kwargs)

        fixture.owner.remote_head.side_effect = git_remote_head
        fixture.owner._run.side_effect = run
        return remote

    def register_local_branch(self):
        from runtime.task_lifecycle import BranchBindingStore, ResourceLedgerStore, TaskLifecycleKey, inspect_repository

        store = ResourceLedgerStore(inspect_repository(self.f.repo))
        key = TaskLifecycleKey(self.f.key["task_id"], self.f.key["lifecycle_generation"])
        binding = BranchBindingStore(store.repository).read(key)
        store.establish_current(key, binding_revision=binding.binding_revision, branch_name=binding.branch_name,
                                branch_ownership="guru_owned", worktree_ownership="not_applicable")
        return store, key

    def ready_to_prepare(self):
        from runtime.reviewed_content import reviewed_content_identity

        self.f.projection.begin_check(
            self.f.key,
            self.f.projection.candidate(["app.txt"], head_ref=self.f.head, base_ref=self.base),
        )
        review = self.f.single_review()
        self.mode = "workflow"
        self.public = {
            "profile": "delivery_prepare_publication",
            "mode": self.mode,
            "task_ref": self.f.task_ref,
            "delivery_key": self.f.key,
            "branch_review_commit": self.f.head,
            "full_review_result_id": review["full_review_result_id"],
            "architecture_assessment": {
                "head": self.f.head,
                "content_identity": "sha256:" + reviewed_content_identity(self.f.repo)["sha256"],
                "promotion_state": "no_change",
            },
        }
        self.semantic = json.loads((PACKAGE / "examples/semantic-publication-readiness-1.0.json").read_text())
        self.semantic["pr_payload"] = {"title": "完成本批交付", "body": "本次验证结果覆盖当前切片。"}
        self.release = json.loads((PACKAGE / "examples/semantic-review.json").read_text())

    def run_profile(self, input_data, review=None, identity=None, *, expected_status=0):
        for module in ("current", "invoke", "readiness"):
            sys.modules.pop(module, None)
        from runtime.command import main

        args = ["invoke-guru-publish-task-delivery", "--root", str(self.f.repo), "--input", json.dumps(input_data)]
        if review is not None:
            args.extend(("--review-input", json.dumps(review)))
        if identity is not None:
            args.extend(("--confirmed-preview-sha256", identity))
        with redirect_stdout(io.StringIO()) as stdout:
            status = main(PACKAGE, args)
        value = json.loads(stdout.getvalue())
        self.assertEqual(expected_status, status, value)
        return value

    def prepare(self):
        return self.run_profile(self.public, self.semantic)

    def execute(self, preview):
        return self.run_profile({"profile": "delivery_execute_publication", "prepared": preview},
                                self.release, preview["preview_identity"])

    def test_new_entry_prepares_without_remote_writes_and_executes_exact_preview(self):
        self.ready_to_prepare()
        preview = self.prepare()
        self.assertEqual("publication_prepared", preview["exit_id"])
        self.assertEqual(self.semantic["pr_payload"]["body"], preview["pr_body"])
        self.assertEqual(["push_content", "create_pr", "mark_ready"], preview["target"]["actions"])
        self.assertEqual([], self.effects)
        with self.provider_reads():
            result = self.execute(preview)
        self.assertEqual("ready_for_merge", result["exit_id"])
        self.assertEqual(["push", "create", "ready"], self.effects)
        self.assertEqual(42, result["pr_number"])

    def test_reprepare_after_lost_push_preserves_first_remote_snapshot(self):
        self.bare_origin()
        store, key = self.register_local_branch()
        self.ready_to_prepare()
        self.drop = "push"
        self.assertEqual("resume_publication", self.execute(self.prepare())["exit_id"])
        refreshed = self.prepare()
        self.assertNotIn("push_content", refreshed["target"]["actions"])
        self.assertFalse(any(row.kind == "remote_branch" for row in store.read(key).resources))
        run = fixture.owner._run.side_effect

        def observe_create(root, argv, **kwargs):
            if argv[:3] == ["gh", "pr", "create"]:
                remote, = [row for row in store.read(key).resources if row.kind == "remote_branch"]
                self.assertEqual(("guru_owned", self.f.head), (remote.ownership, remote.expected_cleanup_head))
            return run(root, argv, **kwargs)

        with patch.object(fixture.owner, "_run", side_effect=observe_create), self.provider_reads():
            self.assertEqual("ready_for_merge", self.execute(refreshed)["exit_id"])
        self.assertEqual(["push", "create", "ready"], self.effects)

    def test_existing_pr_changes_the_waiting_preview(self):
        store, key = self.register_local_branch()
        self.ready_to_prepare()
        preview = self.prepare()
        self.remote = self.f.head
        self.pr = {"number":42, "url":"https://github.com/example/repo/pull/42", "state":"OPEN",
                   "isDraft":True, "title":"此前标题", "body":"此前正文",
                   "headRefName":"feat/flow", "headRefOid":self.remote, "baseRefName":"main",
                   "headRepositoryOwner":{"login":"example"}}
        self.assertEqual("reprepare_required", self.execute(preview)["exit_id"])
        self.assertEqual([], self.effects)
        updated = self.prepare()
        self.assertEqual(["converge_metadata", "mark_ready"], updated["target"]["actions"])
        with self.provider_reads():
            result = self.execute(updated)
        self.assertEqual(42, result["pr_number"])
        self.assertEqual(["edit", "ready"], self.effects)
        remote, = [row for row in store.read(key).resources if row.kind == "remote_branch"]
        self.assertEqual(("caller_owned", self.f.head), (remote.ownership, remote.expected_cleanup_head))

    def test_ready_sync_skips_ineligible_and_already_recorded_resources_without_git(self):
        transaction = {
            "input": {"task_ref": self.f.task_ref, "delivery_key": self.f.key, "profile": "delivery_review_ready"},
            "head_branch": "feat/flow", "reviewed_head": self.f.head, "repo_ref": "example/repo",
            "initial_remote_head": None,
        }

        def skip():
            with patch("subprocess.Popen", side_effect=AssertionError("unexpected Git call")), \
                    patch.object(fixture.owner, "remote_head", side_effect=AssertionError("unexpected remote lookup")):
                fixture.owner.sync_remote_delivery(self.f.repo, transaction, ready=True)

        skip()  # No ledger.
        store, key = self.register_local_branch()
        transaction["head_branch"] = "shared"
        skip()
        transaction["head_branch"] = "feat/flow"
        self.remote = self.f.head
        fixture.owner.sync_remote_delivery(self.f.repo, transaction, ready=True)
        skip()
        store.seal_for_finish(key, finish_result_id="finish:flow", finish_head=self.f.head)
        sealed = store.read(key)
        skip()
        self.assertEqual(sealed, store.read(key))

    def test_recovers_lost_preview_and_a_lost_create_response(self):
        self.bare_origin()
        self.ready_to_prepare()
        self.prepare()
        self.assertEqual("publishing", self.f.projection.resolve(self.f.key)["phase"])
        restarted = self.prepare()
        self.assertEqual("publication_prepared", restarted["exit_id"])
        self.assertEqual([], self.effects)
        store, key = self.register_local_branch()
        self.drop = "create"
        paused = self.execute(restarted)
        remote, = [row for row in store.read(key).resources if row.kind == "remote_branch"]
        self.assertEqual(("guru_owned", self.f.head), (remote.ownership, remote.expected_cleanup_head))
        self.assertEqual("resume_publication", paused["exit_id"])
        self.semantic["pr_payload"]["body"] = "本次验证结果覆盖当前切片。环境观察仍待补充。"
        resumed = self.prepare()
        self.assertEqual(["converge_metadata", "mark_ready"], resumed["target"]["actions"])
        self.assertEqual(42, resumed["target"]["pr_number"])
        with self.provider_reads():
            result = self.execute(resumed)
        self.assertEqual("ready_for_merge", result["exit_id"])
        self.assertEqual(["push", "create", "edit", "ready"], self.effects)

    def test_merges_route_before_refreshing_readiness(self):
        self.ready_to_prepare()
        preview = self.prepare()
        with self.provider_reads():
            self.execute(preview)
        self.pr["state"] = "MERGED"
        result = self.prepare()
        self.assertEqual("merged_recovery_required", result["exit_id"])
        self.assertEqual(42, result["pr_number"])
        self.assertEqual(["push", "create", "ready"], self.effects)

    def interrupted_ready_projection(self):
        self.bare_origin()
        self.ready_to_prepare()
        preview = self.prepare()
        with patch.object(fixture.owner, "ready_output",
                          side_effect=fixture.owner.WorkflowError("Projection response lost.", code="external_command_failed")):
            self.assertEqual("resume_publication", self.execute(preview)["exit_id"])
        selected = self.f.projection.resolve(self.f.key)
        self.assertIsNone(selected["publication_result"])
        # A completed historical transaction can predate local resource registration.
        return self.register_local_branch()

    def test_ready_recovery_does_not_register_a_remote_that_advanced(self):
        store, key = self.interrupted_ready_projection()
        before = store.read(key)
        advanced = self.f.git("commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "remote update").strip()
        self.f.git("push", "origin", f"{advanced}:refs/heads/feat/flow")
        with self.provider_reads():
            output = self.prepare()
        self.assertEqual("ready_for_merge", output["exit_id"])
        self.assertEqual(before, store.read(key))
        self.assertEqual([advanced, "refs/heads/feat/flow"],
                         self.f.git("ls-remote", "--heads", "origin", "refs/heads/feat/flow").split())

    def test_recovers_terminal_transaction_when_public_projection_was_interrupted(self):
        store, key = self.interrupted_ready_projection()
        with self.provider_reads():
            output = self.prepare()
        remote, = [row for row in store.read(key).resources if row.kind == "remote_branch"]
        self.assertEqual(("guru_owned", self.f.head), (remote.ownership, remote.expected_cleanup_head))
        self.assertEqual("ready_for_merge", output["exit_id"])
        self.assertEqual(["push", "create", "ready"], self.effects)
        self.assertEqual(42, self.f.projection.resolve(self.f.key)["publication_result"]["pr_number"])

    def resume(self, interrupted):
        return self.run_profile({
            "profile": "delivery_same_plan_resume", "mode": self.mode,
            "task_ref": self.f.task_ref, "delivery_key": self.f.key,
            "transaction_ref": interrupted["transaction_ref"],
        })

    def test_same_plan_recovers_ready_response_without_replaying_it(self):
        self.ready_to_prepare()
        preview = self.prepare()
        self.drop = "ready"
        interrupted = self.execute(preview)
        self.assertEqual("resume_publication", interrupted["exit_id"])
        self.assertIsNone(self.f.projection.resolve(self.f.key)["publication_result"])
        with self.provider_reads():
            output = self.resume(interrupted)
        self.assertEqual("ready_for_merge", output["exit_id"])
        self.assertEqual(42, output["pr_number"])
        self.assertEqual(["push", "create", "ready"], self.effects)

    def test_same_plan_recovers_draft_response_and_public_rework(self):
        self.bare_origin()
        store, key = self.register_local_branch()
        self.ready_to_prepare()
        with self.provider_reads():
            self.execute(self.prepare())
        returning = {
            "profile": "delivery_return_to_draft", "mode": self.mode,
            "task_ref": self.f.task_ref, "delivery_key": self.f.key,
            "revision_reason": "Correct a normal implementation finding before publishing.",
        }
        draft_review = {**self.release, "route": {"typed_exit": "draft_revision_ready"}}
        context = fixture.owner.plan_from_input(self.f.repo, returning)
        self.drop = "draft"
        interrupted = self.run_profile(returning, draft_review, context["confirmation_identity"])
        self.assertEqual("resume_publication", interrupted["exit_id"])
        self.assertTrue(self.pr["isDraft"])
        self.assertEqual("publishing", self.f.projection.resolve(self.f.key)["phase"])
        output = self.resume(interrupted)
        self.assertEqual("draft_revision_ready", output["exit_id"])
        self.assertEqual(42, output["pr_number"])
        self.assertEqual("implementing", self.f.projection.resolve(self.f.key)["phase"])
        self.assertEqual(output, self.resume(interrupted))
        self.assertEqual(["push", "create", "ready", "draft"], self.effects)

        (self.f.repo / "app.txt").write_text("revised candidate")
        self.f.git("add", "app.txt")
        self.f.git("commit", "-qm", "reviewed successor")
        self.f.head = self.f.git("rev-parse", "HEAD").strip()
        self.ready_to_prepare()
        with self.provider_reads():
            successor = self.execute(self.prepare())
        self.assertEqual("ready_for_merge", successor["exit_id"])
        self.assertEqual(output["pr_number"], successor["pr_number"])
        remote, = [row for row in store.read(key).resources if row.kind == "remote_branch"]
        self.assertEqual(("guru_owned", self.f.head), (remote.ownership, remote.expected_cleanup_head))
        self.assertEqual([self.f.head, remote.branch_ref],
                         self.f.git("ls-remote", "--heads", "origin", remote.branch_ref).split())

    def test_routes_already_merged_transaction_without_publication_fact(self):
        self.ready_to_prepare()
        preview = self.prepare()
        with patch.object(fixture.owner, "ready_output",
                          side_effect=fixture.owner.WorkflowError("Projection response lost.", code="external_command_failed")):
            self.assertEqual("resume_publication", self.execute(preview)["exit_id"])
        self.pr["state"] = "MERGED"
        output = self.prepare()
        self.assertEqual("merged_adoption_required", output["exit_id"])
        self.assertEqual(42, output["pr_number"])
        self.assertIsNone(self.f.projection.resolve(self.f.key)["publication_result"])
        self.assertEqual(["push", "create", "ready"], self.effects)

    def test_completed_open_pr_metadata_refresh_retains_same_pr(self):
        self.ready_to_prepare()
        with self.provider_reads():
            original = self.execute(self.prepare())
        self.pr["body"] = "维护者更新了正文。"
        preview = self.prepare()
        self.assertEqual(["converge_metadata"], preview["target"]["actions"])
        with self.provider_reads():
            refreshed = self.execute(preview)
        self.assertEqual("ready_for_merge", refreshed["exit_id"])
        self.assertEqual(original["pr_number"], refreshed["pr_number"])
        self.assertNotEqual(original["publication_result_id"], refreshed["publication_result_id"])
        self.assertEqual(["push", "create", "ready", "edit"], self.effects)

    def test_current_readiness_updates_an_already_published_same_head(self):
        self.ready_to_prepare()
        with self.provider_reads():
            original = self.execute(self.prepare())
        original_body = self.pr["body"]
        self.semantic["pr_payload"]["body"] = "本次验证补充了安装结果。"
        preview = self.prepare()
        self.assertEqual("publication_prepared", preview["exit_id"])
        self.assertEqual(["converge_metadata"], preview["target"]["actions"])
        self.assertEqual(original_body, self.pr["body"])
        self.assertEqual(["push", "create", "ready"], self.effects)
        with self.provider_reads():
            refreshed = self.execute(preview)
            self.assertEqual(refreshed, self.execute(preview))
        self.assertEqual("ready_for_merge", refreshed["exit_id"])
        self.assertEqual(original["pr_number"], refreshed["pr_number"])
        self.assertEqual(self.semantic["pr_payload"]["body"], self.pr["body"])
        self.assertEqual(["push", "create", "ready", "edit"], self.effects)

    def test_current_readiness_refusal_stops_an_already_published_same_head(self):
        self.ready_to_prepare()
        with self.provider_reads():
            original = self.execute(self.prepare())
        ref = "missing-validation"
        self.semantic["candidate_classifications"] = [{
            "candidate_ref": ref,
            "decision": "qualified_current",
            "consumer_use": "delivery_review_route_checker",
            "witness": {
                "requirement_refs": ["AC1"],
                "supported_entry_refs": ["delivery_prepare_publication"],
                "existing_caller_refs": ["guru-publication-entry-router"],
                "honest_action_sequence": ["Publish the reviewed candidate", "Check the current evidence again"],
                "defect_observation": "The required validation service cannot be reached.",
                "excluded_assumptions": [],
            },
        }]
        self.semantic["findings"] = [{
            "finding_ref": ref,
            "candidate_ref": ref,
            "dimension": "validation_truthfulness",
            "summary": "Missing current external validation.",
            "evidence_refs": [ref],
            "route_class": "external_blocker",
            "status": "open",
            "closure_evidence": [],
        }]
        next(item for item in self.semantic["dimensions"]
             if item["id"] == "validation_truthfulness")["status"] = "blocked"
        self.semantic["route"] = {
            "typed_exit": "blocked",
            "reason_code": "validation_unavailable",
            "remediation": "Restore access to current validation.",
        }
        result = self.prepare()
        self.assertEqual("blocked", result["exit_id"])
        self.assertEqual(original["publication_result_id"],
                         self.f.projection.resolve(self.f.key)["publication_result"]["result_id"])
        self.assertEqual(["push", "create", "ready"], self.effects)

    def test_merge_rework_refreshes_readiness_for_same_pr(self):
        from runtime.delivery_projection.adapter import authority_ref
        from runtime.delivery_projection.gates import rework
        self.ready_to_prepare()
        with self.provider_reads():
            initial = self.execute(self.prepare())
        rework(self.f.projection, self.f.key, "delivery", "readiness",
               authority_ref(self.f.repo / "requirements.md", self.f.repo), ["readiness"])
        self.semantic["pr_payload"]["body"] = "复核后更新正文。"
        updated = self.prepare()
        self.assertEqual("publication_prepared", updated["exit_id"])
        self.assertEqual(["converge_metadata"], updated["target"]["actions"])
        with self.provider_reads():
            refreshed = self.execute(updated)
        self.assertEqual("ready_for_merge", refreshed["exit_id"])
        self.assertEqual(initial["pr_number"], refreshed["pr_number"])
        self.assertEqual(["push", "create", "ready", "edit"], self.effects)

    def test_shared_pr_return_to_draft_and_successor_publish_keep_remote_ref(self):
        remote_spec = importlib.util.spec_from_file_location("shared_pr_fixture", PACKAGE / "tests/test_remote_recovery.py")
        remote_fixture = importlib.util.module_from_spec(remote_spec)
        remote_spec.loader.exec_module(remote_fixture)
        bare = self.bare_origin()
        self.ready_to_prepare()
        with self.provider_reads():
            original = self.execute(self.prepare())
        published = self.f.projection.resolve(self.f.key)["publication_result"]
        original_branch = self.pr["headRefName"]
        remote_fixture.RemoteRecovery.independent_clone(self)
        self.f.git("remote", "set-url", "origin", str(bare))
        if self.f.projection.has_context():
            self.f.projection.select(self.f.key)
        self.assertNotEqual(original_branch, self.f.git("branch", "--show-current").strip())
        store, key = self.register_local_branch()
        local_only = store.read(key)
        shared = {
            "profile": "delivery_remote_ready_recovery", "mode": self.mode,
            "task_ref": self.f.task_ref, "delivery_key": self.f.key,
            "source_commit": self.source_commit,
            "pr_ref": {"repo_ref": "example/repo", "pr_number": original["pr_number"]},
            "readiness_result_id": self.f.projection.resolve(self.f.key)["results"]["readiness"]["result_id"],
            "reviewed_head": self.f.head, "pr_title": self.pr["title"], "pr_body": self.pr["body"],
            "remaining_work_state": "none",
        }
        with self.provider_reads():
            recovered = self.run_profile(shared, self.release)
        self.assertEqual(original["pr_number"], recovered["pr_number"])
        self.assertEqual(local_only, store.read(key))
        returning = {
            "profile": "delivery_return_to_draft", "mode": self.mode,
            "task_ref": self.f.task_ref, "delivery_key": self.f.key,
            "revision_reason": "Correct the same published Delivery after shared recovery.",
        }
        draft_review = {**self.release, "route": {"typed_exit": "draft_revision_ready"}}
        context = fixture.owner.plan_from_input(self.f.repo, returning)
        self.assertEqual(original_branch, context["head_branch"])
        self.drop = "draft"
        interrupted = self.run_profile(returning, draft_review, context["confirmation_identity"])
        self.assertEqual("resume_publication", interrupted["exit_id"])
        revised = self.resume(interrupted)
        self.assertEqual("draft_revision_ready", revised["exit_id"])
        self.assertEqual(revised, self.resume(interrupted))
        selected = self.f.projection.resolve(self.f.key)
        self.assertEqual("implementing", selected["phase"])
        self.assertEqual(published, selected["publication_result"])
        for role in ("check", "full_review", "readiness"):
            self.assertIsNone(selected["results"][role])
        self.assertEqual("review_stale", self.prepare()["exit_id"])
        (self.f.repo / "app.txt").write_text("reviewed successor\n")
        self.f.git("add", "app.txt")
        self.f.git("commit", "-qm", "reviewed successor")
        self.f.head = self.f.git("rev-parse", "HEAD").strip()
        self.ready_to_prepare()
        preview = self.prepare()
        self.assertEqual(original_branch, preview["target"]["head_branch"])
        self.assertEqual(original["pr_number"], preview["target"]["pr_number"])
        self.assertNotIn("create_pr", preview["target"]["actions"])
        writes = []
        mutate = fixture.owner._run.side_effect
        def observe(root, argv, **kwargs):
            if argv[:2] == ["git", "push"]:
                writes.append(argv[-1])
            return mutate(root, argv, **kwargs)
        with patch.object(fixture.owner, "_run", side_effect=observe), self.provider_reads():
            final = self.execute(preview)
        self.assertEqual(local_only, store.read(key))
        self.assertEqual([self.f.head + ":refs/heads/" + original_branch], writes)
        self.assertEqual(original["pr_number"], final["pr_number"])
        self.assertFalse(self.pr["isDraft"])
        self.assertEqual("replacement/local", self.f.git("branch", "--show-current").strip())
        self.assertEqual(1, self.effects.count("create"))
        self.assertEqual(1, self.effects.count("draft"))

        merge_package, merge = self.f.load_owner("guru-merge-task-delivery")
        self.addCleanup(sys.path.remove, str(merge_package / "runtime"))
        merge_input = {**final, "profile": "delivery_ready_for_merge", "mode": self.mode,
                       "delivery_key": self.f.key}
        del merge_input["exit_id"]

        def merge_provider(root, argv, operation):
            if argv[:2] == ["pr", "view"]:
                return {**self.pr, "mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN"}
            if argv == ["api", "repos/example/repo"]:
                return {"full_name": "example/repo", "allow_merge_commit": True}
            if argv == ["api", "repos/example/repo/git/ref/heads/main"]:
                return {"object": {"sha": self.base}}
            self.fail(f"Unexpected Merge provider read: {operation}: {argv}")

        with patch.object(merge, "require_gh"), patch.object(merge, "gh_json", side_effect=merge_provider):
            facts = merge.live_facts(self.f.repo, merge_package, merge_input)
        self.assertEqual("replacement/local", facts["task"]["branch"])
        self.assertEqual(original_branch, facts["pr"]["head_branch"])
        self.assertEqual([], facts["objective_blockers"])

    def test_return_to_draft_rejects_changed_candidate_and_original_target(self):
        self.ready_to_prepare()
        with self.provider_reads():
            self.execute(self.prepare())
        returning = {
            "profile": "delivery_return_to_draft", "mode": self.mode,
            "task_ref": self.f.task_ref, "delivery_key": self.f.key,
            "revision_reason": "Correct the original published Delivery.",
        }
        before = list(self.effects)
        self.pr["baseRefName"] = "other-target"
        with self.assertRaises(fixture.owner.WorkflowError) as changed_target:
            fixture.owner.plan_from_input(self.f.repo, returning)
        self.assertEqual("pr_identity_stale", changed_target.exception.code)
        self.pr["baseRefName"] = "main"
        (self.f.repo / "app.txt").write_text("unreviewed local change\n")
        with self.assertRaises(fixture.owner.WorkflowError) as changed_candidate:
            fixture.owner.plan_from_input(self.f.repo, returning)
        self.assertEqual("publication_stale", changed_candidate.exception.code)
        self.assertEqual(before, self.effects)
        self.assertFalse(self.pr["isDraft"])

    def test_return_to_draft_checks_committed_candidate_even_when_worktree_matches(self):
        self.ready_to_prepare()
        with self.provider_reads():
            self.execute(self.prepare())
        returning = {
            "profile": "delivery_return_to_draft", "mode": self.mode,
            "task_ref": self.f.task_ref, "delivery_key": self.f.key,
            "revision_reason": "Return the published candidate to Draft.",
        }
        # A normal Task bookkeeping commit preserves the published candidate.
        self.f.git("add", "--", self.f.task_ref)
        self.f.git("commit", "-qm", "record publication metadata")
        context = fixture.owner.plan_from_input(self.f.repo, returning)
        self.assertEqual(self.f.head, context["reviewed_head"])

        app = self.f.repo / "app.txt"
        published_text = app.read_text()
        app.write_text("different candidate\n")
        self.f.git("add", "app.txt")
        app.write_text(published_text)
        draft_review = {**self.release, "route": {"typed_exit": "draft_revision_ready"}}
        staged = self.run_profile(returning, draft_review, context["confirmation_identity"], expected_status=3)
        self.assertEqual("publication_stale", staged["code"])

        self.f.git("commit", "-qm", "implement another change")
        app.write_text(published_text)
        with self.assertRaises(fixture.owner.WorkflowError) as changed:
            fixture.owner.plan_from_input(self.f.repo, returning)
        self.assertEqual("publication_stale", changed.exception.code)
        self.assertEqual(["push", "create", "ready"], self.effects)
        self.assertEqual("publishing", self.f.projection.resolve(self.f.key)["phase"])

    def test_shared_draft_with_no_publication_fact_uses_explicit_ready_recovery(self):
        remote_spec = importlib.util.spec_from_file_location("shared_draft_fixture", PACKAGE / "tests/test_remote_recovery.py")
        remote_fixture = importlib.util.module_from_spec(remote_spec)
        remote_spec.loader.exec_module(remote_fixture)
        original = fixture.EarlyDraftPublication.public(self)
        remote_fixture.RemoteRecovery.existing_pr(self, original)
        original_branch = self.pr["headRefName"]
        context = patch.dict(os.environ, {"TRELLIS_CONTEXT_ID": "codex_pr946_shared_draft"})
        context.start()
        self.addCleanup(context.stop)
        remote_fixture.RemoteRecovery.independent_clone(self)
        self.f.projection.select(self.f.key)

        draft = {**original, "profile": "delivery_remote_draft_recovery",
                 "source_commit": self.source_commit,
                 "pr_ref": {"repo_ref": "example/repo", "pr_number": self.pr["number"]}}
        self.mode = "workflow"
        review = json.loads((PACKAGE / "examples/semantic-review.json").read_text())
        draft_review = {**review, "route": {"typed_exit": "draft_published"}}
        recovered = self.run_profile(draft, draft_review)
        self.assertEqual("draft_published", recovered["exit_id"])
        self.assertEqual([], self.effects)
        self.assertIsNone(self.f.projection.resolve(self.f.key)["publication_result"])

        (self.f.repo / "app.txt").write_text("reviewed shared Draft correction\n")
        self.f.git("add", "app.txt")
        self.f.git("commit", "-qm", "correct shared Draft")
        self.f.head = self.f.git("rev-parse", "HEAD").strip()
        self.ready_to_prepare()
        # An unrelated same-repository PR uses the local branch for another target.
        read = fixture.owner.gh_json.side_effect
        def filtered_read(root, argv):
            if argv[:2] == ["pr", "list"] and argv[argv.index("--head") + 1] == "replacement/local":
                return [{**self.pr, "number": 43, "url": "https://github.com/example/repo/pull/43",
                         "headRefName": "replacement/local", "baseRefName": "maintenance"}]
            return read(root, argv)

        with patch.object(fixture.owner, "gh_json", side_effect=filtered_read):
            blocked = self.prepare()
            self.assertEqual("foreign_or_mismatched_open_pr", blocked["reason_code"])
            self.assertNotIn("readiness_result_id", blocked)
            self.assertEqual([], self.effects)
            delivery_cli = PACKAGE.parents[4] / ".trellis/scripts/delivery.py"
            current = json.loads(subprocess.check_output(
                [sys.executable, str(delivery_cli), "current", "--json"], cwd=self.f.repo, text=True))
            self.assertEqual(self.f.key, current["key"])
            self.assertEqual("applicable", current["gate_applicability"]["readiness"]["kind"])
            selected = current["delivery"]
            self.assertEqual("ready", selected["results"]["readiness"]["outcome"])
            self.assertEqual(self.f.head, selected["candidate"]["head_ref"])
            self.assertEqual(self.public["full_review_result_id"], selected["results"]["full_review"]["result_id"])
            shared = {
                "profile": "delivery_remote_ready_recovery", "mode": self.mode,
                "task_ref": self.f.task_ref, "delivery_key": self.f.key,
                "source_commit": self.source_commit, "pr_ref": draft["pr_ref"],
                "readiness_result_id": selected["results"]["readiness"]["result_id"],
                "reviewed_head": self.f.head,
                "pr_title": self.semantic["pr_payload"]["title"],
                "pr_body": self.semantic["pr_payload"]["body"],
                "remaining_work_state": self.semantic["remaining_work_state"],
            }
            preview = fixture.owner.plan_from_input(self.f.repo, shared)
            self.assertEqual(original_branch, preview["head_branch"])
            self.assertFalse(preview["create_pr_required"])
            with self.provider_reads():
                result = self.run_profile(shared, self.release, preview["confirmation_identity"])
        self.assertEqual("ready_for_merge", result["exit_id"])
        self.assertEqual(recovered["pr_number"], result["pr_number"])
        self.assertEqual(["push", "edit", "ready"], self.effects)
        self.assertEqual("replacement/local", self.f.git("branch", "--show-current").strip())
