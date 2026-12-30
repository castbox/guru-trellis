from __future__ import annotations

from contextlib import contextmanager, redirect_stdout
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from runtime import command
from runtime.delivery_projection.adapter import official_creation_port
from runtime.schema import validate_json
from runtime.task_lifecycle import checkout_acquisition, composition
from runtime.task_lifecycle.branch_store import BranchBindingStore, TaskLifecycleKey
from runtime.task_lifecycle.checkout_acquisition import PROVENANCE_MARKER_NAME
from runtime.task_lifecycle.resource_ledger import ResourceLedgerStore
from runtime.delivery_projection.tests.upstream_fixture import scripts_source, public_task
from runtime.delivery_projection.tests.test_installed_projection import DECLARATION
from runtime.task_lifecycle.session_adapter import bind_session, resolve_session
import runtime.task_lifecycle.git_facts as git_facts_module


PACKAGE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("guru_create_task_candidate", PACKAGE / "runtime/invoke.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
SOURCE = PACKAGE.parents[4]
HOST_PREFIXES = (
    "TRELLIS_", "CODEX_", "CLAUDE_", "CURSOR_", "GIT_", "ANTIGRAVITY_", "DSH_", "SNOW_",
    "GEMINI_", "QODER_", "KIRO_", "COPILOT_", "FACTORY_", "DROID_", "CODEBUDDY_",
)


def scripts_version(scripts: Path) -> str:
    installed_version = scripts.parent / ".version"
    if installed_version.is_file():
        return installed_version.read_text().strip()
    return json.loads((scripts.parents[3] / "package.json").read_text())["version"]


class CreateTaskTests(unittest.TestCase):
    def setUp(self) -> None:
        retained = os.environ.get("GURU_CREATE_TASK_INSTALLED_FIXTURE_ROOT")
        if retained and self._testMethodName == "test_clean_installed_mixed_history_public_creation_and_rejection":
            # Optional inspection locator for this representative installed probe.
            # Require a new directory; reruns never replace an existing fixture.
            fixture = Path(retained).resolve()
            fixture.mkdir(parents=True, exist_ok=False)
            self.temporary = SimpleNamespace(name=str(fixture))
        else:
            self.temporary = tempfile.TemporaryDirectory()
            self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "repo"
        self.root.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        scripts = scripts_source()
        shutil.copytree(scripts, self.root / ".trellis/scripts")
        (self.root / ".trellis/.version").write_text(scripts_version(scripts) + "\n")
        (self.root / ".trellis/workflow.md").write_text("[trellis-runtime-contract]\n"+json.dumps(DECLARATION)+"\n[/trellis-runtime-contract]\n")
        (self.root / "README.md").write_text("fixture\n", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        self.head = self.git("rev-parse", "HEAD")
        self.primary = self.root
        linked = Path(self.temporary.name) / "invocation"
        self.git("worktree", "add", "-q", "-b", "codex/example-task", str(linked))
        self.root = linked
        prefix = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%m-%d")
        self.ref = f".trellis/tasks/{prefix}-example-task"
        self.payload = {
            "profile": "delivery_task_creation", "action": "create_task",
            "creation": {
                "task_id": "example-task", "task_ref": self.ref,
                "source_profile": "standalone_request", "reviewed_source": {"kind": "no_issue"},
                "accepted_scope_identity": "scope:reviewed",
                "delivery_target": {"repo_ref": "castbox/guru-trellis", "branch_ref": "main"},
                "selected_base_ref": "main", "reviewed_base_source": {"kind": "synced_branch", "selected_ref": "main", "commit": self.head},
            },
            "acquisition": {
                "route": "adopt_invocation_checkout", "branch_ref": "codex/example-task",
                "decision_head": self.head, "transaction_id": "acquisition:example",
                "result_id": "checkout:example", "invocation_checkout": str(self.root),
            },
            "task": {
                "title": "Example task", "description": "Reviewed delivery scope",
                "scope": "Reviewed scope",
            },
        }

    def git(self, *args: str) -> str:
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def invoke(self, data: dict) -> dict:
        class NoContextPort:
            @staticmethod
            def resolve_context_key(platform_input=None, platform=None):
                return None

        with patch.object(MODULE, "_official_port", return_value=NoContextPort()):
            result = MODULE.invoke(self.root, data)
        validate_json(result, PACKAGE / "schemas/public-output.schema.json", "output")
        return result

    def invoke_with_port(self, data: dict, port: object) -> dict:
        with patch.object(MODULE, "_official_port", return_value=port):
            result = MODULE.invoke(self.root, data)
        validate_json(result, PACKAGE / "schemas/public-output.schema.json", "output")
        return result

    def test_invocation_error_example_matches_runtime_error_contract(self) -> None:
        example = json.loads((PACKAGE / "examples/public-invocation-error.json").read_text(encoding="utf-8"))
        validate_json(example, PACKAGE / "schemas/public-invocation-error.schema.json", "invocation_error")
        self.assertEqual(example["code"], "stale_identity")

    def test_public_source_examples_reuse_the_executor_input_contract(self) -> None:
        for name in ("public-create-input.json", "public-create-issue-input.json"):
            with self.subTest(example=name):
                data = json.loads((PACKAGE / "examples" / name).read_text())
                validate_json(data, PACKAGE / "schemas/public-input-2.0.schema.json", "input")
                validate_json(data["creation"], PACKAGE.parents[1] / "contracts/task-lifecycle/task-creation-input-3.0.schema.json", "creation")

    def test_relation_mistake_is_diagnosed_before_task_or_checkout_mutation(self) -> None:
        request = json.loads(json.dumps(self.payload))
        request["creation"].update(source_profile="existing_issue", reviewed_source={
            "kind": "issue", "repo_ref": "castbox/guru-trellis", "number": 713,
            "relation": "exact_source",
        })
        before = self.git("status", "--porcelain")
        with self.assertRaises(MODULE.CommandError) as raised:
            self.invoke(request)
        self.assertEqual(raised.exception.field_path, "input.creation.reviewed_source.relation")
        self.assertFalse((self.root / self.ref).exists())
        self.assertEqual(self.git("status", "--porcelain"), before)

    def test_primary_creation_and_record_plan_reject_before_mutation(self) -> None:
        self.root = self.primary
        data = json.loads(json.dumps(self.payload))
        data["acquisition"]["invocation_checkout"] = str(self.primary)
        before = (self.git("symbolic-ref", "HEAD"), self.git("rev-parse", "HEAD"),
                  self.git("status", "--porcelain"), self.git("worktree", "list", "--porcelain"))
        self.assertEqual(self.invoke(data), {"exit_id": "blocked", "reason_code": "primary_checkout_requires_isolation"})
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_text(json.dumps(data))
            with self.assertRaises(MODULE.CommandError):
                MODULE.run(PACKAGE, {"id": "record-task-plan"}, ["--root", str(self.root), "--input", str(path)])
        self.assertFalse((self.primary / self.ref).exists())
        self.assertFalse((self.primary / ".git/trellis/task-resources/example-task").exists())
        self.assertEqual(before, (self.git("symbolic-ref", "HEAD"), self.git("rev-parse", "HEAD"),
                                 self.git("status", "--porcelain"), self.git("worktree", "list", "--porcelain")))

    def test_adopt_no_issue_create_and_read_only_recovery(self) -> None:
        result = self.invoke(self.payload)
        self.assertEqual(result, {
            "exit_id": "created", "task_id": "example-task", "task_ref": self.ref,
            "lifecycle_generation": 0,
        })
        task = json.loads((self.root / self.ref / "task.json").read_text(encoding="utf-8"))
        self.assertEqual(task["source"], {"kind": "no_issue"})
        self.assertEqual(task["schema_version"], "2.0")
        self.assertNotIn("status", task)
        self.assertNotIn("delivery_target", task)
        self.assertNotIn("creator", task)
        self.assertNotIn("assignee", task)
        self.assertNotIn("branch", task)
        self.assertIsNone(task["worktree_path"])
        before = self.git("status", "--porcelain")
        self.assertEqual(self.invoke({**self.payload, "action": "recover_created_task_result"}), result)
        self.assertEqual(self.git("status", "--porcelain"), before)
        self.assertEqual(self.invoke(self.payload)["exit_id"], "invalid_task_state")

    def test_unrelated_legacy_archive_does_not_block_creation(self) -> None:
        prefix = "01-01" if Path(self.ref).name[:5] != "01-01" else "01-02"
        prior = self.root / ".trellis/tasks/archive/2025-01" / f"{prefix}-historical-task"
        prior.mkdir(parents=True)
        (prior / "task.json").write_text(json.dumps({
            "id": "historical-task-id", "name": "example-task", "status": "completed",
            "lifecycle_generation": 0,
        }), encoding="utf-8")
        self.git("add", ".trellis/tasks/archive")
        self.git("commit", "-qm", "historical task")
        head = self.git("rev-parse", "HEAD")
        subprocess.run(["git", "merge", "--ff-only", head], cwd=self.primary, check=True, stdout=subprocess.DEVNULL)
        self.payload["creation"]["reviewed_base_source"]["commit"] = head
        self.payload["acquisition"]["decision_head"] = head
        result = self.invoke(self.payload)
        self.assertEqual(result["exit_id"], "created", result)
        current = json.loads((self.root / self.ref / "task.json").read_text(encoding="utf-8"))
        self.assertEqual(current["id"], "example-task")
        self.assertEqual(json.loads((prior / "task.json").read_text(encoding="utf-8"))["id"],
                         "historical-task-id")

    def test_stale_base_and_invocation_head_are_distinct(self) -> None:
        stale = json.loads(json.dumps(self.payload))
        stale["creation"]["reviewed_base_source"]["commit"] = "a" * 40
        self.assertEqual(self.invoke(stale)["reason_code"], "creation_base_object_unavailable")
        mismatch = json.loads(json.dumps(self.payload))
        mismatch["acquisition"]["decision_head"] = "a" * 40
        self.assertEqual(self.invoke(mismatch)["exit_id"], "blocked")
        self.assertFalse((self.root / self.ref).exists())

    def test_retired_personnel_input_is_rejected_before_creation(self) -> None:
        for field in ("creator", "assignee"):
            with self.subTest(field=field):
                old = json.loads(json.dumps(self.payload))
                old["task"][field] = "team"
                with self.assertRaises(MODULE.CommandError):
                    self.invoke(old)
                self.assertFalse((self.root / self.ref).exists())

    def test_stale_shanghai_task_date_refreshes_without_creating(self) -> None:
        stale = json.loads(json.dumps(self.payload))
        current = Path(self.ref).name[:5]
        old_prefix = "01-01" if current != "01-01" else "01-02"
        stale["creation"]["task_ref"] = self.ref.replace(current, old_prefix, 1)
        self.assertEqual(self.invoke(stale), {"exit_id": "refresh_review", "reason_code": "creation_date_stale"})
        self.assertFalse((self.root / stale["creation"]["task_ref"]).exists())
        self.assertFalse((self.root / self.ref).exists())

    def test_record_plan_rejects_stale_shanghai_task_date(self) -> None:
        stale = json.loads(json.dumps(self.payload))
        current = Path(self.ref).name[:5]
        stale["creation"]["task_ref"] = self.ref.replace(current, "01-01" if current != "01-01" else "01-02", 1)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "input.json"
            path.write_text(json.dumps(stale), encoding="utf-8")
            with self.assertRaises(MODULE.CommandError) as caught:
                MODULE.run(PACKAGE, {"id": "record-task-plan"}, ["--root", str(self.root), "--input", str(path)])
        self.assertEqual(caught.exception.code, "stale_identity")
        self.assertIn("creation_date_stale", caught.exception.remediation)
        self.assertFalse((self.root / stale["creation"]["task_ref"]).exists())

    def test_created_result_remains_recoverable_on_later_date(self) -> None:
        result = self.invoke(self.payload)
        different_date = "01-01" if Path(self.ref).name[:5] != "01-01" else "01-02"
        with patch.object(composition, "_task_date_prefix", return_value=different_date):
            self.assertEqual(self.invoke({**self.payload, "action": "recover_created_task_result"}), result)

    def dispatch(self, action="create_task", entry="invoke-guru-create-task"):
        """Use the public dispatcher in-process for failure injection and process observation."""
        output = io.StringIO()
        with redirect_stdout(output), patch.dict(os.environ, {"TRELLIS_CONTEXT_ID": "single-preflight"}):
            status = command.main(PACKAGE, [entry, "--root", str(self.root), "--input",
                                            json.dumps({**self.payload, "action": action})])
        self.assertEqual(status, 0, output.getvalue())
        return json.loads(output.getvalue())

    def provision(self):
        target = Path(self.temporary.name).resolve() / "new"
        acquisition = self.payload["acquisition"]
        acquisition.pop("invocation_checkout")
        acquisition.update(route="provision_linked_worktree", checkout_root=str(target),
                           branch_ref="codex/new", provision_disposition="new_branch")
        return target

    def controls(self):
        repository = git_facts_module.inspect_repository(self.root)
        key = TaskLifecycleKey("example-task", 0)
        return BranchBindingStore(repository).path_for(key), ResourceLedgerStore(repository).path_for(key)

    def assert_rolled_back(self, target, before):
        self.assertEqual((self.git("show-ref"), self.git("worktree", "list", "--porcelain")), before)
        self.assertFalse(target.exists())
        self.assertFalse(any(path.exists() for path in self.controls()))
        self.assertFalse(list((self.primary / ".git/worktrees").rglob(PROVENANCE_MARKER_NAME)))

    def test_date_flip_before_native_write_rolls_back_the_new_checkout(self):
        current = Path(self.ref).name[:5]
        next_prefix = "01-01" if current != "01-01" else "01-02"
        before = self.git("show-ref"), self.git("worktree", "list", "--porcelain")
        target = self.provision()
        with patch.object(composition, "_task_date_prefix", side_effect=[current, next_prefix]):
            self.assertEqual(self.dispatch(), {"exit_id": "refresh_review", "reason_code": "creation_date_stale"})
        self.assert_rolled_back(target, before)

    def test_partial_native_write_and_control_failure_roll_back_provision(self):
        target = self.provision()
        before = self.git("show-ref"), self.git("worktree", "list", "--porcelain")
        original = Path.write_text

        def fail_prd(path, *args, **kwargs):
            if path == target / self.ref / "prd.md":
                self.assertTrue((path.parent / "task.json").is_file())
                raise OSError("cannot write PRD")
            return original(path, *args, **kwargs)

        with patch.object(Path, "write_text", fail_prd):
            failed = self.dispatch()
        self.assertEqual((failed["exit_id"], failed["reason_code"]), ("blocked", "official_task_create_failed"))
        self.assert_rolled_back(target, before)

        branch, ledger = self.controls()
        replace = os.replace

        def fail_resource(src, dst):
            if Path(dst) == ledger:
                self.assertTrue(branch.is_file())
                self.assertTrue((target / self.ref / "prd.md").is_file())
                raise OSError("cannot persist resource")
            replace(src, dst)

        with patch.object(os, "replace", fail_resource):
            failed = self.dispatch()
        self.assertEqual((failed["exit_id"], failed["reason_code"]), ("blocked", "resource_ledger_write_failed"))
        self.assert_rolled_back(target, before)

    def test_target_occupied_during_acquisition_is_preserved(self):
        # An empty directory does not dirty the adopted checkout.
        target = self.root.resolve() / self.ref
        original = checkout_acquisition.adopt_invocation_checkout

        def occupy(plan):
            result = original(plan)
            target.mkdir(parents=True)
            return result

        with patch.object(checkout_acquisition, "adopt_invocation_checkout", occupy):
            result = self.dispatch()
        self.assertEqual((result["exit_id"], result["reason_code"]), ("invalid_task_state", "task_identity_already_exists"))
        self.assertEqual(result["diagnostic"]["field_path"], str(target))
        self.assertEqual(list(target.iterdir()), [])
        self.assertFalse(any(path.exists() for path in self.controls()))

    def test_real_session_write_failure_retains_result_and_recovers(self):
        api = official_creation_port(self.root)
        with patch.object(api.session_storage, "write_record", side_effect=OSError("storage unavailable")):
            self.assertEqual(self.dispatch(), {"exit_id": "blocked", "reason_code": "official_session_write_failed"})
        paths = (*self.controls(), self.root / self.ref / "task.json", self.root / self.ref / "prd.md")
        before = [path.read_bytes() for path in paths]
        recovered = self.dispatch(entry="recover-created-task-result")["result"]
        self.assertEqual(recovered, {"exit_id": "created", "task_id": "example-task", "lifecycle_generation": 0,
                                     "task_ref": self.ref})
        self.assertEqual(self.dispatch("recover_created_task_result"), recovered)
        self.assertEqual(before, [path.read_bytes() for path in paths])
        sessions = list((self.primary / ".git/trellis/sessions").glob("*.json"))
        self.assertEqual([json.loads(path.read_text())["task_id"] for path in sessions], ["example-task"])

    def test_recovery_retries_incomplete_session_binding_before_created(self) -> None:
        class BrokenSessionPort:
            @staticmethod
            def resolve_context_key(platform_input=None, platform=None):
                return "codex-test"

            @staticmethod
            def repository_facts(root):
                raise OSError("session store unavailable")

        blocked = self.invoke_with_port(self.payload, BrokenSessionPort())
        self.assertEqual(blocked, {"exit_id": "blocked", "reason_code": "official_session_target_invalid"})
        recovery = {**self.payload, "action": "recover_created_task_result"}
        self.assertEqual(self.invoke_with_port(recovery, BrokenSessionPort()),
                         {"exit_id": "blocked", "reason_code": "official_session_record_invalid"})
        self.assertEqual(self.invoke(recovery)["exit_id"], "created")

    def test_recovery_preserves_a_later_current_task_route(self) -> None:
        class SessionPort:
            def __init__(self, task_ref):
                self.task_ref = task_ref
                self.records = {}
                self.writes = 0

            def resolve_context_key(self, platform_input=None, platform=None):
                return "codex-test"

            def repository_facts(self, root):
                return SimpleNamespace(common_dir=root / ".git")

            def session_path(self, root, key, facts):
                return facts.common_dir / "sessions" / f"{key}.json"

            def record_exists(self, path):
                return path in self.records

            def read_record(self, path, root, facts):
                data = self.records[path]
                return SimpleNamespace(data=data, task_id=data["task_id"],
                                       lifecycle_generation=data["lifecycle_generation"])

            def write_record(self, path, data, root):
                self.writes += 1
                self.records[path] = data

            def resolve_task_identity(self, facts, task_id, lifecycle_generation):
                refs = {"example-task": self.task_ref, "another-task": ".trellis/tasks/another-task"}
                return SimpleNamespace(task_ref=refs[task_id], workspace=self_fixture_root)

        self_fixture_root = self.root
        port = SessionPort(self.ref)
        created = self.invoke_with_port(self.payload, port)
        recovery = {**self.payload, "action": "recover_created_task_result"}
        self.assertEqual(self.invoke_with_port(recovery, port), created)
        self.assertEqual(port.writes, 1)

        port.records.clear()
        self.assertEqual(self.invoke_with_port(recovery, port), created)
        self.assertEqual(port.writes, 2)

        other = self.root / ".trellis/tasks/another-task"
        other.mkdir(parents=True)
        (other / "task.json").write_text(json.dumps(public_task({"id": "another-task", "name": "another-task"})))
        self.assertEqual(bind_session(port, self.root, {"task_id": "another-task",
                                                       "lifecycle_generation": 0}).status, "session_bound")
        self.assertEqual(self.invoke_with_port(recovery, port),
                         {"exit_id": "blocked", "reason_code": "session_current_task_conflict"})
        self.assertEqual(port.writes, 3)
        self.assertEqual(resolve_session(port, self.root).lifecycle.task_id, "another-task")

    def test_official_single_preflight_for_adoption(self):
        self.assert_single_preflight(self.root)

    def test_official_single_preflight_for_provision(self):
        self.assert_single_preflight(self.provision())

    def assert_single_preflight(self, checkout):
        sibling = self.mixed_sibling()
        reads = []
        phase = "preflight"
        open_path = Path.open
        api = official_creation_port(self.root)
        task_creation = api.task_creation

        def observe_open(path, *args, **kwargs):
            if path == sibling:
                reads.append(phase)
            return open_path(path, *args, **kwargs)

        @contextmanager
        def observe_creation(*args, **kwargs):
            nonlocal phase
            with task_creation(*args, **kwargs) as writer:
                phase = "write"
                yield writer
                phase = "session"

        before = self.git("show-ref"), self.git("worktree", "list", "--porcelain")
        calls = []
        original = subprocess.run

        def observe(argv, *args, **options):
            if isinstance(argv, (tuple, list)):
                self.assertFalse(any(str(item).endswith("/task.py") for item in argv) and "create" in argv)
                if "for-each-ref" in argv and "refs/remotes" in argv:
                    calls.append(argv)
            return original(argv, *args, **options)

        shanghai = datetime.now(ZoneInfo("Asia/Shanghai"))
        zone = "Etc/GMT+12" if shanghai.hour < 18 else "Pacific/Kiritimati"
        self.assertNotEqual(shanghai.date(), shanghai.astimezone(ZoneInfo(zone)).date())
        with patch.dict(os.environ, {"TZ": zone}), patch.object(subprocess, "run", observe):
            if hasattr(time, "tzset"):
                self.addCleanup(time.tzset)
                time.tzset()
                self.assertNotEqual(datetime.now().date(), shanghai.date())
            plan = self.dispatch(entry="record-task-plan")["result"]
            self.assertEqual(plan["status"], "ready")
            self.assertEqual(len(calls), 1)
            self.assertFalse((checkout / self.ref).exists())
            self.assertFalse(any(path.exists() for path in self.controls()))
            self.assertEqual((self.git("show-ref"), self.git("worktree", "list", "--porcelain")), before)
            calls.clear()
            with patch.object(api, "task_creation", observe_creation), patch.object(Path, "open", observe_open):
                result = self.dispatch()
            self.assertEqual(result["exit_id"], "created", result)
            self.assertEqual(phase, "session")
            self.assertIn("preflight", reads)
            self.assertNotIn("write", reads)
            self.assertEqual(len(calls), 1)
            calls.clear()
            self.assertEqual(self.dispatch("recover_created_task_result"), result)
            self.assertEqual(calls, [])
        data = json.loads((checkout / self.ref / "task.json").read_text())
        self.assertEqual((data["id"], data["source"], data["lifecycle_generation"]),
                         ("example-task", {"kind": "no_issue"}, 0))
        self.assertEqual((data["name"], data["scope"], data["base_branch"]), ("example-task", "Reviewed scope", "main"))
        self.assertIn(self.payload["task"]["title"], (checkout / self.ref / "prd.md").read_text())

    def assert_public_creation_and_recovery(self, source: dict) -> None:
        # Real public launchers, the official writer, and the production source reader.
        env = {key: value for key, value in os.environ.items()
               if not key.startswith(HOST_PREFIXES)}

        def public(package: Path, payload: dict) -> dict:
            completed = subprocess.run(
                ["bash", str(package / "scripts/invoke.sh"), "--root", str(self.root), "--input", "-"],
                input=json.dumps(payload), text=True, capture_output=True, env=env, check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
            return json.loads(completed.stdout)

        request = json.loads(json.dumps(self.payload))
        request["creation"].update(source_profile="existing_issue" if source["kind"] == "issue"
                                   else "standalone_request", reviewed_source=source)
        created = public(PACKAGE, request)
        self.assertEqual(created, {"exit_id": "created", "task_id": "example-task",
                                  "task_ref": self.ref, "lifecycle_generation": 0})
        metadata_path = self.root / self.ref / "task.json"
        before = metadata_path.read_bytes()
        self.assertEqual(json.loads(before)["source"], source)
        recovered = public(PACKAGE, {**request, "action": "recover_created_task_result"})
        self.assertEqual(recovered, created)
        self.assertEqual(metadata_path.read_bytes(), before)
        identity = public(PACKAGE.parent / "guru-establish-task-identity", {
            "profile": "delivery_active_task", "mode": "standalone", "task_id": "example-task",
            "task_ref": self.ref, "lifecycle_generation": 0,
        })
        self.assertEqual(identity["exit_id"], "identity_established")
        self.assertEqual(identity["source"], source)

    def public_call(self, packages: Path, skill: str, payload: dict, *, validator: str | None = None, root: Path | None = None):
        env = {key: value for key, value in os.environ.items()
               if not key.startswith(HOST_PREFIXES)}
        env["TRELLIS_CONTEXT_ID"] = "mixed-task-fixture"
        if validator:
            wrapper = (SOURCE / "trellis/workflows/guru-team/scripts/bash/run-skill-command.sh"
                       if packages == PACKAGE.parent else packages.parent.parent / "scripts/bash/run-skill-command.sh")
            command = ["bash", str(wrapper),
                       "--package-root", str(packages / skill), "--validator", validator, "--"]
        else:
            command = ["bash", str(packages / skill / "scripts/invoke.sh")]
        if skill == "guru-bind-task-session":
            # Contract fixture for the semantic resume owner after the preceding
            # public creation/checkout assertions establish this exact lifecycle.
            owner = {**payload, "route": "resume", "resume_target": "phase-1",
                     "ai_review_gate": {"status": "passed", "summary": "Fixture resumes the just-created planning lifecycle."}}
            owner_path = Path(self.temporary.name) / "resume-owner.json"
            owner_path.write_text(json.dumps(owner))
            command += ["--owner-result", str(owner_path)]
        completed = subprocess.run([*command, "--root", str(root or self.root), "--input", "-"],
                                   input=json.dumps(payload), text=True, capture_output=True, env=env)
        self.assertTrue(completed.stdout.strip(), completed.stderr)
        output = json.loads(completed.stdout)
        if completed.returncode == 0 and validator and validator != "public_invocation":
            from runtime.io import project_intermediate_receipt
            output = project_intermediate_receipt(output, packages.parent / "schemas")
        return completed, output

    def mixed_sibling(self) -> Path:
        sibling = Path(self.temporary.name) / "historical"
        self.git("worktree", "add", "-q", "-b", "historical", str(sibling))
        path = sibling / ".trellis/tasks/09-23-old/task.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps({"id": "historical-task", "name": "old", "title": "Old task",
                                   "status": "in_progress", "creator": "team", "assignee": "team",
                                   "subtasks": [], "lifecycle_generation": 1}), encoding="utf-8")
        path.chmod(0o640)
        return path.resolve()

    def test_public_mixed_history_create_ensure_bind_and_read_only_recovery(self):
        path = self.mixed_sibling()
        before = (path.read_bytes(), path.stat().st_mode)
        sibling_status = subprocess.check_output(["git", "status", "--porcelain"], cwd=path.parents[3])
        for skill, payload, expected in (
            ("guru-create-task", self.payload, "created"),
            ("guru-ensure-task-checkout", {"profile": "delivery_active_task", "mode": "workflow",
                "task_id": "example-task", "lifecycle_generation": 0}, "checkout_resolved"),
            ("guru-bind-task-session", {"profile": "delivery_resume_current_task", "mode": "standalone",
                "task_id": "example-task", "lifecycle_generation": 0,
                "continuation_id": "fixture-resume"}, "session_resumed"),
            ("guru-establish-task-identity", {"profile": "delivery_active_task", "mode": "standalone",
                "task_id": "example-task", "task_ref": self.ref,
                "lifecycle_generation": 0}, "identity_established"),
            ("guru-create-task", {**self.payload, "action": "recover_created_task_result"}, "created"),
        ):
            completed, output = self.public_call(PACKAGE.parent, skill, payload)
            self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
            self.assertEqual(output["exit_id"], expected, output)
        self.assertEqual((path.read_bytes(), path.stat().st_mode), before)
        self.assertEqual(subprocess.check_output(["git", "status", "--porcelain"], cwd=path.parents[3]), sibling_status)

    def test_public_non_identity_changes_do_not_block_creation_but_selection_rejects(self):
        path = self.mixed_sibling()
        original = json.loads(path.read_text())
        for changes in ({"lifecycle_generation": "1"}, {"lifecycle_generation": None},
                        {"source": {"kind": "unknown"}}, {"status": None},
                        {"unexpected": "ordinary historical field"}):
            with self.subTest(changes=changes):
                path.write_text(json.dumps({**original, **changes}))
                before = (path.read_bytes(), path.stat().st_mode)
                completed, result = self.public_call(PACKAGE.parent, "guru-create-task", self.payload, validator="record_plan")
                self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
                self.assertEqual(result["status"], "ready")
                completed, selected = self.public_call(PACKAGE.parent, "guru-establish-task-identity", {
                    "profile": "delivery_active_task", "mode": "standalone", "task_id": "historical-task",
                    "task_ref": ".trellis/tasks/09-23-old", "lifecycle_generation": 1,
                }, root=path.parents[3])
                self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
                self.assertEqual(selected["reason_code"], "unsupported_legacy_task")
                self.assertEqual((path.read_bytes(), path.stat().st_mode), before)
                self.assertFalse((self.root / self.ref).exists())

    def test_public_mixed_history_errors_report_locator_before_mutation(self):
        path = self.mixed_sibling()
        original = json.loads(path.read_text())
        cases = [(dict(original, id="example-task"), "invalid_task_state", "task_identity_already_exists"),
                 (dict(original, id="EXAMPLE-TASK"), "invalid_task_state", "task_identity_already_exists"),
                 (dict(original, id="bad/id"), "blocked", "invalid_task_id"),
                 ({k: v for k, v in original.items() if k != "id"}, "blocked", "invalid_task_id"),
                 ([], "blocked", "invalid_task_metadata"),
                 ("broken JSON", "blocked", "invalid_task_metadata")]
        before_branches = self.git("branch", "--list")
        before_worktrees = self.git("worktree", "list", "--porcelain")
        for metadata, exit_id, reason in cases:
            with self.subTest(reason=reason, metadata=metadata):
                path.write_text(metadata if isinstance(metadata, str) else json.dumps(metadata))
                before = (path.read_bytes(), path.stat().st_mode)
                completed, output = self.public_call(PACKAGE.parent, "guru-create-task", self.payload)
                self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
                self.assertEqual((output["exit_id"], output["reason_code"]), (exit_id, reason))
                self.assertTrue(output["diagnostic"]["field_path"].startswith(str(path.parent)))
                self.assertTrue(output["diagnostic"]["remediation"])
                if reason == "unsupported_legacy_task":
                    self.assertIn("guru-upgrade-installation", output["diagnostic"]["remediation"])
                validate_json(output, PACKAGE / "consumers/stop/production" / (
                    "invalid-task-state.schema.json" if exit_id == "invalid_task_state" else "blocked.schema.json"), "stop")
                self.assertEqual((path.read_bytes(), path.stat().st_mode), before)
                self.assertFalse((self.root / self.ref).exists())
                self.assertEqual(self.git("branch", "--list"), before_branches)
                self.assertEqual(self.git("worktree", "list", "--porcelain"), before_worktrees)
                self.assertFalse((self.primary / ".git/trellis/task-resources/example-task").exists())
        # The normal objective preflight reports its declared invocation error,
        # rather than converting the lifecycle failure into internal_error.
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "input.json"
            input_path.write_text(json.dumps(self.payload))
            with self.assertRaises(MODULE.CommandError) as caught:
                MODULE.run(PACKAGE, {"id": "record-task-plan"}, ["--root", str(self.root), "--input", str(input_path)])
        self.assertEqual(caught.exception.code, "stale_identity")
        self.assertIn(str(path), caught.exception.field_path)
        completed, error = self.public_call(PACKAGE.parent, "guru-create-task", self.payload, validator="record_plan")
        self.assertEqual(completed.returncode, 3, completed.stdout + completed.stderr)
        self.assertEqual(error["code"], "stale_identity")
        self.assertIn(str(path), error["field_path"])
        self.assertIn("invalid_task_metadata", error["remediation"])

    def assert_creation_rejected(self, locator, code="task_identity_already_exists", exit_id="invalid_task_state"):
        process, error = self.public_call(PACKAGE.parent, "guru-create-task", self.payload)
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        self.assertEqual((error["exit_id"], error["reason_code"]), (exit_id, code))
        self.assertEqual(error["diagnostic"]["field_path"], str(locator))
        self.assertTrue(error["diagnostic"]["remediation"])
        self.assertFalse((self.root / self.ref).exists())
        return error

    def test_public_plan_and_creation_require_the_selected_checkout_api(self):
        # A complete peer installation must not mask an incomplete target installation.
        (self.root / ".trellis/scripts/common/task_preflight.py").unlink()
        process, error = self.public_call(PACKAGE.parent, "guru-create-task", self.payload, validator="record_plan")
        self.assertEqual((process.returncode, error["code"], error["field_path"]),
                         (3, "stale_identity", "upstream.task_creation"))
        error = self.assert_creation_rejected("upstream.task_creation", "official_task_store_missing", "blocked")
        self.assertIn("upgrade", error["diagnostic"]["remediation"])
        self.assertFalse(any(path.exists() for path in self.controls()))

    def assert_plan_conflict(self, locator, code="task_identity_already_exists"):
        process, error = self.public_call(PACKAGE.parent, "guru-create-task", self.payload, validator="record_plan")
        self.assertEqual((process.returncode, error["code"], error["field_path"]),
                         (3, "stale_identity", str(locator)))
        self.assertIn(code, error["remediation"])

    def assert_link_rejected(self, path):
        self.assert_plan_conflict(path, "invalid_task_ref")
        self.assert_creation_rejected(path, "invalid_task_ref", "blocked")

    def test_public_link_precedes_history_conflict(self):
        record = self.mixed_sibling()
        sibling = record.parents[3]
        record.write_text('{"id":"example-task"}')
        self.git("-C", str(sibling), "add", ".trellis/tasks")
        self.git("-C", str(sibling), "commit", "-qm", "historical identity")
        self.git("worktree", "remove", str(sibling))
        link = self.root.resolve() / ".trellis/tasks/alias"
        link.parent.mkdir(parents=True)
        link.symlink_to("missing", target_is_directory=True)
        self.assert_link_rejected(link)

    def test_public_primary_target_precedes_linked_identity(self):
        record = self.root / ".trellis/tasks/another/task.json"
        record.parent.mkdir(parents=True)
        record.write_text('{"id":"example-task"}')
        target = self.primary.resolve() / self.ref
        target.mkdir(parents=True)
        self.assert_plan_conflict(target)
        self.assert_creation_rejected(target)
        (target / "task.json").symlink_to("missing")
        self.assert_link_rejected(target)

    def test_public_linked_trellis_root_is_rejected(self):
        store = self.primary.resolve() / ".trellis"
        store.rename(store.with_name("storage"))
        store.symlink_to("storage", target_is_directory=True)
        self.assert_link_rejected(store)

    def test_public_first_conflict_follows_git_worktree_order(self):
        # The linked invocation sorts before the primary checkout on disk.
        ref = ".trellis/tasks/01-01-earlier/task.json"
        for checkout in (self.primary, self.root):
            record = checkout / ref
            record.parent.mkdir(parents=True)
            record.write_text('{"id":"example-task"}')
        first = self.primary.resolve() / ref
        self.assert_plan_conflict(first)
        self.assert_creation_rejected(first)

    def test_public_first_conflict_precedes_later_incomplete_edit(self):
        tasks = self.root.resolve() / ".trellis/tasks"
        first = tasks / "01-01-earlier/task.json"
        first.parent.mkdir(parents=True)
        first.write_text('{"id":"EXAMPLE-TASK"}')
        later = tasks / "02-01-later/task.json"
        later.parent.mkdir()
        later.touch()
        self.assert_plan_conflict(first)
        self.assert_creation_rejected(first)

    def test_public_plan_does_not_reserve_occupancy_before_creation(self):
        sibling = Path(self.temporary.name).resolve() / "detached"
        self.git("worktree", "add", "-q", "--detach", str(sibling))
        process, plan = self.public_call(PACKAGE.parent, "guru-create-task", self.payload, validator="record_plan")
        self.assertEqual((process.returncode, plan["status"]), (0, "ready"))
        archived = ".trellis/tasks/archive/2026-02/02-11-prior/task.json"
        record = sibling / archived
        record.parent.mkdir(parents=True)
        record.write_text('{"id":"EXAMPLE-TASK"}')
        resources = ResourceLedgerStore(git_facts_module.inspect_repository(self.root))
        key = TaskLifecycleKey("example-task", 1)
        resources.establish_current(key, binding_revision=0, branch_name="main", branch_ownership="caller_owned",
                                    worktree_ownership="not_applicable")
        ledger = resources.path_for(key)
        snapshot = ledger.read_bytes()
        self.assert_creation_rejected(record)
        self.git("-C", str(sibling), "add", archived)
        self.git("-C", str(sibling), "commit", "-qm", "archived identity")
        head = self.git("-C", str(sibling), "rev-parse", "HEAD")
        self.assert_creation_rejected(record)
        self.git("worktree", "remove", str(sibling))
        for branch in ("refs/heads/prior", "refs/remotes/origin/prior"):
            with self.subTest(branch=branch):
                self.git("update-ref", branch, head)
                self.assert_creation_rejected(f"{branch}:{archived}")
                self.git("update-ref", "-d", branch)
        self.assert_plan_conflict(ledger)
        self.assert_creation_rejected(ledger)
        self.assertEqual(ledger.read_bytes(), snapshot)
        self.assertFalse(any(path.exists() for path in self.controls()))

    def test_public_history_reports_first_id_before_later_target(self):
        sibling = Path(self.temporary.name).resolve() / "previous"
        self.git("worktree", "add", "-q", "-b", "previous", str(sibling))
        earlier = self.ref.removesuffix("example-task") + "aaa/task.json"
        for path, task_id in ((earlier, "example-task"), (self.ref + "/task.json", "other-task")):
            record = sibling / path
            record.parent.mkdir(parents=True)
            record.write_text(json.dumps({"id": task_id}))
        self.git("-C", str(sibling), "add", ".trellis/tasks")
        self.git("-C", str(sibling), "commit", "-qm", "two historical tasks")
        self.git("worktree", "remove", str(sibling))
        first = f"refs/heads/previous:{earlier}"
        self.assert_plan_conflict(first)
        self.assert_creation_rejected(first)

    def test_public_history_orders_id_and_directory_only_target(self):
        sibling = Path(self.temporary.name).resolve() / "previous"
        self.git("worktree", "add", "-q", "--detach", str(sibling))
        directory = sibling / self.ref
        directory.mkdir(parents=True)
        (directory / "prd.md").write_text("Draft")
        earlier = self.ref.removesuffix("example-task") + "aaa/task.json"
        self.git("-C", str(sibling), "add", self.ref)
        self.git("-C", str(sibling), "commit", "-qm", "directory only")
        draft = self.git("-C", str(sibling), "rev-parse", "HEAD")
        record = sibling / earlier
        record.parent.mkdir()
        record.write_text('{"id":"example-task"}')
        self.git("-C", str(sibling), "add", earlier)
        self.git("-C", str(sibling), "commit", "-qm", "earlier identity")
        both = self.git("-C", str(sibling), "rev-parse", "HEAD")
        self.git("worktree", "remove", str(sibling))
        for head, locator in ((draft, self.ref), (both, earlier)):
            self.git("update-ref", "refs/heads/previous", head)
            first = f"refs/heads/previous:{locator}"
            self.assert_plan_conflict(first)
            self.assert_creation_rejected(first)

    def test_public_target_record_in_history_and_missing_checkout(self):
        sibling = Path(self.temporary.name).resolve() / "detached"
        self.git("worktree", "add", "-q", "--detach", str(sibling))
        path = sibling / self.ref / "task.json"
        path.parent.mkdir(parents=True)
        path.write_text("[]")
        self.git("-C", str(sibling), "add", self.ref)
        self.git("-C", str(sibling), "commit", "-qm", "occupied target")
        self.git("branch", "prior", self.git("-C", str(sibling), "rev-parse", "HEAD"))
        sibling.rename(sibling.with_name("moved"))
        self.assert_creation_rejected("git.worktree_list", "creation_checkout_stale", "blocked")
        self.git("worktree", "prune")
        self.assert_creation_rejected(f"refs/heads/prior:{self.ref}/task.json", "invalid_task_identity")

    def test_public_history_failure_preserves_git_field(self):
        self.git("update-ref", "refs/remotes/origin/incomplete", self.git("rev-parse", "HEAD:README.md"))
        self.assert_creation_rejected("git", "git_fact_unavailable", "blocked")

    def test_public_invalid_store_components_keep_the_original_locator(self):
        record = self.primary.resolve() / ".trellis/tasks/another/task.json"
        record.mkdir(parents=True)
        later = record.parents[1] / "later"
        later.symlink_to("missing")
        self.assert_creation_rejected(record.parent, "task_not_found", "blocked")
        record.rmdir()
        record.symlink_to("missing")
        self.assert_creation_rejected(record.parent, "invalid_task_ref", "blocked")

    def test_public_occupied_target_directory_refuses_before_mutation(self):
        directory = self.root / self.ref
        directory.mkdir(parents=True)
        before_branches = self.git("branch", "--list")
        before_worktrees = self.git("worktree", "list", "--porcelain")
        completed, output = self.public_call(PACKAGE.parent, "guru-create-task", self.payload)
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        self.assertEqual(output["reason_code"], "task_identity_already_exists")
        self.assertEqual(output["diagnostic"]["field_path"], str(directory.resolve()))
        self.assertEqual(list(directory.iterdir()), [])
        self.assertEqual(self.git("branch", "--list"), before_branches)
        self.assertEqual(self.git("worktree", "list", "--porcelain"), before_worktrees)
        self.assertFalse((self.primary / ".git/trellis/task-resources/example-task").exists())

    def test_optional_diagnostic_preserves_minimal_stop_contracts(self):
        for exit_id, suffix in (("blocked", "blocked"), ("invalid_task_state", "invalid-task-state")):
            minimal = {"exit_id": exit_id, "reason_code": "example"}
            for schema in (PACKAGE / f"schemas/public-{suffix}-output.schema.json",
                           PACKAGE / f"consumers/stop/production/{suffix}.schema.json",
                           PACKAGE / "schemas/public-output.schema.json"):
                validate_json(minimal, schema, "minimal")
                validate_json({**minimal, "diagnostic": {"field_path": "record/task.json", "remediation": "Review this record."}}, schema, "diagnostic")
                with self.assertRaises(MODULE.CommandError):
                    validate_json({**minimal, "diagnostic": {"field_path": "record/task.json"}}, schema, "invalid")

    def test_clean_installed_mixed_history_public_creation_and_rejection(self):
        installer = SOURCE / "trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py"
        (self.root / ".trellis/workflow.md").write_bytes((SOURCE / "trellis/workflows/guru-team/workflow.md").read_bytes())
        (self.root / ".gitignore").write_text(".trellis/.runtime/\n")
        applied = subprocess.run([sys.executable, str(installer), "--repo", str(self.root), "--python", sys.executable, "--json"],
                                 text=True, capture_output=True)
        self.assertEqual(applied.returncode, 0, applied.stdout + applied.stderr)
        self.git("add", ".")
        self.git("commit", "-qm", "install current preset")
        head = self.git("rev-parse", "HEAD")
        subprocess.run(["git", "merge", "--ff-only", head], cwd=self.primary, check=True, stdout=subprocess.DEVNULL)
        self.payload["creation"]["reviewed_base_source"]["commit"] = head
        self.payload["acquisition"]["decision_head"] = head
        path = self.mixed_sibling()
        before = (path.read_bytes(), path.stat().st_mode)
        packages = self.root / ".trellis/guru-team/skills/packages"
        bad = json.loads(path.read_text()); bad["id"] = "bad/id"
        path.write_text(json.dumps(bad))
        failed, output = self.public_call(packages, "guru-create-task", self.payload)
        self.assertEqual(failed.returncode, 0, failed.stdout + failed.stderr)
        self.assertEqual(output["reason_code"], "invalid_task_id")
        self.assertIn(str(path.parent), output["diagnostic"]["field_path"])
        self.assertFalse((self.root / self.ref).exists())
        path.write_bytes(before[0])
        completed, plan = self.public_call(packages, "guru-create-task", self.payload, validator="record_plan")
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        self.assertEqual(plan["status"], "ready")
        completed, selected = self.public_call(packages, "guru-establish-task-identity", {
            "profile": "delivery_active_task", "mode": "standalone", "task_id": "historical-task",
            "task_ref": ".trellis/tasks/09-23-old", "lifecycle_generation": 1,
        }, root=path.parents[3])
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        self.assertEqual(selected["reason_code"], "unsupported_legacy_task")
        completed, created = self.public_call(packages, "guru-create-task", self.payload)
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        self.assertEqual(created["exit_id"], "created", created)
        for skill, data, expected in (
            ("guru-ensure-task-checkout", {"profile": "delivery_active_task", "mode": "workflow", "task_id": "example-task", "lifecycle_generation": 0}, "checkout_resolved"),
            ("guru-bind-task-session", {"profile": "delivery_resume_current_task", "mode": "standalone", "task_id": "example-task", "lifecycle_generation": 0, "continuation_id": "installed-resume"}, "session_resumed"),
            ("guru-establish-task-identity", {"profile": "delivery_active_task", "mode": "standalone", "task_id": "example-task", "task_ref": self.ref, "lifecycle_generation": 0}, "identity_established"),
            ("guru-create-task", {**self.payload, "action": "recover_created_task_result"}, "created"),
        ):
            completed, result = self.public_call(packages, skill, data)
            self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
            self.assertEqual(result["exit_id"], expected, result)
        self.assertEqual((path.read_bytes(), path.stat().st_mode), before)

    def test_public_reference_only_creation_recovery_and_source_identity(self) -> None:
        self.assert_public_creation_and_recovery({"kind": "issue", "repo_ref": "castbox/guru-trellis",
                                                 "number": 490, "disposition": "reference_only"})

    def test_public_exact_source_creation_recovery_and_source_identity(self) -> None:
        self.assert_public_creation_and_recovery({"kind": "issue", "repo_ref": "castbox/guru-trellis",
                                                 "number": 490, "disposition": "exact_source"})

    def test_public_no_issue_creation_recovery_and_source_identity(self) -> None:
        self.assert_public_creation_and_recovery({"kind": "no_issue"})

    def test_provision_new_linked_checkout_and_exact_source(self) -> None:
        subprocess.run(["git", "worktree", "remove", str(self.root)], cwd=self.primary, check=True)
        self.root = self.primary
        self.git("branch", "-D", "codex/example-task")
        linked = Path(self.temporary.name) / "linked"
        request = json.loads(json.dumps(self.payload))
        request["creation"]["source_profile"] = "existing_issue"
        request["creation"]["reviewed_source"] = {
            "kind": "issue", "repo_ref": "castbox/guru-trellis", "number": 454,
            "disposition": "exact_source",
        }
        request["acquisition"] = {
            "route": "provision_linked_worktree", "branch_ref": "codex/example-task",
            "decision_head": self.head, "transaction_id": "acquisition:linked",
            "result_id": "checkout:linked", "provision_disposition": "new_branch",
            "checkout_root": str(linked),
        }
        self.assertEqual(self.invoke(request)["exit_id"], "created")
        data = json.loads((linked / self.ref / "task.json").read_text())
        self.assertEqual(data["source"], request["creation"]["reviewed_source"])
        self.assertEqual(self.invoke({**request, "action": "recover_created_task_result"})["exit_id"], "created")
        self.assertEqual(self.git("branch", "--format=%(refname:short)", "--list", "codex/example-task"),
                         "codex/example-task")

    def test_public_configured_creation_rejects_wrong_plan_then_binds_and_recovers(self):
        config = self.primary / ".trellis/guru-team/config.yml"
        config.parent.mkdir(parents=True, exist_ok=True)
        config.write_text("worktree_root: '../configured locations'\n")
        target = Path(self.temporary.name).resolve() / "configured locations" / "new-task"
        request = json.loads(json.dumps(self.payload))
        request["acquisition"] = {
            "route": "provision_linked_worktree", "branch_ref": "codex/configured-task",
            "decision_head": self.head, "transaction_id": "acquisition:configured",
            "result_id": "checkout:configured", "provision_disposition": "new_branch",
            "path_source": "configured", "worktree_name": "new-task",
            "checkout_root": str(Path(self.temporary.name) / "wrong"),
        }
        before = (self.git("show-ref"), self.git("worktree", "list", "--porcelain"))
        with self.assertRaises(MODULE.CommandError) as raised:
            MODULE.run(PACKAGE, {"id": "record-task-plan"}, ["--root", str(self.root), "--input", json.dumps(request)])
        self.assertIn("configured_checkout_mismatch", raised.exception.remediation)
        process, rejected = self.public_call(PACKAGE.parent, "guru-create-task", request)
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        self.assertEqual(rejected["reason_code"], "configured_checkout_mismatch")
        self.assertIn("checkout_root", rejected["diagnostic"]["field_path"])
        self.assertEqual((self.git("show-ref"), self.git("worktree", "list", "--porcelain")), before)
        self.assertFalse(target.exists())
        self.assertFalse((self.primary / ".git/trellis").exists())
        request["acquisition"]["checkout_root"] = str(target)
        process, created = self.public_call(PACKAGE.parent, "guru-create-task", request)
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        self.assertEqual(created["exit_id"], "created", created)
        self.assertTrue((target / self.ref / "task.json").is_file())
        self.assertEqual(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=target, text=True).strip(), str(target))
        self.assertIn("worktree " + str(target), self.git("worktree", "list", "--porcelain"))
        process, resolved = self.public_call(PACKAGE.parent, "guru-ensure-task-checkout", {
            "profile": "delivery_active_task", "mode": "workflow", "task_id": "example-task", "lifecycle_generation": 0,
        }, root=target)
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        self.assertEqual(resolved["checkout_path"], str(target))
        task_bytes = (target / self.ref / "task.json").read_bytes()
        config.write_text("worktree_root: '../changed-generation-root'\n")
        process, recovered = self.public_call(PACKAGE.parent, "guru-create-task", {**request, "action": "recover_created_task_result"})
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        self.assertEqual(recovered, created)
        self.assertEqual((target / self.ref / "task.json").read_bytes(), task_bytes)

    def test_multi_worktree_create_and_recovery_skip_unrelated_dirty_scans(self) -> None:
        background_paths: set[Path] = set()
        for index in range(3):
            wt = Path(self.temporary.name) / f"unrelated-dirty-{index}"
            subprocess.run(
                ["git", "worktree", "add", "-q", "-b", f"unrelated/dirty-{index}", str(wt), self.head],
                cwd=self.primary,
                check=True,
            )
            (wt / "README.md").write_text(f"modified-{index}\n", encoding="utf-8")
            (wt / f"untracked-{index}.txt").write_text("dirty\n", encoding="utf-8")
            background_paths.add(wt.resolve())
        for index in range(2):
            wt = Path(self.temporary.name) / f"detached-dirty-{index}"
            subprocess.run(
                ["git", "worktree", "add", "-q", "--detach", str(wt), self.head],
                cwd=self.primary,
                check=True,
            )
            (wt / f"detached-{index}.txt").write_text("dirty\n", encoding="utf-8")
            background_paths.add(wt.resolve())

        real_git = git_facts_module._git

        def invoke_with_git_spy(payload: dict):
            calls: list[tuple[str, Path | None, tuple[str, ...]]] = []

            def wrapped(args, *, cwd=None, common_dir=None, check=True):
                subcmd = next((item for item in args if not str(item).startswith("-")), str(args[0]))
                resolved_cwd = Path(cwd).resolve() if cwd is not None else None
                calls.append((subcmd, resolved_cwd, tuple(args)))
                return real_git(args, cwd=cwd, common_dir=common_dir, check=check)

            with patch.object(git_facts_module, "_git", side_effect=wrapped):
                output = self.invoke(payload)
            return output, calls

        prefix = Path(self.ref).name[:5]

        # 1. adopt_invocation_checkout + read-only recovery
        adopted_out, adopt_calls = invoke_with_git_spy(self.payload)
        self.assertEqual(adopted_out["exit_id"], "created")
        self.assertEqual([cwd for cmd, cwd, _ in adopt_calls if cmd == "status"], [self.root.resolve()])
        self.assertEqual([cmd for cmd, _, _ in adopt_calls].count("symbolic-ref"), 0)
        self.assertTrue(background_paths.isdisjoint({cwd for cmd, cwd, _ in adopt_calls if cmd == "status"}))

        adopt_rec, adopt_rec_calls = invoke_with_git_spy({**self.payload, "action": "recover_created_task_result"})
        self.assertEqual(adopt_rec, adopted_out)
        self.assertEqual([cmd for cmd, _, _ in adopt_rec_calls].count("status"), 0)
        self.assertEqual([cmd for cmd, _, _ in adopt_rec_calls].count("symbolic-ref"), 0)
        self.assertEqual([cmd for cmd, _, _ in adopt_rec_calls].count("worktree"), 2)

        # 2. provision_linked_worktree (new_branch) + read-only recovery
        self.root = self.primary
        new_target = (Path(self.temporary.name) / "provision-new").resolve()
        new_payload = json.loads(json.dumps(self.payload))
        new_payload["creation"]["task_id"] = "multi-new-task"
        new_payload["creation"]["task_ref"] = f".trellis/tasks/{prefix}-multi-new-task"
        new_payload["acquisition"] = {
            "route": "provision_linked_worktree",
            "branch_ref": "codex/multi-new-task",
            "decision_head": self.head,
            "transaction_id": "acquisition:multi-new",
            "result_id": "checkout:multi-new",
            "provision_disposition": "new_branch",
            "checkout_root": str(new_target),
        }
        new_out, new_calls = invoke_with_git_spy(new_payload)
        self.assertEqual(new_out["exit_id"], "created")
        add_index = next(i for i, (_, _, args) in enumerate(new_calls) if args[:2] == ("worktree", "add"))
        self.assertEqual([cmd for cmd, _, _ in new_calls[:add_index]].count("status"), 0)
        self.assertEqual([cwd for cmd, cwd, _ in new_calls if cmd == "status"], [new_target])
        self.assertEqual([cmd for cmd, _, _ in new_calls].count("symbolic-ref"), 0)

        new_rec, new_rec_calls = invoke_with_git_spy({**new_payload, "action": "recover_created_task_result"})
        self.assertEqual(new_rec, new_out)
        self.assertEqual([cmd for cmd, _, _ in new_rec_calls].count("status"), 0)
        self.assertEqual([cmd for cmd, _, _ in new_rec_calls].count("worktree"), 2)

        # 3. provision_linked_worktree (existing_branch)
        subprocess.run(["git", "branch", "codex/multi-existing-branch", self.head], cwd=self.primary, check=True)
        existing_branch_target = (Path(self.temporary.name) / "provision-existing-branch").resolve()
        existing_branch_payload = json.loads(json.dumps(self.payload))
        existing_branch_payload["creation"]["task_id"] = "multi-existing-branch"
        existing_branch_payload["creation"]["task_ref"] = f".trellis/tasks/{prefix}-multi-existing-branch"
        existing_branch_payload["acquisition"] = {
            "route": "provision_linked_worktree",
            "branch_ref": "codex/multi-existing-branch",
            "decision_head": self.head,
            "transaction_id": "acquisition:multi-existing-branch",
            "result_id": "checkout:multi-existing-branch",
            "provision_disposition": "existing_branch",
            "checkout_root": str(existing_branch_target),
        }
        eb_out, eb_calls = invoke_with_git_spy(existing_branch_payload)
        self.assertEqual(eb_out["exit_id"], "created")
        self.assertEqual([cwd for cmd, cwd, _ in eb_calls if cmd == "status"], [existing_branch_target])
        self.assertEqual([cmd for cmd, _, _ in eb_calls].count("symbolic-ref"), 0)

        # 4. provision_linked_worktree (existing_checkout)
        existing_checkout_target = (Path(self.temporary.name) / "provision-existing-checkout").resolve()
        subprocess.run(
            ["git", "worktree", "add", "-q", "-b", "codex/multi-existing-checkout", str(existing_checkout_target), self.head],
            cwd=self.primary,
            check=True,
        )
        existing_checkout_payload = json.loads(json.dumps(self.payload))
        existing_checkout_payload["creation"]["task_id"] = "multi-existing-checkout"
        existing_checkout_payload["creation"]["task_ref"] = f".trellis/tasks/{prefix}-multi-existing-checkout"
        existing_checkout_payload["acquisition"] = {
            "route": "provision_linked_worktree",
            "branch_ref": "codex/multi-existing-checkout",
            "decision_head": self.head,
            "transaction_id": "acquisition:multi-existing-checkout",
            "result_id": "checkout:multi-existing-checkout",
            "provision_disposition": "existing_checkout",
            "checkout_root": str(existing_checkout_target),
        }
        ec_out, ec_calls = invoke_with_git_spy(existing_checkout_payload)
        self.assertEqual(ec_out["exit_id"], "created")
        self.assertEqual([cwd for cmd, cwd, _ in ec_calls if cmd == "status"], [existing_checkout_target])
        self.assertEqual([cmd for cmd, _, _ in ec_calls].count("symbolic-ref"), 0)


if __name__ == "__main__":
    unittest.main()
