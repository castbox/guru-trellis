from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import apply_guru_team_trellis_preset as preset
import test_apply_guru_team_trellis_preset as installer_tests


setUpModule = installer_tests.setUpModule
tearDownModule = installer_tests.tearDownModule


class PlatformSkillWhitelistProjectionTests(unittest.TestCase):
    def test_platform_projection_excludes_non_whitelist_assets_and_keeps_runtime_copy(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            mappings = preset.managed_source_projections(
                root, root / ".trellis/guru-team", {"claude", "codex", "cursor"}
            )
            forbidden_roots = {
                "schemas",
                "examples",
                "evals",
                "consumers",
                "runtime",
                "tests",
                "errors",
            }
            forbidden_files = {"interface.json", "commands.json"}
            for skill_root in preset.selected_skill_roots({"claude", "codex", "cursor"}):
                for target in mappings:
                    if not target.is_relative_to(skill_root):
                        continue
                    rel = target.relative_to(skill_root)
                    if not rel.parts[0].startswith("guru-"):
                        continue
                    inner = Path(*rel.parts[1:])
                    self.assertNotIn(inner.parts[0], forbidden_roots, str(target))
                    self.assertNotIn(inner.as_posix(), forbidden_files, str(target))

            for orchestration in (
                "guru-orchestrate-issue-dag",
                "guru-orchestrate-issue-sequence",
            ):
                self.assertIn(
                    Path(".agents/skills") / orchestration / "agents/openai.yaml",
                    mappings,
                )

            # Installed runtime packages still keep runtime schemas and examples,
            # while excluding tests and evals.
            self.assertIn(
                Path(".trellis/guru-team/skills/packages/guru-select-workflow-mode/schemas/public-input.schema.json"),
                mappings,
            )
            self.assertIn(
                Path(".trellis/guru-team/skills/packages/guru-select-workflow-mode/examples/public-input.json"),
                mappings,
            )
            for target in mappings:
                if target.is_relative_to(Path(".trellis/guru-team/skills/packages")):
                    self.assertNotIn("tests", target.parts, str(target))
                    self.assertNotIn("evals", target.parts, str(target))

    def test_whitelist_projects_only_allowed_roots_and_declared_public_wrapper(self):
        with tempfile.TemporaryDirectory() as directory:
            package = Path(directory)
            interface = {
                "id": "example-skill",
                "public_contracts": {
                    "invocation": {
                        "wrapper": "scripts/invoke.sh",
                    }
                },
            }
            (package / "interface.json").write_text(json.dumps(interface), encoding="utf-8")
            files = (
                "SKILL.md",
                "references/contract.md",
                "references/tests/nested_test.md",
                "references/evals/nested_eval.md",
                "templates/plan.md",
                "agents/openai.yaml",
                "scripts/invoke.sh",
                "scripts/record-private.sh",
                "schemas/public-input.schema.json",
                "examples/public-input.json",
                "evals/evals.json",
                "consumers/workflow/example.schema.json",
                "commands.json",
                "runtime/invoke.py",
                "tests/test_contract.py",
                "errors/catalog.json",
            )
            for relative in files:
                path = package / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("placeholder", encoding="utf-8")

            projected = {
                path.relative_to(package).as_posix()
                for path in preset.skill_platform_public_files(package)
            }
            self.assertEqual(
                projected,
                {
                    "SKILL.md",
                    "references/contract.md",
                    "templates/plan.md",
                    "agents/openai.yaml",
                    "scripts/invoke.sh",
                },
            )
            # instruction_only package with wrapper=None must not turn None into "None"
            null_wrapper_interface = {
                "id": "instruction-skill",
                "public_contracts": {"invocation": {"wrapper": None}},
            }
            (package / "interface.json").write_text(json.dumps(null_wrapper_interface), encoding="utf-8")
            (package / "None").write_text("should-not-match\n", encoding="utf-8")
            null_projected = {
                path.relative_to(package).as_posix()
                for path in preset.skill_platform_public_files(package)
            }
            self.assertNotIn("None", null_projected)
            self.assertNotIn("scripts/invoke.sh", null_projected)
            (package / "None").unlink()
            (package / "interface.json").write_text(json.dumps(interface), encoding="utf-8")
            installed_set = {
                path.relative_to(package).as_posix()
                for path in preset.skill_package_installed_files(package)
            }
            self.assertNotIn("tests/test_contract.py", installed_set)
            self.assertNotIn("evals/evals.json", installed_set)
            self.assertIn("schemas/public-input.schema.json", installed_set)
            self.assertIn("examples/public-input.json", installed_set)
            self.assertIn("runtime/invoke.py", installed_set)

    def test_existing_repo_upgrade_cleans_obsolete_platform_and_eval_assets_and_preserves_local_edits(self):
        fixture = installer_tests.PlatformOverlayInstallerTest()
        fixture.setUp()
        self.addCleanup(fixture.tearDown)

        first = fixture.install({"claude", "codex", "cursor"})
        self.assertEqual(first["skill_installed_validation"]["returncode"], 0)

        manifest_path = fixture.install_dst / "extension.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

        # Seed old managed files that existed before the whitelist tightening:
        # platform JSON files, runtime evals/adapters/schemas/eval_runner.py,
        # eval bash wrappers, and legacy .agent/skills/ files.
        obsolete_skill_files = {
            ".agents/skills/guru-sync-base/schemas/public-input.schema.json": b'{"old": true}\n',
            ".agents/skills/guru-sync-base/examples/public-input.json": b'{"old": true}\n',
            ".claude/skills/guru-sync-base/interface.json": b'{"id": "guru-sync-base"}\n',
            ".cursor/skills/guru-sync-base/commands.json": b'{}\n',
            ".agent/skills/guru-sync-base/SKILL.md": b"# old antigravity path\n",
            ".trellis/guru-team/skills/packages/guru-sync-base/evals/evals.json": b'{}\n',
            ".trellis/guru-team/skills/adapters/eval/shared.sh": b"#!/bin/sh\n",
            ".trellis/guru-team/skills/schemas/skill-eval-manifest.schema.json": b'{}\n',
            ".trellis/guru-team/runtime/eval_runner.py": b"# old runner\n",
        }
        obsolete_managed_assets = {
            ".trellis/guru-team/scripts/bash/discover-skill-evals.sh": b"#!/bin/sh\n# old discover\n",
            ".trellis/guru-team/scripts/bash/run-skill-evals.sh": b"#!/bin/sh\n# old run\n",
        }
        for rel, content in obsolete_skill_files.items():
            target = fixture.repo / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            manifest["skill_packages"]["files"].append({
                "path": rel,
                "source": "trellis/skills/guru-team/legacy",
                "sha256": hashlib.sha256(content).hexdigest(),
                "executable": False,
                "action": "installed",
            })
        for rel, content in obsolete_managed_assets.items():
            target = fixture.repo / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            manifest["install"]["managed_assets"].append(rel)
            manifest["install"]["managed_asset_hashes"][rel] = hashlib.sha256(content).hexdigest()
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        upgraded = fixture.install({"claude", "codex", "cursor"})
        self.assertEqual(upgraded["skill_packages"]["status"], "ok", upgraded["skill_packages"]["conflicts"])
        self.assertEqual(upgraded["skill_installed_validation"]["returncode"], 0,
                         upgraded["skill_installed_validation"])
        for rel in (*obsolete_skill_files, *obsolete_managed_assets):
            self.assertFalse((fixture.repo / rel).exists(), f"{rel} should be removed")
        self.assertFalse((fixture.repo / ".trellis/guru-team/skills/adapters").exists())
        self.assertFalse((fixture.repo / ".trellis/guru-team/skills/packages/guru-sync-base/evals").exists())
        self.assertFalse((fixture.repo / ".agent/skills/guru-sync-base").exists())

        # Local edit on an obsolete managed file must be preserved as a conflict
        # while untouched obsolete files are still cleaned up.
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        edited_rel = ".agents/skills/guru-sync-base/examples/public-input.json"
        untouched_rel = ".trellis/guru-team/skills/schemas/skill-eval-result.schema.json"
        original_bytes = b'{"managed": 1}\n'
        edited_bytes = b'{"local_user_edit": true}\n'
        untouched_bytes = b'{"managed": 2}\n'
        (fixture.repo / edited_rel).parent.mkdir(parents=True, exist_ok=True)
        (fixture.repo / edited_rel).write_bytes(edited_bytes)
        (fixture.repo / untouched_rel).write_bytes(untouched_bytes)
        manifest["skill_packages"]["files"].extend([
            {
                "path": edited_rel,
                "source": "trellis/skills/guru-team/legacy",
                "sha256": hashlib.sha256(original_bytes).hexdigest(),
                "executable": False,
                "action": "installed",
            },
            {
                "path": untouched_rel,
                "source": "trellis/skills/guru-team/legacy",
                "sha256": hashlib.sha256(untouched_bytes).hexdigest(),
                "executable": False,
                "action": "installed",
            },
        ])
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        with_edit = fixture.install({"claude", "codex", "cursor"})
        self.assertEqual(with_edit["skill_packages"]["status"], "conflict")
        self.assertEqual((fixture.repo / edited_rel).read_bytes(), edited_bytes)
        sidecar = fixture.repo / f"{edited_rel}.new"
        self.assertTrue(sidecar.is_file(), "conflict sidecar must be materialized")
        self.assertIn(
            untouched_rel,
            {item["path"] for item in with_edit["skill_packages"]["removals"] if item["action"] == "removed_managed"},
        )
        # After resolving the preserved local edit and removing its sidecar,
        # reapplying activates the cleanup and passes installed validation.
        (fixture.repo / edited_rel).unlink()
        sidecar.unlink()
        resolved = fixture.install({"claude", "codex", "cursor"})
        self.assertEqual(resolved["skill_packages"]["status"], "ok")
        self.assertEqual(resolved["skill_installed_validation"]["returncode"], 0)
        self.assertFalse((fixture.repo / untouched_rel).exists())

    def test_installed_validator_rejects_residual_eval_assets_and_eval_runner_rejects_installed_mode(self):
        fixture = installer_tests.PlatformOverlayInstallerTest()
        fixture.setUp()
        self.addCleanup(fixture.tearDown)
        first = fixture.install({"codex"})
        self.assertEqual(first["skill_installed_validation"]["returncode"], 0)

        residual_cases = (
            (
                ".trellis/guru-team/skills/packages/guru-sync-base/evals/evals.json",
                "contains source-only evals: evals/evals.json",
            ),
            (
                ".trellis/guru-team/skills/adapters/eval/shared.sh",
                "source-only adapters",
            ),
            (
                ".trellis/guru-team/skills/adapters/stray.txt",
                "source-only adapters",
            ),
            (
                ".trellis/guru-team/skills/schemas/skill-eval-manifest.schema.json",
                "source-only eval schema",
            ),
            (
                ".trellis/guru-team/runtime/eval_runner.py",
                "installed shared runtime contains source-only file: eval_runner.py",
            ),
        )
        for rel, expected_error in residual_cases:
            with self.subTest(residual=rel):
                target = fixture.repo / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("residual\n", encoding="utf-8")
                try:
                    checked = preset.run_skill_package_validator(
                        fixture.repo, fixture.guru_root, "installed", Path(sys.executable)
                    )
                    self.assertNotEqual(checked["returncode"], 0, f"expected fail-closed for {rel}")
                    self.assertEqual(checked["status"], "failed")
                    self.assertTrue(
                        any(expected_error in err for err in checked["errors"]),
                        f"expected '{expected_error}' in {checked['errors']}",
                    )
                finally:
                    target.unlink(missing_ok=True)
                    if target.parent.name in {"evals", "eval", "adapters"}:
                        target.parent.rmdir()
                        if target.parent.parent.name == "adapters":
                            target.parent.parent.rmdir()

        # Empty packages/<id>/evals directory must also fail closed explicitly.
        empty_evals = fixture.repo / ".trellis/guru-team/skills/packages/guru-sync-base/evals"
        empty_evals.mkdir(parents=True, exist_ok=True)
        try:
            checked_empty = preset.run_skill_package_validator(
                fixture.repo, fixture.guru_root, "installed", Path(sys.executable)
            )
            self.assertEqual(checked_empty["status"], "failed")
            self.assertTrue(
                any("contains source-only evals directory" in err for err in checked_empty["errors"]),
                checked_empty["errors"],
            )
        finally:
            empty_evals.rmdir()

        # Direct runtime.validate.validate(installed_repo, "installed") must pass on clean
        # installed runtime (without eval_runner.py) and reject non-allowlisted platform files.
        skills_parent = str(fixture.guru_root / "trellis/skills/guru-team")
        if skills_parent not in sys.path:
            sys.path.insert(0, skills_parent)
        from runtime import validate as runtime_validate
        from runtime.io import CommandError

        validated = runtime_validate.validate(fixture.repo, "installed")
        self.assertEqual(validated["status"], "passed")
        validated_platform = runtime_validate.validate(
            fixture.repo, "installed", platform_root=fixture.repo / ".agents/skills"
        )
        self.assertEqual(validated_platform["status"], "passed")
        self.assertGreater(validated_platform["public_projections"], 0)

        extra_eval_runner = fixture.repo / ".trellis/guru-team/runtime/eval_runner.py"
        extra_eval_runner.write_text("# unexpected\n", encoding="utf-8")
        try:
            with self.assertRaises(CommandError) as ctx:
                runtime_validate.validate(fixture.repo, "installed")
            self.assertEqual(ctx.exception.code, "kernel_branching")
        finally:
            extra_eval_runner.unlink(missing_ok=True)

        non_whitelist = fixture.repo / ".agents/skills/guru-sync-base/examples/public-input.json"
        non_whitelist.parent.mkdir(parents=True, exist_ok=True)
        non_whitelist.write_text("{}\n", encoding="utf-8")
        try:
            with self.assertRaises(CommandError) as ctx:
                runtime_validate.validate(
                    fixture.repo, "installed", platform_root=fixture.repo / ".agents/skills"
                )
            self.assertEqual(ctx.exception.code, "projection_invalid")
            checked_platform = preset.run_skill_package_validator(
                fixture.repo, fixture.guru_root, "installed", Path(sys.executable)
            )
            self.assertNotEqual(checked_platform["returncode"], 0)
            self.assertEqual(checked_platform["status"], "failed")
            self.assertTrue(
                any("does not match allowlist" in err for err in checked_platform["errors"]),
                checked_platform["errors"],
            )
        finally:
            non_whitelist.unlink(missing_ok=True)
            non_whitelist.parent.rmdir()

        # Standard .pytest_cache inside both a platform projection and an instruction_only
        # package must be skipped symmetrically by BOTH runtime.validate and runtime.installed.
        for cache_root_rel in (
            ".agents/skills/guru-sync-base/.pytest_cache",
            ".trellis/guru-team/skills/packages/guru-orchestrate-issue-dag/.pytest_cache",
        ):
            with self.subTest(pytest_cache=cache_root_rel):
                cache_root = fixture.repo / cache_root_rel
                pytest_cache_file = cache_root / "v/cache/lastfailed"
                pytest_cache_file.parent.mkdir(parents=True, exist_ok=True)
                pytest_cache_file.write_text("{}\n", encoding="utf-8")
                try:
                    validated_with_cache = runtime_validate.validate(
                        fixture.repo, "installed", platform_root=fixture.repo / ".agents/skills"
                    )
                    self.assertEqual(validated_with_cache["status"], "passed")
                    checked_with_cache = preset.run_skill_package_validator(
                        fixture.repo, fixture.guru_root, "installed", Path(sys.executable)
                    )
                    self.assertEqual(checked_with_cache["returncode"], 0, checked_with_cache["errors"])
                    self.assertEqual(checked_with_cache["status"], "passed")
                finally:
                    shutil.rmtree(cache_root, ignore_errors=True)

        # Empty forbidden/unexpected directories in platform_root must fail BOTH
        # runtime.validate.validate(..., platform_root=...) AND installed.py validator.
        for empty_rel in (
            ".agents/skills/guru-sync-base/schemas",
            ".agents/skills/guru-sync-base/references/stray",
            ".agents/skills/guru-orchestrate-issue-dag/scripts",
        ):
            with self.subTest(empty_dir=empty_rel):
                empty_dir = fixture.repo / empty_rel
                empty_dir.mkdir(parents=True, exist_ok=True)
                try:
                    with self.assertRaises(CommandError) as ctx:
                        runtime_validate.validate(
                            fixture.repo, "installed", platform_root=fixture.repo / ".agents/skills"
                        )
                    self.assertEqual(ctx.exception.code, "projection_invalid")
                    checked_empty_platform = preset.run_skill_package_validator(
                        fixture.repo, fixture.guru_root, "installed", Path(sys.executable)
                    )
                    self.assertNotEqual(checked_empty_platform["returncode"], 0)
                    self.assertEqual(checked_empty_platform["status"], "failed")
                    self.assertTrue(
                        any("contains unexpected directory" in err for err in checked_empty_platform["errors"]),
                        checked_empty_platform["errors"],
                    )
                finally:
                    empty_dir.rmdir()

        # Symlink replacing an expected file (not masked by set difference if symlink check is missing)
        # and a dangling symlink inside platform_root must both be rejected.
        expected_ref = fixture.repo / ".agents/skills/guru-sync-base/references/contract.md"
        original_ref_bytes = expected_ref.read_bytes()
        canonical_ref = fixture.repo / ".trellis/guru-team/skills/packages/guru-sync-base/references/contract.md"
        expected_ref.unlink()
        expected_ref.symlink_to(canonical_ref)
        try:
            with self.assertRaises(CommandError) as ctx:
                runtime_validate.validate(
                    fixture.repo, "installed", platform_root=fixture.repo / ".agents/skills"
                )
            self.assertEqual(ctx.exception.code, "projection_invalid")
        finally:
            expected_ref.unlink(missing_ok=True)
            expected_ref.write_bytes(original_ref_bytes)

        dangling_link = fixture.repo / ".agents/skills/guru-sync-base/references/dangling.md"
        dangling_link.symlink_to(fixture.repo / ".agents/skills/guru-sync-base/references/missing-target.md")
        try:
            with self.assertRaises(CommandError) as ctx:
                runtime_validate.validate(
                    fixture.repo, "installed", platform_root=fixture.repo / ".agents/skills"
                )
            self.assertEqual(ctx.exception.code, "projection_invalid")
        finally:
            dangling_link.unlink(missing_ok=True)

        # run_stage_result_chain.py must also reject --mode installed.
        chain_script = fixture.guru_root / "trellis/skills/guru-team/adapters/eval/run_stage_result_chain.py"
        chain_rejected = subprocess.run(
            [
                sys.executable,
                str(chain_script),
                "--root",
                str(fixture.repo),
                "--run-root",
                "/tmp/unused-chain-run",
                "--model",
                "test-model",
                "--mode",
                "installed",
            ],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(chain_rejected.returncode, 0)
        self.assertIn("invalid choice: 'installed'", chain_rejected.stderr)

        # Both source-only eval bash wrappers must reject --mode installed.
        for script_name, extra_args in (
            ("discover-skill-evals.sh", []),
            ("run-skill-evals.sh", ["--adapter", "shared", "--run-root", "/tmp/unused-eval-run"]),
        ):
            with self.subTest(wrapper=script_name):
                wrapper = fixture.guru_root / "trellis/workflows/guru-team/scripts/bash" / script_name
                rejected = subprocess.run(
                    [
                        "bash",
                        str(wrapper),
                        "--root",
                        str(fixture.repo),
                        "--mode",
                        "installed",
                        "--skill",
                        "guru-sync-base",
                        *extra_args,
                    ],
                    capture_output=True,
                    text=True,
                )
                self.assertNotEqual(rejected.returncode, 0)
                self.assertIn("invalid choice: 'installed'", rejected.stderr)


if __name__ == "__main__":
    unittest.main()
