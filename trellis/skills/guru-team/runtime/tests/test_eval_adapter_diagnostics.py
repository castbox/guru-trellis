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

    def test_production_staging_eval_runs_without_installed_evals(self):
        skills = Path(__file__).resolve().parents[2]
        repo = skills.parents[2]
        with tempfile.TemporaryDirectory(prefix="guru-prod-staging-") as temporary:
            run_root = Path(temporary)
            wrapper = repo / "trellis/workflows/guru-team/scripts/bash/run-skill-evals.sh"
            result = subprocess.run(
                [
                    "bash",
                    str(wrapper),
                    "--root",
                    str(repo),
                    "--mode",
                    "source",
                    "--skill",
                    "guru-approve-task-plan",
                    "--adapter",
                    "shared",
                    "--case",
                    "approved-initial",
                    "--run-root",
                    str(run_root),
                    "--json",
                ],
                text=True,
                capture_output=True,
            )
            self.assertIn(result.returncode, (0, 2), result.stdout + result.stderr)
            emitted = json.loads(result.stdout)
            case = emitted["cases"][0]
            self.assertEqual(case["actual_exit"], "approved")
            self.assertTrue(case["deterministic_results"])
            self.assertTrue(
                all(item["passed"] for item in case["deterministic_results"]),
                case["deterministic_results"],
            )


if __name__ == '__main__':
    unittest.main()
