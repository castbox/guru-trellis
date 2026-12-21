from __future__ import annotations

import copy
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from runtime.io import CommandError
from runtime.parent_git import ParentGitError, parent_status_records, preserved_worktree_paths, unstaged_preserved
from runtime.task_lifecycle import LifecycleContractError, resolve_active_task_checkout
from runtime.delivery_projection import DeliveryProjection

EXITS = {
    "reconciled", "review_continuity_required", "implementation_required",
    "planning_stale", "scope_confirmation_required", "blocked",
}

POST_REVIEW_PROFILES = {
    "delivery_post_branch_review", "delivery_post_publication", "delivery_finalizer_base_mismatch",
}

PRE_REVIEW_PROFILES = {"delivery_post_plan", "delivery_post_check", "delivery_post_commit"}

def validate_json(instance: Any, schema_path: Path, field_path: str) -> None:
    try:
        from jsonschema import Draft202012Validator
        from referencing import Registry, Resource
        schema = json.loads(schema_path.read_text())
        schema["$id"] = schema_path.as_uri()

        def retrieve(uri: str) -> Resource[Any]:
            target = Path(uri.removeprefix("file://")).resolve()
            schema_root = schema_path.parent.resolve()
            if target.parent != schema_root or not target.is_file() or target.is_symlink():
                raise CommandError("unsafe_path", field_path, "Resolve schema references only inside the package schema directory.")
            return Resource.from_contents(json.loads(target.read_text()))

        registry = Registry(retrieve=retrieve).with_resource(schema_path.as_uri(), Resource.from_contents(schema))
        errors = sorted(Draft202012Validator(schema, registry=registry).iter_errors(instance), key=lambda item: list(item.path))
    except (OSError, json.JSONDecodeError) as exc:
        raise CommandError("runtime_dependency_missing", field_path, "Restore the package schema inventory.") from exc
    if errors:
        suffix = ".".join(str(part) for part in errors[0].path)
        raise CommandError("schema_mismatch", field_path + (f".{suffix}" if suffix else ""), "Repair the value to match the declared schema.")


def parse(parser: Any, argv: list[str]) -> Any:
    try:
        return parser.parse_args(argv)
    except SystemExit as exc:
        raise CommandError("invalid_arguments", "arguments", "Use the exact command help contract.") from exc


def repo_root(value: str | None) -> Path:
    root = Path(value or ".").resolve()
    probe = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if probe.returncode or Path(probe.stdout.strip()).resolve() != root:
        raise CommandError("unsafe_path", "root", "Use the exact Git worktree root.")
    return root


def read_json(repo: Path, package: Path, locator: str, field: str) -> dict[str, Any]:
    raw: str
    if locator == "-":
        raw = sys.stdin.read()
    else:
        path = Path(locator)
        choices = [path] if path.is_absolute() else [repo / path, package / path]
        selected = next((item for item in choices if item.is_file() and not item.is_symlink()), None)
        if selected is None:
            raise CommandError("unsafe_path", field, "Use a regular JSON file below the repository or package.")
        raw = selected.read_text()
    try:
        value = json.loads(raw)
    except (OSError, json.JSONDecodeError) as exc:
        raise CommandError("invalid_json", field, "Provide one JSON object.") from exc
    if not isinstance(value, dict):
        raise CommandError("invalid_json", field, "Provide one JSON object.")
    return value


