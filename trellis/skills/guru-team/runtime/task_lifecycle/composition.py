from __future__ import annotations

from contextlib import contextmanager
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
import json
import re
import subprocess
from pathlib import Path
from typing import Any, Iterator
from zoneinfo import ZoneInfo

from .branch_store import BranchBinding, BranchBindingStore, TaskLifecycleKey
from .checkout_acquisition import CheckoutAcquisitionPlan, CheckoutAcquisitionResult
from .checkout_resolution import canonical_head_ref
from .errors import LifecycleContractError
from .git_facts import (
    RepositoryFacts, commit_path_bytes, inspect_registered_worktree, inspect_repository,
    list_worktree_registrations, local_branch_head, run_common_git,
)
from .identity import (
    _identity_reservations, _read_reserved_task_id, check_task_store_links, normalize_task_id, normalize_task_ref,
    resolve_task_ref, task_resource_state,
)
from .resource_ledger import ResourceLedgerStore
from .schema import load_contract, validate_dto
from .session_adapter import OfficialSessionPort, SessionAdapterResult, bind_session
from .source import normalize_delivery_target, normalize_source


def _input(name: str, payload: Any) -> dict[str, Any]:
    from jsonschema import Draft202012Validator

    schema = load_contract(name)
    errors = list(Draft202012Validator(schema).iter_errors(payload))
    if errors:
        first = min(errors, key=lambda error: (len(error.path), tuple(map(str, error.path))))
        field = ".".join(map(str, first.path)) or name
        raise LifecycleContractError("input_schema_mismatch", field, "Provide the exact closed C6 input requirements.")
    return deepcopy(payload)


@dataclass(frozen=True)
class CreationInputs:
    task_id: str
    task_ref: str
    source_profile: str
    reviewed_source: dict[str, Any]
    accepted_scope_identity: str
    delivery_target: dict[str, str]
    selected_base_ref: str
    reviewed_base_head: str
    acquisition: CheckoutAcquisitionPlan

    @property
    def result_id(self) -> str:
        return f"task-created:{self.task_id}"


def _created_checkout(inputs: CreationInputs, result: CheckoutAcquisitionResult) -> None:
    plan = inputs.acquisition
    repository = inspect_repository(plan.repository_context)
    if plan.route == "adopt_invocation_checkout":
        expected_path = plan.invocation_checkout
        expected_branch_owner = "caller_owned"
        expected_worktree_owner = "not_applicable" if result.checkout.topology == "primary" else "caller_owned"
        expected_created = (False, False)
    else:
        expected_path = plan.target_path
        expected_branch_owner = "guru_owned" if plan.provision_disposition == "new_branch" else "caller_owned"
        expected_worktree_owner = "caller_owned" if plan.provision_disposition == "existing_checkout" else "guru_owned"
        expected_created = (plan.provision_disposition == "new_branch", plan.provision_disposition != "existing_checkout")
    if (
        result.route != plan.route
        or result.transaction_id != plan.transaction_id
        or result.result_id != plan.result_id
        or expected_path is None or result.checkout.path != expected_path.resolve()
        or result.branch_ownership != expected_branch_owner
        or result.worktree_ownership != expected_worktree_owner
        or (result.created_branch, result.created_worktree) != expected_created
        or result.checkout.common_dir != repository.common_dir
        or result.checkout.branch_ref != canonical_head_ref(plan.branch_ref)
        or result.checkout.head != plan.decision_head
    ):
        raise LifecycleContractError("creation_acquisition_mismatch", "checkout_result", "Use the exact reviewed acquisition result.")
    resolved_checkout = result.checkout.path.resolve()
    registrations = list_worktree_registrations(repository)
    registration = next((row for row in registrations if row.path == resolved_checkout), None)
    if registration is None:
        raise LifecycleContractError("creation_checkout_stale", "checkout_result", "Resolve the acquired registered checkout.")
    live = inspect_registered_worktree(
        repository,
        registration,
        registrations=registrations,
        include_dirty=False,
    )
    if (
        live.inspection_error
        or live.git_dir != result.checkout.git_dir
        or live.branch_ref != result.checkout.branch_ref
        or live.head != result.checkout.head
    ):
        raise LifecycleContractError("creation_checkout_stale", "checkout_result", "Resolve the exact current acquisition checkout.")
    artifact = resolve_task_ref(live.path, inputs.task_ref, expected_task_id=inputs.task_id)
    if artifact.lifecycle_state != "active" or artifact.lifecycle_generation != 0:
        raise LifecycleContractError("creation_identity_mismatch", "task_ref", "Use the newly created planning task incarnation.")
    try:
        metadata = json.loads((live.path / inputs.task_ref / "task.json").read_text(encoding="utf-8"))
        source = normalize_source(metadata.get("source"))
    except (OSError, ValueError, LifecycleContractError) as exc:
        raise LifecycleContractError("creation_identity_mismatch", "task_ref", "Read the created planning task.") from exc
    if task_resource_state(live.path, metadata) != "active" or source != inputs.reviewed_source or metadata.get("base_branch") != inputs.selected_base_ref.removeprefix("refs/heads/"):
        raise LifecycleContractError("creation_identity_mismatch", "task_ref", "Recover only the exact reviewed task source and base.")


