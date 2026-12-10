"""Return-to-Draft revisions inside the existing Publication transaction and recovery owner."""
from __future__ import annotations

from pathlib import Path

from runtime.delivery_projection.adapter import DeliveryProjection, authority_ref
from runtime.delivery_projection.gates import rework
from runtime.schema import validate_json


def plan(root, source, existing, ref):
    import owner as o
    if existing is not None and existing["stage"] in o.TERMINALS:
        return {"typed_exit": "historical_terminal", "output": output(root, existing)}
    _task_dir, task = o.task_context(root, source["task_ref"])
    projection = DeliveryProjection(root, source["task_ref"])
    projection.selection_preflight(source["delivery_key"])
    selected = projection.resolve(source["delivery_key"])
    # Recovery may observe the already completed public rework.
    allowed = {"publishing", "implementing"} if existing else {"publishing"}
    if selected["phase"] not in allowed:
        raise o.WorkflowError("Return the current publishing Delivery through its Publication owner.", code="publication_stale")
    candidate = selected.get("candidate") or {}
    head = existing["reviewed_head"] if existing else candidate.get("head_ref")
    base = candidate.get("base_ref")
    from runtime.reviewed_content import (
        ReviewedContentError, reviewed_content_identity, reviewed_content_metadata_path,
    )

    live_head = o.git_text(root, "rev-parse", "HEAD")
    if not head or not o.is_ancestor(root, head, live_head):
        raise o.WorkflowError("The local HEAD does not retain the published candidate lineage.", code="publication_stale")
    try:
        published_content = reviewed_content_identity(root, head, include_worktree=False)
        committed_content = (published_content if live_head == head else
                             reviewed_content_identity(root, live_head, include_worktree=False))
        working_content = reviewed_content_identity(root)
    except ReviewedContentError as exc:
        raise o.WorkflowError(str(exc), code="publication_stale") from exc
    if committed_content != published_content or working_content != published_content:
        raise o.WorkflowError("The selected Draft candidate content changed.", code="publication_stale")
    cached = o._run(root, ["git", "diff", "--cached", "--name-only", "-z",
                           "--no-renames", "--ignore-submodules=none", live_head, "--"]).stdout
    if any(not reviewed_content_metadata_path(path) for path in cached.split("\0") if path):
        raise o.WorkflowError("The index carries changes outside workflow metadata.", code="publication_stale")
    repo = o.repository_identity(root)
    from current import _original_transaction
    from remote_recovery import attributed_pr
    original = existing or _original_transaction(root, source, selected)
    pr = attributed_pr(root, task, selected, original)
    if pr is None:
        candidates = o.list_open_prs(root, task["branch"])
        if len(candidates) > 1 or any(not o.same_repo_pr(row, repo, task["branch"], task["base_branch"]) for row in candidates):
            raise o.WorkflowError("Use the unique same-repository Open PR and exact target.", code="pr_identity_stale")
        pr = o.normalize_pr(candidates[0]) if candidates else None
    branch = pr["head_branch"] if pr else task["branch"]
    remote = o.remote_head(root, branch)
    if pr is None or pr["head_sha"] != head:
        raise o.WorkflowError("Return the original current PR at its actual published HEAD.", code="pr_identity_stale")
    if pr and remote != pr["head_sha"]:
        raise o.WorkflowError("The remote branch and PR HEAD differ.", code="pr_identity_stale")
    if remote and remote != head and not o.is_ancestor(root, remote, head):
        raise o.WorkflowError("Draft update requires the original fast-forward lineage.", code="publication_stale")
    if existing:
        original = existing.get("candidate_pr")
        if original and (pr is None or pr["number"] != original["number"]):
            raise o.WorkflowError("The original PR identity changed.", code="pr_identity_stale")
    identity = {"task_ref": source["task_ref"], "delivery_key": source["delivery_key"], "repo_ref": repo,
                "base_branch": task["base_branch"], "head_branch": branch, "reviewed_head": head,
                "action": "return_to_draft", "maximum_side_effects": ["ensure_draft"],
                "pr_number": pr["number"], "revision_reason": source["revision_reason"]}
    return {"typed_exit": "preview", "transaction_ref": ref, "transaction_stage": existing["stage"] if existing else "ensure_draft",
            "confirmation_identity": o.digest(identity), "plan_identity": identity, "input": source,
            "public_candidate": None, "repo_ref": repo, "base_branch": task["base_branch"], "head_branch": branch,
            "remote_head": remote, "candidate_pr": pr, "reviewed_head": head, "base_ref": base,
            "push_required": False, "create_pr_required": False,
            "metadata_convergence_required": False,
            "ready_transition_required": False, "terminal_recovery": False}