def git(repo: Path, *args: str, check: bool = True) -> str:
    process = subprocess.run(["git", *args], cwd=repo, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and process.returncode:
        raise CommandError("stale_identity", "repository", process.stderr.strip() or "Refresh current Git identity.", 3)
    return process.stdout.strip()


def resolve_commit(repo: Path, value: str, field: str) -> str:
    process = subprocess.run(["git", "rev-parse", "--verify", f"{value}^{{commit}}"], cwd=repo, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if process.returncode:
        raise CommandError("stale_identity", field, "Use one current unambiguous commit identity.", 3)
    return process.stdout.strip()


def _identity_json(path: Path, field: str) -> dict[str, Any]:
    if not path.is_file() or path.is_symlink():
        raise CommandError("stale_identity", field, "Restore the exact current task runtime identity.", 3)
    try:
        value = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise CommandError("stale_identity", field, "Restore the exact current task runtime identity.", 3) from exc
    if not isinstance(value, dict):
        raise CommandError("stale_identity", field, "Restore the exact current task runtime identity.", 3)
    return value


def task_identity(repo: Path, task_ref: str, *, delivery_key: dict) -> dict:
    try:
        current = resolve_active_task_checkout(repo, task_ref)
        artifact = current.artifact
        projection = DeliveryProjection(repo, artifact.task_ref)
        projection.resolve(delivery_key)
        if (delivery_key["task_id"] != artifact.task_id
                or delivery_key["lifecycle_generation"] != artifact.lifecycle_generation):
            raise CommandError("stale_identity", "delivery_key", "Use the current Task generation and selected Delivery.", 3)
        return {"task_id": artifact.task_id, "task_ref": artifact.task_ref,
                "branch": current.branch_name, "delivery_key": delivery_key}
    except LifecycleContractError as exc:
        raise CommandError("stale_identity", exc.field_path, exc.remediation, 3) from exc


def is_ancestor(repo: Path, older: str, newer: str) -> bool:
    return subprocess.run(["git", "merge-base", "--is-ancestor", older, newer], cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.PIPE).returncode == 0


def merge_base(repo: Path, left: str, right: str) -> str:
    values = [line for line in git(repo, "merge-base", "--all", left, right).splitlines() if line]
    if len(values) != 1:
        raise CommandError(
            "stale_identity",
            "base_pair",
            "Use task and selected-base histories with one unambiguous merge base.",
            3,
        )
    return resolve_commit(repo, values[0], "old_base_head")


def operation_pair(repo: Path, public: dict[str, Any]) -> tuple[str, str, str]:
    task_head = resolve_commit(repo, public["task_head"], "task_head")
    new_base = resolve_commit(repo, public["selected_base_ref"], "selected_base_ref")
    if public["selected_base_ref"] != new_base:
        raise CommandError("stale_identity", "selected_base_ref", "Supply this integration operation's fixed target OID; do not follow a moving ref.", 3)
    if public["profile"] in PRE_REVIEW_PROFILES:
        return task_head, merge_base(repo, task_head, new_base), new_base
    old_base = resolve_commit(repo, public["old_base_head"], "old_base_head")
    declared_new = resolve_commit(repo, public["new_base_head"], "new_base_head")
    if declared_new != new_base:
        raise CommandError("stale_identity", "new_base_head", "Refresh the selected base exactly once.", 3)
    if not is_ancestor(repo, old_base, new_base):
        raise CommandError("stale_identity", "base_pair", "History rewrites require explicit recovery.", 3)
    return task_head, old_base, new_base


def index_tree_digest(repo: Path, *, index_file: Path | None = None) -> str:
    process = subprocess.run(
        ["git", "ls-files", "--stage", "-z"],
        cwd=repo,
        env={**os.environ, "GIT_INDEX_FILE": str(index_file)} if index_file else None,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if process.returncode:
        raise CommandError("stale_identity", "repository.index", "Refresh the exact candidate index.", 3)
    entries: list[tuple[bytes, bytes, bytes]] = []
    blobs: dict[bytes, bytes] = {}
    for entry in process.stdout.split(b"\0"):
        if not entry:
            continue
        metadata, separator, path = entry.partition(b"\t")
        parts = metadata.split()
        if not separator or len(parts) != 3 or parts[2] != b"0":
            raise CommandError(
                "candidate_failed", "repository.index",
                "Resolve the candidate before computing its identity.", 3,
            )
        mode, oid, _ = parts
        entries.append((path, mode, oid))
        if mode != b"160000":
            blobs.setdefault(oid, b"")
    if blobs:
        # Both directions use files: Git finishes before Python reads any output.
        # Only content digests survive parsing, including for repeated blob OIDs.
        with tempfile.TemporaryFile() as requests, tempfile.TemporaryFile() as response:
            for oid in blobs:
                requests.write(oid + b"\n")
            requests.seek(0)
            batch = subprocess.run(
                ["git", "cat-file", "--batch"], cwd=repo, stdin=requests,
                stdout=response, stderr=subprocess.PIPE,
            )
            if batch.returncode:
                raise CommandError(
                    "candidate_failed", "repository.index",
                    batch.stderr.decode("utf-8", "replace").strip()
                    or "Read the exact candidate blob identity.", 3,
                )
            response.seek(0)
            for oid in blobs:
                header = response.readline().split()
                if (len(header) != 3 or header[0] != oid or header[1] != b"blob"
                        or not header[2].isdigit()):
                    raise CommandError(
                        "candidate_failed", "repository.index",
                        "Read the exact candidate blob identity.", 3,
                    )
                remaining = int(header[2])
                content = hashlib.sha256()
                while remaining:
                    chunk = response.read(min(remaining, 1024 * 1024))
                    if not chunk:
                        raise CommandError(
                            "candidate_failed", "repository.index",
                            "Read the complete candidate blob content.", 3,
                        )
                    content.update(chunk)
                    remaining -= len(chunk)
                if response.read(1) != b"\n":
                    raise CommandError(
                        "candidate_failed", "repository.index",
                        "Read the complete candidate blob response.", 3,
                    )
                blobs[oid] = content.hexdigest().encode("ascii")
    result = hashlib.sha256()
    for path, mode, oid in entries:
        if mode == b"160000":
            result.update(path + b"\0" + mode + b"\0" + oid + b"\0")
        else:
            result.update(path + b"\0" + blobs[oid] + b"\0")
    return result.hexdigest()


def committed_tree_digest(
    repo: Path, *, tree_memo: dict[tuple[Path, str], str] | None = None,
) -> str:
    resolved = subprocess.run(
        ["git", "rev-parse", "--verify", "HEAD^{tree}"], cwd=repo,
        text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if resolved.returncode:
        raise CommandError("stale_identity", "repository.tree", "Read the committed reconciliation tree.", 3)
    tree = resolved.stdout.strip()
    key = (repo.resolve(), tree)
    if tree_memo is not None and key in tree_memo:
        return tree_memo[key]
    with tempfile.TemporaryDirectory(prefix="guru-reconcile-tree-") as directory:
        index = Path(directory) / "index"
        loaded = subprocess.run(
            ["git", "read-tree", tree], cwd=repo,
            env={**os.environ, "GIT_INDEX_FILE": str(index)},
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        if loaded.returncode:
            raise CommandError("stale_identity", "repository.tree", "Read the committed reconciliation tree.", 3)
        value = index_tree_digest(repo, index_file=index)
    if tree_memo is not None:
        tree_memo[key] = value
    return value


def parent_changes(repo: Path) -> list[dict]:
    try:
        return parent_status_records(repo)
    except ParentGitError as exc:
        raise CommandError("stale_identity", "worktree", str(exc), 3) from exc


def require_clean_worktree(repo: Path, *, allow_pending: bool = False) -> tuple[set[str], bool]:
    rows = parent_changes(repo)
    preserved = preserved_worktree_paths(repo) if rows else set()
    local = set()
    for row in rows:
        path = row["path"]
        if unstaged_preserved(row["status_text"], path, preserved):
            local.add(path)
        elif path in preserved or row["renamed_from"] in preserved:
            staged = path if path in preserved else row["renamed_from"]
            raise CommandError("stale_identity", "worktree",
                               f"Resolve staged changes to preserved path {staged} before reconciliation.", 3)
    pending = len(rows) > len(local)
    if pending and local:
        raise CommandError("stale_identity", "worktree",
                           "Handle the other local changes first. Preserved files cannot be stashed.", 3)
    if pending and not allow_pending:
        raise CommandError("stale_identity", "worktree", "Use a clean branch-bound task worktree.", 3)
    return local, pending


def digest(value: Any) -> str:
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def validate_public(package: Path, value: dict[str, Any]) -> None:
    validate_json(value, package / "schemas/delivery-public-input-3.0.schema.json", "public_input")


def objective_identity(repo: Path, public: dict[str, Any], *, expected_head: str | None = None) -> tuple[str, str, str]:
    task_identity(repo, public["task_ref"], delivery_key=public["delivery_key"])
    task_head, old_base, new_base = operation_pair(repo, public)
    if task_head != public["task_head"]:
        raise CommandError("stale_identity", "task_head", "Use the full current task commit identity.", 3)
    if resolve_commit(repo, "HEAD", "HEAD") != (expected_head or task_head):
        raise CommandError("stale_identity", "task_head", "Rebuild the pair for current task content.", 3)
    branch_commit = public.get("branch_review_commit")
    if branch_commit and resolve_commit(repo, branch_commit, "branch_review_commit") != branch_commit:
        raise CommandError("stale_identity", "branch_review_commit", "Use the exact existing review commit.", 3)
    return task_head, old_base, new_base


def checkpoint_path(repo: Path, task_ref: str, *, delivery_key: dict) -> Path:
    identity = task_identity(repo, task_ref, delivery_key=delivery_key)
    namespace = f"{identity['task_id']}-{delivery_key['lifecycle_generation']}-{delivery_key['delivery_id']}"
    return repo / ".trellis/.runtime/guru-team/owner-checkpoints" / namespace / "guru-reconcile-task-base" / "base-reconciliation.json"


def validate_result(
    package: Path, repo: Path, result: dict[str, Any],
    public: dict[str, Any] | None = None, *,
    tree_memo: dict[tuple[Path, str], str] | None = None,
) -> None:
    validate_json(result, package / "schemas/delivery-base-reconciliation.schema.json", "owner_result")
    unsigned = {key: copy.deepcopy(value) for key, value in result.items() if key != "facts_sha256"}
    if result["facts_sha256"] != digest(unsigned):
        raise CommandError("stale_identity", "facts_sha256", "Rerecord the current semantic result.", 3)
    if result["semantic_gate"]["typed_exit"] != result["typed_output"]["exit_id"]:
        raise CommandError("schema_mismatch", "typed_output.exit_id", "Match the AI-selected typed exit.")
    expected = public or {
        key: result[key] for key in ("profile", "mode", "task_ref", "delivery_key", "selected_base_ref", "resume_target")
    }
    expected["task_head"] = result["prior_task_head"]
    if result["profile"] in POST_REVIEW_PROFILES:
        expected["old_base_head"] = result["old_base_head"]
        expected["new_base_head"] = result["new_base_head"]
    if "branch_review_commit" in result:
        expected["branch_review_commit"] = result["branch_review_commit"]
    validate_public(package, expected)
    _, old_base, new_base = objective_identity(repo, expected, expected_head=result["task_head"])
    for key in ("profile", "mode", "task_ref", "delivery_key", "selected_base_ref", "resume_target"):
        if result[key] != expected[key]:
            raise CommandError("stale_identity", key, "Use the result for this exact invocation pair.", 3)
    if result["old_base_head"] != old_base or result["new_base_head"] != new_base:
        raise CommandError("stale_identity", "base_pair", "Use the live operation-scoped base pair.", 3)
    if result["prior_task_head"] != expected["task_head"]:
        raise CommandError("stale_identity", "prior_task_head", "Use the result for the exact pre-reconciliation task HEAD.", 3)
    if result.get("branch_review_commit") != expected.get("branch_review_commit"):
        raise CommandError("stale_identity", "branch_review_commit", "Use the result for the exact caller review identity.", 3)
    exit_id = result["typed_output"]["exit_id"]
    receipt = result.get("reconciliation_result")
    committed_reconciliation = (
        exit_id == "review_continuity_required"
        or (exit_id == "reconciled" and result["profile"] in PRE_REVIEW_PROFILES)
    )
    if committed_reconciliation:
        if not receipt:
            raise CommandError("schema_mismatch", "reconciliation_result", "This route requires one current reconciliation result.")
        for key, expected_value in {
            "profile": result["profile"],
            "resume_target": result["resume_target"],
            "prior_task_head": result["prior_task_head"],
            "old_base_head": result["old_base_head"],
            "new_base_head": result["new_base_head"],
            "reconciled_task_head": result["task_head"],
            "candidate_tree_sha256": result["semantic_gate"]["route_payload"]["candidate_tree_sha256"],
        }.items():
            if receipt[key] != expected_value:
                raise CommandError("stale_identity", f"reconciliation_result.{key}", "Use the exact checked reconciliation result.", 3)
        if result["profile"] in POST_REVIEW_PROFILES and receipt.get("branch_review_commit") != result["branch_review_commit"]:
            raise CommandError("stale_identity", "reconciliation_result.branch_review_commit", "Use the exact prior full-review identity.", 3)
        if not is_ancestor(repo, result["prior_task_head"], result["task_head"]):
            raise CommandError("stale_identity", "prior_task_head", "The prior task HEAD must remain an ancestor.", 3)
        if not is_ancestor(repo, result["new_base_head"], result["task_head"]):
            raise CommandError("stale_identity", "new_base_head", "The reviewed new base must remain an ancestor.", 3)
        if result["profile"] in POST_REVIEW_PROFILES and not is_ancestor(repo, result["branch_review_commit"], result["task_head"]):
            raise CommandError("stale_identity", "branch_review_commit", "The prior full-review commit must remain an ancestor.", 3)
        require_clean_worktree(repo, allow_pending=result["profile"] in PRE_REVIEW_PROFILES)
        if committed_tree_digest(repo, tree_memo=tree_memo) != receipt["candidate_tree_sha256"]:
            raise CommandError("stale_identity", "candidate_tree_sha256", "The committed tree must match the reviewed candidate.", 3)
    elif receipt is not None or result["task_head"] != result["prior_task_head"]:
        raise CommandError("schema_mismatch", "reconciliation_result", "Only committed reconciliation routes may consume a reconciliation result.")


def output_for(public: dict[str, Any], gate: dict[str, Any], exit_id: str, *, task_head: str | None = None) -> dict[str, Any]:
    current_task_head = task_head or public["task_head"]
    if exit_id == "reconciled":
        resume_target = (
            "phase2"
            if public["profile"] in {"delivery_post_check", "delivery_post_commit"}
            else public["resume_target"]
        )
        return {"exit_id": exit_id, "task_ref": public["task_ref"], "delivery_key": public["delivery_key"], "task_head": current_task_head, "new_base_head": public["new_base_head"], "resume_target": resume_target}
    if exit_id == "review_continuity_required":
        details = gate["route_payload"]
        if "branch_review_commit" not in public:
            raise CommandError("schema_mismatch", "branch_review_commit", "Continuity requires an existing branch review identity.")
        return {"exit_id": exit_id, "task_ref": public["task_ref"], "delivery_key": public["delivery_key"], "task_head": current_task_head, "old_base_head": public["old_base_head"], "new_base_head": public["new_base_head"], "branch_review_commit": public["branch_review_commit"], "candidate_tree_sha256": details.get("candidate_tree_sha256"), "relevant_paths": details.get("relevant_paths"), "resume_target": public["resume_target"]}
    if exit_id == "implementation_required":
        return {"exit_id": exit_id, "task_ref": public["task_ref"], "delivery_key": public["delivery_key"], "task_head": public["task_head"], "finding_refs": gate["route_payload"].get("finding_refs"), "resume_target": public["resume_target"]}
    if exit_id == "planning_stale":
        return {"exit_id": exit_id, "task_ref": public["task_ref"], "delivery_key": public["delivery_key"], "reason_refs": gate["route_payload"].get("reason_refs")}
    if exit_id == "scope_confirmation_required":
        return {"exit_id": exit_id, "task_ref": public["task_ref"], "delivery_key": public["delivery_key"], "proposal_refs": gate["route_payload"].get("proposal_refs")}
    if exit_id == "blocked":
        return {"exit_id": "blocked"}
    raise CommandError("schema_mismatch", "typed_exit", "Select exactly one declared typed exit.")
