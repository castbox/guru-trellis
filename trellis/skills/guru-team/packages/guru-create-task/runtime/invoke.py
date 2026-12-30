from __future__ import annotations

import argparse
import importlib.util
import shutil
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from runtime.io import CommandError, fail, read_json, write_json
from runtime.schema import validate_json
from runtime.task_lifecycle.branch_store import BranchBindingStore, TaskLifecycleKey
from runtime.task_lifecycle.checkout_acquisition import CheckoutAcquisitionPlan, CheckoutAcquisitionResult, acquire_checkout
from runtime.task_lifecycle.composition import (
    bind_created_session, establish_created_control_state, prepare_creation_inputs,
    creation_context, normalize_creation_inputs, recover_created_control_state, require_current_task_date,
)
from runtime.task_lifecycle.errors import LifecycleContractError
from runtime.task_lifecycle.git_facts import inspect_registered_worktree, inspect_repository, list_worktree_registrations
from runtime.task_lifecycle.resource_ledger import ResourceLedgerStore
from runtime.task_lifecycle.session_adapter import resolve_session
from runtime.worktree_paths import resolve_worktree_paths


PACKAGE = Path(__file__).resolve().parents[1]


def _plan(root: Path, data: dict[str, Any]) -> CheckoutAcquisitionPlan:
    value = data["acquisition"]
    if (data["action"] == "create_task" and value.get("path_source") == "configured"
            and value["route"] == "provision_linked_worktree"
            and value.get("provision_disposition") != "existing_checkout"):
        resolve_worktree_paths(root).target(value["worktree_name"], value["checkout_root"])
    return CheckoutAcquisitionPlan(
        route=value["route"], repository_context=root,
        task_id=data["creation"]["task_id"], task_ref=data["creation"]["task_ref"],
        lifecycle_generation=0, branch_ref=value["branch_ref"],
        expected_status="active", decision_head=value["decision_head"],
        transaction_id=value["transaction_id"], result_id=value["result_id"],
        provision_disposition=value.get("provision_disposition"),
        invocation_checkout=Path(value["invocation_checkout"]).resolve() if "invocation_checkout" in value else None,
        target_path=Path(value["checkout_root"]).resolve() if "checkout_root" in value else None,
        forbidden_branch_refs=(data["creation"]["selected_base_ref"], data["creation"]["delivery_target"]["branch_ref"]),
        task_artifact_expectation="absent",
    )


def _created_result(inputs: Any) -> dict[str, Any]:
    return {
        "exit_id": "created", "task_id": inputs.task_id,
        "task_ref": inputs.task_ref, "lifecycle_generation": 0,
    }


def _recover_acquired(plan: CheckoutAcquisitionPlan) -> CheckoutAcquisitionResult:
    expected = plan.invocation_checkout if plan.route == "adopt_invocation_checkout" else plan.target_path
    repository = inspect_repository(plan.repository_context)
    resolved_expected = Path(expected).resolve() if expected is not None else None
    registrations = list_worktree_registrations(repository) if resolved_expected is not None else ()
    registration = (
        next((row for row in registrations if row.path == resolved_expected), None)
        if resolved_expected is not None
        else None
    )
    if registration is None:
        field = "acquisition.invocation_checkout" if plan.route == "adopt_invocation_checkout" else "acquisition.checkout_root"
        raise LifecycleContractError("creation_result_mismatch", field, "Recover only the reviewed registered checkout path in the same repository.")
    checkout = inspect_registered_worktree(
        repository,
        registration,
        registrations=registrations,
        include_dirty=False,
    )
    if checkout.inspection_error or checkout.branch_ref != plan.request().branch_ref or checkout.head != plan.decision_head:
        raise LifecycleContractError("creation_result_mismatch", "checkout", "Recover only the reviewed branch and decision HEAD.")
    disposition = plan.provision_disposition
    created_branch = plan.route == "provision_linked_worktree" and disposition == "new_branch"
    created_worktree = plan.route == "provision_linked_worktree" and disposition != "existing_checkout"
    return CheckoutAcquisitionResult(
        route=plan.route, action="recovered", checkout=checkout,
        transaction_id=plan.transaction_id, result_id=plan.result_id,
        branch_ownership="guru_owned" if created_branch else "caller_owned",
        worktree_ownership=("not_applicable" if checkout.topology == "primary" else
                            "guru_owned" if created_worktree else "caller_owned"),
        created_branch=created_branch, created_worktree=created_worktree,
    )


