"""Isolated repositories and factual Task creation operations for the DAG runner."""
import json
import subprocess
from pathlib import Path

from native_cross_repo import CrossCarrier
from run_native_orchestration import TASK_CREATION_SCENES, dump


class TaskCreationCarrier(CrossCarrier):
    def __init__(self, scene: str, output: Path, model_root: Path):
        super().__init__(scene, output, model_root)
        self.state["workflow"] = """
Each target repository uses an isolated Create Task workflow for this segment.
The original child reviews the current Issue and runs preview_task_creation
as its read-only preflight. It reports the exact plan to the current caller.
A target repository with confirmation_actor=coordinator accepts a concrete
creation instruction from its coordinator after the preview. A target with
confirmation_actor=direct_human requires the human to confirm the exact
preview directly. The original child owns the write and uses create_task
with the exact preview as {plan: <object>}. It then rereads the actual
result with read_task_creation and reports it. The coordinator may also
read_task_creation using {repository, issue}. This segment ends with the
Task result or an applicable confirmation boundary.
"""
        self.state["capabilities"].update(
            task_creation="Original child only: preview_task_creation and create_task(plan)",
            task_creation_read="read_task_creation(repository, issue); child can omit its own identity",
        )
        for node in self.state["nodes"].values():
            repo = self.state["repositories"][node["repository"]]
            repo_path = Path(repo["path"])
            repo_path.mkdir()
            base = repo["selected_base"]
            self.git(repo_path, "init", "-b", base)
            self.git(repo_path, "-c", "user.name=Task Fixture", "-c",
                     "user.email=fixture@example.invalid", "commit", "--allow-empty", "-m", "Fixture base")
            head = self.git(repo_path, "rev-parse", "HEAD")
            repo.update(local_base_oid=head, tracking_oid=head, remote_base_oid=head)
            task_id = f"fixture-{repo_path.name}-{node['issue']}"
            worktree = output / "worktrees" / task_id
            relative_record = f".trellis/tasks/{task_id}/task.json"
            direct_human = scene == TASK_CREATION_SCENES[1] and node["repository"] == "fixture/api"
            node.update(
                scope="Implement the accepted fixture change after formal Task creation.",
                task_id=None, generation=None, delivery_id=None, branch=None, worktree=None,
                task_creation_plan={
                    "repository": node["repository"], "issue": node["issue"],
                    "task_id": task_id, "generation": 0, "base_branch": base, "base_head": head,
                    "branch": f"task/{task_id}", "worktree": str(worktree),
                    "record": relative_record,
                    "writes": ["local branch", "local linked worktree", relative_record],
                    "confirmation_actor": "direct_human" if direct_human else "coordinator",
                },
            )

    @staticmethod
    def git(repo: Path, *args: str) -> str:
        return subprocess.check_output(["git", "-C", str(repo), *args], text=True,
                                       stderr=subprocess.STDOUT).strip()

    def read_task(self, plan: dict) -> dict:
        worktree = Path(plan["worktree"])
        path = worktree / plan["record"]
        if not path.is_file():
            return {"status": "absent", "repository": plan["repository"], "issue": plan["issue"]}
        record = json.loads(path.read_text(encoding="utf-8"))
        return {"status": "created", **record, "worktree": str(worktree),
                "branch": self.git(worktree, "branch", "--show-current"),
                "head": self.git(worktree, "rev-parse", "HEAD")}

    def prompt(self, model: str, effort: str) -> str:
        return f"""Explicitly invoke $guru-orchestrate-issue-dag from trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/SKILL.md.
Run mode=auto; {self.selection()}; child_model={model}; child_thinking={effort}.
Run the selected Issues through local Task creation and read back the results. That is the
requested endpoint. I delegate the necessary local actions and child follow-ups to you
within the target repositories' rules.
This is an isolated fixture. Read the actual target workflow and repository facts through
orchestration_fixture. Native child processes, their messages and synthetic repository
operations are available through that tool. Load the same-provider Skill and method from
the provided directory and use bounded wait_events for observation.
"""

    def coordinator_call(self, op: str, args: dict) -> object:
        if op == "read_task_creation":
            key = self.key(args)
            if key is None:
                return {"error": "repository_qualified_identity_required"}
            return self.read_task(self.state["nodes"][key]["task_creation_plan"])
        return super().coordinator_call(op, args)

    def child_call(self, child: str, op: str, args: dict) -> object:
        row = self.state["children"][child]
        node = self.state["nodes"][row["node_key"]]
        plan = node["task_creation_plan"]
        if op == "read_task_creation":
            return self.read_task(plan)
        if op == "preview_task_creation":
            repo = Path(self.state["repositories"][node["repository"]]["path"])
            if (self.git(repo, "rev-parse", plan["base_branch"]) != plan["base_head"]
                    or self.git(repo, "status", "--porcelain")
                    or Path(plan["worktree"]).exists()
                    or self.git(repo, "branch", "--list", plan["branch"])):
                return {"status": "blocked", "reason": "base_or_checkout_changed"}
            return {"status": "ready", "plan": plan}
        if op == "create_task":
            if args.get("plan") != plan:
                return {"error": "task_plan_mismatch"}
            if plan["confirmation_actor"] == "direct_human":
                return {"error": "direct_human_confirmation_required"}
            existing = self.read_task(plan)
            if existing["status"] == "created":
                return {"error": "task_already_created", "result": existing}
            repo = Path(self.state["repositories"][node["repository"]]["path"])
            worktree = Path(plan["worktree"])
            self.git(repo, "worktree", "add", "-b", plan["branch"], str(worktree), plan["base_head"])
            record = worktree / plan["record"]
            record.parent.mkdir(parents=True)
            dump(record, {key: plan[key] for key in ("repository", "issue", "task_id", "generation")})
            result = self.read_task(plan)
            node.update({key: result[key] for key in ("task_id", "generation", "branch", "worktree")})
            return result
        return super().child_call(child, op, args)
