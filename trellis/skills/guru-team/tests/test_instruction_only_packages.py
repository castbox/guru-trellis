from __future__ import annotations

import copy
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[4]
SKILLS = REPO / "trellis/skills/guru-team"
sys.path.insert(0, str(SKILLS))
sys.path.insert(0, str(REPO / "trellis/presets/guru-team/scripts/python"))
from runtime.discovery import discover  # noqa: E402
from runtime.io import CommandError  # noqa: E402
from runtime.validate import validate, validate_instruction_package, validate_interface_contract  # noqa: E402
import apply_guru_team_trellis_preset as preset  # noqa: E402


IDS = ("guru-orchestrate-issue-dag", "guru-orchestrate-issue-sequence")


class InstructionOnlyPackageTests(unittest.TestCase):
    def package(self, package_id: str):
        row = next(row for row in json.loads((SKILLS / "registry.json").read_text())["skills"] if row["id"] == package_id)
        package = SKILLS / row["package"]
        interface = json.loads((package / "interface.json").read_text())
        return row, package, interface

    def test_native_conversation_contract_discovers_without_a_cli_wrapper(self) -> None:
        for package_id in IDS:
            with self.subTest(package=package_id):
                row, package, interface = self.package(package_id)
                validate_interface_contract(SKILLS, package, row, interface)
                validate_instruction_package(package, row, interface, source=True)
                result = discover(SKILLS, package_id)
                self.assertEqual(result["input"]["kind"], "conversation")
                self.assertEqual(result["invocation"], {"kind": "agent", "entrypoint": "SKILL.md", "explicit_only": True})
                self.assertEqual([item["exit_id"] for item in result["outputs"]], [item["id"] for item in interface["external_exits"]])
                for legacy_asset in ("commands.json", "scripts", "runtime", "errors"):
                    self.assertFalse((package / legacy_asset).exists())

    def test_command_interfaces_keep_their_existing_required_runtime_contract(self) -> None:
        package_id = "guru-review-change"
        row, package, interface = self.package(package_id)
        incomplete = copy.deepcopy(interface)
        del incomplete["validators"]
        with self.assertRaises(CommandError) as result:
            validate_interface_contract(SKILLS, package, row, incomplete)
        self.assertEqual(result.exception.code, "schema_mismatch")

    def test_omitted_native_explicit_policy_is_a_package_error(self) -> None:
        row, package, interface = self.package(IDS[0])
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / package.name
            shutil.copytree(package, candidate)
            metadata = candidate / "agents/openai.yaml"
            metadata.write_text("interface:\n  display_name: Orchestrator\n", encoding="utf-8")
            with self.assertRaises(CommandError) as result:
                validate_instruction_package(candidate, row, interface, source=True)
        self.assertEqual(result.exception.code, "projection_invalid")

    def test_installer_preserves_metadata_and_only_projects_to_codex(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installed = root / ".trellis/guru-team"
            result = preset.install_skill_packages(root, REPO, installed, {"codex", "claude"}, None)
            self.assertEqual(result["status"], "ok", result["conflicts"])
            projections = preset.managed_source_projections(root, installed, {"codex", "claude"})
            spec_root = Path(".trellis/spec/workflow")
            shared = projections[spec_root / "issue-orchestration.md"].read_text()
            for package_id in IDS:
                row, package, interface = self.package(package_id)
                projected = root / ".agents/skills" / package_id
                self.assertEqual((projected / "agents/openai.yaml").read_bytes(), (package / "agents/openai.yaml").read_bytes())
                self.assertFalse((projected / "tests").exists())
                runtime_package = installed / "skills/packages" / package_id
                self.assertFalse((runtime_package / "tests").exists())
                validate_instruction_package(runtime_package, row, interface, source=False)
                public = discover(installed / "skills", package_id)
                for relative in (public["invocation"]["entrypoint"], public["input"]["contract"]):
                    expected = (package / relative).read_bytes()
                    self.assertEqual((runtime_package / relative).read_bytes(), expected)
                    self.assertEqual((projected / relative).read_bytes(), expected)

                # Resolve the core's cross-spec link through the managed target paths.
                entry = (projected / public["invocation"]["entrypoint"]).read_text()
                shared_stop, _ = re.findall(r"`(## Conditional [^`]+)`", entry)
                core, _ = shared.split(f"\n{shared_stop}\n")
                links = re.findall(r"\]\((workflow-contract\.md)#([^)]+)\)", core)
                self.assertIn(("workflow-contract.md", "interaction-budget"), links)
                for filename, anchor in set(links):
                    contract = projections[spec_root / filename].read_text()
                    headings = re.findall(r"^## (.+)$", contract, re.M)
                    self.assertEqual([h.lower().replace(" ", "-") for h in headings].count(anchor), 1, anchor)
                self.assertFalse((root / ".codex/skills" / package_id).exists())
                self.assertFalse((root / ".claude/skills" / package_id).exists())
            for relative in (".agents/skills", ".claude/skills"):
                self.assertEqual(validate(REPO, "source", root / relative)["status"], "passed")
            misplaced = root / ".claude/skills" / IDS[0]
            shutil.copytree(root / ".agents/skills" / IDS[0], misplaced)
            with self.assertRaises(CommandError) as failure:
                validate(REPO, "source", root / ".claude/skills")
            self.assertEqual(failure.exception.code, "projection_invalid")
            shutil.rmtree(misplaced)
            reapplied = preset.install_skill_packages(root, REPO, installed, {"codex", "claude"}, {"skill_packages": result})
            self.assertEqual(reapplied["status"], "ok", reapplied["conflicts"])
            self.assertEqual(reapplied["sidecars"], [])
            switched = preset.install_skill_packages(root, REPO, installed, {"claude"}, {"skill_packages": reapplied})
            self.assertEqual(switched["status"], "ok", switched["conflicts"])
            for package_id in IDS:
                self.assertFalse((root / ".agents/skills" / package_id).exists())
                self.assertTrue((installed / "skills/packages" / package_id / "SKILL.md").is_file())
            restored = preset.install_skill_packages(root, REPO, installed, {"codex", "claude"}, {"skill_packages": switched})
            self.assertEqual(restored["status"], "ok", restored["conflicts"])
            # An ordinary local metadata edit uses the existing conflict path.
            metadata = root / ".agents/skills" / IDS[0] / "agents/openai.yaml"
            edited = metadata.read_text() + "# local display preference\n"
            metadata.write_text(edited, encoding="utf-8")
            conflicted = preset.install_skill_packages(root, REPO, installed, {"codex", "claude"}, {"skill_packages": restored})
            self.assertEqual(conflicted["status"], "conflict")
            self.assertEqual(metadata.read_text(), edited)
            self.assertIn(metadata.relative_to(root).as_posix() + ".new", conflicted["sidecars"])

    def test_startup_ranges_from_discovered_entries(self) -> None:
        shared = (REPO / "trellis/presets/guru-team/spec/workflow/issue-orchestration.md").read_text()
        for package_id in IDS:
            with self.subTest(package=package_id):
                _, package, interface = self.package(package_id)
                public = discover(SKILLS, package_id)
                entry = (package / public["invocation"]["entrypoint"]).read_text()
                self.assertEqual(interface["schema_version"], "1.9")
                self.assertIn("description: " + interface["description"], entry.splitlines())
                self.assertIn("Codex or Antigravity", interface["description"])
                self.assertEqual(len(interface["external_exits"]), 7)
                local_path = public["input"]["contract"]
                self.assertIn(f"({local_path})", entry)
                local = (package / local_path).read_text()

                # Follow the actual heading selectors in the entry, including EOF sections.
                shared_stop, local_stop = re.findall(r"`(## Conditional [^`]+)`", entry)
                core, appendix = shared.split(f"\n{shared_stop}\n")
                main, optional = local.split(f"\n{local_stop}\n")
                self.assertIn("\n## Core Execution Spine\n", core)
                core_headings = set(re.findall(r"^### .+$", core, re.M))
                self.assertIn("### Quiet Notifications", core_headings)
                self.assertIn("### Overall Responsibility And Active Unblocking", core_headings)
                self.assertRegex(appendix, re.compile(
                    r"^### Supported Workflow Recovery And Interruption Resume$", re.M
                ))
                exits = re.findall(r"^\| `([a-z_]+)` \|", main.split("## Public Conversation Contract")[1], re.M)
                self.assertCountEqual(exits, [item["exit_id"] for item in public["outputs"]])
                self.assertEqual(shared_stop, "## Conditional Reference Appendix")
                self.assertEqual(local_stop, "## Conditional DAG Capabilities" if package_id == IDS[0]
                                 else "## Conditional Chain Rules")
                sections = {}
                for body in (appendix, optional):
                    for section in re.split(r"(?=^### )", body, flags=re.M):
                        if section.strip():
                            heading, content = section.split("\n", 1)
                            self.assertTrue(content.strip(), heading)
                            self.assertNotIn(heading, sections)
                            sections[heading] = content
                self.assertCountEqual(re.findall(r"`(### [^`]+)`", entry), sections.keys())
                for heading in sections:
                    self.assertNotIn(heading, (core + main).splitlines())
                for host, required, excluded in (
                    ("Codex", ("create_thread", "wait_threads", "spawn_agent"), "ConversationService/"),
                    ("Antigravity", ("ConversationService/CreateConversation", "ConversationService/GetConversation",
                                     "ConversationService/DeleteConversation", "transcript.jsonl",
                                     "transcript_full.jsonl", "schedule", "manage_task", "invoke_subagent"), "wait_threads"),
                ):
                    startup = core + main + sections[f"### {host} Host Adapter"]
                    for marker in (*required, "turbo", "#quiet-notifications"):
                        self.assertIn(marker, startup)
                    self.assertNotIn(excluded, startup)
                    self.assertNotIn("Codex-only", startup)
                    self.assertNotIn("ai-chat-roleplay-backend", startup)
                if package_id == IDS[0]:
                    for marker in ("continue_independent", "independent ready nodes may still launch and proceed",
                                   "block launching permitted local work"):
                        self.assertIn(marker, main)


if __name__ == "__main__":
    unittest.main()
