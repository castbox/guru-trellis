"""Actual adapter subprocess failures keep their original diagnostic output."""
from __future__ import annotations

import argparse
import subprocess
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from runtime import eval_runner


class AdapterDiagnosticsTests(unittest.TestCase):
    def test_real_failure_and_invalid_response_keep_process_output(self):
        for returncode, stdout in ((4, 'partial original output'), (0, '{}')):
            with self.subTest(returncode=returncode), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                adapter = root / 'adapters/eval/failure.py'
                adapter.parent.mkdir(parents=True)
                adapter.write_text(f'#!{sys.executable}\nimport sys\n'
                    f'print({stdout!r})\nprint("original error detail", file=sys.stderr)\n'
                    f'raise SystemExit({returncode})\n')
                adapter.chmod(0o755)
                request = root / 'adapter-request.json'
                request.write_text(json.dumps({'schema_version': '1.0', 'corpus_sha256': 'a' * 64}))
                # The actual published response schema rejects the invalid object.
                (root / 'schemas').symlink_to(Path(__file__).resolve().parents[2] / 'schemas', target_is_directory=True)
                result = eval_runner.call_adapter(root, {'executable': 'failure.py', 'native_command': 'unused'}, request)
                self.assertEqual(result['capability_status'], 'execution_error')
                diagnostic = json.loads(Path(result['transcript_locator']).read_text())
                self.assertEqual(diagnostic['returncode'], returncode)
                self.assertEqual(diagnostic['stdout'], stdout + '\n')
                self.assertEqual(diagnostic['stderr'], 'original error detail\n')
                self.assertEqual('validation_error' in diagnostic, returncode == 0)


    def test_ordinary_interface_run_is_generated_and_consumed_by_current_reader(self):
        skills = Path(__file__).resolve().parents[2]
        repo = skills.parents[2]
        with tempfile.TemporaryDirectory(prefix="guru-ordinary-run5-") as temporary:
            run_root = Path(temporary)
            wrapper = repo / "trellis/workflows/guru-team/scripts/bash/run-skill-evals.sh"
            result = subprocess.run(["bash", str(wrapper), "--root", str(repo), "--mode", "source", "--skill", "guru-sync-base", "--adapter", "shared", "--case", "skipped-route", "--run-root", str(run_root), "--json"], text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            emitted = json.loads(result.stdout)
            run_root = Path(emitted["evidence_path"]).parent
            self.assertEqual((emitted["status"], emitted["cases"][0]["actual_exit"]), ("passed", "skipped"))
            package, interface, row = eval_runner.package_context(skills, "guru-sync-base")
            evals, _ = eval_runner.corpus(skills, package, interface)
            cases = eval_runner.applicable_eval_cases(evals["evals"], "shared", "skipped-route")
            args = argparse.Namespace(skill="guru-sync-base", adapter="shared")
            consumed = eval_runner.grade_completed_run(skills, args, run_root, [("current", package)], cases,
                ["skipped-route"], row, eval_runner.discover(skills, "guru-sync-base"), repo,
                eval_runner.descriptors(skills)["shared"], {"results":[]})
            self.assertEqual(consumed, emitted)
            self.assertEqual(json.loads(Path(consumed["evidence_path"]).read_text()), emitted)

    def test_eval_tree_hashes_exclude_nested_tests_and_evals(self):
        from adapters.eval.eval_support import package_tree_sha256

        skills = Path(__file__).resolve().parents[2]
        repo = skills.parents[2]
        with tempfile.TemporaryDirectory(prefix="guru-tree-hash-") as temporary:
            root_a = Path(temporary) / "with-nested"
            root_b = Path(temporary) / "without-nested"
            for root in (root_a, root_b):
                (root / "sub").mkdir(parents=True)
                (root / "sub/module.py").write_text("x = 1\n", encoding="utf-8")
            (root_a / "sub/tests").mkdir(parents=True)
            (root_a / "sub/tests/test_unit.py").write_text("pass\n", encoding="utf-8")
            (root_a / "sub/evals").mkdir(parents=True)
            (root_a / "sub/evals/evals.json").write_text("{}\n", encoding="utf-8")
            self.assertEqual(package_tree_sha256(root_a), package_tree_sha256(root_b))
            self.assertEqual(eval_runner.tree_sha256(root_a), eval_runner.tree_sha256(root_b))
        # Live canonical runtime (contains nested */tests/) must match installed runtime hash.
        self.assertEqual(
            package_tree_sha256(repo / "trellis/skills/guru-team/runtime"),
            package_tree_sha256(repo / ".trellis/guru-team/runtime"),
        )

    def test_source_only_eval_adapter_wrappers_reject_installed_only_layout(self):
        import shutil

        skills = Path(__file__).resolve().parents[2]
        with tempfile.TemporaryDirectory(prefix="guru-adapter-installed-only-") as temporary:
            root = Path(temporary)
            # Only installed-layout ../../../runtime/resolve-python.sh exists; source ../../runtime does not.
            installed_resolver = root / ".trellis/guru-team/runtime/resolve-python.sh"
            installed_resolver.parent.mkdir(parents=True)
            installed_resolver.write_text("#!/usr/bin/env bash\nexit 0\n", encoding="utf-8")
            installed_resolver.chmod(0o755)
            adapters_dir = root / ".trellis/guru-team/skills/adapters/eval"
            adapters_dir.mkdir(parents=True)
            for name in ("shared.sh", "codex.sh", "claude.sh", "cursor.sh"):
                with self.subTest(wrapper=name):
                    target = adapters_dir / name
                    shutil.copy2(skills / "adapters/eval" / name, target)
                    target.chmod(0o755)
                    result = subprocess.run(
                        ["bash", str(target)],
                        text=True,
                        capture_output=True,
                    )
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("runtime_dependency_missing", result.stderr)
                    self.assertIn("complete guru-trellis source checkout", result.stderr)

    def test_check_legacy_fixture_reads_source_gate_without_installed_evals(self):
        import shutil
        from adapters.eval import check_legacy_fixture

        skills = Path(__file__).resolve().parents[2]
        repo = skills.parents[2]
        with tempfile.TemporaryDirectory(prefix="guru-legacy-fixture-") as temporary:
            fixture = Path(temporary) / "repo"
            shutil.copytree(repo / ".trellis/guru-team/runtime", fixture / ".trellis/guru-team/runtime")
            shutil.copytree(repo / ".trellis/guru-team/skills/schemas", fixture / ".trellis/guru-team/skills/schemas")
            shutil.copy2(repo / ".trellis/guru-team/skills/registry.json", fixture / ".trellis/guru-team/skills/registry.json")
            installed_pkg = fixture / ".trellis/guru-team/skills/packages/guru-check-task"
            shutil.copytree(repo / ".trellis/guru-team/skills/packages/guru-check-task", installed_pkg)
            self.assertFalse((installed_pkg / "evals").exists())
            request = {"package_root": str(skills / "packages/guru-check-task")}
            staged_package, runtime_target, extra_env = check_legacy_fixture.stage(request, fixture)
            self.assertEqual(staged_package, installed_pkg)
            self.assertEqual(runtime_target, fixture / ".trellis/guru-team/scripts/bash/run-skill-command.sh")
            self.assertEqual(extra_env, {})
            public_input = fixture / ".trellis/.runtime/guru-team/evals/public-input.json"
            self.assertTrue(public_input.is_file())
            self.assertEqual(json.loads(public_input.read_text(encoding="utf-8"))["profile"], "legacy_control_retirement")

    def test_production_fixtures_stage_extension_and_base_reconciliation_without_installed_evals(self):
        import shutil
        from unittest import mock
        from adapters.eval import production_fixtures

        skills = Path(__file__).resolve().parents[2]
        repo = skills.parents[2]
        wrapper = repo / "trellis/workflows/guru-team/scripts/bash/run-skill-evals.sh"
        with tempfile.TemporaryDirectory(prefix="guru-prod-extension-") as temporary:
            result = subprocess.run(
                [
                    "bash",
                    str(wrapper),
                    "--root",
                    str(repo),
                    "--mode",
                    "source",
                    "--skill",
                    "guru-verify-extension-installation",
                    "--adapter",
                    "shared",
                    "--case",
                    "source-remote-unavailable",
                    "--run-root",
                    temporary,
                    "--json",
                ],
                text=True,
                capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            emitted = json.loads(result.stdout)
            case = emitted["cases"][0]
            self.assertEqual(emitted["status"], "passed")
            self.assertEqual(case["actual_exit"], "blocked", case)
            self.assertTrue(case["deterministic_results"])
            self.assertTrue(
                all(item["passed"] for item in case["deterministic_results"]),
                case["deterministic_results"],
            )

        # Verify stage_base_reconciliation (production_fixtures.py) accepts an installed
        # guru-reconcile-task-base package without evals/evals.json and stages public input.
        with tempfile.TemporaryDirectory(prefix="guru-prod-base-reconcile-") as temporary:
            fixture = Path(temporary) / "repo"
            fixture.mkdir()
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=fixture, check=True)
            subprocess.run(["git", "config", "user.name", "Eval Test"], cwd=fixture, check=True)
            subprocess.run(["git", "config", "user.email", "eval@example.invalid"], cwd=fixture, check=True)
            installed_pkg = fixture / ".trellis/guru-team/skills/packages/guru-reconcile-task-base"
            shutil.copytree(repo / ".trellis/guru-team/skills/packages/guru-reconcile-task-base", installed_pkg)
            shutil.copytree(repo / ".trellis/guru-team/skills/schemas", fixture / ".trellis/guru-team/skills/schemas")
            self.assertFalse((installed_pkg / "evals").exists())
            src_pkg = skills / "packages/guru-reconcile-task-base"
            public_input_path = src_pkg / "evals/files/post-plan-reconciled-input.json"
            fixture_runtime_target = fixture / ".trellis/guru-team/scripts/bash/run-skill-command.sh"
            original_run = production_fixtures.subprocess.run
            fake_receipt = {
                "schema_version": "1.0",
                "formal_exit": False,
                "result": {
                    "schema_version": "1.0",
                    "exit_id": "reconciled",
                    "result_id": "base-reconciled:eval-1",
                },
            }

            def fake_run(cmd, *args, **kwargs):
                if isinstance(cmd, (list, tuple)) and any(str(part).endswith("record-base-reconciliation.sh") for part in cmd):
                    return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(fake_receipt) + "\n", stderr="")
                if isinstance(cmd, (list, tuple)) and any(str(part).endswith("check-base-reconciliation.sh") for part in cmd):
                    return subprocess.CompletedProcess(cmd, 0, stdout='{"status":"ok"}\n', stderr="")
                return original_run(cmd, *args, **kwargs)

            with mock.patch.object(production_fixtures.subprocess, "run", side_effect=fake_run):
                staged_pkg, staged_runner, staged_env = production_fixtures.stage_base_reconciliation_owner_execution(
                    {"skill_id": "guru-reconcile-task-base"},
                    fixture,
                    fixture_runtime_target,
                    src_pkg,
                    "base-reconciled",
                    public_input_path,
                )
            self.assertEqual(staged_pkg, installed_pkg)
            self.assertEqual(staged_runner, fixture_runtime_target)
            self.assertEqual(staged_env, {"GURU_TEAM_EVAL_STAGING": "1"})
            self.assertTrue((fixture / production_fixtures.OWNER_INPUT).is_file())
            self.assertTrue((fixture / production_fixtures.OWNER_INVOCATION).is_file())


if __name__ == '__main__':
    unittest.main()