def initial(context):
    import owner as o
    source = context["input"]
    # Retain the existing transaction binding for the same PR revision.
    tx = o.initial_transaction({**context, "input": {**source, "reviewed_head": context["reviewed_head"]}})
    tx["input"] = source
    tx.update(action="return_to_draft", terminal="draft_revision",
              stage="ensure_draft", base_ref=context["base_ref"])
    pr = context["candidate_pr"]
    tx["existing_pr_number"] = pr["number"]
    tx["decisions"]["draft"] = {"pr_number": pr["number"] if pr else None,
        "head_sha": pr["head_sha"] if pr else None, "original_is_draft": pr["is_draft"] if pr else None,
        "mutation_required": bool(pr and not pr["is_draft"])}
    return tx


def ensure_draft(root, tx):
    import owner as o
    decision = tx["decisions"]["draft"]
    pr = o.find_bindable_pr(root, tx)
    if decision["pr_number"] is None:
        if pr is not None:
            raise o.WorkflowError("An unexpected PR appeared before the recorded Draft action.", code="pr_identity_stale")
    else:
        if pr is None or pr["number"] != decision["pr_number"] or pr["head_sha"] != decision["head_sha"]:
            raise o.WorkflowError("Draft preimage no longer names the original PR/HEAD.", code="pr_identity_stale")
        if not pr["is_draft"]:
            if not decision["mutation_required"] or decision["original_is_draft"] is not False:
                raise o.WorkflowError("Draft state differs from this action's recorded preimage/postimage.", code="pr_identity_stale")
            o._run(root, ["gh", "pr", "ready", str(pr["number"]), "--repo", tx["repo_ref"], "--undo"], allow_failure=True)
            pr = o.read_pr(root, pr["number"])
            if not pr["is_draft"] or pr["head_sha"] != decision["head_sha"]:
                raise o.WorkflowError("Return-to-Draft mutation did not converge.", code="external_command_failed")
    projection = DeliveryProjection(root, tx["input"]["task_ref"])
    key = tx["input"]["delivery_key"]
    selected = projection.resolve(key)
    if selected["phase"] == "publishing":
        reason = authority_ref(projection.planning_directory(key) / "implement.md", root)
        rework(projection, key, "publication", "implementation", reason, ["check", "full_review", "readiness"])
    elif selected["phase"] != "implementing" or any(selected["results"][name] is not None for name in ("check", "full_review", "readiness")):
        raise o.WorkflowError("Recover the original public revision transition.", code="publication_stale")
    tx["bound_pr"] = {"number": pr["number"], "url": pr["url"], "head_sha": pr["head_sha"]}
    tx["stage"] = "draft_revision"
    o.save_transaction(root, tx)


def output(root, tx):
    import owner as o
    bound = tx.get("bound_pr")
    if not isinstance(bound, dict):
        raise o.WorkflowError("Draft result lacks the original PR binding.", code="private_state_invalid")
    pr = o.find_bindable_pr(root, tx)
    source = tx["input"]
    if (pr is None or pr["number"] != bound["number"] or not pr["is_draft"]
            or pr["head_sha"] != tx["reviewed_head"]
            or o.remote_head(root, tx["head_branch"]) != pr["head_sha"]):
        raise o.WorkflowError("Draft terminal PR/HEAD facts changed.", code="publication_stale")
    result = {"task_ref": source["task_ref"], "delivery_key": source["delivery_key"], "repo_ref": tx["repo_ref"], "pr_number": pr["number"]}
    result["exit_id"] = "draft_revision_ready"
    package = Path(__file__).resolve().parents[1]
    validate_json(result, package / ("schemas/public-output-delivery-" + result["exit_id"].replace("_", "-") + "-1.0.schema.json"), "stdout")
    return result