def establish_created_control_state(inputs: CreationInputs, result: CheckoutAcquisitionResult) -> BranchBinding:
    """Compose initial branch and C5 ownership from the exact acquisition disposition."""

    _created_checkout(inputs, result)
    repository = inspect_repository(inputs.acquisition.repository_context)
    key = TaskLifecycleKey(inputs.task_id, 0)
    branches = BranchBindingStore(repository)
    resources = ResourceLedgerStore(repository)
    if branches.read(key) is not None or resources.read(key) is not None:
        raise LifecycleContractError("creation_control_state_exists", "control_state", "Recover the exact existing result instead of creating it twice.")
    before_branch = branches.snapshot(key)
    before_resources = resources.snapshot(key)
    try:
        binding = branches.establish(key, inputs.acquisition.branch_ref.removeprefix("refs/heads/"))
        resources.establish_current(
            key,
            binding_revision=binding.binding_revision,
            branch_name=binding.branch_name,
            branch_ownership=result.branch_ownership,
            worktree_ownership=result.worktree_ownership,
        )
        return binding
    except Exception:
        try:
            resources.restore(key, before_resources)
        finally:
            branches.restore(before_branch)
        raise


def recover_created_control_state(
    inputs: CreationInputs, result: CheckoutAcquisitionResult, *, expected_result_id: str,
) -> BranchBinding:
    """Rematerialize an exact result without repeating a task or control-state write."""

    if expected_result_id != inputs.result_id:
        raise LifecycleContractError("creation_result_mismatch", "result_id", "Recover the stable task creation result identity.")
    _created_checkout(inputs, result)
    repository = inspect_repository(inputs.acquisition.repository_context)
    key = TaskLifecycleKey(inputs.task_id, 0)
    binding = BranchBindingStore(repository).read(key)
    ledger = ResourceLedgerStore(repository).read(key)
    if (
        binding is None or ledger is None or binding.binding_revision != 0
        or binding.branch_ref != canonical_head_ref(inputs.acquisition.branch_ref)
    ):
        raise LifecycleContractError("creation_result_mismatch", "control_state", "Recover only the exact initial branch result.")
    current = [row for row in ledger.resources if row.state == "current"]
    expected = {"current_branch"}
    if result.worktree_ownership != "not_applicable":
        expected.add("current_worktree")
    if (
        ledger.ledger_revision != 1
        or {row.responsibility_role for row in current} != expected
        or any(row.binding_revision != 0 for row in current)
        or any(row.branch_ref != binding.branch_ref for row in current if row.responsibility_role in {"current_branch", "current_worktree"})
        or any(row.ownership != result.branch_ownership for row in current if row.responsibility_role == "current_branch")
        or any(row.ownership != result.worktree_ownership for row in current if row.responsibility_role == "current_worktree")
    ):
        raise LifecycleContractError("creation_result_mismatch", "resource_ledger", "Recover only the exact acquisition ownership.")
    return binding


def bind_created_session(
    official: OfficialSessionPort,
    inputs: CreationInputs,
    result: CheckoutAcquisitionResult,
    *,
    platform_input: dict[str, Any] | None = None,
    platform: str | None = None,
) -> SessionAdapterResult:
    """Bind a completed creation; session failure never undoes task ownership."""

    recover_created_control_state(
        inputs, result, expected_result_id=inputs.result_id,
    )
    return bind_session(
        official,
        result.checkout.path,
        {"task_id": inputs.task_id, "lifecycle_generation": 0},
        platform_input=platform_input,
        platform=platform,
    )


