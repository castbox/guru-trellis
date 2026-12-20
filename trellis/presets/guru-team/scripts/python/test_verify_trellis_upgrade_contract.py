from __future__ import annotations

import argparse
import ast
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


REPO = Path(__file__).resolve().parents[5]
VERIFIER = REPO / "trellis/presets/guru-team/scripts/bash/verify-throwaway-install.sh"
FINISH_WORK_WRAPPER = REPO / "trellis/workflows/guru-team/scripts/bash/finish-work.sh"
MATRIX_HELPER = (
    REPO
    / "trellis/presets/guru-team/scripts/python/verify_trellis_compatibility_matrix.py"
)
PLATFORM_SELECTION_HELPER = (
    REPO
    / "trellis/presets/guru-team/scripts/python/verify_upgrade_platform_selection.py"
)


def load_matrix_helper():
    spec = importlib.util.spec_from_file_location(
        "verify_trellis_compatibility_matrix", MATRIX_HELPER
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load compatibility matrix helper")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_platform_selection_helper():
    spec = importlib.util.spec_from_file_location(
        "verify_upgrade_platform_selection", PLATFORM_SELECTION_HELPER
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load platform selection helper")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def mock_fork_ci(matrix, **updates):
    original = matrix._run
    def run(command, **kwargs):
        if tuple(command[:2]) != ("gh", "api"):
            return original(command, **kwargs)
        payload = {"id": 34838784963, "head_sha": original(
            ("git", "rev-parse", "HEAD"), cwd=kwargs["cwd"], capture=True).strip(),
            "status": "completed", "conclusion": "success",
            "repository": {"full_name": "castbox/Trellis"}}
        payload.update(updates)
        return json.dumps(payload)
    return mock.patch.object(matrix, "_run", side_effect=run)


class NormalPhase0AuthoringTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with mock.patch.object(sys, "path", [str(MATRIX_HELPER.parent), *sys.path]):
            import verify_installed_phase0_transcript
        cls.helper = verify_installed_phase0_transcript

    def issue(self):
        return {"url": "https://github.com/example/guru-extension/issues/145",
                "title": "Fixture", "body": "Current requirement", "state": "OPEN",
                "updatedAt": "2026-01-01T00:00:00Z"}

    def test_clarification_leaves_owner_derivations_to_recorder(self):
        recorded = {"content_identity": {"result_sha256": "r" * 64}}
        checked = {"status": "passed", "typed_exit": "clear"}
        transition = {"target_locator": self.issue()["url"], "context_result_sha256": "c" * 64}
        snapshot = {"query": "current issue", "checked_at": "2026-01-01T00:00:00Z",
                    "candidates": [], "facts_sha256": "d" * 64}
        with mock.patch.object(self.helper, "live_issue", return_value=self.issue()), \
             mock.patch.object(self.helper, "record_semantic", side_effect=[recorded, checked]) as call:
            self.assertEqual(self.helper.clarification_owner_for_issue(
                Path("/fixture"), {}, transition, snapshot), (recorded, checked))
        record_envelope = call.call_args_list[0].args[-1]
        authored = record_envelope["owner_result"]
        self.assertNotIn("content_identity", authored)
        self.assertNotIn("facts_sha256", authored["review_target"])
        self.assertNotIn("disposition_digest", authored["target_disposition"])
        self.assertEqual(authored["target_disposition"]["duplicate_facts_sha256"], "d" * 64)
        self.assertNotIn("payload_sha256", authored["source_actions"][0])
        self.assertNotIn("action_digest", authored["source_actions"][0])
        expected_source = {
            "kind": "issue", "repo": "example/guru-extension", "number": 145,
            "title": self.issue()["title"], "body": self.issue()["body"],
            "updated_at": self.issue()["updatedAt"],
        }
        self.assertEqual(record_envelope["owner_context"], {"change_request": expected_source})
        check_envelope = call.call_args_list[1].args[-1]
        self.assertIs(check_envelope["owner_result"], recorded)
        self.assertEqual(check_envelope["owner_context"], {"change_request": expected_source})

    def test_readiness_all_routes_author_only_semantic_gate_fields(self):
        with mock.patch.object(self.helper, "live_issue", return_value=self.issue()):
            for route in ("ready", "clarify_requirements", "refresh_context"):
                with self.subTest(route=route):
                    authored = self.helper.readiness_owner_for_issue(Path("/fixture"), {}, {}, route)
                    self.assertEqual(set(authored["semantic_review"]["ai_review_gate"]),
                                     {"status", "reviewer", "summary"})
                    self.assertEqual(authored["typed_exit"], route)

    def test_old_workspace_recorder_is_retired_from_current_packages(self):
        self.assertFalse((REPO / "trellis/skills/guru-team/packages/guru-create-task-workspace").exists())
        migration = (REPO / "trellis/presets/guru-team/MIGRATION-434.md").read_text()
        self.assertIn("`record-task-workspace-plan` | `replaced(record-task-plan)`", migration)

    def test_activation_requires_exact_unmatched_session_no_task_result(self):
        healthy = {"current_task": None, "source": "none", "stale": False}
        cases = [(1, healthy, True), (0, healthy, False), (2, healthy, False)]
        cases += [(1, {**healthy, **change}, False) for change in (
            {"current_task": {"status": "in_progress"}}, {"source": "session"},
            {"stale": True}, {"error": "cannot resolve session"},
        )]
        for code, payload, accepted in cases:
            with self.subTest(code=code, payload=payload), tempfile.TemporaryDirectory() as directory:
                root = Path(directory).resolve()
                workspace = root / "workspace"
                task_ref = ".trellis/tasks/fixture"
                task_dir = workspace / task_ref
                task_dir.mkdir(parents=True)
                started = False
                foreign_callers = []

                def load(path):
                    if path.name == "task.json":
                        return {"status": "in_progress" if started else "planning"}
                    return {"workspace_path": str(workspace)}

                def run(argv, **kwargs):
                    nonlocal started
                    returncode, stdout, stderr = 0, "", ""
                    if Path(argv[0]).name == "start-task.sh":
                        if not kwargs.get("check", True):
                            returncode, stderr = 1, "no curated entries"
                        else:
                            mode = argv[argv.index("--mode") + 1]
                            if mode == "initial":
                                started = True
                            stdout = json.dumps({
                                "status": "ok",
                                "exit_id": "activated",
                                "mode": mode,
                                "task_ref": task_ref,
                                "task_status": "in_progress",
                                "upstream_start_executed": mode == "initial",
                            })
                    elif "current" in argv:
                        if kwargs["env"].get("TRELLIS_CONTEXT_ID") == "codex_phase0_unmatched":
                            foreign_callers.append(kwargs["cwd"])
                            returncode, stdout = code, json.dumps(payload)
                        else:
                            stdout = json.dumps({"resolved_task_path": str(task_dir),
                                "task_workspace_root": str(workspace),
                                "current_task": {"status": "in_progress"}})
                    elif Path(argv[0]).name == "check-task-checkout-boundary.sh":
                        stdout = json.dumps({"status": "ok"})
                    elif Path(argv[1]).name == "get_context.py":
                        stdout = f"Resolved task: {task_dir}\n"
                    if kwargs.get("check", True) and returncode:
                        raise RuntimeError(f"command failed ({returncode})")
                    return subprocess.CompletedProcess(argv, returncode, stdout, stderr)

                with mock.patch.object(self.helper, "load_json", side_effect=load), \
                     mock.patch.object(self.helper, "run", side_effect=run):
                    created = {"workspace_slug": "fixture", "task_slug": "fixture",
                               "task_artifact_dir": task_ref}
                    if accepted:
                        result = self.helper.verify_created_activation(root, {}, created)
                        self.assertEqual(result["activation_status"], "in_progress")
                        self.assertEqual(foreign_callers, [workspace, root])
                    else:
                        with self.assertRaisesRegex(RuntimeError, "unmatched session"):
                            self.helper.verify_created_activation(root, {}, created)


class VerifyTrellisUpgradeContractTests(unittest.TestCase):
    def setUp(self):
        patcher = mock_fork_ci(self.matrix)
        patcher.start()
        self.addCleanup(patcher.stop)

    @classmethod
    def setUpClass(cls) -> None:
        cls.text = VERIFIER.read_text(encoding="utf-8")
        cls.matrix_text = MATRIX_HELPER.read_text(encoding="utf-8")
        cls.matrix = load_matrix_helper()

    @staticmethod
    def template_fixture(root: Path, original: bytes = b"official\n") -> None:
        (root / ".trellis").mkdir(parents=True, exist_ok=True)
        (root / "AGENTS.md").write_bytes(original)
        (root / ".trellis/.template-hashes.json").write_text(json.dumps({
            "__version": 2, "hashes": {"AGENTS.md": hashlib.sha256(original).hexdigest()},
        }))

    def test_cli_version_parser_ignores_update_banner_and_keeps_suffix(self):
        output = "Trellis update available: 0.6.17 -> 0.7.0-castbox.1\n0.7.0-castbox.1\n"
        self.assertEqual(self.matrix._parse_cli_version(output), "0.7.0-castbox.1")

    def fork_fixture(self, root: Path) -> tuple[Path, Path]:
        root = root.resolve()
        source, repo = root / "fork checkout", root / "extension"
        source.mkdir()
        files = {
            "package.json": json.dumps({"packageManager": "pnpm@10.32.1"}),
            "packages/cli/package.json": json.dumps({"version": "0.6.17", "type": "module"}),
            "packages/core/package.json": json.dumps({"version": "0.6.17"}),
            "packages/cli/bin/trellis.js": 'import("../dist/cli/index.js");\n',
            "packages/cli/dist/cli/index.js": 'console.log("0.6.17");\n',
            "packages/core/dist/index.js": "export {};\n",
            "packages/cli/src/templates/trellis/example.md": "template\n",
            "packages/cli/dist/templates/trellis/example.md": "template\n",
            ".gitignore": "**/dist/\n",
        }
        for relative, content in files.items():
            path = source / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        def git(*args):
            return subprocess.run(("git", *args), cwd=source, check=True,
                                  text=True, capture_output=True).stdout.strip()
        git("init", "-q")
        base_branch = git("branch", "--show-current")
        git("add", ".")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "source fixture base")
        git("branch", "feature")
        (source / "main.txt").write_text("main\n")
        git("add", "main.txt")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "main parent")
        git("checkout", "-q", "feature")
        (source / "feature.txt").write_text("feature\n")
        git("add", "feature.txt")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "feature parent")
        git("checkout", "-q", base_branch)
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "merge", "--no-ff", "-qm", "merge source fixture", "feature")
        (source / "packages/cli/dist/.guru-source-commit").write_text(git("rev-parse", "HEAD") + "\n")
        git("remote", "add", "upstream", "https://github.com/castbox/Trellis.git")
        lock = repo / "trellis/presets/guru-team/source/trellis-source.json"
        lock.parent.mkdir(parents=True)
        lock.write_text(json.dumps({"schema_version": "1.0",
            "repository": "https://github.com/castbox/Trellis.git", "commit": git("rev-parse", "HEAD"),
            "parents": git("show", "-s", "--format=%P", "HEAD").split(),
            "tree": git("rev-parse", "HEAD^{tree}"),
            "cli_version": "0.6.17", "package_manager": "pnpm@10.32.1",
            "ci_run_id": 34838784963}))
        return repo, source

    def test_skill_eval_docs_distinguish_codex_execution_roots_by_mode(self) -> None:
        docs = [
            REPO / ".trellis/spec/workflow/quality-guidelines.md",
            REPO / ".trellis/spec/workflow/companion-scripts.md",
            REPO / ".trellis/spec/docs/public-docs.md",
            REPO / "trellis/presets/guru-team/spec/workflow/quality-guidelines.md",
            REPO / "trellis/presets/guru-team/spec/workflow/companion-scripts.md",
        ]
        for path in docs:
            with self.subTest(path=path.relative_to(REPO)):
                text = path.read_text(encoding="utf-8")
                self.assertIn("post_owner", text)
                self.assertIn("semantic_authoring", text)
                self.assertIn("trusted Git root", text)
                self.assertIn("isolated model root", text)
                self.assertIn("--skip-git-repo-check", text)
                self.assertNotIn("Codex uses a trusted Git root", text)
                self.assertNotIn("Codex 使用 trusted Git root", text)

    def test_current_platform_docs_use_two_layer_platform_authority(self) -> None:
        expected = {
            REPO / ".trellis/spec/preset/installer.md": (
                "pinned upstream `AI_TOOLS`",
                "Antigravity, Claude, Codex, and Cursor",
                "exact installed selection",
            ),
            REPO / ".trellis/spec/preset/overlay-guidelines.md": (
                "pinned upstream `AI_TOOLS`",
                "Antigravity, Claude, Codex, and Cursor",
                "exact installed selection",
            ),
            REPO / ".trellis/spec/preset/upstream-ownership.md": (
                "does not define the platform inventory",
                "does not define dogfood selection",
            ),
        }
        stale = (
            "Guru-supported projections",
            "deferred upstream platforms",
            "all four platforms",
            "exactly four overlay files",
        )
        for path, required in expected.items():
            with self.subTest(path=path.relative_to(REPO)):
                text = path.read_text(encoding="utf-8")
                for phrase in required:
                    self.assertIn(phrase, text)
                for phrase in stale:
                    self.assertNotIn(phrase, text)

    def test_fork_source_uses_real_node_esm_entry_and_observed_identity(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            repo, source = self.fork_fixture(Path(directory))
            result = self.matrix.validate_fork_source(repo, source)
            self.assertEqual(result["cli_version"], "0.6.17")
            self.assertEqual(result["ci_run_id"], 34838784963)
            self.assertEqual(result["command"][1], str(source / "packages/cli/bin/trellis.js"))
            self.assertEqual(result["template_count"], 1)
            self.assertEqual(result["commit"], json.loads((repo /
                "trellis/presets/guru-team/source/trellis-source.json").read_text())["commit"])
            self.assertEqual(result["parents"], json.loads((repo /
                "trellis/presets/guru-team/source/trellis-source.json").read_text())["parents"])
            self.assertEqual(result["tree"], json.loads((repo /
                "trellis/presets/guru-team/source/trellis-source.json").read_text())["tree"])

    def test_current_source_requires_positive_integer_ci_identity(self):
        for value in (None, 0, -1, True, "34838784963"):
            with self.subTest(value=value), tempfile.TemporaryDirectory() as directory:
                repo, source = self.fork_fixture(Path(directory))
                path = repo / "trellis/presets/guru-team/source/trellis-source.json"
                lock = json.loads(path.read_text())
                lock["ci_run_id"] = value
                path.write_text(json.dumps(lock))
                with self.assertRaisesRegex(self.matrix.MatrixError, "invalid Trellis source lock"):
                    self.matrix.validate_fork_source(repo, source)

    def test_current_source_requires_full_parent_and_tree_identity(self):
        mutations = (
            ("parents", None),
            ("parents", []),
            ("parents", ["short"]),
            ("tree", None),
            ("tree", "short"),
        )
        for key, value in mutations:
            with self.subTest(key=key, value=value), tempfile.TemporaryDirectory() as directory:
                repo, source = self.fork_fixture(Path(directory))
                path = repo / "trellis/presets/guru-team/source/trellis-source.json"
                lock = json.loads(path.read_text())
                lock[key] = value
                path.write_text(json.dumps(lock))
                with self.assertRaisesRegex(self.matrix.MatrixError, "invalid Trellis source lock"):
                    self.matrix.validate_fork_source(repo, source)

    def test_ci_run_must_match_completed_successful_source(self):
        for update in ({"id": 1}, {"head_sha": "0" * 40},
                       {"status": "in_progress"}, {"conclusion": "failure"},
                       {"repository": {"full_name": "other/Trellis"}}):
            with self.subTest(update=update), tempfile.TemporaryDirectory() as directory:
                repo, source = self.fork_fixture(Path(directory))
                with mock_fork_ci(self.matrix, **update), self.assertRaisesRegex(
                    self.matrix.MatrixError, "fork CI run identity/status"
                ):
                    self.matrix.validate_fork_source(repo, source)

    def test_ci_success_does_not_replace_local_build_marker(self):
        with tempfile.TemporaryDirectory() as directory:
            repo, source = self.fork_fixture(Path(directory))
            (source / "packages/cli/dist/.guru-source-commit").unlink()
            with self.assertRaisesRegex(self.matrix.MatrixError, "stale fork build origin"):
                self.matrix.validate_fork_source(repo, source)

    def test_fork_source_rejects_wrong_stale_missing_and_dirty_inputs(self) -> None:
        cases = ("head", "parents", "tree", "schema", "manager", "version", "remote", "dirty", "missing", "template", "runtime")
        for case in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as directory:
                repo, source = self.fork_fixture(Path(directory))
                lock_path = repo / "trellis/presets/guru-team/source/trellis-source.json"
                lock = json.loads(lock_path.read_text())
                if case in ("head", "schema", "manager", "version"):
                    key, value = {"head": ("commit", "0" * 40), "schema": ("schema_version", "2.0"),
                                  "manager": ("package_manager", "pnpm@9.0.0"),
                                  "version": ("cli_version", "0.6.15")}[case]
                    lock[key] = value
                    lock_path.write_text(json.dumps(lock))
                elif case == "parents":
                    lock["parents"] = list(reversed(lock["parents"]))
                    lock_path.write_text(json.dumps(lock))
                elif case == "tree":
                    lock["tree"] = "0" * 40
                    lock_path.write_text(json.dumps(lock))
                elif case == "remote":
                    subprocess.run(("git", "remote", "set-url", "upstream",
                                    "https://github.com/mindfold-ai/Trellis.git"), cwd=source, check=True)
                elif case == "dirty":
                    (source / "packages/cli/bin/trellis.js").write_text("changed\n")
                elif case == "missing":
                    (source / "packages/cli/dist/cli/index.js").unlink()
                elif case == "template":
                    (source / "packages/cli/dist/templates/trellis/example.md").write_text("old\n")
                else:
                    (source / "packages/cli/dist/cli/index.js").write_text('console.log("0.6.15");\n')
                with self.assertRaises(self.matrix.MatrixError):
                    self.matrix.validate_fork_source(repo, source)

    def test_full_mode_blocks_before_creating_resources(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repo, source = self.fork_fixture(root)
            args = argparse.Namespace(repo_root=repo, fork_source=source,
                                      mode="full", work_root=root / "work")
            with self.assertRaisesRegex(self.matrix.MatrixError, "requires --predecessor-source") as raised:
                self.matrix.run_matrix(args)
            failure = self.matrix.matrix_failure_payload(raised.exception)["failure"]
            self.assertEqual(failure["stage"], "pre-matrix")
            self.assertEqual(failure["command_label"], "predecessor-source-validation")
            self.assertFalse(args.work_root.exists())

    def test_full_public_dispatch_reaches_catalog_with_verified_sources(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repo, source = self.fork_fixture(root)
            commit = json.loads((repo / "trellis/presets/guru-team/source/trellis-source.json").read_text())["commit"]
            args = argparse.Namespace(repo_root=repo, fork_source=source, mode="full",
                predecessor_source=source, predecessor_commit=commit, before_cli="0.6.17")
            with mock.patch.object(self.matrix, "_run_historical_matrix", return_value={"status": "passed"}) as catalog:
                self.assertEqual(self.matrix.run_matrix(args), {"status": "passed"})
            catalog.assert_called_once()
            self.assertEqual(catalog.call_args.kwargs["predecessor"]["commit"], commit)
            self.assertEqual(catalog.call_args.kwargs["source"]["command"],
                             catalog.call_args.kwargs["predecessor"]["command"])
            self.assertEqual(args.target_cli, "0.6.17")

    def test_predecessor_accepts_flat_build_and_rejects_wrong_identity(self) -> None:
        import shutil

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repo, source = self.fork_fixture(root)
            flat = root / "old fork"
            shutil.copytree(source / "packages/cli", flat)
            (flat / ".gitignore").write_text("dist/\n")
            def git(*args):
                return subprocess.run(("git", *args), cwd=flat, check=True,
                                      text=True, capture_output=True).stdout.strip()
            git("init", "-q")
            git("add", ".")
            git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "flat")
            (flat / "dist/.guru-source-commit").write_text(git("rev-parse", "HEAD") + "\n")
            git("remote", "add", "origin", "https://github.com/castbox/Trellis.git")
            args = argparse.Namespace(repo_root=repo, predecessor_source=flat,
                predecessor_commit=git("rev-parse", "HEAD"), before_cli="0.6.17")
            result = self.matrix.validate_predecessor_source(args)
            self.assertEqual(result["command"][1], str(flat.resolve() / "bin/trellis.js"))
            args.before_cli = "0.6.5"
            with self.assertRaisesRegex(self.matrix.MatrixError, "version/package manager"):
                self.matrix.validate_predecessor_source(args)
            args.before_cli = "0.6.17"
            args.predecessor_commit = "0" * 40
            with self.assertRaisesRegex(self.matrix.MatrixError, "HEAD"):
                self.matrix.validate_predecessor_source(args)

    def test_full_catalog_runs_cells_parallel_check_and_owner_representative(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            repo, source = self.fork_fixture(root)
            commit = json.loads((repo / "trellis/presets/guru-team/source/trellis-source.json").read_text())["commit"]
            args = argparse.Namespace(repo_root=repo, fork_source=source, mode="full",
                predecessor_source=source, predecessor_commit=commit, before_cli="0.6.17",
                before_tag="before", work_root=root / "install/matrix", workflow_source="fixture",
                allow_local_sample=False)
            cells = [{"cell_id": "codex-" + scenario, "platform": "codex", "scenario": scenario}
                     for scenario in ("clean", "existing")]
            def cell(**kwargs):
                target = kwargs["cell_root"] / "project"
                target.mkdir()
                (target / "installed-marker").write_text("installed")
                self.assertEqual(kwargs["predecessor"]["commit"], commit)
                return {"status": "passed", "workflow_sample": "exact_marketplace"}
            real_run = self.matrix._run
            def run(command, **kwargs):
                if any(str(part).endswith("verify_installed_parallel_finish.py") for part in command):
                    return '{"status":"passed"}'
                return real_run(command, **kwargs)
            with mock.patch.object(self.matrix, "build_matrix", return_value={
                    "cells": cells, "platform_inventory_sha256": "platforms", "matrix_sha256": "matrix"}), \
                 mock.patch.object(self.matrix, "source_state", return_value={"head": commit, "identity_sha256": "state"}), \
                 mock.patch.object(self.matrix, "resolve_before_tag", return_value={
                    "before_tag": "before", "before_commit": commit, "before_tag_object": commit}), \
                 mock.patch.object(self.matrix, "_run_cell", side_effect=cell) as run_cell, \
                 mock.patch.object(self.matrix, "_run", side_effect=run):
                result = self.matrix.run_matrix(args)
            self.assertEqual(run_cell.call_count, 2)
            self.assertEqual(result["mode"], "full")
            self.assertEqual(result["parallel_finish"]["status"], "passed")
            self.assertEqual((root / "install/project/installed-marker").read_text(), "installed")

    def test_existing_cell_seeds_before_command_then_calls_public_tools_owner(self) -> None:
        for maintenance_exit in ("tools_upgraded", "upgraded"):
            with self.subTest(maintenance_exit=maintenance_exit):
                self._assert_existing_cell_maintenance_preimage(maintenance_exit)

    def _assert_existing_cell_maintenance_preimage(self, maintenance_exit: str) -> None:
        import apply_guru_team_trellis_preset as preset

        # Exercise coordinator handoff and the real hash/renderer gate. External
        # installation and maintenance are isolated; this is not writer evidence.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            self.template_fixture(root)
            init_agents = (root / "AGENTS.md").read_bytes()
            maintenance_agents = (
                init_agents + (preset.AGENTS_AI_FIRST_START_MARKER
                + "\npredecessor guidance\n" + preset.AGENTS_AI_FIRST_END_MARKER
                + "\n").encode()
            )
            before = ("node", "/before/bin/trellis.js")
            target = ("node", "/target/packages/cli/bin/trellis.js")
            projection = {
                "projection_sha256": "projection",
                "schema_version": "1.0",
                "extension": {
                    "extension_id": "guru-team",
                    "version": "0.6.17-guru.test",
                    "target_trellis_cli": "0.6.17",
                    "requires_trellis_cli": "0.6.17",
                    "tested_trellis_cli": ["0.6.17"],
                },
                "workflow": {},
                "task_data": {},
                "docs_authority": {},
            }
            predecessor_extension = {
                "version": "0.6.16-guru.41",
                "target_trellis_cli": "0.6.16",
                "public_api": {
                    "managed_paths": [
                        ".agents/skills/guru-*/",
                        ".codex/skills/guru-*/",
                        ".cursor/skills/guru-*/",
                        ".claude/skills/guru-*/",
                    ]
                },
            }
            workflow_bytes = b"before workflow\n"
            def export_tree(_repo, _tag, destination, _archive):
                workflow = destination / "trellis/workflows/guru-team/workflow.md"
                workflow.parent.mkdir(parents=True)
                workflow.write_bytes(workflow_bytes)
            def install_workflow(project, *unused):
                workflow = project / ".trellis/workflow.md"
                workflow.parent.mkdir(parents=True)
                workflow.write_bytes(workflow_bytes)
                self.template_fixture(project)
                return False
            def load_json(path):
                if path.name == "guru-team-extension.json":
                    return predecessor_extension
                if path.name == ".template-hashes.json":
                    return json.loads(path.read_text())
                return {"extension": predecessor_extension}
            def apply_preset(_source, project, _platform, log, **unused):
                original = (project / "AGENTS.md").read_bytes()
                (project / "AGENTS.md").write_bytes(
                    maintenance_agents if log.name == "preset-initial.log"
                    else preset.render_agents_ai_first_principles(original)
                )
                return {}
            def maintain(_source, project, *unused):
                self.assertEqual((project / "AGENTS.md").read_bytes(), maintenance_agents)
                baseline = maintenance_agents if maintenance_exit == "tools_upgraded" else init_agents
                # Model the external writer's baseline update and renderer output.
                self.template_fixture(project, baseline)
                (project / "AGENTS.md").write_bytes(preset.render_agents_ai_first_principles(baseline))
                return {"exit_id": maintenance_exit}
            def validate(project, *unused, agents_preimage):
                expected = maintenance_agents if maintenance_exit == "tools_upgraded" else init_agents
                self.assertEqual(agents_preimage, expected)
                gate = self.matrix._assert_template_hashes(project, root, agents_preimage)
                self.assertEqual(gate["known_preset_projection_paths"], ["AGENTS.md"])
                return {}
            with mock.patch.object(self.matrix, "validate_fork_source", return_value={"command": target}), \
                 mock.patch.object(self.matrix, "_init_git_repo"), \
                 mock.patch.object(self.matrix, "_assert_version", side_effect=["0.6.5", "0.6.17"]), \
                 mock.patch.object(self.matrix, "_checkout_predecessor_source", side_effect=export_tree), \
                 mock.patch.object(self.matrix, "_install_workflow", side_effect=install_workflow) as init, \
                 mock.patch.object(self.matrix, "_docs_authority_snapshot", return_value={}), \
                 mock.patch.object(self.matrix, "_apply_preset", side_effect=apply_preset), \
                 mock.patch.object(self.matrix, "predecessor_capability_projection", return_value=projection), \
                 mock.patch.object(self.matrix, "predecessor_installed_capability_projection", return_value=projection), \
                 mock.patch.object(self.matrix, "capability_projection", return_value=projection), \
                 mock.patch.object(self.matrix, "installed_capability_projection", return_value=projection), \
                 mock.patch.object(self.matrix, "_load_json", side_effect=load_json), \
                 mock.patch.object(self.matrix, "_run", side_effect=["This will UPGRADE", ""]) as run, \
                 mock.patch.object(self.matrix, "_workflow_source_requires_local_sample", return_value=False), \
                 mock.patch.object(self.matrix, "_preview_and_switch_workflow") as switch, \
                 mock.patch.object(self.matrix, "_upgrade_bootstrap_fixture", side_effect=maintain) as upgrade, \
                 mock.patch.object(self.matrix, "_assert_docs_authority"), \
                 mock.patch.object(self.matrix, "compare_capabilities", return_value={"comparison_sha256": "comparison"}), \
                 mock.patch.object(self.matrix, "_assert_projection_consistency"), \
                 mock.patch.object(self.matrix, "validate_cell", side_effect=validate):
                result = self.matrix._run_cell(repo_root=root, cell_root=root / "cell", platform="codex",
                    scenario="existing", workflow_source="fixture", before_tag="before",
                    before_cli="0.6.16", target_cli="0.6.17", allow_local_sample=False,
                    fork_source=root / "fork", predecessor={"command": before})
            self.assertEqual(init.call_args.args[1], before)
            run.assert_not_called()
            switch.assert_not_called()
            self.assertEqual(upgrade.call_args.args[:4],
                             (root, root / "cell/project", root / "fork", "fixture"))
            expected_mode = ("source_locked_tools_upgrade" if maintenance_exit == "tools_upgraded"
                             else "source_locked_installation_upgrade")
            self.assertEqual(result["update_mode"], expected_mode)
            self.assertEqual(result["workflow_sample"], expected_mode)

    def test_existing_cell_uses_supported_predecessor_seed_for_new_platform(self) -> None:
        predecessor_extension = {
            "public_api": {
                "managed_paths": [
                    ".agents/skills/guru-*/",
                    ".codex/skills/guru-*/",
                    ".cursor/skills/guru-*/",
                    ".claude/skills/guru-*/",
                ]
            }
        }
        self.assertEqual(
            self.matrix._predecessor_seed_platform(
                predecessor_extension, "opencode"
            ),
            "codex",
        )
        self.assertEqual(
            self.matrix._predecessor_seed_platform(
                predecessor_extension, "cursor"
            ),
            "cursor",
        )

    def test_existing_fixture_refuses_unreviewed_task_projection(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "project"
            manifest = target / ".trellis/guru-team/extension.json"
            manifest.parent.mkdir(parents=True)
            manifest.write_text(json.dumps({"extension": {"version": "0.7.0-guru.3"}}))
            preview = {"result": {"inventory": {"workspaces": [{
                "root": str(target), "local_sessions": [],
                "tasks": [{"task_ref": ".trellis/tasks/business"}],
            }], "common_sessions": [], "branch_bindings": []}}}
            with mock.patch.object(self.matrix, "_git", return_value="a" * 40), \
                 mock.patch.object(self.matrix, "_run", return_value=json.dumps(preview)) as run:
                with self.assertRaisesRegex(self.matrix.MatrixError, "exactly the init-owned bootstrap"):
                    self.matrix._upgrade_bootstrap_fixture(
                        root, target, root, "gh:castbox/guru-trellis/trellis#" + "a" * 40, root, {},
                    )
            self.assertEqual(run.call_count, 1)
            self.assertEqual(Path(run.call_args.args[0][0]).name, "preview.sh")

    def test_native_bootstrap_tools_freezes_one_original_owner_plan(self) -> None:
        import base64

        runtime = REPO / "trellis/skills/guru-team"
        package = runtime / "packages/guru-upgrade-tools"
        with mock.patch.object(sys, "path", [str(runtime), *sys.path]):
            spec = importlib.util.spec_from_file_location("matrix_tools_owner", package / "runtime/tools_owner.py")
            owner = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(owner)
            installer = owner.legacy_owner(package).installer(REPO)
        content = "# 项目规则\n保留用户正文。\n"
        snapshot = {"content_base64": base64.b64encode(content.encode()).decode(),
                    "sha256": hashlib.sha256(content.encode()).hexdigest(), "mode": 0o644}
        other = {"path": ".trellis/config.yaml", "source": {"sha256": "other"},
                 "status": "conflict", "required": False}
        capability = {"tools_custom_instruction": {"path": "AGENTS.md", "action": "custom"}}
        for status in ("unchanged", "conflict"):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                workflow = root / "trellis/workflows/guru-team/workflow.md"
                workflow.parent.mkdir(parents=True)
                workflow.write_text("canonical workflow")
                transport = mock.Mock()
                transport._invoke.return_value = {"contract": {"cli_version": "cli", "core_version": "core"},
                                                   "core_package_root": str(root / "core")}
                transport.package_digest.return_value = "digest"
                responses = [{"result": {"public_tools": {"files": [
                    {"path": "AGENTS.md", "source": snapshot, "status": status, "required": False}, other]}}},
                    {"result": {"plan": {"upstream_plan": {"operation_id": "original"}}}},
                    {"exit_id": "tools_upgraded", "unverified": []}]
                with mock.patch.object(self.matrix.importlib.util, "spec_from_file_location"), \
                     mock.patch.object(self.matrix.importlib.util, "module_from_spec", return_value=transport), \
                     mock.patch.object(self.matrix, "_run", side_effect=[json.dumps(row) for row in responses]) as run:
                    result = self.matrix._upgrade_native_bootstrap_tools(root, root / "target", root / "fork",
                        "a" * 40, {"install": {"selected_platforms": ["codex"]}}, root, {})
                self.assertEqual(result, responses[-1])
                self.assertEqual([Path(call.args[0][0]).name for call in run.call_args_list],
                                 ["preview.sh", "prepare.sh", "invoke.sh"])
                frozen = root / "tools-plan.json"
                self.assertEqual(json.loads(frozen.read_text()), responses[1]["result"]["plan"])
                self.assertEqual(run.call_args_list[-1].args[0][-2:], ("--plan", str(frozen)))
                request = json.loads((root / "tools-prepare.json").read_text())
                tools = request["tools_input"]
                self.assertEqual(tools["workflow"]["content"], "canonical workflow")
                decisions = tools["file_decisions"]
                self.assertEqual([row for row in decisions if row["path"] == "AGENTS.md"],
                                 [{"path": "AGENTS.md", "source": snapshot, "action": "custom", "content": content}])
                self.assertEqual([row for row in decisions if row["path"] != "AGENTS.md"],
                                 [{"path": other["path"], "source": other["source"], "action": "preserve"}])
                composed = owner.compose_agents_input(tools, installer, capability)
                self.assertEqual(composed["file_decisions"][0]["source"], snapshot)
                self.assertTrue(composed["file_decisions"][0]["content"].startswith(content))
                self.assertEqual(composed["file_decisions"][0]["content"].count(installer.AGENTS_AI_FIRST_START_MARKER), 1)
                self.assertEqual(tools["file_decisions"][0]["content"], content)
                self.assertEqual(request["upstream_source"]["dependency_mode"], "source_locked")

    def test_bootstrap_schema_selects_original_owner_and_preserves_artifacts(self) -> None:
        import base64
        import hashlib
        for schema in ("1.0", "2.0"):
            with self.subTest(schema=schema), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                target = root / "project"
                ref = ".trellis/tasks/00-bootstrap-guidelines"
                task_path = target / ref / "task.json"
                task_path.parent.mkdir(parents=True)
                task_path.write_text(json.dumps({"schema_version": schema,
                    "lifecycle_generation": 0, "deliveries": []}))
                original = {"content_base64": base64.b64encode(task_path.read_bytes()).decode(),
                    "sha256": hashlib.sha256(task_path.read_bytes()).hexdigest(), "mode": 0o644}
                artifact_path = target / ref / "prd.md"
                artifact_content = "# Bootstrap guidelines\n保留原始文档。\n".encode()
                artifact_path.write_bytes(artifact_content)
                artifact_path.chmod(0o644)
                artifact_identity = {"sha256": hashlib.sha256(artifact_content).hexdigest(),
                                     "mode": 0o644}
                manifest = target / ".trellis/guru-team/extension.json"
                manifest.parent.mkdir(parents=True)
                manifest.write_text(json.dumps({"extension": {"version": "0.7.0-guru.4"},
                    "install": {"selected_platforms": ["codex"]}}))
                workflow = root / "trellis/workflows/guru-team/workflow.md"
                workflow.parent.mkdir(parents=True)
                workflow.write_text("[trellis-runtime-contract]{}[/trellis-runtime-contract]")
                workspace = {"root": str(target), "local_sessions": [], "tasks": [{
                    "task_ref": ref, "source": original, "artifacts": {ref + "/prd.md": artifact_identity}}],
                    "prospective_templates": {"files": [], "contents": {}, "candidate_sha256": "a" * 64},
                    "receipt_source": {"content_base64": base64.b64encode(b'{"hashes":{}}').decode()},
                    "workflow_source": None, "version_source": None}
                preview = {"result": {"inventory": {"workspaces": [workspace],
                    "common_sessions": [], "branch_bindings": []}, "installed_core": "old",
                    "source_candidate": {}, "fork_candidate": {}}}
                with mock.patch.object(self.matrix, "_git", return_value="a" * 40), \
                     mock.patch.object(self.matrix, "_run", side_effect=[json.dumps(preview),
                        json.dumps({"result": {}}), json.dumps({"exit_id": "upgraded", "unverified": []})]) as run, \
                     mock.patch.object(self.matrix, "_upgrade_native_bootstrap_tools",
                        return_value={"exit_id": "tools_upgraded", "unverified": []}) as tools:
                    result = self.matrix._upgrade_bootstrap_fixture(root, target, root,
                        "gh:castbox/guru-trellis/trellis#" + "a" * 40, root, {})
                self.assertEqual(task_path.read_bytes(), base64.b64decode(original["content_base64"]))
                self.assertEqual(artifact_path.read_bytes(), artifact_content)
                self.assertEqual(artifact_path.stat().st_mode & 0o777, 0o644)
                if schema == "2.0":
                    self.assertEqual(result["exit_id"], "tools_upgraded")
                    tools.assert_called_once()
                    self.assertEqual(run.call_count, 1)
                else:
                    tools.assert_not_called()
                    self.assertEqual(result["exit_id"], "upgraded")
                    plan = json.loads((root / "upgrade-plan.json").read_text())
                    self.assertEqual(plan["core_plan"]["tasks"][0]["disposition"], "defer")
                    self.assertEqual(plan["core_plan"]["tasks"][0]["source_task_schema"], "1.0")

    def test_install_workflow_omits_task_personnel_identity(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target"
            target.mkdir()
            with mock.patch.object(
                self.matrix, "_workflow_source_requires_local_sample", return_value=False
            ), mock.patch.object(self.matrix, "_run") as runner:
                self.matrix._install_workflow(
                    target,
                    ("node", "trellis.js"),
                    {},
                    "codex",
                    "fixture",
                    root,
                    False,
                    "0.7.0-castbox.1",
                    root / "install.log",
                )
                command = runner.call_args.args[0]
                self.assertEqual(command[:4], ("node", "trellis.js", "init", "-y"))
                self.assertTrue({"--user", "--creator", "--assignee"}.isdisjoint(command))

    def test_install_workflow_uses_custom_init_and_local_candidate_only_with_sample_permission(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target"
            target.mkdir()
            candidate = root / "trellis/workflows/guru-team/workflow.md"
            candidate.parent.mkdir(parents=True)
            candidate.write_text("# Local candidate\n", encoding="utf-8")
            installed = target / ".trellis/workflow.md"
            installed.parent.mkdir()
            installed.write_text("# Before init\n", encoding="utf-8")
            def custom_init(command, **kwargs):
                self.assertEqual(command, (
                    "node", "trellis.js", "init", "-y", "--codex",
                    "--workflow", "guru-team", "--workflow-source",
                    "gh:castbox/guru-trellis/trellis#main",
                ))
                self.assertEqual(kwargs["cwd"], target)
                installed.write_text("# Public marketplace workflow\n", encoding="utf-8")
            with mock.patch.object(
                self.matrix, "_workflow_source_requires_local_sample", return_value=True
            ), mock.patch.object(self.matrix, "_run", side_effect=custom_init) as runner:
                with self.assertRaisesRegex(self.matrix.MatrixError, "TRELLIS_ALLOW_PUBLIC_MARKETPLACE_SAMPLE"):
                    self.matrix._install_workflow(
                        target, ("node", "trellis.js"), {}, "codex",
                        "gh:castbox/guru-trellis/trellis#main", root, False,
                        "fixture", root / "init.log",
                    )
                runner.assert_not_called()
                self.assertEqual(installed.read_text(), "# Before init\n")
                local_sample = self.matrix._install_workflow(
                    target,
                    ("node", "trellis.js"),
                    {},
                    "codex",
                    "gh:castbox/guru-trellis/trellis#main",
                    root,
                    True,
                    "0.6.17",
                    root / "init.log",
                )
            self.assertTrue(local_sample)
            runner.assert_called_once()
            self.assertEqual(installed.read_text(encoding="utf-8"), "# Local candidate\n")

    def test_local_sample_workflow_switch_uses_exact_local_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target"
            workflow = target / ".trellis/workflow.md"
            workflow.parent.mkdir(parents=True)
            workflow.write_text("# Previous\n", encoding="utf-8")
            previous = root / "previous/trellis/workflows/guru-team/workflow.md"
            previous.parent.mkdir(parents=True)
            previous.write_text("# Previous\n", encoding="utf-8")
            candidate = root / "trellis/workflows/guru-team/workflow.md"
            candidate.parent.mkdir(parents=True)
            candidate.write_text(
                '# Candidate\n<!-- guru-routing-reference: {"path":"references/routing.md"} -->\n',
                encoding="utf-8",
            )
            routing = candidate.parent / "references/routing.md"
            routing.parent.mkdir()
            routing.write_text('<!-- guru-skill-invoke: {"skill":"guru-sync-base","required":true} -->\n', encoding="utf-8")
            with mock.patch.object(self.matrix, "_run") as runner:
                self.matrix._preview_and_switch_workflow(
                    target,
                    ("node", "trellis.js"),
                    {},
                    "gh:castbox/guru-trellis/trellis#main",
                    root,
                    previous,
                    True,
                    root / "work",
                )
            runner.assert_not_called()
            self.assertEqual(workflow.read_bytes(), candidate.read_bytes())
            self.assertFalse((target / ".trellis/workflow.md.new").exists())
            self.assertFalse((target / ".trellis/workflow.md.bak").exists())

    def test_standalone_shell_env_forwards_default_and_explicit_selections(self) -> None:
        import shutil
        import sys

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shell = root / VERIFIER.relative_to(REPO)
            shell.parent.mkdir(parents=True)
            shutil.copy2(VERIFIER, shell)
            runtime = root / "trellis/skills/guru-team/runtime"
            runtime.mkdir(parents=True)
            (runtime / "bootstrap.py").write_text('print("{}")\n')
            resolver = runtime / "resolve-python.sh"
            resolver.write_text(f'#!/bin/sh\nshift 2\nexec "{sys.executable}" "$@"\n')
            resolver.chmod(0o755)
            helpers = shell.parent / "verify-throwaway-runtime-helpers.sh"
            helpers.write_text(f'source_python() {{ "{sys.executable}" "$@"; }}\nassert_source_runtime_checkpoint() {{ :; }}\n')
            scripts = shell.parent.parent / "python"
            scripts.mkdir()
            (scripts / "verify_throwaway_python_routing.py").write_text('print("{}")\n')
            (scripts / MATRIX_HELPER.name).write_text(
                'import json, sys\n'
                'if sys.argv[1] == "validate-source":\n'
                '  print(json.dumps({"status":"passed"}))\n'
                '  raise SystemExit(0)\n'
                'mode = sys.argv[sys.argv.index("--mode") + 1]\n'
                'platform = sys.argv[sys.argv.index("--platform") + 1] if "--platform" in sys.argv else None\n'
                'print(json.dumps({"status":"passed","mode":mode,"platform":platform,"argv":sys.argv[1:]}))\n'
            )
            (scripts / PLATFORM_SELECTION_HELPER.name).write_text(
                'import json, sys\n'
                'if sys.argv[1] == "inventory-lines": print("antigravity\\nclaude\\ncodex\\ncursor\\nopencode")\n'
                'elif sys.argv[1] == "validate-upgrade": print(json.dumps({"status":"passed"}))\n'
                'else:\n'
                '  platforms = [sys.argv[i+1] for i, value in enumerate(sys.argv) if value == "--platform"]\n'
                '  print(json.dumps({"status":"passed","mode":sys.argv[sys.argv.index("--mode")+1],"selected_platforms":platforms}))\n'
            )
            env = {**os.environ, "TRELLIS_FORK_SOURCE": str(root / "target fork"),
                   "TRELLIS_PREDECESSOR_SOURCE": str(root / "before fork"),
                   "TRELLIS_PREDECESSOR_COMMIT": "a" * 40}
            for options, expected_mode, expected_source, expected_tag, expected_cli, expected_platforms in (
                ([], "focused", env["TRELLIS_FORK_SOURCE"], "v0.6.5-guru.10", "0.6.5", ["antigravity", "claude", "codex", "cursor"]),
                (["--mode", "focused", "--fork-source", str(root / "explicit fork"), "--platform", "opencode"], "focused", str(root / "explicit fork"), "v0.6.5-guru.10", "0.6.5", ["opencode"]),
                (["--mode", "full", "--platform", "codex"], "full", env["TRELLIS_FORK_SOURCE"], "v0.6.5-guru.10", "0.6.5", ["codex"]),
                (["--mode", "existing", "--before-tag", "v0.6.16-guru.1", "--before-cli", "0.6.16", "--platform", "cursor"], "existing", env["TRELLIS_FORK_SOURCE"], "v0.6.16-guru.1", "0.6.16", ["cursor"]),
            ):
                result = subprocess.run([str(shell), str(root / expected_mode), *options],
                                        env=env, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                payload = json.loads(result.stdout.splitlines()[-1])
                self.assertEqual(payload["mode"], expected_mode)
                self.assertEqual(payload["selected_platforms"], expected_platforms)
                for platform in expected_platforms:
                    matrix_payload = json.loads((root / expected_mode /
                        f"matrix-{expected_mode}-{platform}.json").read_text())
                    argv = matrix_payload["argv"]
                    for flag, value in (("--mode", expected_mode), ("--fork-source", expected_source),
                        ("--predecessor-source", env["TRELLIS_PREDECESSOR_SOURCE"]),
                        ("--predecessor-commit", "a" * 40), ("--before-tag", expected_tag),
                        ("--before-cli", expected_cli), ("--platform", platform)):
                        self.assertEqual(argv[argv.index(flag) + 1], value)

    def test_upgrade_selection_uses_exact_installed_cli_flags(self) -> None:
        helper = load_platform_selection_helper()
        source = {
            "public_api": {"platform_capabilities": {"upstream_platforms": [
                {"id": "antigravity", "cli_flag": "antigravity"},
                {"id": "claude-code", "cli_flag": "claude"},
                {"id": "codex", "cli_flag": "codex"},
                {"id": "cursor", "cli_flag": "cursor"},
                {"id": "opencode", "cli_flag": "opencode"},
            ]}}
        }
        supported = helper.platform_inventory(source)
        installed = {
            section: {"selected_platforms": ["claude", "opencode"]}
            for section in ("install", "skill_packages", "overlays")
        }
        selection = helper.installed_selection(installed, supported)
        self.assertEqual(
            helper.validate_requested_selection(
                ["opencode", "claude"], selection, supported
            ),
            ("claude", "opencode"),
        )
        self.assertEqual(
            helper.platform_args(selection),
            ["--platform", "claude", "--platform", "opencode"],
        )
        with self.assertRaisesRegex(helper.SelectionError, "do not match"):
            helper.validate_requested_selection(["codex"], selection, supported)

    def test_existing_mode_runs_one_exact_predecessor_cell(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repo, source_root = self.fork_fixture(root)
            source = self.matrix.validate_fork_source(repo, source_root)
            predecessor = {"commit": "b" * 40, "command": ("node", "/before/trellis.js")}
            args = argparse.Namespace(
                repo_root=repo, fork_source=source_root, mode="existing",
                work_root=root / "work", platform="codex", workflow_source="fixture",
                allow_local_sample=False, before_tag="v0.6.16-guru.1",
                before_cli="0.6.16", target_cli=None,
                predecessor_source=root / "before", predecessor_commit="b" * 40,
            )
            cell_result = {
                "status": "passed",
                "workflow_sample": "exact_marketplace",
                "predecessor": {
                    "tag": "v0.6.16-guru.1",
                    "extension_version": "0.6.16-guru.41",
                    "trellis_cli": "0.6.16",
                },
            }
            state = {"head": "c" * 40, "identity_sha256": "source-state"}
            with mock.patch.object(self.matrix, "validate_predecessor_source", return_value=predecessor) as predecessor_check, \
                 mock.patch.object(self.matrix, "source_state", return_value=state), \
                 mock.patch.object(self.matrix, "resolve_before_tag", return_value={
                     "before_tag": "v0.6.16-guru.1", "before_tag_object": "d" * 40,
                     "before_commit": "e" * 40, "fetch_performed": False}), \
                 mock.patch.object(self.matrix, "_run_cell", return_value=cell_result) as run_cell:
                result = self.matrix.run_matrix(args)
            self.assertEqual(run_cell.call_count, 1)
            self.assertEqual(run_cell.call_args.kwargs["scenario"], "existing")
            self.assertEqual(run_cell.call_args.kwargs["before_tag"], "v0.6.16-guru.1")
            self.assertFalse(run_cell.call_args.kwargs["run_cumulative_smokes"])
            self.assertEqual(result["cell_count"], 1)
            self.assertTrue(result["predecessor_upgrade_verified"])
            self.assertFalse(result["full_matrix_verified"])
            self.assertEqual(result["cell"]["predecessor"]["extension_version"], "0.6.16-guru.41")
            self.assertTrue((args.work_root / "existing-summary.json").is_file())
            self.assertEqual(predecessor_check.call_count, 2)

    def test_release_predecessor_tags_expose_expected_extension_identity(self) -> None:
        expected = {
            "v0.6.16-guru.1": ("0.6.16-guru.41", "0.6.16"),
            "v0.6.15-guru.6": ("0.6.15-guru.40", "0.6.15"),
        }
        for tag, identity in expected.items():
            with self.subTest(tag=tag):
                manifest = json.loads(subprocess.run(
                    ("git", "show", f"{tag}:trellis/guru-team-extension.json"),
                    cwd=REPO, text=True, stdout=subprocess.PIPE, check=True,
                ).stdout)
                self.assertEqual(
                    (manifest["version"], manifest["target_trellis_cli"]), identity
                )

    def test_focused_mode_passes_exact_command_and_labels_its_boundary(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repo, source = self.fork_fixture(root)
            args = argparse.Namespace(repo_root=repo, fork_source=source, mode="focused",
                work_root=root / "work", platform="codex", workflow_source="fixture", allow_local_sample=False)
            def init(target, command, *unused):
                (target / ".trellis/spec").mkdir(parents=True)
                (target / ".trellis/guru-team").mkdir()
                (target / ".trellis/guru-team/trellis-source.json").write_bytes(
                    (repo / "trellis/presets/guru-team/source/trellis-source.json").read_bytes())
                (target / ".trellis/.version").write_text("0.6.17")
                self.template_fixture(target)
                self.assertEqual(command[1], str(source / "packages/cli/bin/trellis.js"))
                return False
            with mock.patch.object(self.matrix, "_install_workflow", side_effect=init), \
                 mock.patch.object(self.matrix, "_apply_preset", return_value={}), \
                 mock.patch.object(self.matrix, "_assert_template_hashes", return_value={}), \
                 mock.patch.object(
                     self.matrix,
                     "verify_native_platform_load",
                     return_value={"status": "passed", "actual_load": "projection_parity"},
                 ) as native_load, \
                 mock.patch.object(self.matrix, "_verify_focused_sessions", return_value={"status": "passed"}) as sessions, \
                 mock.patch.object(self.matrix, "_run", wraps=self.matrix._run) as runner, \
                 mock.patch.object(self.matrix, "_preview_and_switch_workflow"):
                result = self.matrix.run_matrix(args)
            updates = [call.args[0] for call in runner.call_args_list if "update" in call.args[0]]
            self.assertEqual(updates, [(*result["source"]["command"], "update", "--skip-all")] * 2)
            self.assertEqual(result["same_candidate_update_count"], 2)
            self.assertFalse(result["predecessor_upgrade_verified"])
            self.assertFalse(result["full_matrix_verified"])
            self.assertTrue((args.work_root / "focused-summary.json").is_file())
            native_load.assert_called_once_with(
                args.work_root.resolve() / "project",
                "codex",
                args.work_root.resolve() / "native-load",
            )
            sessions.assert_called_once_with(args.work_root.resolve() / "project", "codex", args.work_root.resolve())
            self.assertEqual(result["session_binding"], {"status": "passed"})

    def test_focused_session_probe_uses_installed_python_and_runtime(self):
        root = Path("/fixture/project")
        with mock.patch.object(self.matrix, "_run") as run:
            result = self.matrix._verify_focused_sessions(root, "codex", Path("/fixture/logs"))
        self.assertEqual(result["status"], "passed")
        self.assertEqual(run.call_args.args[0], (
            str(root / ".trellis/guru-team/runtime/resolve-python.sh"),
            str(root), str(root / ".trellis/guru-team/runtime"),
            str(MATRIX_HELPER.with_name("fork_session_probe.py")),
            str(root / ".trellis/scripts"), str(root / ".codex/hooks")))
        self.assertEqual(run.call_args.kwargs["cwd"], root)

    def test_focused_session_probe_executes_real_resolver_argument_contract(self):
        import shutil
        import sys

        with tempfile.TemporaryDirectory(prefix="focused resolver ") as directory:
            work = Path(directory).resolve()
            target, probes = work / "target project", work / "source probes"
            runtime = target / ".trellis/guru-team/runtime"
            state = target / ".trellis/.runtime/guru-team/python"
            identity = "a" * 24
            interpreter = work / "cache" / identity / "venv/bin/python"
            for path in (runtime, state, probes, interpreter.parent):
                path.mkdir(parents=True)
            interpreter.symlink_to(sys.executable)
            for name in ("resolve-python.sh", "manage-python.sh"):
                shutil.copy2(REPO / "trellis/skills/guru-team/runtime" / name, runtime / name)
            # Real shell and Python processes; only the environment owner's
            # resolve/exec body and the final probe are unit substitutes.
            receipt = work / "bootstrap-argv.json"
            (runtime / "bootstrap.py").write_text(
                "import json, os, sys\nfrom pathlib import Path\n"
                f"Path({str(receipt)!r}).write_text(json.dumps(sys.argv))\n"
                "command=sys.argv[sys.argv.index('--')+1:]\n"
                f"os.execv({str(interpreter)!r}, [{str(interpreter)!r}, *command])\n")
            (probes / "fork_session_probe.py").write_text(
                "import json, sys\nfrom pathlib import Path\n"
                f"Path({str(work / 'probe-argv.json')!r}).write_text(json.dumps(sys.argv))\n")
            with mock.patch.object(self.matrix, "SCRIPT_ROOT", probes), \
                 mock.patch.dict(os.environ, {"GURU_TEAM_PYTHON_CACHE_ROOT": str(work / "cache")}):
                result = self.matrix._verify_focused_sessions(target, "codex", work)
            self.assertEqual(result["status"], "passed")
            self.assertEqual(json.loads((work / "bootstrap-argv.json").read_text()), [
                str(runtime / "bootstrap.py"), "--repo", str(target),
                "--runtime-assets", str(runtime), "--exec-active", "--",
                str(probes / "fork_session_probe.py"), str(target / ".trellis/scripts"),
                str(target / ".codex/hooks")])
            self.assertEqual(json.loads((work / "probe-argv.json").read_text()), [
                str(probes / "fork_session_probe.py"), str(target / ".trellis/scripts"),
                str(target / ".codex/hooks")])

    def test_focused_non_codex_does_not_claim_session_hook_proof(self):
        with mock.patch.object(self.matrix, "_run") as run:
            result = self.matrix._verify_focused_sessions(Path("/fixture"), "claude", Path("/logs"))
        run.assert_not_called()
        self.assertEqual(result["status"], "UNVERIFIED")

    def create_shallow_before_tag_fixture(
        self,
        root: Path,
        *,
        push_tag: bool = True,
    ) -> tuple[Path, str, str, str, str]:
        remote = root / "origin.git"
        source = root / "source"
        checkout = root / "checkout"
        tag_name = "v0.6.5-guru.10"
        subprocess.run(("git", "init", "--bare", "--quiet", str(remote)), check=True)
        subprocess.run(("git", "init", "--quiet", str(source)), check=True)
        subprocess.run(
            ("git", "config", "user.email", "matrix@example.com"),
            cwd=source,
            check=True,
        )
        subprocess.run(
            ("git", "config", "user.name", "Matrix Test"),
            cwd=source,
            check=True,
        )
        tracked = source / "tracked.txt"
        tracked.write_text("before\n", encoding="utf-8")
        subprocess.run(("git", "add", "tracked.txt"), cwd=source, check=True)
        subprocess.run(
            ("git", "commit", "--quiet", "-m", "before"),
            cwd=source,
            check=True,
        )
        subprocess.run(
            ("git", "tag", "-a", tag_name, "-m", "before tag"),
            cwd=source,
            check=True,
        )
        tag_object = subprocess.run(
            ("git", "rev-parse", tag_name),
            cwd=source,
            text=True,
            stdout=subprocess.PIPE,
            check=True,
        ).stdout.strip()
        before_commit = subprocess.run(
            ("git", "rev-parse", f"{tag_name}^{{commit}}"),
            cwd=source,
            text=True,
            stdout=subprocess.PIPE,
            check=True,
        ).stdout.strip()
        tracked.write_text("candidate\n", encoding="utf-8")
        subprocess.run(("git", "add", "tracked.txt"), cwd=source, check=True)
        subprocess.run(
            ("git", "commit", "--quiet", "-m", "candidate"),
            cwd=source,
            check=True,
        )
        candidate = subprocess.run(
            ("git", "rev-parse", "HEAD"),
            cwd=source,
            text=True,
            stdout=subprocess.PIPE,
            check=True,
        ).stdout.strip()
        subprocess.run(
            ("git", "remote", "add", "origin", str(remote)),
            cwd=source,
            check=True,
        )
        subprocess.run(
            ("git", "push", "--quiet", "origin", "HEAD:refs/heads/main"),
            cwd=source,
            check=True,
        )
        if push_tag:
            subprocess.run(
                ("git", "push", "--quiet", "origin", f"refs/tags/{tag_name}"),
                cwd=source,
                check=True,
            )
        subprocess.run(("git", "init", "--quiet", str(checkout)), check=True)
        subprocess.run(
            ("git", "remote", "add", "origin", str(remote)),
            cwd=checkout,
            check=True,
        )
        subprocess.run(
            ("git", "fetch", "--depth=1", "origin", candidate),
            cwd=checkout,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True,
        )
        subprocess.run(
            ("git", "checkout", "--quiet", "--detach", "FETCH_HEAD"),
            cwd=checkout,
            check=True,
        )
        return checkout, tag_name, tag_object, before_commit, candidate

    def one_cell_matrix(self) -> dict[str, object]:
        return {
            "platform_inventory_sha256": "inventory",
            "matrix_sha256": "matrix",
            "cells": [
                {
                    "cell_id": "codex-clean",
                    "platform": "codex",
                    "scenario": "clean",
                }
            ],
        }

    def matrix_args(
        self,
        checkout: Path,
        work_root: Path,
        before_tag: str,
    ) -> argparse.Namespace:
        return argparse.Namespace(
            repo_root=checkout,
            work_root=work_root,
            workflow_source="gh:castbox/guru-trellis/trellis#candidate",
            before_tag=before_tag,
            before_cli="0.6.5",
            target_cli="0.6.15",
            allow_local_sample=False,
            fork_source=checkout,
        )

    def test_default_entry_delegates_to_live_manifest_matrix(self) -> None:
        dispatch = self.text.index('RESULT_FILES=()')
        segment = self.text[dispatch:]
        self.assertIn('source_python "$COMPATIBILITY_MATRIX_HELPER" "${MATRIX_ARGS[@]}"', segment)
        self.assertIn('--fork-source "$FORK_SOURCE"', segment)
        self.assertIn('--mode "$VERIFY_MODE"', segment)
        self.assertIn('--before-tag "$BEFORE_TAG"', segment)
        self.assertIn('--before-cli "$BEFORE_CLI"', segment)
        self.assertIn('--platform "$platform"', segment)
        self.assertIn('VERIFY_PLATFORMS=(antigravity claude codex cursor)', self.text)
        self.assertIn('validate-upgrade', self.text)

    def test_empty_cleanup_preserves_the_primary_verifier_failure(self) -> None:
        self.assertIn('if [[ "${#GURU_TEMP_FILES[@]}" -gt 0 ]]; then', self.text)
        with tempfile.TemporaryDirectory() as directory:
            work_dir = Path(directory)
            (work_dir / "project").mkdir()
            result = subprocess.run(
                (str(VERIFIER), str(work_dir)),
                cwd=REPO,
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Target already exists", result.stderr)
        self.assertNotIn("GURU_TEMP_FILES[@]: unbound variable", result.stderr)

    def test_nonempty_cleanup_removes_only_allowed_temporary_files(self) -> None:
        cleanup_start = self.text.index("GURU_TEMP_FILES=()")
        cleanup_end = self.text.index("trap cleanup_guru_temporary_objects", cleanup_start)
        cleanup_source = self.text[cleanup_start:cleanup_end]
        with tempfile.TemporaryDirectory() as directory:
            work_dir = Path(directory)
            allowed = work_dir / "guru-task-commit-input.allowed"
            unrelated = work_dir / "unrelated.txt"
            allowed.write_text("temporary\n", encoding="utf-8")
            unrelated.write_text("preserve\n", encoding="utf-8")
            script = f"""set -euo pipefail
WORK_DIR={json.dumps(str(work_dir))}
GURU_AUTO_WORK_DIR=0
{cleanup_source}
GURU_TEMP_FILES+=({json.dumps(str(allowed))})
GURU_TEMP_FILES+=({json.dumps(str(unrelated))})
trap cleanup_guru_temporary_objects EXIT
printf '%s\\n' 'primary verifier failure' >&2
exit 23
"""
            result = subprocess.run(
                ("bash", "-c", script),
                cwd=REPO,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 23)
            self.assertIn("primary verifier failure", result.stderr)
            self.assertFalse(allowed.exists())
            self.assertTrue(unrelated.exists())

    def test_live_platform_authorities_derive_exact_platform_matrix(self) -> None:
        inventory = self.matrix.derive_platform_inventory(REPO)
        plan = self.matrix.build_matrix(REPO)

        self.assertEqual(len(inventory["platforms"]), 22)
        self.assertEqual(inventory["dogfood_platforms"], ["antigravity", "claude", "codex", "cursor"])
        self.assertEqual(plan["cell_count"], 8)
        self.assertEqual(
            [cell["cell_id"] for cell in plan["cells"]],
            [
                "claude-clean",
                "claude-existing",
                "codex-clean",
                "codex-existing",
                "cursor-clean",
                "cursor-existing",
                "opencode-clean",
                "opencode-existing",
            ],
        )
        self.assertTrue(all(cell["shared_projection"] for cell in plan["cells"]))

    def test_before_tag_exact_fetch_resolves_identity_and_enters_first_cell(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            checkout, tag_name, tag_object, before_commit, candidate = (
                self.create_shallow_before_tag_fixture(root)
            )
            missing = subprocess.run(
                ("git", "rev-parse", "--verify", f"refs/tags/{tag_name}"),
                cwd=checkout,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
            self.assertNotEqual(missing.returncode, 0)
            with mock.patch.object(
                self.matrix,
                "build_matrix",
                return_value=self.one_cell_matrix(),
            ), mock.patch.object(
                self.matrix,
                "source_state",
                return_value={"head": candidate, "identity_sha256": "source"},
            ), mock.patch.object(
                self.matrix,
                "_run_cell",
                side_effect=self.matrix.MatrixError("sentinel cell failure"),
            ) as run_cell, mock.patch.object(
                self.matrix,
                "_run",
                wraps=self.matrix._run,
            ) as run_command:
                with self.assertRaises(self.matrix.MatrixError) as raised:
                    self.matrix._run_historical_matrix(
                        self.matrix_args(checkout, root / "work", tag_name)
                    )

            fetches = [
                call.args[0]
                for call in run_command.call_args_list
                if call.args and tuple(call.args[0])[:2] == ("git", "fetch")
            ]
            self.assertEqual(
                fetches,
                [
                    (
                        "git",
                        "fetch",
                        "--no-tags",
                        "--depth=1",
                        "origin",
                        f"refs/tags/{tag_name}:refs/tags/{tag_name}",
                    )
                ],
            )
            self.assertEqual(raised.exception.stage, "matrix-cell")
            self.assertEqual(raised.exception.cell_id, "codex-clean")
            run_cell.assert_called_once()
            self.assertEqual(
                subprocess.run(
                    ("git", "rev-parse", f"refs/tags/{tag_name}"),
                    cwd=checkout,
                    text=True,
                    stdout=subprocess.PIPE,
                    check=True,
                ).stdout.strip(),
                tag_object,
            )
            self.assertEqual(
                subprocess.run(
                    ("git", "rev-parse", f"refs/tags/{tag_name}^{{commit}}"),
                    cwd=checkout,
                    text=True,
                    stdout=subprocess.PIPE,
                    check=True,
                ).stdout.strip(),
                before_commit,
            )

    def test_before_tag_local_identity_performs_no_fetch(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            checkout, tag_name, tag_object, before_commit, _ = (
                self.create_shallow_before_tag_fixture(root)
            )
            subprocess.run(
                (
                    "git",
                    "fetch",
                    "--no-tags",
                    "--depth=1",
                    "origin",
                    f"refs/tags/{tag_name}:refs/tags/{tag_name}",
                ),
                cwd=checkout,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True,
            )
            with mock.patch.object(self.matrix, "_run") as run_command:
                identity = self.matrix.resolve_before_tag(checkout, tag_name)
            run_command.assert_not_called()
            self.assertEqual(
                identity,
                {
                    "before_tag": tag_name,
                    "before_tag_object": tag_object,
                    "before_commit": before_commit,
                    "fetch_performed": False,
                },
            )

    def test_before_tag_existing_noncommit_ref_is_pre_matrix_failure_without_fetch_or_cells(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            checkout, tag_name, _, _, candidate = self.create_shallow_before_tag_fixture(
                root
            )
            blob = subprocess.run(
                ("git", "hash-object", "tracked.txt"),
                cwd=checkout,
                text=True,
                stdout=subprocess.PIPE,
                check=True,
            ).stdout.strip()
            subprocess.run(
                (
                    "git",
                    "-c",
                    "user.name=Matrix Test",
                    "-c",
                    "user.email=matrix@example.com",
                    "tag",
                    "-a",
                    tag_name,
                    blob,
                    "-m",
                    "non-commit before tag",
                ),
                cwd=checkout,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True,
            )
            with mock.patch.object(
                self.matrix,
                "build_matrix",
                return_value=self.one_cell_matrix(),
            ), mock.patch.object(
                self.matrix,
                "source_state",
                return_value={"head": candidate, "identity_sha256": "source"},
            ), mock.patch.object(
                self.matrix,
                "_run",
            ) as run_command, mock.patch.object(
                self.matrix,
                "_run_cell",
            ) as run_cell:
                with self.assertRaises(self.matrix.MatrixError) as raised:
                    self.matrix._run_historical_matrix(
                        self.matrix_args(checkout, root / "work", tag_name)
                    )
            failure = self.matrix.matrix_failure_payload(raised.exception)["failure"]
            self.assertEqual(failure["stage"], "pre-matrix")
            self.assertIsNone(failure["cell_id"])
            self.assertIn("not a resolvable commit", str(raised.exception))
            self.assertIn("expected commit type", failure["error_tail"])
            run_command.assert_not_called()
            run_cell.assert_not_called()
            self.assertEqual(list((root / "work").iterdir()), [])

    def test_before_tag_missing_remote_is_pre_matrix_failure_with_zero_cells(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            checkout, tag_name, _, _, candidate = self.create_shallow_before_tag_fixture(
                root,
                push_tag=False,
            )
            with mock.patch.object(
                self.matrix,
                "build_matrix",
                return_value=self.one_cell_matrix(),
            ), mock.patch.object(
                self.matrix,
                "source_state",
                return_value={"head": candidate, "identity_sha256": "source"},
            ), mock.patch.object(self.matrix, "_run_cell") as run_cell:
                with self.assertRaises(self.matrix.MatrixError) as raised:
                    self.matrix._run_historical_matrix(
                        self.matrix_args(checkout, root / "work", tag_name)
                    )
            failure = self.matrix.matrix_failure_payload(raised.exception)["failure"]
            self.assertEqual(failure["stage"], "pre-matrix")
            self.assertIsNone(failure["cell_id"])
            run_cell.assert_not_called()
            self.assertEqual(list((root / "work").iterdir()), [])

    def test_malformed_before_tag_is_pre_matrix_failure_without_fetch_or_cells(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            checkout = root / "checkout"
            checkout.mkdir()
            with mock.patch.object(
                self.matrix,
                "build_matrix",
                return_value=self.one_cell_matrix(),
            ), mock.patch.object(
                self.matrix,
                "source_state",
                return_value={"head": "a" * 40, "identity_sha256": "source"},
            ), mock.patch.object(self.matrix, "_run") as run_command, mock.patch.object(
                self.matrix,
                "_run_cell",
            ) as run_cell:
                with self.assertRaises(self.matrix.MatrixError) as raised:
                    self.matrix._run_historical_matrix(
                        self.matrix_args(checkout, root / "work", "../bad^{commit}")
                    )
            failure = self.matrix.matrix_failure_payload(raised.exception)["failure"]
            self.assertEqual(failure["stage"], "pre-matrix")
            self.assertIsNone(failure["cell_id"])
            run_command.assert_not_called()
            run_cell.assert_not_called()
            self.assertEqual(list((root / "work").iterdir()), [])

    def test_managed_workflow_preview_and_force_switch_are_content_bound(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target, current, managed, work = (
                root / "target", root / "current", root / "managed", root / "work"
            )
            workflow = target / ".trellis/workflow.md"
            candidate = current / "trellis/workflows/guru-team/workflow.md"
            expected = managed / "workflow.md"
            for path, value in ((workflow, "before\n"), (expected, "before\n"), (candidate, "candidate\n")):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(value, encoding="utf-8")
            work.mkdir()
            calls: list[tuple[str, ...]] = []

            def fake_run(argv, **kwargs):
                args = tuple(str(value) for value in argv)
                calls.append(args)
                if "--create-new" in args:
                    Path(str(workflow) + ".new").write_text("candidate\n", encoding="utf-8")
                elif "--force" in args:
                    workflow.write_text("candidate\n", encoding="utf-8")
                return ""

            with mock.patch.object(self.matrix, "_run", side_effect=fake_run):
                self.matrix._preview_and_switch_workflow(
                    target, ("node", "/fixture/bin/trellis.js"), {}, "gh:example/workflows#candidate",
                    current, expected, False, work,
                )
            self.assertEqual(workflow.read_text(), "candidate\n")
            self.assertIn("--create-new", calls[0])
            self.assertIn("--force", calls[1])
            self.assertFalse(Path(str(workflow) + ".new").exists())

    def test_workflow_switch_preserves_user_edits_and_existing_sidecars(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target, current, managed = root / "target", root / "current", root / "managed"
            workflow = target / ".trellis/workflow.md"
            candidate = current / "trellis/workflows/guru-team/workflow.md"
            expected = managed / "workflow.md"
            for path, value in ((workflow, "user edit\n"), (expected, "managed\n"), (candidate, "candidate\n")):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(value, encoding="utf-8")
            with mock.patch.object(self.matrix, "_run") as runner:
                with self.assertRaisesRegex(self.matrix.MatrixError, "not the expected managed"):
                    self.matrix._preview_and_switch_workflow(
                        target, ("node", "/fixture/bin/trellis.js"), {}, "source", current, expected, False, root,
                    )
                runner.assert_not_called()
            self.assertEqual(workflow.read_text(), "user edit\n")

            workflow.write_text("managed\n", encoding="utf-8")
            sidecar = Path(str(workflow) + ".new")
            sidecar.write_text("unresolved\n", encoding="utf-8")
            with mock.patch.object(self.matrix, "_run") as runner:
                with self.assertRaisesRegex(self.matrix.MatrixError, "unresolved"):
                    self.matrix._preview_and_switch_workflow(
                        target, ("node", "/fixture/bin/trellis.js"), {}, "source", current, expected, False, root,
                    )
                runner.assert_not_called()
            self.assertEqual(sidecar.read_text(), "unresolved\n")

    def test_post_update_unknown_workflow_fails_before_preview_or_force(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target"
            current = root / "current"
            workflow = target / ".trellis/workflow.md"
            candidate = current / "trellis/workflows/guru-team/workflow.md"
            expected = root / "upstream/packages/cli/src/templates/trellis/workflow.md"
            for path, value in (
                (workflow, "unknown post-update bytes\n"),
                (candidate, "candidate\n"),
                (expected, "official update bytes\n"),
            ):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(value, encoding="utf-8")

            with mock.patch.object(self.matrix, "_run") as runner:
                with self.assertRaisesRegex(
                    self.matrix.MatrixError,
                    "not the expected managed before-candidate",
                ):
                    self.matrix._preview_and_switch_workflow(
                        target,
                        ("node", "/fixture/bin/trellis.js"),
                        {},
                        "source",
                        current,
                        expected,
                        False,
                        root / "work",
                    )
            runner.assert_not_called()
            self.assertEqual(workflow.read_text(), "unknown post-update bytes\n")
            self.assertFalse(Path(str(workflow) + ".new").exists())
            self.assertFalse(Path(str(workflow) + ".bak").exists())

    def test_workflow_switch_preserves_dangling_new_and_backup_symlinks(self) -> None:
        for suffix in (".new", ".bak"):
            with self.subTest(sidecar=suffix), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                target, current, managed = (
                    root / "target",
                    root / "current",
                    root / "managed",
                )
                workflow = target / ".trellis/workflow.md"
                candidate = current / "trellis/workflows/guru-team/workflow.md"
                expected = managed / "workflow.md"
                for path in (workflow, candidate, expected):
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text("managed\n", encoding="utf-8")
                sidecar = Path(str(workflow) + suffix)
                dangling_target = root / f"missing{suffix}"
                sidecar.symlink_to(dangling_target)

                self.assertTrue(sidecar.is_symlink())
                self.assertFalse(sidecar.exists())
                with mock.patch.object(self.matrix, "_run") as runner:
                    with self.assertRaisesRegex(self.matrix.MatrixError, "unresolved"):
                        self.matrix._preview_and_switch_workflow(
                            target,
                            ("node", "/fixture/bin/trellis.js"),
                            {},
                            "source",
                            current,
                            expected,
                            False,
                            root,
                        )
                    runner.assert_not_called()
                self.assertTrue(sidecar.is_symlink())
                self.assertEqual(sidecar.readlink(), dangling_target)

    def test_workflow_switch_retains_bad_preview_and_primary_switch_error(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target, current, managed = root / "target", root / "current", root / "managed"
            workflow = target / ".trellis/workflow.md"
            candidate = current / "trellis/workflows/guru-team/workflow.md"
            expected = managed / "workflow.md"
            for path, value in ((workflow, "managed\n"), (expected, "managed\n"), (candidate, "candidate\n")):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(value, encoding="utf-8")

            def mismatched_preview(argv, **kwargs):
                Path(str(workflow) + ".new").write_text("other\n", encoding="utf-8")
                return ""

            with mock.patch.object(self.matrix, "_run", side_effect=mismatched_preview):
                with self.assertRaisesRegex(self.matrix.MatrixError, "does not match"):
                    self.matrix._preview_and_switch_workflow(
                        target, ("node", "/fixture/bin/trellis.js"), {}, "source", current, expected, False, root,
                    )
            self.assertEqual(Path(str(workflow) + ".new").read_text(), "other\n")

            Path(str(workflow) + ".new").unlink()
            calls = 0

            def failing_switch(argv, **kwargs):
                nonlocal calls
                calls += 1
                if calls == 1:
                    Path(str(workflow) + ".new").write_text("candidate\n", encoding="utf-8")
                    return ""
                raise self.matrix.MatrixError("primary workflow switch failure")

            with mock.patch.object(self.matrix, "_run", side_effect=failing_switch):
                with self.assertRaisesRegex(self.matrix.MatrixError, "primary workflow switch failure"):
                    self.matrix._preview_and_switch_workflow(
                        target, ("node", "/fixture/bin/trellis.js"), {}, "source", current, expected, False, root,
                    )

    def test_matrix_retains_legacy_representative_and_runs_parallel_finish(self) -> None:
        run_matrix = self.matrix_text[self.matrix_text.index("def run_matrix(") :]
        self.assertIn('verify_installed_parallel_finish.py', run_matrix)
        self.assertIn('parallel_finish.get("status") != "passed"', run_matrix)
        self.assertIn('legacy_representative = work_root.parent / "project"', run_matrix)
        self.assertIn('"representative_root": "project"', run_matrix)
        self.assertIn('"external_boundaries"', run_matrix)

    def test_matrix_failure_projection_is_bounded_structured_and_secret_safe(self) -> None:
        failure = self.matrix.MatrixError(
            "cell command failed",
            stage="matrix-cell",
            cell_id="codex-clean",
            command_label="run-skill-evals.sh",
            exit_code=17,
            error_tail=(
                "prefix\nhttps://user:password@example.com/repo.git\n"
                "github_pat_SECRET\nAuthorization: Bearer bearer-secret\n"
                "GITHUB_TOKEN=environment-secret\n"
                "https://example.com/object?X-Amz-Signature=signed-secret\n"
                "https://example.com/object?X-Amz-Credential=aws-access-id%2Fscope\n"
                "https://example.com/object?X-Goog-Credential=gcp-access-id%2Fscope\n"
                "-----BEGIN PRIVATE KEY-----\nprivate-secret\n"
                "-----END PRIVATE KEY-----\n"
                + ("x" * 3000)
            ),
        )
        payload = self.matrix.matrix_failure_payload(failure)
        self.assertEqual(payload["status"], "failed")
        self.assertEqual(payload["failure"]["stage"], "matrix-cell")
        self.assertEqual(payload["failure"]["cell_id"], "codex-clean")
        self.assertEqual(payload["failure"]["command_label"], "run-skill-evals.sh")
        self.assertEqual(payload["failure"]["exit_code"], 17)
        self.assertLessEqual(len(payload["failure"]["error_tail"]), 2000)
        serialized = json.dumps(payload)
        self.assertNotIn("github_pat_SECRET", serialized)
        self.assertNotIn("user:password", serialized)
        self.assertNotIn("bearer-secret", serialized)
        self.assertNotIn("environment-secret", serialized)
        self.assertNotIn("signed-secret", serialized)
        self.assertNotIn("aws-access-id", serialized)
        self.assertNotIn("gcp-access-id", serialized)
        self.assertNotIn("private-secret", serialized)

    def test_matrix_command_label_uses_the_invoked_helper_not_temporary_paths(self) -> None:
        self.assertEqual(
            self.matrix._stable_command_label(
                (
                    "/tmp/project/.trellis/guru-team/runtime/resolve-python.sh",
                    "/tmp/project",
                    "/tmp/project/.trellis/guru-team/runtime",
                    "/source/verify_installed_closeout.py",
                    "--repo",
                    "/tmp/project",
                )
            ),
            "verify_installed_closeout.py",
        )
        self.assertEqual(
            self.matrix._stable_command_label(("python3", "-m", "unittest")),
            "python3",
        )

    def test_matrix_run_reports_bounded_timeout_diagnostics(self) -> None:
        with tempfile.TemporaryDirectory() as directory, mock.patch.dict(
            os.environ, {"GURU_MATRIX_COMMAND_TIMEOUT_SECONDS": "0.01"}
        ), mock.patch.object(
            self.matrix.subprocess,
            "run",
            side_effect=subprocess.TimeoutExpired(("sleep", "1"), 0.01, output="partial"),
        ):
            with self.assertRaises(self.matrix.MatrixError) as raised:
                self.matrix._run(("sleep", "1"), cwd=Path(directory))
        self.assertIn("command timed out after 0.010s", str(raised.exception))
        self.assertEqual(raised.exception.command_label, "sleep")
        self.assertEqual(raised.exception.exit_code, 124)
        self.assertIn("partial", raised.exception.error_tail)

    def test_matrix_failure_context_distinguishes_pre_cell_and_post_stages(self) -> None:
        pre = self.matrix.matrix_failure_payload(self.matrix.MatrixError("pre"))
        self.assertEqual(pre["failure"]["stage"], "pre-matrix")
        self.assertIsNone(pre["failure"]["cell_id"])

        cell = self.matrix.MatrixError(
            "command failed",
            command_label="git",
            exit_code=9,
            error_tail="failed",
        ).with_context("matrix-cell", "cursor-existing")
        projected_cell = self.matrix.matrix_failure_payload(cell)
        self.assertEqual(projected_cell["failure"]["stage"], "matrix-cell")
        self.assertEqual(projected_cell["failure"]["cell_id"], "cursor-existing")

        post = cell.with_context("post-matrix", None)
        projected_post = self.matrix.matrix_failure_payload(post)
        self.assertEqual(projected_post["failure"]["stage"], "post-matrix")
        self.assertIsNone(projected_post["failure"]["cell_id"])

    def test_matrix_runs_installed_profile_corpora_and_binds_platform_projection(self) -> None:
        smoke = self.matrix_text[
            self.matrix_text.index("def _run_installed_smokes(") :
            self.matrix_text.index("\ndef validate_cell(")
        ]
        self.assertIn('wrappers / "discover-skill-contract.sh"', smoke)
        self.assertIn('wrappers / "run-skill-command.sh"', smoke)
        self.assertNotIn('wrappers / "run-skill-evals.sh"', smoke)
        self.assertIn('"platform_projection": platform', smoke)
        self.assertIn('"guru-maintain-requirements-design-test-ssot"', smoke)
        self.assertIn('"guru-maintain-architecture-baseline"', smoke)
        self.assertIn('"guru-bootstrap-repository-ssot"', smoke)
        self.assertIn("discovered_profiles != declared_profiles", smoke)
        self.assertNotIn('"--help"', smoke)

    def test_python_matrix_runs_installed_smokes_through_target_resolver(self) -> None:
        target, source, work = Path("/fixture/target"), Path("/fixture/source"), Path("/fixture/work")
        def load(path):
            return {"public_contracts": {"input": {"profiles": [{"id": "normal"}]}}}
        def run(argv, **kwargs):
            if Path(argv[0]).name == "discover-skill-contract.sh":
                return json.dumps({
                    "status": "ok",
                    "input": {"profiles": [{"id": "normal"}]},
                })
            if Path(argv[0]).name == "run-skill-command.sh":
                return json.dumps({
                    "formal_exit": False,
                    "result": {"guru_team_extension": {"status": "ok"}},
                })
            if any(
                Path(str(part)).name == "verify_installed_task_workspace.py"
                for part in argv
            ):
                return json.dumps({
                    "status": "ok",
                    "legacy_preserved": True,
                    "lifecycle_outcome_sha256": "a" * 64,
                })
            return json.dumps({"status": "ok"})
        for scenario in ("clean", "existing"):
            with self.subTest(scenario=scenario), \
                 mock.patch.object(self.matrix, "_load_json", side_effect=load), \
                 mock.patch.object(
                     self.matrix,
                     "_prepare_clean_candidate_source",
                     return_value=source,
                 ) as prepare_clean, \
                 mock.patch.object(self.matrix, "_apply_preset") as apply_clean, \
                 mock.patch.object(
                     self.matrix,
                     "verify_native_platform_load",
                     return_value={"status": "passed", "actual_load": "projection_parity"},
                 ) as native_load, \
                 mock.patch.object(self.matrix, "_run", side_effect=run) as invoked:
                result = self.matrix._run_installed_smokes(target, source, work, scenario, "codex")
                prepare_clean.assert_called_once_with(
                    source, work / "clean-candidate-source"
                )
                apply_clean.assert_called_once_with(
                    source,
                    target,
                    "codex",
                    work / "preset-clean-provenance.log",
                )
                native_load.assert_called_once_with(target, "codex", work / "native-load")
                self.assertEqual(result["runtime_smokes"], [
                    "guru-maintain-requirements-design-test-ssot",
                    "guru-maintain-architecture-baseline",
                    "guru-bootstrap-repository-ssot",
                ])
                invoked_names = [Path(call.args[0][0]).name for call in invoked.call_args_list]
                self.assertEqual(invoked_names.count("discover-skill-contract.sh"), 3)
                self.assertEqual(invoked_names.count("run-skill-command.sh"), 1)
                calls = [call.args[0] for call in invoked.call_args_list
                         if Path(call.args[0][0]).name == "resolve-python.sh"]
                self.assertEqual(calls, [])

    def test_python_matrix_installed_smokes_rejects_profile_mismatch_and_non_ok_extension(self) -> None:
        target, source, work = Path("/fixture/target"), Path("/fixture/source"), Path("/fixture/work")

        def load(_path):
            return {"public_contracts": {"input": {"profiles": [{"id": "normal"}]}}}

        def run_profile_mismatch(argv, **kwargs):
            if Path(argv[0]).name == "discover-skill-contract.sh":
                return json.dumps({
                    "status": "ok",
                    "input": {"profiles": [{"id": "drifted"}]},
                })
            return json.dumps({"status": "ok"})

        with mock.patch.object(self.matrix, "_load_json", side_effect=load), \
             mock.patch.object(self.matrix, "_prepare_clean_candidate_source", return_value=source), \
             mock.patch.object(self.matrix, "_apply_preset"), \
             mock.patch.object(self.matrix, "verify_native_platform_load", return_value={"status": "passed"}), \
             mock.patch.object(self.matrix, "_run", side_effect=run_profile_mismatch):
            with self.assertRaises(self.matrix.MatrixError) as mismatch_err:
                self.matrix._run_installed_smokes(target, source, work, "clean", "codex")
        self.assertIn("profile discovery mismatch", str(mismatch_err.exception))

        def run_extension_not_ok(argv, **kwargs):
            if Path(argv[0]).name == "discover-skill-contract.sh":
                return json.dumps({
                    "status": "ok",
                    "input": {"profiles": [{"id": "normal"}]},
                })
            if Path(argv[0]).name == "run-skill-command.sh":
                return json.dumps({
                    "formal_exit": False,
                    "result": {"guru_team_extension": {"status": "failed"}},
                })
            return json.dumps({"status": "ok"})

        with mock.patch.object(self.matrix, "_load_json", side_effect=load), \
             mock.patch.object(self.matrix, "_prepare_clean_candidate_source", return_value=source), \
             mock.patch.object(self.matrix, "_apply_preset"), \
             mock.patch.object(self.matrix, "verify_native_platform_load", return_value={"status": "passed"}), \
             mock.patch.object(self.matrix, "_run", side_effect=run_extension_not_ok):
            with self.assertRaises(self.matrix.MatrixError) as ext_err:
                self.matrix._run_installed_smokes(target, source, work, "clean", "codex")
        self.assertIn("did not verify extension projection", str(ext_err.exception))

    def test_existing_mode_cell_keeps_installed_validator_without_cumulative_smokes(self) -> None:
        target, source, work = Path("/fixture/target"), Path("/fixture/source"), Path("/fixture/work")
        installed = {
            "extension": {"version": "0.6.17-guru.43", "target_trellis_cli": "0.6.17"},
            "install": {"selected_platforms": ["codex"]},
            "skill_packages": {"selected_platforms": ["codex"]},
            "overlays": {"selected_platforms": ["codex"]},
        }
        with mock.patch.object(Path, "read_text", return_value="0.6.17"), \
             mock.patch.object(self.matrix, "_load_json", return_value=installed), \
             mock.patch.object(self.matrix, "_assert_installed_file_modes"), \
             mock.patch.object(self.matrix, "_assert_platform_projection"), \
             mock.patch.object(self.matrix, "_assert_template_hashes", return_value={}), \
             mock.patch.object(self.matrix, "_sidecars", return_value=[]), \
             mock.patch.object(
                 self.matrix,
                 "_run_installed_smokes",
                 return_value={
                     "package_validator": "passed",
                     "cumulative_runtime_smokes": False,
                     "runtime_smokes": [],
                 },
             ) as installed_smokes:
            result = self.matrix.validate_cell(
                target,
                "codex",
                "existing",
                "0.6.17",
                "0.6.17",
                source,
                work,
                "0.6.16",
                False,
            )
        installed_smokes.assert_called_once_with(
            target, source, work, "existing", "codex", False
        )
        self.assertEqual(result["installed_smokes"]["package_validator"], "passed")
        self.assertFalse(result["installed_smokes"]["cumulative_runtime_smokes"])

    def test_capability_projection_is_compact_and_complete(self) -> None:
        projection = self.matrix.capability_projection(REPO)

        self.assertRegex(projection["projection_sha256"], r"^[0-9a-f]{64}$")
        self.assertEqual(len(projection["skill_api"]["interfaces"]), len(self.matrix._active_registry_rows(REPO)))
        self.assertEqual(len(projection["workflow"]["skill_invokes"]), 36)
        self.assertEqual(len(projection["workflow"]["skill_exits"]), 190)
        self.assertEqual(len(projection["workflow"]["workflow_targets"]), 84)
        self.assertEqual(len(projection["workflow"]["stop_targets"]), 40)
        self.assertEqual(
            projection["distribution"]["platforms"],
            list(self.matrix.PLATFORM_FLAGS),
        )

    def test_capability_projection_distribution_matches_extension_whitelist(self) -> None:
        projection = self.matrix.capability_projection(REPO)
        extension = json.loads((REPO / ".trellis/guru-team/extension.json").read_text(encoding="utf-8"))
        projected_files = projection["distribution"]["skill_package_files_and_modes"]
        self.assertGreater(len(projected_files), 0)
        self.assertEqual(len(projected_files), len(extension["skill_packages"]["files"]))
        for entry in projected_files:
            rel_path = entry.split(":", 1)[0]
            self.assertNotIn("/evals/", rel_path)
            if rel_path.startswith((".agents/skills/guru-", ".claude/skills/guru-", ".cursor/skills/guru-")):
                self.assertFalse(rel_path.endswith(".json"), f"redundant platform json: {rel_path}")
        self.assertGreater(
            len(projection["distribution"]["managed_asset_files_and_modes"]),
            0,
        )

    def test_source_state_binds_head_tracked_delta_and_untracked_bytes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            subprocess.run(("git", "init", "-q"), cwd=repo, check=True)
            subprocess.run(
                ("git", "config", "user.name", "Matrix Test"), cwd=repo, check=True
            )
            subprocess.run(
                ("git", "config", "user.email", "matrix@example.invalid"),
                cwd=repo,
                check=True,
            )
            tracked = repo / "tracked.txt"
            tracked.write_text("base\n")
            subprocess.run(("git", "add", "tracked.txt"), cwd=repo, check=True)
            subprocess.run(
                ("git", "commit", "-q", "-m", "base"), cwd=repo, check=True
            )

            clean = self.matrix.source_state(repo)
            self.assertFalse(clean["dirty"])
            self.assertEqual(clean["untracked_files"], [])
            self.assertEqual(
                clean["candidate_tree"],
                subprocess.run(
                    ("git", "rev-parse", "HEAD^{tree}"),
                    cwd=repo,
                    check=True,
                    text=True,
                    stdout=subprocess.PIPE,
                ).stdout.strip(),
            )

            tracked.write_text("candidate\n")
            untracked = repo / "new.sh"
            untracked.write_text("#!/bin/sh\n")
            untracked.chmod(0o755)
            dirty = self.matrix.source_state(repo)
            self.assertTrue(dirty["dirty"])
            self.assertEqual(dirty["head"], clean["head"])
            self.assertNotEqual(dirty["identity_sha256"], clean["identity_sha256"])
            self.assertNotEqual(dirty["candidate_tree"], clean["candidate_tree"])
            self.assertEqual(
                dirty["untracked_files"],
                [
                    {
                        "path": "new.sh",
                        "mode": "100755",
                        "sha256": hashlib.sha256(b"#!/bin/sh\n").hexdigest(),
                    }
                ],
            )

            tracked.write_text("different candidate\n")
            changed = self.matrix.source_state(repo)
            self.assertNotEqual(
                changed["identity_sha256"], dirty["identity_sha256"]
            )

    def test_docs_authority_snapshot_covers_versioned_bodies(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "repo"
            self.matrix._init_git_repo(target)
            projection = target / ".trellis/spec/docs/index.md"
            projection.parent.mkdir(parents=True, exist_ok=True)
            projection.write_text("# Minimal projection\n")
            snapshot = self.matrix._docs_authority_snapshot(target)

            self.assertEqual(len(snapshot), 8)
            self.assertTrue(
                all(
                    f"docs/{domain}/versions/current-business/authority.md"
                    in snapshot
                    for domain in ("requirements", "design", "test", "architecture")
                )
            )
            self.matrix._assert_docs_authority(target, snapshot)

            removed = (
                target
                / "docs/requirements/versions/current-business/authority.md"
            )
            removed.unlink()
            with self.assertRaisesRegex(
                self.matrix.MatrixError, "changed Docs authority"
            ):
                self.matrix._assert_docs_authority(target, snapshot)

    def test_overlay_mode_projection_ignores_archive_umask_but_preserves_executable(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "entry.md"
            path.write_text("entry\n")

            path.chmod(0o644)
            self.assertEqual(self.matrix._executable_projection(path), 0)
            path.chmod(0o664)
            self.assertEqual(self.matrix._executable_projection(path), 0)
            path.chmod(0o755)
            self.assertEqual(self.matrix._executable_projection(path), 1)

    def test_capability_comparison_isolates_version_binding(self) -> None:
        before = self.matrix.capability_projection(REPO)
        after = json.loads(json.dumps(before))
        after["extension"]["version"] = "0.6.15-guru.test"
        after["extension"]["target_trellis_cli"] = "0.6.15"
        after["extension"]["requires_trellis_cli"] = "0.6.15"
        after["extension"]["tested_trellis_cli"] = ["0.6.15"]

        version_only = self.matrix.compare_capabilities(before, after)
        self.assertTrue(version_only["capabilities_preserved"])
        self.assertEqual(version_only["blocking_differences"], [])
        self.assertEqual(version_only["additive_differences"], [])

        after = json.loads(json.dumps(before))
        after["workflow"]["skill_invokes"].append(
            '{"required":true,"skill":"guru-new-capability"}'
        )
        additive = self.matrix.compare_capabilities(before, after)
        self.assertTrue(additive["capabilities_preserved"])
        self.assertEqual(additive["blocking_differences"], [])
        self.assertEqual(
            additive["additive_differences"],
            [
                {
                    "group": "workflow",
                    "added": {
                        "skill_invokes": [
                            '{"required":true,"skill":"guru-new-capability"}'
                        ]
                    },
                }
            ],
        )

        after = json.loads(json.dumps(before))
        after["workflow"]["skill_invokes"] = after["workflow"]["skill_invokes"][1:]
        lost = self.matrix.compare_capabilities(before, after)
        self.assertFalse(lost["capabilities_preserved"])
        self.assertEqual(
            [difference["group"] for difference in lost["blocking_differences"]],
            ["workflow"],
        )

        after = json.loads(json.dumps(before))
        after["extension"]["extension_id"] = "guru-team-drifted"
        identity_drift = self.matrix.compare_capabilities(before, after)
        self.assertTrue(identity_drift["capabilities_preserved"])
        self.assertEqual(identity_drift["blocking_differences"], [])
        self.assertEqual(
            identity_drift["extension_identity"],
            {
                "before": {"extension_id": before["extension"]["extension_id"]},
                "after": {"extension_id": "guru-team-drifted"},
                "consistent": False,
            },
        )

        after = json.loads(json.dumps(before))
        after["distribution"]["skill_package_files_and_modes"] = after[
            "distribution"
        ]["skill_package_files_and_modes"][1:]
        projection_change = self.matrix.compare_capabilities(before, after)
        self.assertTrue(projection_change["capabilities_preserved"])
        self.assertEqual(projection_change["blocking_differences"], [])

        after = json.loads(json.dumps(before))
        after["skill_api"]["typed_output_schema_ids"] = []
        api_projection_change = self.matrix.compare_capabilities(before, after)
        self.assertTrue(api_projection_change["capabilities_preserved"])
        self.assertEqual(api_projection_change["blocking_differences"], [])

    def test_source_and_installed_consumers_block_identity_drift_independently(self) -> None:
        before = self.matrix.capability_projection(REPO)
        after = json.loads(json.dumps(before))
        after["extension"]["extension_id"] = "guru-team-drifted"
        comparison = self.matrix.compare_capabilities(before, after)

        self.assertTrue(comparison["capabilities_preserved"])
        self.assertFalse(comparison["extension_identity"]["consistent"])
        for projection_name in ("source", "installed"):
            with self.subTest(projection=projection_name), self.assertRaisesRegex(
                self.matrix.MatrixError,
                rf"^{projection_name} extension identity changed:",
            ):
                self.matrix._assert_projection_consistency(
                    comparison, projection_name
                )

        self.assertIn(
            '_assert_projection_consistency(\n        current_projection_comparison,',
            self.matrix_text,
        )
        self.assertIn('"current source/installed",', self.matrix_text)
        self.assertIn("require_exact=True", self.matrix_text)

    def test_runtime_contract_projection_excludes_repository_only_docs(self) -> None:
        source = self.matrix.capability_projection(REPO)
        installed = self.matrix.installed_capability_projection(REPO)
        source["docs_authority"]["locators"].append("docs/source-only.md")

        comparison = self.matrix.compare_capabilities(
            self.matrix.runtime_contract_projection(source),
            self.matrix.runtime_contract_projection(installed),
        )

        self.matrix._assert_projection_consistency(
            comparison, "current source/installed", require_exact=True
        )

    def test_installed_projection_is_current(self) -> None:
        installed = self.matrix.installed_capability_projection(REPO)
        comparison = self.matrix.compare_capabilities(installed, installed)

        self.assertTrue(comparison["capabilities_preserved"])
        self.assertEqual(len(installed["skill_api"]["interfaces"]), len(self.matrix._active_registry_rows(REPO)))
        self.assertEqual(installed["distribution"]["platforms"], ["antigravity", "claude", "codex", "cursor"])
        source = self.matrix.capability_projection(REPO)
        current = self.matrix.compare_capabilities(
            self.matrix.runtime_contract_projection(source),
            self.matrix.runtime_contract_projection(installed),
        )
        self.matrix._assert_projection_consistency(
            current, "current source/installed", require_exact=True
        )

    def test_arbitrary_agents_edits_fail_hash_gate(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            source, target = Path(directory) / "source", Path(directory) / "target"
            for root in (source, target):
                self.template_fixture(root)
            self.matrix._assert_template_hashes(target, source)
            (target / "AGENTS.md").write_text("unrelated local edit\n")
            with self.assertRaisesRegex(self.matrix.MatrixError, "AGENTS.md"):
                self.matrix._assert_template_hashes(target, source)

    def test_agents_preset_delta_requires_original_hash_and_exact_block(self) -> None:
        import apply_guru_team_trellis_preset as preset

        with tempfile.TemporaryDirectory() as directory:
            source, target = Path(directory) / "source", Path(directory) / "target"
            original = b"official\n"
            for root in (source, target):
                self.template_fixture(root, original)
            preimage = self.matrix._capture_agents_preimage(target)
            projected = preset.render_agents_ai_first_principles(original)
            (target / "AGENTS.md").write_bytes(projected)
            result = self.matrix._assert_template_hashes(target, source, preimage)
            self.assertEqual(result["known_preset_projection_paths"], ["AGENTS.md"])
            for changed in (b"other\n" + projected, projected + b"extra\n", projected.replace(b"AI-first", b"AI-first-edited", 1)):
                (target / "AGENTS.md").write_bytes(changed)
                with self.assertRaisesRegex(self.matrix.MatrixError, "AGENTS.md"):
                    self.matrix._assert_template_hashes(target, source, preimage)

    def test_agents_old_block_replacement_uses_bound_preimage_and_preserves_user_bytes(self) -> None:
        import apply_guru_team_trellis_preset as preset

        original = (b"user preface\n" + (
            preset.AGENTS_AI_FIRST_START_MARKER + "\nolder guidance\n"
            + preset.AGENTS_AI_FIRST_END_MARKER + "\n"
        ).encode() + b"\nuser notes\n")
        with tempfile.TemporaryDirectory() as directory:
            source, target = Path(directory) / "source", Path(directory) / "target"
            for root in (source, target):
                self.template_fixture(root, original)
            preimage = self.matrix._capture_agents_preimage(target)
            hash_bytes = (target / ".trellis/.template-hashes.json").read_bytes()
            projected = preset.render_agents_ai_first_principles(preimage)
            for root in (source, target):
                (root / "AGENTS.md").write_bytes(projected)
            # Source equality alone cannot establish the target's managed change.
            with self.assertRaisesRegex(self.matrix.MatrixError, "AGENTS.md"):
                self.matrix._assert_template_hashes(target, source)
            result = self.matrix._assert_template_hashes(target, source, preimage)
            self.assertEqual(result["known_preset_projection_paths"], ["AGENTS.md"])
            self.assertTrue(projected.startswith(b"user preface\n"))
            self.assertTrue(projected.endswith(b"\nuser notes\n"))
            self.assertNotIn(b"older guidance", projected)
            self.assertEqual(preset.render_agents_ai_first_principles(projected), projected)
            self.assertEqual((target / ".trellis/.template-hashes.json").read_bytes(), hash_bytes)
            with self.assertRaisesRegex(self.matrix.MatrixError, "original template hash"):
                self.matrix._capture_agents_preimage(target)
            (target / "AGENTS.md").write_bytes(projected + b"new user note\n")
            with self.assertRaisesRegex(self.matrix.MatrixError, "AGENTS.md"):
                self.matrix._assert_template_hashes(target, source, preimage)

    def test_managed_asset_hashes_are_a_verified_subset_of_managed_assets(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target"
            source = root / "source"
            hashed = target / "managed/hashed.txt"
            unhashed = target / "managed/unhashed.txt"
            managed_script = target / ".trellis/guru-team/scripts/bash/managed.sh"
            overlay_target = target / "overlay.sh"
            overlay_source = source / "canonical/overlay.sh"
            for path, content in (
                (hashed, b"hashed\n"),
                (unhashed, b"unhashed\n"),
                (managed_script, b"#!/bin/sh\n"),
                (overlay_target, b"#!/bin/sh\n"),
                (overlay_source, b"#!/bin/sh\n"),
            ):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
            overlay_target.chmod(0o755)
            overlay_source.chmod(0o755)
            managed_script.chmod(0o755)

            installed = {
                "skill_packages": {
                    "files": [
                        {"path": "managed/hashed.txt", "executable": False},
                        {"path": "managed/unhashed.txt", "executable": False},
                    ]
                },
                "overlays": {
                    "files": [
                        {
                            "path": "overlay.sh",
                            "source": "canonical/overlay.sh",
                            "executable": True,
                        }
                    ]
                },
                "install": {
                    "managed_assets": [
                        "managed/hashed.txt",
                        "managed/unhashed.txt",
                        ".trellis/guru-team/scripts/bash/managed.sh",
                    ],
                    "managed_asset_hashes": {
                        "managed/hashed.txt": hashlib.sha256(
                            hashed.read_bytes()
                        ).hexdigest()
                    },
                },
            }

            self.matrix._assert_installed_file_modes(target, installed, source)

            managed_script.chmod(0o644)
            with self.assertRaisesRegex(
                self.matrix.MatrixError, "managed asset mode drift"
            ):
                self.matrix._assert_installed_file_modes(target, installed, source)

            managed_script.chmod(0o755)
            installed["install"]["managed_asset_hashes"] = {
                "managed/not-declared.txt": "0" * 64
            }
            with self.assertRaisesRegex(
                self.matrix.MatrixError, "managed asset path/hash inventory mismatch"
            ):
                self.matrix._assert_installed_file_modes(target, installed, source)

    def test_existing_preset_reapply_reconciles_exact_before_backups(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source"
            previous = root / "previous"
            target = root / "target"
            relative = Path(
                ".trellis/guru-team/skills/packages/example/runtime/value.txt"
            )
            for base, value in (
                (source, "candidate\n"),
                (previous, "before\n"),
                (target, "before\n"),
            ):
                path = base / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(value)
            installer = (
                source
                / "trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py"
            )
            installer.parent.mkdir(parents=True, exist_ok=True)
            installer.write_text(
                "import json,sys\n"
                "from pathlib import Path\n"
                "repo=Path(sys.argv[sys.argv.index('--repo')+1])\n"
                f"relative=Path({relative.as_posix()!r})\n"
                "current=repo/relative\n"
                "backup=Path(str(current)+'.bak')\n"
                "if current.read_text() == 'before\\n':\n"
                "    backup.write_bytes(current.read_bytes())\n"
                "    current.write_text('candidate\\n')\n"
                "    print(json.dumps({'status':'conflict','new_copies':[],'managed_backups':[],"
                "'skill_packages':{'sidecars':[relative.as_posix()+'.bak']},'overlays':{'sidecars':[]}}))\n"
                "    raise SystemExit(2)\n"
                "print(json.dumps({'status':'ok','new_copies':[],'managed_backups':[],"
                "'skill_packages':{'sidecars':[]},'overlays':{'sidecars':[]}}))\n"
            )

            result = self.matrix._apply_preset(
                source,
                target,
                "claude",
                root / "preset.log",
                previous_root=previous,
            )

            self.assertEqual(result["status"], "passed")
            self.assertEqual(
                result["reconciled_backups"], [relative.as_posix() + ".bak"]
            )
            self.assertEqual((target / relative).read_text(), "candidate\n")
            self.assertFalse(Path(str(target / relative) + ".bak").exists())
            self.assertIn(
                "reconciled known upgrade backups",
                (root / "preset.log").read_text(),
            )

    def test_existing_preset_reapply_reconciles_all_declared_backup_owners(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source"
            previous = root / "previous"
            target = root / "target"
            relatives = {
                "managed": Path(".trellis/guru-team/scripts/python/value.py"),
                "skill": Path(".agents/skills/guru-example/SKILL.md"),
                "overlay": Path(".codex/prompts/guru-example.md"),
            }
            for relative in relatives.values():
                for base, value in (
                    (source, "candidate\n"),
                    (previous, "before\n"),
                    (target, "before\n"),
                ):
                    path = base / relative
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(value)
            installer = (
                source
                / "trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py"
            )
            installer.parent.mkdir(parents=True, exist_ok=True)
            serialized = {key: value.as_posix() for key, value in relatives.items()}
            installer.write_text(
                "import json,sys\n"
                "from pathlib import Path\n"
                "repo=Path(sys.argv[sys.argv.index('--repo')+1])\n"
                f"relatives={serialized!r}\n"
                "paths={key:Path(value) for key,value in relatives.items()}\n"
                "if (repo/paths['managed']).read_text() == 'before\\n':\n"
                "    for relative in paths.values():\n"
                "        current=repo/relative\n"
                "        Path(str(current)+'.bak').write_bytes(current.read_bytes())\n"
                "        current.write_text('candidate\\n')\n"
                "    print(json.dumps({\n"
                "        'status':'conflict',\n"
                "        'new_copies':[],\n"
                "        'managed_backups':[paths['managed'].as_posix()+'.bak'],\n"
                "        'skill_packages':{'sidecars':[paths['skill'].as_posix()+'.bak']},\n"
                "        'overlays':{'sidecars':[paths['overlay'].as_posix()+'.bak']},\n"
                "    }))\n"
                "    raise SystemExit(2)\n"
                "print(json.dumps({\n"
                "    'status':'ok',\n"
                "    'new_copies':[],\n"
                "    'managed_backups':[],\n"
                "    'skill_packages':{'sidecars':[]},\n"
                "    'overlays':{'sidecars':[]},\n"
                "}))\n"
            )

            result = self.matrix._apply_preset(
                source,
                target,
                "claude",
                root / "preset.log",
                previous_root=previous,
            )

            expected = sorted(
                relative.as_posix() + ".bak" for relative in relatives.values()
            )
            self.assertEqual(result["status"], "passed")
            self.assertEqual(result["reconciled_backups"], expected)
            for relative in relatives.values():
                self.assertEqual((target / relative).read_text(), "candidate\n")
                self.assertFalse(Path(str(target / relative) + ".bak").exists())

    def test_existing_preset_reapply_preserves_declared_new_copy(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source"
            previous = root / "previous"
            target = root / "target"
            relative = Path(".trellis/workflow.md")
            for base in (source, previous, target):
                path = base / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("before\n")
            installer = (
                source
                / "trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py"
            )
            installer.parent.mkdir(parents=True, exist_ok=True)
            invocation_count = root / "invocation-count"
            installer.write_text(
                "import json,sys\n"
                "from pathlib import Path\n"
                "repo=Path(sys.argv[sys.argv.index('--repo')+1])\n"
                f"relative=Path({relative.as_posix()!r})\n"
                f"count=Path({str(invocation_count)!r})\n"
                "count.write_text(str(int(count.read_text())+1) if count.exists() else '1')\n"
                "new_copy=Path(str(repo/relative)+'.new')\n"
                "new_copy.write_text('candidate\\n')\n"
                "print(json.dumps({\n"
                "    'status':'conflict',\n"
                "    'new_copies':[relative.as_posix()+'.new'],\n"
                "    'managed_backups':[],\n"
                "    'skill_packages':{'sidecars':[]},\n"
                "    'overlays':{'sidecars':[]},\n"
                "}))\n"
                "raise SystemExit(2)\n"
            )

            with self.assertRaisesRegex(
                self.matrix.MatrixError, "unexpected preset migration sidecar"
            ):
                self.matrix._apply_preset(
                    source,
                    target,
                    "claude",
                    root / "preset.log",
                    previous_root=previous,
                )

            self.assertEqual(invocation_count.read_text(), "1")
            self.assertEqual(Path(str(target / relative) + ".new").read_text(), "candidate\n")

    def test_preset_subprocess_failure_preserves_command_and_exit_identity(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source"
            target = root / "target"
            installer = (
                source
                / "trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py"
            )
            installer.parent.mkdir(parents=True)
            installer.write_text(
                "import json\n"
                "print(json.dumps({'status': 'failed'}))\n"
                "raise SystemExit(9)\n",
                encoding="utf-8",
            )

            with self.assertRaises(self.matrix.MatrixError) as raised:
                self.matrix._apply_preset(
                    source,
                    target,
                    "codex",
                    root / "preset.log",
                )

            self.assertEqual(
                raised.exception.command_label,
                "apply_guru_team_trellis_preset.py",
            )
            self.assertEqual(raised.exception.exit_code, 9)
            self.assertIn('"status": "failed"', raised.exception.error_tail)

    def test_cli_install_and_upgrade_stay_in_disposable_prefix(self) -> None:
        self.assertNotIn('npm install', self.text)
        self.assertNotIn('trellis upgrade --tag', self.text)
        self.assertNotIn("trellis()", self.text)
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run((str(VERIFIER), directory), capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("--fork-source is required", result.stderr)

    def test_old_finish_work_wrapper_is_retired(self) -> None:
        self.assertFalse(FINISH_WORK_WRAPPER.exists())
        migration = (REPO / "trellis/presets/guru-team/MIGRATION-434.md").read_text()
        self.assertIn("`finish-work.sh` | `retired_without_replacement`", migration)


if __name__ == "__main__":
    unittest.main()
