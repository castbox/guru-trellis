from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from runtime.delivery_projection.tests.upstream_fixture import install_common, public_task

from runtime.task_lifecycle.checkout_acquisition import (
    CheckoutAcquisitionPlan,
    PROVENANCE_MARKER_NAME,
    adopt_invocation_checkout,
    provision_linked_worktree,
    recover_checkout_acquisition,
)
from runtime.task_lifecycle.checkout_resolution import (
    CheckoutRequest,
    canonical_head_ref,
    discover_validate_classify,
    select_or_specify,
    validate_candidate,
)
from runtime.task_lifecycle.errors import LifecycleContractError
from runtime.task_lifecycle.git_facts import (
    WorktreeFacts,
    discover_worktree_facts,
    inspect_registered_worktree,
    inspect_repository,
    list_worktree_registrations,
    populate_worktree_dirty_paths,
)
import runtime.task_lifecycle.git_facts as git_facts_module


TASK_ID = "454-task-lifecycle-state-model"
TASK_REF = ".trellis/tasks/09-20-454-task-lifecycle-state-model"


class GitFixture:
    def __init__(self, root: Path, name: str = "repo") -> None:
        self.repo = root / name
        self.repo.mkdir()
        self.git("init", "-b", "main")
        install_common(self.repo)
        self.git("config", "user.email", "tests@example.com")
        self.git("config", "user.name", "Checkout Tests")
        task = self.repo / TASK_REF
        task.mkdir(parents=True)
        (task / "task.json").write_text(
            json.dumps(
                public_task({
                    "id": TASK_ID,
                    "name": task.name,
                    "status": "in_progress",
                    "lifecycle_generation": 0,
                })
            ),
            encoding="utf-8",
        )
        (self.repo / "README.md").write_text("fixture\n", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-m", "fixture")

    def git(self, *args: str, cwd: Path | None = None, check: bool = True) -> str:
        completed = subprocess.run(
            ["git", *args],
            cwd=cwd or self.repo,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if check and completed.returncode != 0:
            raise AssertionError(f"git {' '.join(args)} failed: {completed.stderr}")
        return completed.stdout.strip()

    @property
    def head(self) -> str:
        return self.git("rev-parse", "HEAD")

    def branch(self, name: str) -> None:
        self.git("branch", name, self.head)

    def linked(self, root: Path, branch: str, *, force: bool = False) -> Path:
        path = root / branch.replace("/", "-")
        args = ["worktree", "add"]
        if force:
            args.append("--force")
        args.extend([str(path), branch])
        self.git(*args)
        return path


class CheckoutSubstrateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.fixture = GitFixture(self.root)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def request(
        self,
        branch: str,
        *,
        head: str | None = None,
        forbidden: tuple[str, ...] = (),
        artifact_expectation: str = "required",
    ) -> CheckoutRequest:
        return CheckoutRequest(
            repository=inspect_repository(self.fixture.repo),
            task_id=TASK_ID,
            task_ref=TASK_REF,
            lifecycle_generation=0,
            branch_ref=branch,
            expected_status="active",
            expected_head=head,
            forbidden_branch_refs=forbidden,
            task_artifact_expectation=artifact_expectation,
        )

    def plan(
        self,
        route: str,
        branch: str,
        *,
        disposition: str | None = None,
        invocation: Path | None = None,
        target: Path | None = None,
        head: str | None = None,
        artifact_expectation: str = "required",
        transaction_id: str = "checkout-transaction:1",
        result_id: str = "checkout-result:1",
    ) -> CheckoutAcquisitionPlan:
        return CheckoutAcquisitionPlan(
            route=route,
            repository_context=self.fixture.repo,
            task_id=TASK_ID,
            task_ref=TASK_REF,
            lifecycle_generation=0,
            branch_ref=branch,
            expected_status="active",
            decision_head=head or self.fixture.head,
            transaction_id=transaction_id,
            result_id=result_id,
            provision_disposition=disposition,
            invocation_checkout=invocation,
            target_path=target,
            task_artifact_expectation=artifact_expectation,
        )

    def remove_task_artifact(self, checkout: Path) -> None:
        task = checkout / TASK_REF
        for path in sorted(task.rglob("*"), reverse=True):
            if path.is_file():
                path.unlink()
            elif path.is_dir():
                path.rmdir()
        task.rmdir()

    def provenance_marker(self, checkout_git_dir: Path | None) -> Path:
        self.assertIsNotNone(checkout_git_dir)
        return checkout_git_dir / PROVENANCE_MARKER_NAME

    def test_primary_and_linked_invocation_checkouts_are_adopted_as_caller_owned(self) -> None:
        self.fixture.git("checkout", "-b", "task-primary")
        primary = adopt_invocation_checkout(
            self.plan("adopt_invocation_checkout", "task-primary", invocation=self.fixture.repo)
        )
        self.assertEqual((primary.checkout.topology, primary.branch_ownership), ("primary", "caller_owned"))
        self.assertEqual(primary.worktree_ownership, "not_applicable")

        self.fixture.git("checkout", "main")
        self.fixture.branch("task-linked")
        linked_path = self.fixture.linked(self.root, "task-linked")
        linked = adopt_invocation_checkout(
            self.plan("adopt_invocation_checkout", "task-linked", invocation=linked_path)
        )
        self.assertEqual((linked.checkout.topology, linked.branch_ownership), ("linked", "caller_owned"))
        self.assertEqual(linked.worktree_ownership, "caller_owned")

    def test_new_existing_branch_and_exact_checkout_provision_routes(self) -> None:
        new_target = self.root / "new-target"
        created = provision_linked_worktree(
            self.plan(
                "provision_linked_worktree",
                "task-new",
                disposition="new_branch",
                target=new_target,
            )
        )
        self.assertEqual((created.branch_ownership, created.worktree_ownership), ("guru_owned", "guru_owned"))
        self.assertEqual(created.action, "created_branch_and_worktree")

        self.fixture.branch("task-existing")
        existing_target = self.root / "existing-target"
        existing = provision_linked_worktree(
            self.plan(
                "provision_linked_worktree",
                "task-existing",
                disposition="existing_branch",
                target=existing_target,
            )
        )
        self.assertEqual((existing.branch_ownership, existing.worktree_ownership), ("caller_owned", "guru_owned"))

        self.fixture.branch("task-reuse")
        reuse_path = self.fixture.linked(self.root, "task-reuse")
        reused = provision_linked_worktree(
            self.plan(
                "provision_linked_worktree",
                "task-reuse",
                disposition="existing_checkout",
                target=reuse_path,
            )
        )
        self.assertEqual((reused.branch_ownership, reused.worktree_ownership), ("caller_owned", "caller_owned"))
        self.assertEqual(reused.action, "reused_exact_checkout")
        with self.assertRaisesRegex(LifecycleContractError, "provision_pre_state_changed"):
            provision_linked_worktree(
                self.plan(
                    "provision_linked_worktree",
                    "task-reuse",
                    disposition="existing_checkout",
                    target=self.root / "different-reviewed-target",
                )
            )

    def test_existing_primary_checkout_must_use_adopt_route(self) -> None:
        self.fixture.git("checkout", "-b", "task-primary-provision")
        with self.assertRaisesRegex(LifecycleContractError, "primary_checkout_requires_adoption"):
            provision_linked_worktree(
                self.plan(
                    "provision_linked_worktree",
                    "task-primary-provision",
                    disposition="existing_checkout",
                    target=self.fixture.repo,
                )
            )

    def test_pre_task_adopt_and_provision_require_the_task_artifact_to_be_absent(self) -> None:
        self.fixture.git("checkout", "-b", "task-prebuilt")
        self.remove_task_artifact(self.fixture.repo)
        self.fixture.git("add", "-A")
        self.fixture.git("commit", "-m", "pre-task checkout")
        adopted = adopt_invocation_checkout(
            self.plan(
                "adopt_invocation_checkout",
                "task-prebuilt",
                invocation=self.fixture.repo,
                artifact_expectation="absent",
            )
        )
        self.assertEqual(adopted.checkout.path, self.fixture.repo.resolve())

        target = self.root / "pre-task-provision"
        provisioned = provision_linked_worktree(
            self.plan(
                "provision_linked_worktree",
                "task-pre-task-provision",
                disposition="new_branch",
                target=target,
                head=self.fixture.head,
                artifact_expectation="absent",
            )
        )
        self.assertEqual(provisioned.checkout.path, target.resolve())

        with self.assertRaisesRegex(LifecycleContractError, "task_artifact_missing"):
            adopt_invocation_checkout(
                self.plan(
                    "adopt_invocation_checkout",
                    "task-prebuilt",
                    invocation=self.fixture.repo,
                    artifact_expectation="required",
                )
            )

    def test_pre_task_candidate_allows_unrelated_active_task(self) -> None:
        self.fixture.git("checkout", "-b", "task-prebuilt-conflict")
        self.remove_task_artifact(self.fixture.repo)
        other = self.fixture.repo / ".trellis/tasks/09-21-other-active"
        other.mkdir(parents=True)
        (other / "task.json").write_text(
            json.dumps(
                {
                    "id": "other-active-task",
                    "name": other.name,
                    "status": "in_progress",
                    "lifecycle_generation": 0,
                }
            ),
            encoding="utf-8",
        )
        self.fixture.git("add", "-A")
        self.fixture.git("commit", "-m", "other active task authority")

        resolution = discover_validate_classify(
            self.request(
                "task-prebuilt-conflict",
                head=self.fixture.head,
                artifact_expectation="absent",
            )
        )
        self.assertEqual((resolution.kind, resolution.reason_code),
                         ("checkout_resolved", "unique_validated_candidate"))
        adopted = adopt_invocation_checkout(
            self.plan(
                "adopt_invocation_checkout", "task-prebuilt-conflict",
                invocation=self.fixture.repo, artifact_expectation="absent",
            )
        )
        self.assertEqual(adopted.checkout.path, self.fixture.repo.resolve())
        self.assertTrue((other / "task.json").is_file())
        target = self.root / "unrelated-active-provision"
        provisioned = provision_linked_worktree(
            self.plan(
                "provision_linked_worktree", "task-prebuilt-other",
                disposition="new_branch", target=target,
                head=self.fixture.head, artifact_expectation="absent",
            )
        )
        self.assertEqual(provisioned.checkout.path, target.resolve())
        self.assertTrue((target / ".trellis/tasks/09-21-other-active/task.json").is_file())

    def test_transaction_and_result_ids_match_shared_identifier_grammar(self) -> None:
        self.fixture.git("checkout", "-b", "task-identifiers")
        accepted = adopt_invocation_checkout(
            self.plan(
                "adopt_invocation_checkout",
                "task-identifiers",
                invocation=self.fixture.repo,
                transaction_id="A.b_c:d-1",
                result_id="result:1.2_test-value",
            )
        )
        self.assertEqual(accepted.transaction_id, "A.b_c:d-1")
        self.assertEqual(accepted.result_id, "result:1.2_test-value")

        for field, value in [("transaction_id", "bad/id"), ("result_id", "@bad")]:
            overrides = {field: value}
            with self.subTest(field=field, value=value), self.assertRaisesRegex(
                LifecycleContractError,
                "invalid_transaction_identity",
            ):
                adopt_invocation_checkout(
                    self.plan(
                        "adopt_invocation_checkout",
                        "task-identifiers",
                        invocation=self.fixture.repo,
                        **overrides,
                    )
                )

    def test_wrong_repository_detached_dirty_and_head_drift_are_distinct(self) -> None:
        foreign = GitFixture(self.root, "foreign")
        foreign.git("checkout", "-b", "task-foreign")
        wrong = select_or_specify(self.request("task-foreign"), explicit_target=foreign.repo)
        self.assertEqual((wrong.kind, wrong.reason_code), ("authority_conflict", "wrong_repository"))

        detached = self.root / "detached"
        self.fixture.git("worktree", "add", "--detach", str(detached), self.fixture.head)
        detached_result = discover_validate_classify(self.request("task-detached", head=self.fixture.head))
        self.assertEqual(detached_result.kind, "selection_required")
        self.assertIn("detached_checkout", {row.reason_code for row in detached_result.candidates})

        self.fixture.branch("task-dirty")
        dirty = self.fixture.linked(self.root, "task-dirty")
        (dirty / "README.md").write_text("dirty\n", encoding="utf-8")
        dirty_result = discover_validate_classify(self.request("task-dirty", head=self.fixture.head))
        self.assertEqual(dirty_result.kind, "selection_required")
        self.assertIn("dirty_checkout", {row.reason_code for row in dirty_result.candidates})

        self.fixture.branch("task-drift")
        drift = self.fixture.linked(self.root, "task-drift")
        (drift / "drift.txt").write_text("drift\n", encoding="utf-8")
        self.fixture.git("add", "drift.txt", cwd=drift)
        self.fixture.git("commit", "-m", "drift", cwd=drift)
        drift_result = discover_validate_classify(self.request("task-drift", head="a" * 40))
        self.assertEqual((drift_result.kind, drift_result.reason_code), ("authority_conflict", "head_drift"))

    def test_stale_registration_becomes_closed_inspection_error_candidate(self) -> None:
        self.fixture.branch("task-live")
        live_path = self.fixture.linked(self.root, "task-live")
        self.fixture.branch("task-stale-registration")
        stale_path = self.fixture.linked(self.root, "task-stale-registration")
        shutil.rmtree(stale_path)

        resolution = discover_validate_classify(self.request("task-live", head=self.fixture.head))

        self.assertEqual((resolution.kind, resolution.selected.facts.path), ("checkout_resolved", live_path.resolve()))
        stale = next(row for row in resolution.candidates if row.facts.path == stale_path.resolve())
        self.assertEqual(
            (stale.status, stale.reason_code, stale.facts.inspection_error),
            ("invalid_candidate", "git_fact_unavailable", "git_fact_unavailable"),
        )

    def test_stale_requested_branch_registration_remains_authority_conflict(self) -> None:
        self.fixture.branch("task-stale-requested")
        stale_path = self.fixture.linked(self.root, "task-stale-requested")
        shutil.rmtree(stale_path)

        resolution = discover_validate_classify(self.request("task-stale-requested", head=self.fixture.head))

        self.assertEqual((resolution.kind, resolution.reason_code), ("authority_conflict", "git_fact_unavailable"))
        stale = next(row for row in resolution.candidates if row.facts.path == stale_path.resolve())
        self.assertEqual((stale.status, stale.facts.inspection_error), ("authority_conflict", "git_fact_unavailable"))

    def test_registered_worktree_inspection_does_not_swallow_semantic_contract_errors(self) -> None:
        repository = inspect_repository(self.fixture.repo)
        registration = list_worktree_registrations(repository)[0]
        semantic_error = LifecycleContractError(
            "invalid_worktree_porcelain",
            "git.worktree_list",
            "Repair the Git worktree registry before resolving a checkout.",
        )

        with patch(
            "runtime.task_lifecycle.git_facts.list_worktree_registrations",
            side_effect=semantic_error,
        ), self.assertRaisesRegex(LifecycleContractError, "invalid_worktree_porcelain"):
            inspect_registered_worktree(repository, registration)

    def test_checkout_contracts_do_not_expose_cleanliness_opt_out(self) -> None:
        self.assertNotIn("clean_required", CheckoutRequest.__dataclass_fields__)
        self.assertNotIn("clean_required", CheckoutAcquisitionPlan.__dataclass_fields__)

    def test_target_path_conflict_uses_exact_public_error_shape(self) -> None:
        target = self.root / "occupied-target"
        target.mkdir()
        with self.assertRaises(LifecycleContractError) as raised:
            provision_linked_worktree(
                self.plan(
                    "provision_linked_worktree",
                    "task-target-conflict",
                    disposition="new_branch",
                    target=target,
                )
            )
        self.assertEqual(
            raised.exception.as_dict(),
            {
                "code": "target_path_conflict",
                "field_path": "target_path",
                "remediation": "Choose an absent path or the exact registered checkout selected for reuse.",
            },
        )

    def test_delivery_base_and_reserved_refs_are_rejected_before_discovery(self) -> None:
        with self.assertRaisesRegex(LifecycleContractError, "delivery_or_base_branch_forbidden"):
            self.request("main", forbidden=("main", "develop"))
        for value in ["guru-task-lifecycle/task", "refs/heads/guru-task-lifecycle/task"]:
            with self.subTest(value=value), self.assertRaisesRegex(LifecycleContractError, "invalid_branch_ref"):
                canonical_head_ref(value)

    def test_zero_one_and_multiple_candidates_use_closed_classification(self) -> None:
        zero = discover_validate_classify(self.request("task-zero", head=self.fixture.head))
        self.assertEqual((zero.kind, zero.reason_code), ("selection_required", "zero_validated_candidates"))

        self.fixture.branch("task-one")
        self.fixture.linked(self.root, "task-one")
        one = discover_validate_classify(self.request("task-one", head=self.fixture.head))
        self.assertEqual((one.kind, one.selected.facts.branch_ref), ("checkout_resolved", "refs/heads/task-one"))

        second = self.root / "task-one-second"
        self.fixture.git("worktree", "add", "--force", str(second), "task-one")
        multiple = discover_validate_classify(self.request("task-one", head=self.fixture.head))
        self.assertEqual((multiple.kind, multiple.reason_code), ("selection_required", "multiple_validated_candidates"))

    def test_authority_conflict_cannot_be_downgraded_to_invalid_candidate(self) -> None:
        self.fixture.branch("task-conflict")
        path = self.fixture.linked(self.root, "task-conflict")
        metadata = path / TASK_REF / "task.json"
        payload = json.loads(metadata.read_text(encoding="utf-8"))
        payload["id"] = "another-task"
        metadata.write_text(json.dumps(payload), encoding="utf-8")
        self.fixture.git("add", str(metadata.relative_to(path)), cwd=path)
        self.fixture.git("commit", "-m", "conflicting task artifact", cwd=path)
        conflict = discover_validate_classify(self.request("task-conflict", head=self.fixture.head))
        self.assertEqual(conflict.kind, "authority_conflict")
        self.assertEqual(conflict.reason_code, "task_artifact_mismatch")

    def test_worktree_move_and_selected_candidate_revalidation_use_fresh_path(self) -> None:
        self.fixture.branch("task-move")
        old_path = self.fixture.linked(self.root, "task-move")
        initial = discover_validate_classify(self.request("task-move", head=self.fixture.head))
        self.assertEqual(initial.kind, "checkout_resolved")
        new_path = self.root / "moved-task"
        self.fixture.git("worktree", "move", str(old_path), str(new_path))
        refreshed = select_or_specify(
            self.request("task-move", head=self.fixture.head),
            selected_candidate_id=initial.selected.candidate_id,
        )
        self.assertEqual((refreshed.kind, refreshed.selected.facts.path), ("checkout_resolved", new_path.resolve()))

    def test_stale_selected_candidate_does_not_silently_switch_to_another_checkout(self) -> None:
        self.fixture.branch("task-stale")
        selected_path = self.fixture.linked(self.root, "task-stale")
        initial = discover_validate_classify(self.request("task-stale", head=self.fixture.head))
        self.assertEqual(initial.kind, "checkout_resolved")
        self.fixture.git("worktree", "remove", str(selected_path))
        replacement = self.root / "task-stale-replacement"
        self.fixture.git("worktree", "add", str(replacement), "task-stale")
        refreshed = select_or_specify(
            self.request("task-stale", head=self.fixture.head),
            selected_candidate_id=initial.selected.candidate_id,
        )
        self.assertEqual((refreshed.kind, refreshed.reason_code), ("selection_required", "selected_candidate_stale"))

    def test_adopt_does_not_bypass_multiple_candidate_selection(self) -> None:
        self.fixture.branch("task-ambiguous")
        first = self.fixture.linked(self.root, "task-ambiguous")
        second = self.root / "task-ambiguous-second"
        self.fixture.git("worktree", "add", "--force", str(second), "task-ambiguous")
        with self.assertRaisesRegex(LifecycleContractError, "multiple_validated_candidates"):
            adopt_invocation_checkout(
                self.plan("adopt_invocation_checkout", "task-ambiguous", invocation=first)
            )

    def test_explicit_target_is_revalidated_after_head_change(self) -> None:
        self.fixture.branch("task-explicit")
        path = self.fixture.linked(self.root, "task-explicit")
        reviewed_head = self.fixture.head
        initial = discover_validate_classify(self.request("task-explicit", head=reviewed_head))
        self.assertEqual(initial.kind, "checkout_resolved")
        (path / "change.txt").write_text("change\n", encoding="utf-8")
        self.fixture.git("add", "change.txt", cwd=path)
        self.fixture.git("commit", "-m", "advance", cwd=path)
        current = select_or_specify(self.request("task-explicit", head=reviewed_head), explicit_target=path)
        self.assertEqual((current.kind, current.reason_code), ("authority_conflict", "head_drift"))

    def test_output_loss_recovery_rematerializes_without_mutation(self) -> None:
        target = self.root / "recover-target"
        plan = self.plan(
            "provision_linked_worktree",
            "task-recover",
            disposition="new_branch",
            target=target,
        )
        created = provision_linked_worktree(plan)
        marker = self.provenance_marker(created.checkout.git_dir)
        self.assertTrue(marker.is_file())
        before = list_worktree_registrations(inspect_repository(self.fixture.repo))
        recovered = recover_checkout_acquisition(plan)
        after = list_worktree_registrations(inspect_repository(self.fixture.repo))
        self.assertEqual(before, after)
        self.assertEqual(recovered.checkout.path, created.checkout.path)
        self.assertEqual(
            (
                recovered.action,
                recovered.branch_ownership,
                recovered.worktree_ownership,
                recovered.created_branch,
                recovered.created_worktree,
            ),
            (
                created.action,
                created.branch_ownership,
                created.worktree_ownership,
                created.created_branch,
                created.created_worktree,
            ),
        )
        self.assertTrue(marker.is_file())

    def test_recovery_rejects_replacement_resources_with_changed_identity(self) -> None:
        target = self.root / "replacement-target"
        plan = self.plan(
            "provision_linked_worktree",
            "task-replacement",
            disposition="new_branch",
            target=target,
        )
        provision_linked_worktree(plan)
        self.fixture.git("worktree", "remove", str(target))
        self.fixture.git("branch", "-D", "task-replacement")
        self.fixture.git("worktree", "add", "-b", "task-replacement", str(target), self.fixture.head)
        (target / "replacement.txt").write_text("replacement\n", encoding="utf-8")
        self.fixture.git("add", "replacement.txt", cwd=target)
        self.fixture.git("commit", "-m", "replace acquisition resource", cwd=target)
        with self.assertRaisesRegex(LifecycleContractError, "head_drift"):
            recover_checkout_acquisition(plan)

    def test_recovery_rejects_same_head_replacement_at_another_path(self) -> None:
        self.fixture.branch("task-replacement-same-head")
        target = self.root / "same-head-target"
        plan = self.plan(
            "provision_linked_worktree",
            "task-replacement-same-head",
            disposition="existing_branch",
            target=target,
        )
        provision_linked_worktree(plan)
        self.fixture.git("worktree", "remove", str(target))
        replacement = self.root / "same-head-replacement"
        self.fixture.git("worktree", "add", str(replacement), "task-replacement-same-head")

        with self.assertRaisesRegex(LifecycleContractError, "acquisition_result_mismatch"):
            recover_checkout_acquisition(plan)

        registrations = list_worktree_registrations(inspect_repository(self.fixture.repo))
        self.assertIn(replacement.resolve(), {row.path for row in registrations})

    def test_recovery_rejects_same_path_same_head_replacement_without_marker(self) -> None:
        self.fixture.branch("task-same-path-replacement")
        target = self.root / "same-path-target"
        plan = self.plan(
            "provision_linked_worktree",
            "task-same-path-replacement",
            disposition="existing_branch",
            target=target,
        )
        created = provision_linked_worktree(plan)
        marker = self.provenance_marker(created.checkout.git_dir)
        self.assertTrue(marker.is_file())
        self.fixture.git("worktree", "remove", str(target))
        self.fixture.git("worktree", "add", str(target), "task-same-path-replacement")
        self.assertFalse(marker.exists())

        with self.assertRaisesRegex(LifecycleContractError, "acquisition_result_mismatch"):
            recover_checkout_acquisition(plan)

        registrations = list_worktree_registrations(inspect_repository(self.fixture.repo))
        self.assertIn(target.resolve(), {row.path for row in registrations})

    def test_recovery_rejects_missing_and_mismatched_provenance_markers(self) -> None:
        for suffix, mutation in (
            ("missing", lambda marker: marker.unlink()),
            (
                "mismatch",
                lambda marker: marker.write_text(
                    json.dumps(
                        {
                            **json.loads(marker.read_text(encoding="utf-8")),
                            "transaction_id": "different-transaction:1",
                        }
                    ),
                    encoding="utf-8",
                ),
            ),
        ):
            with self.subTest(suffix=suffix):
                branch = f"task-marker-{suffix}"
                target = self.root / f"marker-{suffix}-target"
                plan = self.plan(
                    "provision_linked_worktree",
                    branch,
                    disposition="new_branch",
                    target=target,
                    transaction_id=f"transaction-{suffix}:1",
                    result_id=f"result-{suffix}:1",
                )
                created = provision_linked_worktree(plan)
                marker = self.provenance_marker(created.checkout.git_dir)
                mutation(marker)

                with self.assertRaisesRegex(LifecycleContractError, "acquisition_result_mismatch"):
                    recover_checkout_acquisition(plan)

                self.assertTrue(target.is_dir())

    def test_successful_post_acquire_removes_provenance_marker(self) -> None:
        target = self.root / "post-acquire-target"
        plan = self.plan(
            "provision_linked_worktree",
            "task-post-acquire",
            disposition="new_branch",
            target=target,
        )
        observed_markers: list[Path] = []

        def consume(result) -> None:
            marker = self.provenance_marker(result.checkout.git_dir)
            self.assertFalse(marker.exists())
            observed_markers.append(marker)

        result = provision_linked_worktree(plan, post_acquire=consume)

        self.assertEqual(result.checkout.path, target.resolve())
        self.assertEqual(len(observed_markers), 1)
        self.assertFalse(observed_markers[0].exists())
        self.assertTrue(target.is_dir())

    def test_failure_rolls_back_only_transaction_created_resources(self) -> None:
        target = self.root / "rollback-target"
        plan = self.plan(
            "provision_linked_worktree",
            "task-rollback",
            disposition="new_branch",
            target=target,
        )
        observed_markers: list[Path] = []

        def fail_after_acquire(result) -> None:
            marker = self.provenance_marker(result.checkout.git_dir)
            self.assertFalse(marker.exists())
            observed_markers.append(marker)
            raise RuntimeError("downstream failed")

        with self.assertRaisesRegex(RuntimeError, "downstream failed"):
            provision_linked_worktree(plan, post_acquire=fail_after_acquire)
        self.assertEqual(len(observed_markers), 1)
        self.assertFalse(observed_markers[0].exists())
        self.assertFalse(target.exists())
        self.assertEqual(
            self.fixture.git("show-ref", "--verify", "--quiet", "refs/heads/task-rollback", check=False),
            "",
        )

    def test_new_checkout_runtime_has_zero_legacy_mapping_access(self) -> None:
        runtime = Path(__file__).resolve().parent.parent
        fragments = [
            "task_" + "workspace",
            "worktree_" + "path",
            "source_" + "checkout",
            ".trellis/" + "workspace",
        ]
        for name in ["git_facts.py", "checkout_resolution.py", "checkout_acquisition.py"]:
            content = (runtime / name).read_text(encoding="utf-8")
            for fragment in fragments:
                with self.subTest(name=name, fragment=fragment):
                    self.assertNotIn(fragment, content)

    @staticmethod
    def _git_subcommand(args) -> str:
        return next((item for item in args if not str(item).startswith("-")), str(args[0]))

    def _capture_git_calls(self):
        real_git = git_facts_module._git
        calls: list[tuple[str, Path | None, Path | None, tuple[str, ...]]] = []

        def wrapped(args, *, cwd=None, common_dir=None, check=True, stdin=None):
            resolved_cwd = Path(cwd).resolve() if cwd is not None else None
            resolved_common = Path(common_dir).resolve() if common_dir is not None else None
            calls.append((self._git_subcommand(args), resolved_cwd, resolved_common, tuple(args)))
            return real_git(args, cwd=cwd, common_dir=common_dir, check=check, stdin=stdin)

        return calls, patch.object(git_facts_module, "_git", side_effect=wrapped)

    def _populate_dirty_background_worktrees(self) -> tuple[list[Path], list[Path]]:
        unrelated: list[Path] = []
        for index in range(3):
            branch = f"bg-dirty-{index}"
            self.fixture.branch(branch)
            path = self.fixture.linked(self.root, branch)
            (path / "README.md").write_text(f"modified-{index}\n", encoding="utf-8")
            (path / f"untracked-{index}.txt").write_text("dirty\n", encoding="utf-8")
            unrelated.append(path.resolve())
        detached: list[Path] = []
        for index in range(2):
            path = self.root / f"bg-detached-{index}"
            self.fixture.git("worktree", "add", "--detach", str(path), self.fixture.head)
            (path / f"detached-dirty-{index}.txt").write_text("dirty\n", encoding="utf-8")
            detached.append(path.resolve())
        return unrelated, detached

    def test_discover_worktree_facts_reuses_registrations_and_gates_dirty_inspection(self) -> None:
        unrelated, detached = self._populate_dirty_background_worktrees()
        repository = inspect_repository(self.fixture.repo)
        expected_count = 1 + len(unrelated) + len(detached)

        calls, spy = self._capture_git_calls()
        with spy:
            lightweight = discover_worktree_facts(repository, include_dirty=False)
        subcommands = [row[0] for row in calls]
        self.assertEqual(len(lightweight), expected_count)
        self.assertEqual(subcommands.count("worktree"), 1)
        self.assertEqual(subcommands.count("rev-parse"), expected_count)
        self.assertEqual(subcommands.count("status"), 0)
        self.assertEqual(subcommands.count("symbolic-ref"), 0)
        self.assertTrue(all(item.dirty_paths == () for item in lightweight))
        self.assertEqual(lightweight[0].topology, "primary")
        self.assertTrue(all(item.topology == "linked" for item in lightweight[1:]))
        by_path = {item.path: item for item in lightweight}
        for path in detached:
            self.assertIsNone(by_path[path].branch_ref)

        calls_full, spy_full = self._capture_git_calls()
        with spy_full:
            full = discover_worktree_facts(repository)
        full_subcommands = [row[0] for row in calls_full]
        self.assertEqual(full_subcommands.count("worktree"), 1)
        self.assertEqual(full_subcommands.count("rev-parse"), expected_count)
        self.assertEqual(full_subcommands.count("status"), expected_count)
        self.assertEqual(full_subcommands.count("symbolic-ref"), 0)
        full_by_path = {item.path: item for item in full}
        for path in unrelated + detached:
            self.assertFalse(full_by_path[path].clean)

    def test_two_stage_discovery_skips_unrelated_dirty_worktrees_and_checks_only_matching_branch(self) -> None:
        unrelated, detached = self._populate_dirty_background_worktrees()
        self.fixture.branch("task-target")
        target = self.fixture.linked(self.root, "task-target").resolve()
        request = self.request("task-target", head=self.fixture.head)
        expected_count = 1 + len(unrelated) + len(detached) + 1

        calls_clean, spy_clean = self._capture_git_calls()
        with spy_clean:
            resolved = discover_validate_classify(request)
        self.assertEqual((resolved.kind, resolved.selected.facts.path), ("checkout_resolved", target))
        self.assertEqual(len(resolved.candidates), expected_count)
        self.assertEqual([row[0] for row in calls_clean].count("worktree"), 1)
        self.assertEqual([row[0] for row in calls_clean].count("rev-parse"), expected_count)
        self.assertEqual([row[0] for row in calls_clean].count("symbolic-ref"), 0)
        self.assertEqual([row[1] for row in calls_clean if row[0] == "status"], [target])

        (target / "README.md").write_text("target-modified\n", encoding="utf-8")
        (target / "target-untracked.txt").write_text("target-untracked\n", encoding="utf-8")
        calls_dirty, spy_dirty = self._capture_git_calls()
        with spy_dirty:
            dirty_resolution = discover_validate_classify(request)
        self.assertEqual((dirty_resolution.kind, dirty_resolution.reason_code), ("selection_required", "zero_validated_candidates"))
        self.assertEqual([row[1] for row in calls_dirty if row[0] == "status"], [target])
        target_candidate = next(row for row in dirty_resolution.candidates if row.facts.path == target)
        self.assertEqual((target_candidate.status, target_candidate.reason_code), ("invalid_candidate", "dirty_checkout"))
        self.assertTrue(any("README.md" in item for item in target_candidate.reason_refs))
        self.assertTrue(any("target-untracked.txt" in item for item in target_candidate.reason_refs))

        drift_request = self.request("task-target", head="a" * 40)
        calls_drift, spy_drift = self._capture_git_calls()
        with spy_drift:
            drift_resolution = discover_validate_classify(drift_request)
        self.assertEqual((drift_resolution.kind, drift_resolution.reason_code), ("authority_conflict", "head_drift"))
        self.assertEqual([row[0] for row in calls_drift].count("status"), 0)

        pre_inspected = next(row for row in discover_worktree_facts(request.repository, include_dirty=False) if row.path == target)
        calls_pure, spy_pure = self._capture_git_calls()
        with spy_pure:
            pure_candidate = validate_candidate(request, pre_inspected)
        self.assertEqual(calls_pure, [])
        self.assertEqual(pure_candidate.status, "valid")

    def test_stage_two_dirty_inspection_failure_blocks_as_authority_conflict_and_preserves_contract_errors(self) -> None:
        self.fixture.git("config", "extensions.worktreeConfig", "true")
        self.fixture.branch("task-broken-unrelated")
        unrelated = self.fixture.linked(self.root, "task-broken-unrelated")
        self.fixture.git("config", "--worktree", "status.showUntrackedFiles", "invalid", cwd=unrelated)

        self.fixture.branch("task-broken-target")
        target = self.fixture.linked(self.root, "task-broken-target")
        request = self.request("task-broken-target", head=self.fixture.head)

        healthy = discover_validate_classify(request)
        self.assertEqual((healthy.kind, healthy.selected.facts.path), ("checkout_resolved", target.resolve()))

        self.fixture.git("config", "--worktree", "status.showUntrackedFiles", "invalid", cwd=target)
        conflict = discover_validate_classify(request)
        self.assertEqual((conflict.kind, conflict.reason_code), ("authority_conflict", "git_fact_unavailable"))
        target_candidate = next(row for row in conflict.candidates if row.facts.path == target.resolve())
        self.assertEqual(
            (target_candidate.status, target_candidate.reason_code, target_candidate.facts.inspection_error),
            ("authority_conflict", "git_fact_unavailable", "git_fact_unavailable"),
        )

        calls_noop, spy_noop = self._capture_git_calls()
        with spy_noop:
            unchanged = populate_worktree_dirty_paths(target_candidate.facts)
        self.assertEqual(calls_noop, [])
        self.assertEqual(unchanged, target_candidate.facts)

        clean_facts = next(
            row for row in discover_worktree_facts(request.repository, include_dirty=False)
            if row.path == self.fixture.repo.resolve()
        )
        semantic_error = LifecycleContractError(
            "invalid_worktree_porcelain",
            "git.worktree_list",
            "Repair the Git worktree registry before resolving a checkout.",
        )
        with patch.object(git_facts_module, "_dirty_paths", side_effect=semantic_error), self.assertRaisesRegex(
            LifecycleContractError,
            "invalid_worktree_porcelain",
        ):
            populate_worktree_dirty_paths(clean_facts)

    def test_rev_parse_protocol_handles_head_file_spaced_paths_unborn_bare_and_nested_missing_git(self) -> None:
        self.fixture.branch("task-spaced")
        spaced_path = self.root / "  spaced worktree  "
        self.fixture.git("worktree", "add", str(spaced_path), "task-spaced")
        (spaced_path / "HEAD").write_text("collision\n", encoding="utf-8")
        self.fixture.git("add", "HEAD", cwd=spaced_path)
        self.fixture.git("commit", "-m", "file named HEAD", cwd=spaced_path)
        spaced_head = self.fixture.git("rev-parse", "HEAD", cwd=spaced_path)

        calls_repo, spy_repo = self._capture_git_calls()
        with spy_repo:
            spaced_repo = inspect_repository(spaced_path)
        self.assertEqual([row[0] for row in calls_repo], ["rev-parse"])
        self.assertEqual(spaced_repo.context_path, spaced_path.resolve())
        spaced_resolution = discover_validate_classify(self.request("task-spaced", head=spaced_head))
        self.assertEqual((spaced_resolution.kind, spaced_resolution.selected.facts.path), ("checkout_resolved", spaced_path.resolve()))

        unborn = self.root / "unborn-repo"
        unborn.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=unborn, check=True)
        unborn_repo = inspect_repository(unborn)
        self.assertEqual(unborn_repo.context_path, unborn.resolve())
        unborn_registrations = list_worktree_registrations(unborn_repo)
        unborn_facts = inspect_registered_worktree(
            unborn_repo,
            unborn_registrations[0],
            registrations=unborn_registrations,
            include_dirty=False,
        )
        self.assertEqual(unborn_facts.inspection_error, "git_fact_unavailable")

        bare = self.root / "bare-repo.git"
        bare.mkdir()
        subprocess.run(["git", "init", "-q", "--bare"], cwd=bare, check=True)
        with self.assertRaisesRegex(LifecycleContractError, "git_fact_unavailable"):
            inspect_repository(bare)

        self.fixture.branch("task-nested-other")
        nested_other = self.fixture.repo / "nested-other"
        self.fixture.git("worktree", "add", str(nested_other), "task-nested-other")
        (nested_other / ".git").unlink()

        self.fixture.branch("task-nested-target")
        nested_target = self.fixture.repo / "nested-target"
        self.fixture.git("worktree", "add", str(nested_target), "task-nested-target")
        (nested_target / ".git").unlink()

        other_resolution = discover_validate_classify(self.request("task-spaced", head=spaced_head))
        self.assertEqual((other_resolution.kind, other_resolution.selected.facts.path), ("checkout_resolved", spaced_path.resolve()))
        nested_other_candidate = next(row for row in other_resolution.candidates if row.facts.path == nested_other.resolve())
        self.assertEqual((nested_other_candidate.status, nested_other_candidate.reason_code), ("invalid_candidate", "git_fact_unavailable"))

        target_resolution = discover_validate_classify(self.request("task-nested-target", head=self.fixture.head))
        self.assertEqual((target_resolution.kind, target_resolution.reason_code), ("authority_conflict", "git_fact_unavailable"))

    def test_explicit_foreign_target_probes_single_registration_without_dirty_scan_and_stage_one_blocks_wrong_repo(self) -> None:
        foreign = GitFixture(self.root, "foreign-multi")
        foreign.branch("foreign-a")
        foreign_a = foreign.linked(self.root, "foreign-a")
        (foreign_a / "dirty-a.txt").write_text("dirty\n", encoding="utf-8")
        foreign.branch("foreign-b")
        foreign_b = foreign.linked(self.root, "foreign-b")
        (foreign_b / "dirty-b.txt").write_text("dirty\n", encoding="utf-8")

        request = self.request("foreign-a", head=self.fixture.head)
        calls, spy = self._capture_git_calls()
        with spy:
            wrong = select_or_specify(request, explicit_target=foreign_a)
        self.assertEqual((wrong.kind, wrong.reason_code), ("authority_conflict", "wrong_repository"))
        self.assertEqual([row[0] for row in calls].count("worktree"), 3)
        self.assertEqual([row[0] for row in calls].count("status"), 0)
        rev_parse_cwds = [row[1] for row in calls if row[0] == "rev-parse"]
        self.assertIn(foreign_a.resolve(), rev_parse_cwds)
        self.assertNotIn(foreign_b.resolve(), rev_parse_cwds)
        self.assertNotIn(foreign.repo.resolve(), rev_parse_cwds)

        self.fixture.branch("hijacked-non-target")
        hijacked = self.fixture.linked(self.root, "hijacked-non-target")
        foreign_git_dir = Path(foreign.git("rev-parse", "--absolute-git-dir", cwd=foreign_b)).resolve()
        shutil.rmtree(hijacked)
        hijacked.mkdir()
        (hijacked / ".git").write_text(f"gitdir: {foreign_git_dir}\n", encoding="utf-8")
        foreign_worktree_gitdir = foreign_git_dir / "gitdir"
        original_gitdir_text = foreign_worktree_gitdir.read_text(encoding="utf-8")
        try:
            foreign_worktree_gitdir.write_text(f"{hijacked.resolve() / '.git'}\n", encoding="utf-8")
            calls_stage1, spy_stage1 = self._capture_git_calls()
            with spy_stage1:
                blocked = discover_validate_classify(self.request("unrelated-requested-branch", head=self.fixture.head))
            self.assertEqual((blocked.kind, blocked.reason_code), ("authority_conflict", "wrong_repository"))
            self.assertEqual([row[0] for row in calls_stage1].count("status"), 0)
        finally:
            foreign_worktree_gitdir.write_text(original_gitdir_text, encoding="utf-8")

    def test_rollback_created_reuses_registrations_and_preserves_dirty_created_worktree(self) -> None:
        target = self.root / "dirty-rollback-target"
        plan = self.plan(
            "provision_linked_worktree",
            "task-dirty-rollback",
            disposition="new_branch",
            target=target,
        )
        rollback_calls: list[tuple[str, Path | None, Path | None, tuple[str, ...]]] = []
        real_git = git_facts_module._git
        capturing = False

        def wrapped(args, *, cwd=None, common_dir=None, check=True, stdin=None):
            if capturing:
                resolved_cwd = Path(cwd).resolve() if cwd is not None else None
                resolved_common = Path(common_dir).resolve() if common_dir is not None else None
                rollback_calls.append((self._git_subcommand(args), resolved_cwd, resolved_common, tuple(args)))
            return real_git(args, cwd=cwd, common_dir=common_dir, check=check, stdin=stdin)

        def dirty_then_fail(result) -> None:
            nonlocal capturing
            (result.checkout.path / "uncommitted.txt").write_text("preserve me\n", encoding="utf-8")
            capturing = True
            raise RuntimeError("post_acquire failed after dirtying worktree")

        with patch.object(git_facts_module, "_git", side_effect=wrapped), self.assertRaisesRegex(
            RuntimeError,
            "post_acquire failed after dirtying worktree",
        ):
            provision_linked_worktree(plan, post_acquire=dirty_then_fail)

        self.assertTrue(target.is_dir())
        self.assertEqual((target / "uncommitted.txt").read_text(encoding="utf-8"), "preserve me\n")
        self.assertEqual(
            self.fixture.git("rev-parse", "--verify", "refs/heads/task-dirty-rollback"),
            self.fixture.head,
        )
        self.assertEqual([row[1] for row in rollback_calls if row[0] == "status"], [target.resolve()])
        self.assertEqual([row[0] for row in rollback_calls].count("worktree"), 2)
        self.assertFalse(any(row[3][:2] == ("worktree", "remove") for row in rollback_calls))

    def test_explicit_local_target_reuses_registrations_and_populates_dirty_only_for_matching_branch(self) -> None:
        unrelated, _ = self._populate_dirty_background_worktrees()
        self.fixture.branch("task-explicit-local")
        target = self.fixture.linked(self.root, "task-explicit-local").resolve()
        request = self.request("task-explicit-local", head=self.fixture.head)

        calls_mismatch, spy_mismatch = self._capture_git_calls()
        with spy_mismatch:
            mismatch = select_or_specify(request, explicit_target=unrelated[0])
        self.assertEqual((mismatch.kind, mismatch.reason_code), ("selection_required", "branch_mismatch"))
        self.assertEqual([row[0] for row in calls_mismatch].count("worktree"), 2)
        self.assertEqual([row[1] for row in calls_mismatch if row[0] == "status"], [target])

        calls_clean, spy_clean = self._capture_git_calls()
        with spy_clean:
            clean_explicit = select_or_specify(request, explicit_target=target)
        self.assertEqual((clean_explicit.kind, clean_explicit.reason_code), ("checkout_resolved", "selected_target_revalidated"))
        self.assertEqual(clean_explicit.selected.facts.path, target)
        self.assertEqual([row[0] for row in calls_clean].count("worktree"), 3)
        self.assertEqual([row[1] for row in calls_clean if row[0] == "status"], [target, target, target])

        (target / "README.md").write_text("dirty-explicit\n", encoding="utf-8")
        (target / "explicit-untracked.txt").write_text("dirty\n", encoding="utf-8")
        calls_dirty, spy_dirty = self._capture_git_calls()
        with spy_dirty:
            dirty_explicit = select_or_specify(request, explicit_target=target)
        self.assertEqual((dirty_explicit.kind, dirty_explicit.reason_code), ("selection_required", "dirty_checkout"))
        self.assertEqual([row[0] for row in calls_dirty].count("worktree"), 2)
        self.assertEqual([row[1] for row in calls_dirty if row[0] == "status"], [target, target])
        explicit_candidate = dirty_explicit.candidates[-1]
        self.assertEqual((explicit_candidate.status, explicit_candidate.reason_code), ("invalid_candidate", "dirty_checkout"))
        self.assertTrue(any("README.md" in item for item in explicit_candidate.reason_refs))
        self.assertTrue(any("explicit-untracked.txt" in item for item in explicit_candidate.reason_refs))


if __name__ == "__main__":
    unittest.main()