def normalize_creation_inputs(
    repo_root: Path | str,
    payload: dict[str, Any],
    acquisition: CheckoutAcquisitionPlan,
) -> CreationInputs:
    """Validate the same source and acquisition for creation and result recovery."""

    data = _input("task-creation-input-3.0.schema.json", payload)
    task_id = normalize_task_id(data["task_id"])
    task_ref = normalize_task_ref(data["task_ref"])
    source = normalize_source(data["reviewed_source"])
    target = normalize_delivery_target(data["delivery_target"])
    selected_base = canonical_head_ref(data["selected_base_ref"], field_path="selected_base_ref")
    expected_kind = "issue" if data["source_profile"] == "existing_issue" else "no_issue"
    if source["kind"] != expected_kind:
        raise LifecycleContractError("source_profile_mismatch", "reviewed_source", "Use the reviewed source profile.")
    repository = inspect_repository(repo_root)
    base = data["reviewed_base_source"]
    if base["kind"] == "synced_branch" and canonical_head_ref(
        base["selected_ref"], field_path="reviewed_base_source.selected_ref",
    ) != selected_base:
        raise LifecycleContractError("creation_base_source_mismatch", "reviewed_base_source.selected_ref", "Project the actual synchronized branch and its Task base branch.")
    try:
        object_type = run_common_git(repository, ["cat-file", "-t", base["commit"]]).stdout.strip()
    except LifecycleContractError as exc:
        raise LifecycleContractError("creation_base_object_unavailable", "reviewed_base_source.commit", "Obtain the exact reviewed commit in the selected repository through the original base owner.") from exc
    if object_type != "commit":
        raise LifecycleContractError("creation_base_object_unavailable", "reviewed_base_source.commit", "Use the exact commit object from the reviewed base source.")
    if acquisition.decision_head != base["commit"]:
        raise LifecycleContractError("creation_acquisition_mismatch", "acquisition.decision_head", "Use the acquisition plan for the reviewed base head.")
    if inspect_repository(acquisition.repository_context).common_dir != repository.common_dir:
        raise LifecycleContractError("creation_repository_mismatch", "acquisition", "Use the selected repository.")
    if (
        acquisition.task_id != task_id
        or acquisition.task_ref != task_ref
        or acquisition.lifecycle_generation != 0
        or acquisition.task_artifact_expectation != "absent"
        or acquisition.expected_status != "active"
        or acquisition.route not in {"adopt_invocation_checkout", "provision_linked_worktree"}
    ):
        raise LifecycleContractError("creation_acquisition_mismatch", "acquisition", "Acquire the exact pre-task generation-zero checkout.")
    request = acquisition.request()
    if request.branch_ref in {canonical_head_ref(target["branch_ref"]), selected_base}:
        raise LifecycleContractError("delivery_or_base_branch_forbidden", "acquisition.branch_ref", "Select a non-base, non-delivery task branch.")
    if acquisition.route == "adopt_invocation_checkout":
        if acquisition.invocation_checkout is None or acquisition.provision_disposition is not None:
            raise LifecycleContractError("creation_acquisition_mismatch", "acquisition", "Bind the exact invocation checkout.")
        if inspect_repository(acquisition.invocation_checkout).common_dir != repository.common_dir:
            raise LifecycleContractError("creation_repository_mismatch", "acquisition.invocation_checkout", "Select the reviewed checkout in the same Git common directory.")
    elif acquisition.provision_disposition not in {"new_branch", "existing_branch", "existing_checkout"}:
        raise LifecycleContractError("creation_acquisition_mismatch", "acquisition", "Bind the reviewed provision disposition.")
    return CreationInputs(
        task_id, task_ref, data["source_profile"], source, data["accepted_scope_identity"],
        target, selected_base, base["commit"], acquisition,
    )


def _task_date_prefix() -> str:
    return datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%m-%d")


def require_current_task_date(task_ref: str) -> None:
    if Path(task_ref).name[:5] != _task_date_prefix():
        raise LifecycleContractError("creation_date_stale", "task_ref", "Review a TaskRef for the current Shanghai business date.")