def _official_port(checkout: Path) -> Any:
    module_path = PACKAGE.parent / "guru-bind-task-session/runtime/invoke.py"
    spec = importlib.util.spec_from_file_location("guru_creation_session_port", module_path)
    if spec is None or spec.loader is None:
        raise LifecycleContractError("official_session_unavailable", "session", "Install the Fixed Fork session API.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.official_port(checkout)


def invoke(root: Path, data: dict[str, Any]) -> dict[str, Any]:
    validate_json(data, PACKAGE / "schemas/public-input-2.0.schema.json", "input")
    try:
        plan = _plan(root, data)
        if data["action"] == "recover_created_task_result":
            # Recovery must not run the pre-creation uniqueness check or repeat mutation.
            inputs = normalize_creation_inputs(root, data["creation"], plan)
            acquired = _recover_acquired(plan)
            key = TaskLifecycleKey(inputs.task_id, 0)
            binding = BranchBindingStore(inspect_repository(root)).read(key)
            if binding is None:
                raise LifecycleContractError("creation_result_mismatch", "binding", "Recover the completed initial binding.")
            recover_created_control_state(inputs, acquired, expected_result_id=inputs.result_id)
            official = _official_port(acquired.checkout.path)
            current = resolve_session(official, acquired.checkout.path)
            if current.status == "session_resolved":
                if current.lifecycle != key or current.task_ref != inputs.task_ref:
                    return {"exit_id": "blocked", "reason_code": "session_current_task_conflict"}
            elif current.status == "explicit_task_mode" and current.reason_code == "session_record_missing":
                session = bind_created_session(
                    official, inputs, acquired,
                )
                if session.status != "session_bound":
                    return {"exit_id": "blocked", "reason_code": session.reason_code or session.status}
            elif current.status != "explicit_task_mode" or current.reason_code != "context_key_unavailable":
                return {"exit_id": "blocked", "reason_code": current.reason_code or current.status}
        else:
            with creation_context(root, data["creation"], plan) as (inputs, writer):
                def materialize(result: CheckoutAcquisitionResult) -> None:
                    checkout = result.checkout.path
                    key = TaskLifecycleKey(inputs.task_id, 0)
                    repository = inspect_repository(root)
                    branches = BranchBindingStore(repository)
                    resources = ResourceLedgerStore(repository)
                    before_branch = branches.snapshot(key)
                    before_resources = resources.snapshot(key)
                    directory = Path(inputs.task_ref).name
                    task = data["task"]
                    created = False
                    try:
                        require_current_task_date(inputs.task_ref)
                        writer.create(
                            checkout, title=task["title"], description=task["description"],
                            slug=directory[6:], task_id=inputs.task_id, source=inputs.reviewed_source,
                            base_branch=inputs.selected_base_ref.removeprefix("refs/heads/"),
                            schema_version="2.0", no_start=True, date_prefix=directory[:5], scope=task["scope"],
                        )
                        created = True
                        establish_created_control_state(inputs, result)
                    except Exception as exc:
                        try:
                            resources.restore(key, before_resources)
                        finally:
                            branches.restore(before_branch)
                            # A target rejected during native validation belongs to its existing owner.
                            task_path = checkout / inputs.task_ref
                            if (created or getattr(exc, "code", None) == "write_failed") and task_path.is_dir():
                                shutil.rmtree(task_path)
                        raise

                acquired = acquire_checkout(plan, post_acquire=materialize)
            # Session binding follows the durable task/control transaction. A missing
            # context key is an explicit-task result; a session write failure is reported
            # without deleting the task that was already created.
            session = bind_created_session(_official_port(acquired.checkout.path), inputs, acquired)
            if session.status not in {"session_bound", "explicit_task_mode"}:
                return {"exit_id": "blocked", "reason_code": session.reason_code or session.status}
        return _created_result(inputs)
    except LifecycleContractError as exc:
        if exc.code in {"creation_base_stale", "creation_date_stale"}:
            return {"exit_id": "refresh_review", "reason_code": exc.code}
        diagnostic = {}
        if exc.code in {
            "task_identity_already_exists", "invalid_task_identity", "invalid_task_metadata",
            "invalid_task_id", "unsupported_legacy_task", "invalid_lifecycle_generation",
            "invalid_task_ref", "task_not_found", "official_task_store_missing",
            "creation_checkout_stale", "git_fact_unavailable", "official_task_create_failed",
            "primary_anchor_unavailable", "invalid_worktree_name", "invalid_worktree_root",
            "configured_checkout_mismatch", "worktree_config_conflict",
            "creation_base_source_mismatch", "creation_base_object_unavailable",
            "creation_acquisition_mismatch", "creation_repository_mismatch",
            "creation_result_mismatch",
        }:
            diagnostic = {"diagnostic": {"field_path": exc.field_path, "remediation": exc.remediation}}
        if exc.code in {"task_identity_already_exists", "creation_identity_mismatch", "creation_control_state_exists", "creation_result_mismatch", "invalid_task_identity"}:
            return {"exit_id": "invalid_task_state", "reason_code": exc.code, **diagnostic}
        return {"exit_id": "blocked", "reason_code": exc.code, **diagnostic}


def run(package_root: Path, command: dict, argv: list[str]) -> dict[str, Any]:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--root", default=".")
    parser.add_argument("--input", required=True)
    args = parser.parse_args(argv)
    data = read_json(args.input, "input")
    command_id = command.get("id", "invoke-guru-create-task")
    if command_id == "record-task-plan":
        validate_json(data, package_root / "schemas/public-input-2.0.schema.json", "input")
        if data["action"] != "create_task":
            raise CommandError("invalid_arguments", "action", "Record only a fresh task creation plan.")
        try:
            prepare_creation_inputs(Path(args.root).resolve(), data["creation"], _plan(Path(args.root).resolve(), data))
        except LifecycleContractError as exc:
            raise CommandError("stale_identity", exc.field_path, f"{exc.code}: {exc.remediation}", 3) from exc
        return {"status": "ready", "task_id": data["creation"]["task_id"]}
    if command_id in {"check-task-creation-result", "recover-created-task-result"}:
        data = {**data, "action": "recover_created_task_result"}
    elif command_id == "create-task":
        data = {**data, "action": "create_task"}
    output = invoke(Path(args.root).resolve(), data)
    validate_json(output, package_root / "schemas/public-output.schema.json", "stdout")
    return output


def main(argv: list[str]) -> int:
    try:
        output = run(PACKAGE, {}, argv)
        write_json(output)
        return 0
    except LifecycleContractError as exc:
        return fail(CommandError("stale_identity", exc.field_path, exc.remediation, 3))
    except CommandError as exc:
        return fail(exc)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
