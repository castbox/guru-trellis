"""Read the current generation's normal Cleanup targets before or after Finish."""

import argparse
from pathlib import Path

from invoke import git, remote_matches
from runtime.io import CommandError
from runtime.task_lifecycle.branch_store import TaskLifecycleKey
from runtime.task_lifecycle.errors import LifecycleContractError
from runtime.task_lifecycle.git_facts import (
    RepositoryFacts, inspect_registered_worktree, inspect_repository,
    list_local_branch_refs, list_worktree_registrations,
)
from runtime.task_lifecycle.resource_ledger import ResourceLedgerStore


def remote_heads(root: Path, resources) -> dict[tuple[str, str], str]:
    heads = {}
    remotes = {}
    for row in resources:
        if row.kind == "remote_branch":
            ref = row.portable_ref
            remotes.setdefault((ref["remote_name"], ref["repository_ref"]), []).append(row.branch_ref)
    for (name, repo), refs in remotes.items():
        if not remote_matches(root, {"remote_name": name, "repository_ref": repo}):
            raise CommandError("stale_identity", "remote", "Check the registered remote repository.", 3)
        result = git(root, "ls-remote", "--heads", name, *refs, check=False)
        if result.returncode:
            raise CommandError("stale_identity", "remote", "Restore access to the registered remote.", 3)
        for line in result.stdout.splitlines():
            head, branch = line.split()
            heads[name, branch] = head
    return heads


def preview(repository: RepositoryFacts, key: TaskLifecycleKey) -> dict:
    ledger = ResourceLedgerStore(repository).read(key)
    result = {"task_id": key.task_id, "lifecycle_generation": key.lifecycle_generation,
              "ownership": "resource_ownership_missing" if ledger is None else "registered",
              "resources": []}
    if ledger is None:
        return result

    result["finish_result_id"] = ledger.finish_result_id
    resources = [row for row in ledger.resources
                 if row.ownership == "guru_owned" and row.state in {"current", "cleanup_pending"}]
    registrations = list_worktree_registrations(repository)
    branches = dict(list_local_branch_refs(repository))
    remote = remote_heads(repository.context_path, resources)
    for row in resources:
        ref = row.branch_ref
        item = {"kind": row.kind, "ref": ref, "state": row.state,
                "expected_cleanup_head": row.expected_cleanup_head}
        if row.kind == "remote_branch":
            name = row.portable_ref["remote_name"]
            item.update(remote_name=name, repository_ref=row.portable_ref["repository_ref"])
            head = remote.get((name, ref))
        else:
            matches = [entry for entry in registrations if entry.registered_branch_ref == ref]
            if row.kind == "local_branch":
                item["checked_out"] = bool(matches)
                head = branches.get(ref)
            else:
                if len(matches) > 1 or (matches and matches[0] == registrations[0]):
                    raise CommandError("stale_identity", "worktree", "Resolve the linked worktree registration.", 3)
                entry = matches[0] if matches else None
                item.update(checkout_path=str(entry.path) if entry else None, dirty=None)
                head = None
                if entry and entry.path.exists():
                    facts = inspect_registered_worktree(repository, entry, registrations=registrations)
                    if facts.common_dir != repository.common_dir or facts.branch_ref != ref:
                        raise CommandError("stale_identity", "worktree", "Check the registered worktree identity.", 3)
                    head = facts.head
                    item["dirty"] = not facts.clean
        item.update(present=head is not None, live_head=head)
        result["resources"].append(item)
    return result


def run(package_root: Path, command: dict, argv: list[str]) -> dict:
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument("--root", required=True)
    parser.add_argument("--task-id", required=True)
    parser.add_argument("--lifecycle-generation", required=True, type=int)
    try:
        args = parser.parse_args(argv)
        key = TaskLifecycleKey(args.task_id, args.lifecycle_generation)
    except (SystemExit, LifecycleContractError) as exc:
        raise CommandError("invalid_arguments", "arguments", "Provide root, TaskId and nonnegative generation.") from exc
    try:
        return preview(inspect_repository(args.root), key)
    except LifecycleContractError as exc:
        raise CommandError("stale_identity", exc.field_path, exc.remediation, 3) from exc