def _creation_inputs(
    repo_root: Path | str,
    payload: dict[str, Any],
    acquisition: CheckoutAcquisitionPlan,
) -> tuple[CreationInputs, RepositoryFacts, list[Path]]:
    inputs = normalize_creation_inputs(repo_root, payload, acquisition)
    repository = inspect_repository(repo_root)
    if acquisition.route == "adopt_invocation_checkout":
        invocation = inspect_repository(acquisition.invocation_checkout)
        if invocation.git_dir == invocation.common_dir:
            raise LifecycleContractError(
                "primary_checkout_requires_isolation", "acquisition.invocation_checkout",
                "Review a clean linked non-base checkout for adoption or provision a linked worktree before creating the task.",
            )
    require_current_task_date(inputs.task_ref)
    if (payload["reviewed_base_source"]["kind"] == "synced_branch"
            and local_branch_head(repository, inputs.selected_base_ref) != inputs.reviewed_base_head):
        raise LifecycleContractError("creation_base_stale", "reviewed_base_source.commit", "Refresh the synchronized base through the original Sync owner.")
    roots = [row.path for row in list_worktree_registrations(repository) if not row.bare]
    if any(not root.is_dir() for root in roots):
        raise LifecycleContractError("creation_checkout_stale", "git.worktree_list", "Resolve registered task checkouts before creation.")
    return inputs, repository, roots


def _preflight_error(repository: RepositoryFacts, inputs: CreationInputs, roots: list[Path],
                     error: Any) -> LifecycleContractError:
    """Locate the first Guru diagnostic only after the Fork has rejected creation."""
    if error.workspace is None:
        _check_store_links(roots)
        if error.source == "history" and error.code == "task_ref_occupied":
            return _history_target_error(repository, inputs, error)
        return _creation_error(repository, error)
    for root in roots:
        reported = root == error.workspace
        try:
            # Git lists the primary first. Native path order may have stopped
            # before it, or a later malformed record may hide an earlier ID.
            if root > error.workspace or (reported and error.code == "invalid_task_metadata"):
                if (root / inputs.task_ref).exists():
                    check_task_store_links(root, inputs.task_ref)
                    return _occupied(str(root / inputs.task_ref))
                for task_id, ref in _identity_reservations(root):
                    if task_id.casefold() == inputs.task_id.casefold():
                        return _occupied(str(root / ref / "task.json"))
            check_task_store_links(root, error.path if reported else None)
        except LifecycleContractError as exc:
            return LifecycleContractError(exc.code, str(root / exc.field_path), exc.remediation)
        if reported:
            break
    return _creation_error(repository, error)


def _history_target_error(repository: RepositoryFacts, inputs: CreationInputs, error: Any) -> LifecycleContractError:
    """Native history checks target names first. Restore Git order on the rejected ref only."""
    from ..delivery_projection.adapter import official_creation_port

    target = error.path + "/task.json"
    root = repository.context_path
    api = official_creation_port(root)
    try:
        earlier = {}
        for path, entry in api.git_objects.read_tree(root, error.ref, ".trellis/tasks").items():
            if path == error.path:
                break
            if entry.kind == "blob" and re.fullmatch(r"\.trellis/tasks/(?:archive/.+/)?[^/]+/task\.json", path):
                earlier[path] = entry.oid
        ids = api.git_objects.read_blob_facts(
            root, list(earlier.values()),
            lambda stream, size: api.task_utils.task_blob_reservation(stream.read(size)).historical_id,
            stream_only=True,
        )
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        raise LifecycleContractError("git_fact_unavailable", "git",
                                      "Restore a readable Git repository and repeat the live fact inspection.") from exc
    for path, oid in earlier.items():
        if ids[oid] == inputs.task_id.casefold():
            return _occupied(f"{error.ref}:{path}")
    raw = commit_path_bytes(repository, error.ref, target)
    if raw is None:
        return _occupied(f"{error.ref}:{error.path}")
    try:
        record = json.loads(raw)
    except ValueError:
        record = None
    if not isinstance(record, dict):
        return LifecycleContractError("invalid_task_identity", f"{error.ref}:{target}",
                                      "Resolve the task artifact on the local branch.")
    return _occupied(f"{error.ref}:{target}")


def _occupied(locator: str) -> LifecycleContractError:
    return LifecycleContractError("task_identity_already_exists", locator,
                                  "Resolve the existing task or select an unused TaskId and TaskRef.")


def _check_store_links(roots: list[Path]) -> None:
    for root in roots:
        try:
            check_task_store_links(root)
        except LifecycleContractError as exc:
            raise LifecycleContractError(exc.code, str(root / exc.field_path), exc.remediation) from exc


def _creation_error(repository: RepositoryFacts, error: Any) -> LifecycleContractError:
    path = error.path
    if error.code == "invalid_task_metadata" and error.workspace and path:
        # Native metadata errors group file, JSON and identity failures together.
        try:
            _read_reserved_task_id(error.workspace, path.removesuffix("/task.json"))
        except LifecycleContractError as exc:
            return LifecycleContractError(exc.code, str(error.workspace / exc.field_path), exc.remediation)
        return LifecycleContractError("invalid_task_metadata", str(error.workspace / path), "Repair the task metadata JSON.")
    if error.code in {"task_id_collision", "task_ref_occupied"}:
        if error.source == "history":
            locator = f"{error.ref}:{path}"
        else:
            locator = str(error.workspace / path)
        return _occupied(locator)
    if error.code in {"unsafe_path", "invalid_task_ref"}:
        if error.workspace and path:
            return LifecycleContractError("invalid_task_ref", str(error.workspace / path),
                                          "Keep the task artifact inside the selected repository.")
        return LifecycleContractError("invalid_task_ref", "task_ref", "Use the official date-prefixed task locator.")
    if error.code == "invalid_task_id":
        return LifecycleContractError("invalid_task_id", "task_id", "Use an [A-Za-z0-9][A-Za-z0-9._-]* value.")
    if error.code in {"history_unavailable", "invalid_workspace", "foreign_workspace"}:
        return LifecycleContractError("git_fact_unavailable", "git",
                                      "Restore a readable Git repository and repeat the live fact inspection.")
    return LifecycleContractError("official_task_create_failed", "task.py create",
                                  "Resolve the official task creation failure without forcing an existing task.")


def _check_resources(repository: RepositoryFacts, task_id: str) -> None:
    resources = ResourceLedgerStore(repository)
    for ledger in resources.iter_ledgers(task_id=task_id):
        if ledger.task_id.casefold() == task_id.casefold() and any(row.state != "resolved" for row in ledger.resources):
            raise LifecycleContractError(
                "task_identity_already_exists", str(resources.path_for(TaskLifecycleKey(ledger.task_id, ledger.lifecycle_generation))),
                "Resolve the existing task resource ledger before reusing its TaskId.",
            )


def prepare_creation_inputs(
    repo_root: Path | str, payload: dict[str, Any], acquisition: CheckoutAcquisitionPlan,
) -> CreationInputs:
    """Plan without acquiring resources or retaining the native preflight."""
    from ..delivery_projection.adapter import official_creation_port

    inputs, repository, roots = _creation_inputs(repo_root, payload, acquisition)
    api = official_creation_port(repo_root)
    try:
        api.preflight_task_creation(repository.context_path, inputs.task_id, task_ref=inputs.task_ref)
    except api.TaskCreationError as exc:
        raise _preflight_error(repository, inputs, roots, exc) from exc
    _check_store_links(roots)
    _check_resources(repository, inputs.task_id)
    return inputs


@contextmanager
def creation_context(
    repo_root: Path | str, payload: dict[str, Any], acquisition: CheckoutAcquisitionPlan,
) -> Iterator[tuple[CreationInputs, Any]]:
    """Keep the native writer alive only through checkout acquisition and its callback."""
    from ..delivery_projection.adapter import official_creation_port

    inputs, repository, roots = _creation_inputs(repo_root, payload, acquisition)
    api = official_creation_port(repo_root)
    try:
        with api.task_creation(repository.context_path, inputs.task_id, task_ref=inputs.task_ref) as writer:
            _check_store_links(roots)
            _check_resources(repository, inputs.task_id)
            try:
                yield inputs, writer
            except api.TaskCreationError as exc:
                raise _creation_error(repository, exc) from exc
    except api.TaskCreationError as exc:
        raise _preflight_error(repository, inputs, roots, exc) from exc


__all__ = [
    "CreationInputs", "bind_created_session", "creation_context", "require_current_task_date", "establish_created_control_state",
    "normalize_creation_inputs", "prepare_creation_inputs", "recover_created_control_state",
]
