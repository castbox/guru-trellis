from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from runtime.io import project_intermediate_receipt


class RequirementsClarificationPackageContractTests(unittest.TestCase):
    def test_standalone_draft_wording_uses_public_wrapper_without_task_writes(self):
        public = json.loads((self.package / "examples/public-standalone-wording-review-input.json").read_text())
        conclusion = "The stated default and exception remain explicit."
        envelope = {"schema_version": "1.0", "public_input": public,
                    "owner_context": {}, "owner_result": {
                        "typed_exit": "reviewed", "conclusion": conclusion, "findings": []}}
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            before = list(root.iterdir())
            result = subprocess.run([str(self.package / "scripts/invoke.sh"), "--invocation", "-"],
                cwd=root, input=json.dumps(envelope), text=True, capture_output=True,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
            self.assertEqual(0, result.returncode, result.stdout + result.stderr)
            self.assertEqual({"exit_id": "reviewed", "conclusion": conclusion, "findings": []}, json.loads(result.stdout))
            self.assertEqual(before, list(root.iterdir()))

    def test_checker_requires_recorded_source_identity(self):
        recorded = self.record_owner(self.example)
        del recorded["source_content_sha256"]
        result = self.command("check-requirements-clarification.sh", recorded, "--input", "-")
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        self.assertEqual("input.source_content_sha256", json.loads(result.stdout)["field_path"])

    def test_scope_invoke_rejects_root_from_neighboring_commands(self):
        envelope = json.loads((self.package / "examples/task-scope-requirements-acceptance-invocation.json").read_text())
        result = self.command("invoke.sh", envelope, "--root", ".", "--invocation", "-")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["code"], "invalid_arguments")

    def test_scope_acceptance_schema_requires_the_reviewed_authority(self) -> None:
        from jsonschema import Draft202012Validator

        schema = json.loads((self.package / "schemas/semantic-scope-continuation-2.0.schema.json").read_text())
        validator = Draft202012Validator(schema)
        public = json.loads((self.package / "examples/public-task-scope-requirements-acceptance-input.json").read_text())
        owner = {
            "public_input": public, "typed_exit": "scope_ready", "reason": "Reviewed current whole requirements.",
            "ai_review_gate": {"status": "passed", "summary": "Current scope is complete."},
            "source_selection": public["source_selection"], "revision_refs": public["revision_refs"],
            "scope_action": "revised",
        }
        errors = list(validator.iter_errors(owner))
        self.assertTrue(any(error.validator == "required" and "authority" in error.message for error in errors))

    def test_scope_schema_keeps_blocked_and_source_judgments_without_authority(self) -> None:
        from jsonschema import Draft202012Validator

        schema = json.loads((self.package / "schemas/semantic-scope-continuation-2.0.schema.json").read_text())
        validator = Draft202012Validator(schema)
        for profile in ("task_scope_requirements_acceptance", "delivery_active_task_scope_change", "delivery_task_scope_revision"):
            public = json.loads((self.package / f"examples/public-{profile.replace('_', '-')}-input.json").read_text())
            owner = {
                "public_input": public, "typed_exit": "blocked", "reason": "A current scope choice remains unresolved.",
                "ai_review_gate": {"status": "blocked", "summary": "The required authority choice is unavailable."},
            }
            with self.subTest(profile=profile, typed_exit="blocked"):
                validator.validate(owner)
            if profile != "task_scope_requirements_acceptance":
                owner.update(typed_exit="scope_ready", source_selection=[], revision_refs=["docs/source.md"], scope_action="revised")
                owner["ai_review_gate"] = {"status": "passed", "summary": "The source judgment is ready for Author."}
                with self.subTest(profile=profile, typed_exit="scope_ready"):
                    validator.validate(owner)

    def test_current_clear_and_context_outputs_reach_declared_consumers(self) -> None:
        from runtime.schema import validate_json
        contracts = self.interface["public_contracts"]
        for projection_id in ("project_clear", "project_needs_context"):
            projection = next(row for row in contracts["projections"] if row["id"] == projection_id)
            output_contract = next(row for row in contracts["outputs"] if row["exit_id"] == projection["exit_id"])
            output = json.loads((self.package / output_contract["example"]["path"]).read_text())
            seed = {row["target"]: output[row["source"]] for row in projection["mappings"] if row["source"] in output}
            consumer = next(row for row in contracts["consumer_inputs"] if row["id"] == projection["consumer_input_id"])
            contract = consumer["contract"]
            if contract["kind"] == "json_schema":
                validate_json(seed, self.package.parents[1] / contract["path"], "consumer")
            else:
                authoring = json.loads((self.package / contract["authoring_example"]["path"]).read_text())
                self.assertEqual(set(authoring), set(contract["authoring_fields"]))
                self.assertEqual(set(seed), set(contract["seed_fields"]))
                target_interface_path = self.package.parents[1] / contract["interface_path"]
                target_interface = json.loads(target_interface_path.read_text())
                target = next(row for row in target_interface["public_contracts"]["input"]["profiles"] if row["id"] == contract["profile_id"])
                validate_json({**authoring, **seed}, target_interface_path.parent / target["schema"]["path"], "consumer")

    def test_current_ai_owns_unexecuted_review_without_external_handoff(self) -> None:
        package = Path(__file__).resolve().parents[1]
        for path in ("SKILL.md", "references/contract.md"):
            with self.subTest(path=path):
                text = " ".join((package / path).read_text(encoding="utf-8").split())
                self.assertIn("The current executing AI is this Skill's semantic owner", text)
                self.assertIn("`owner_not_yet_executed`", text)
                self.assertIn("not a typed", text)
                self.assertIn("agent ID", text)
                self.assertIn("subagent evidence", text)
                self.assertIn("pre-existing owner result", text)
        contract = " ".join((package / "references/contract.md").read_text(encoding="utf-8").split())
        self.assertIn("Each recorded round addresses one `question_id`", contract)
        self.assertIn("Pass only actual public invoke stdout", contract)
        self.assertIn("never read or reconstruct producer-private results", contract)
        self.assertIn("declared blocker or re-entry route when a real gap remains", contract)
        interface = json.loads((package / "interface.json").read_text(encoding="utf-8"))
        self.assertEqual(interface["judgment_mode"], "semantic")
        self.assertNotIn("owner_not_yet_executed", [row["id"] for row in interface["external_exits"]])

    def source_for(self, owner):
        source = copy.deepcopy(self.source)
        if owner.get("typed_exit") in {"blocked", "needs_context"}:
            return None
        target = owner.get("review_target", {})
        target = target if isinstance(target, dict) else {}
        source.update(kind=target.get("kind"), repo=target.get("repo"))
        if source["kind"] == "issue":
            source.update(number=target["issue_number"], updated_at=target["updated_at"])
        return source

    def command(self, script, payload, *args):
        if isinstance(payload, dict) and payload.get("schema_version") == "6.0":
            payload = {"owner_result": payload, "owner_context": {"change_request": self.source_for(payload)}}
        elif isinstance(payload, dict) and payload.get("owner_result", {}).get("schema_version") == "6.0":
            payload = copy.deepcopy(payload)
            payload["owner_context"] = {"change_request": self.source_for(payload["owner_result"])}
        return subprocess.run(
            [str(self.package / "scripts" / script), "--json", *args],
            input=json.dumps(payload), text=True, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, check=False,
        )

    def authoring(self, owner):
        value = copy.deepcopy(owner)
        value.pop("content_identity", None)
        value.pop("source_content_sha256", None)
        value["review_target"].pop("facts_sha256", None)
        if value["target_disposition"] is not None:
            value["target_disposition"].pop("disposition_digest", None)
        for proposal in value["scope_proposals"]:
            proposal.pop("proposal_digest", None)
        for action in value["source_actions"]:
            action.pop("payload_sha256", None)
            action.pop("action_digest", None)
        return value

    def record_owner(self, owner):
        result = self.command("record-requirements-clarification.sh", self.authoring(owner),
                              "--mode", owner["mode"], "--input", "-")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return project_intermediate_receipt(json.loads(result.stdout), self.package.parents[1] / "schemas")

    def setUp(self) -> None:
        self.package = Path(__file__).resolve().parents[1]
        self.source = json.loads((self.package / "examples/clarification-source.json").read_text())
        self.interface = json.loads((self.package / "interface.json").read_text(encoding="utf-8"))
        self.example = json.loads(
            (self.package / "examples/requirements-clarification.json").read_text(encoding="utf-8")
        )

    def test_identity_modes_semantic_stages_runtime_and_exits(self) -> None:
        self.assertEqual(self.interface["id"], "guru-clarify-requirements")
        from runtime.schema import validate_json
        registry = json.loads((self.package.parents[1] / "registry.json").read_text())
        selected = next(row for row in registry["skills"] if row["id"] == self.interface["id"])
        version = selected["interface_schema_id"].removeprefix("guru-team-skill-interface-")
        validate_json(self.interface, self.package.parents[1] / "schemas" / f"skill-interface-{version}.schema.json", "selected_interface")
        self.assertEqual(self.interface["judgment_mode"], "semantic")
        workflow = self.interface["modes"]["workflow"]
        standalone = self.interface["modes"]["standalone"]
        self.assertEqual(workflow["entry_precondition_ids"], standalone["entry_precondition_ids"])
        self.assertEqual(
            workflow["entry_precondition_ids"],
            ["runtime_dependency", "review_target", "context_evidence", "source_authority", "invocation_freshness", "standalone_issue_review"],
        )
        self.assertEqual(
            self.interface["ordered_stages"],
            ["forward_behavior", "ai_review_gate", "conditional_human_confirmation", "recorder_validator", "typed_exit"],
        )
        self.assertEqual(
            {item["id"]: item["runtime_command"] for item in self.interface["validators"]},
            {
                "clarification_recorder": "record-requirements-clarification",
                "clarification_checker": "check-requirements-clarification",
                "public_invocation": "invoke-guru-clarify-requirements",
            },
        )
        self.assertEqual(
            [item["id"] for item in self.interface["external_exits"]],
            ["clear", "scope_ready", "needs_context", "refresh_context", "retarget_context", "new_task", "blocked", "supplemented", "reviewed", "issue_reviewed"],
        )
        self.assertEqual(
            [item["consumer"] for item in self.interface["external_exits"]],
            [
                {"kind": "workflow", "id": "guru-requirements-clear-router"},
                {"kind": "workflow", "id": "guru-requirements-clear-router"},
                {"kind": "skill", "id": "guru-discover-change-context"},
                {"kind": "skill", "id": "guru-sync-base"},
                {"kind": "skill", "id": "guru-sync-base"},
                {"kind": "workflow", "id": "guru-full-task-intake-chain"},
                {"kind": "stop", "id": "requirements-clarification-blocked"},
                {"kind": "skill", "id": "guru-review-change-request"},
                {"kind": "stop", "id": "wording-review-response"},
                {"kind": "stop", "id": "issue-review-response"},
            ],
        )

    def test_contract_keeps_semantic_and_mutation_boundaries(self) -> None:
        skill = " ".join((self.package / "SKILL.md").read_text(encoding="utf-8").split())
        contract = " ".join((self.package / "references/contract.md").read_text(encoding="utf-8").split())
        for phrase in (
            "Questions And Convergence",
            "stdout-only",
            "no mutation executor",
            "not self-contained or portable",
        ):
            self.assertIn(phrase, skill)
        for phrase in (
            "repository-answerable question",
            "answer_status=partial",
            "dedicated dialogue-local choice",
            "optional_mechanism_origin=true",
            "mechanism_removed",
            "private 4.0 / scope_ready 1.0",
            "time directly",
            "no authorization",
            "original caller-aware",
            "There is no mutation executor",
            "Success returns `refresh_context`",
            "compact owner-result `decision_trail`",
            "remote authority locator and content checksum",
            "`blocked` if and only if",
        ):
            self.assertIn(phrase, contract)
        recorder = " ".join((self.package / "references/recorder-authoring.md").read_text(encoding="utf-8").split())
        self.assertIn("validates that shape before calculating values", recorder)
        self.assertIn("Supplied derived values are consistency assertions", recorder)
        for path in ("contract.md", "recorder-authoring.md", "public-handoff.md", "qualification-confirmation.md"):
            with self.subTest(path=path):
                method = " ".join((self.package / "references" / path).read_text(encoding="utf-8").split())
                self.assertNotIn("dialogue-local authorization", method)
                self.assertNotIn("user_confirmation", method)
                self.assertNotIn("context_before_task_update_sha256", method)
                self.assertNotIn("preserve the decision trail", method)
        for filename in ("record-requirements-clarification.sh", "check-requirements-clarification.sh", "invoke.sh"):
            path = f".trellis/guru-team/skills/packages/guru-clarify-requirements/scripts/{filename}"
            self.assertIn(path, skill)
            self.assertIn(path, recorder)
            self.assertTrue((self.package / "scripts" / filename).is_file())

    def test_wrappers_are_package_local_launcher_only_and_have_no_mutation(self) -> None:
        wrappers = {
            "record-requirements-clarification.sh": "clarification_recorder",
            "check-requirements-clarification.sh": "clarification_checker",
        }
        for name, validator in wrappers.items():
            path = self.package / "scripts" / name
            content = path.read_text(encoding="utf-8")
            self.assertTrue(path.stat().st_mode & 0o100)
            self.assertIn("runtime/launch.sh", content)
            self.assertNotIn("guru_team_trellis.py", content)
            self.assertNotIn("gh issue", content)
            self.assertNotIn("issue create", content)

    def test_package_only_copy_fails_with_full_preset_remediation(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            copied = Path(temp) / "guru-clarify-requirements"
            shutil.copytree(self.package, copied)
            for name in (
                "record-requirements-clarification.sh",
                "check-requirements-clarification.sh",
            ):
                result = subprocess.run(
                    [str(copied / "scripts" / name), "--help"],
                    text=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                self.assertEqual(result.returncode, 2, result)
                self.assertIn("not self-contained or portable", result.stderr)
                self.assertIn("Install or upgrade the complete Guru Team preset", result.stderr)

    def test_closed_schema_and_core_invariants(self) -> None:
        from jsonschema import Draft202012Validator

        schema = json.loads(
            (self.package / "schemas/requirements-clarification-6.0.schema.json").read_text(encoding="utf-8")
        )
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        self.assertEqual(list(validator.iter_errors(self.example)), [])

        unknown = copy.deepcopy(self.example)
        unknown["unexpected"] = True
        self.assertNotEqual(list(validator.iter_errors(unknown)), [])

        partial = copy.deepcopy(self.example)
        partial["clarification_rounds"] = [{
            "round_id": "round_1", "question_id": "intent", "atomic_group_id": None,
            "atomic_group_reason": None, "category": "product_intent", "question": "Which behavior?",
            "answer_summary": "Only part was answered.", "answer_status": "partial",
            "authority_impact": "load_bearing", "authority_action_ids": [],
            "affected_contracts": ["requirements"], "opened_question_ids": ["intent"],
            "closed_question_ids": ["intent"],
        }]
        self.assertNotEqual(list(validator.iter_errors(partial)), [])

        answered_without_evidence = copy.deepcopy(self.example)
        answered_without_evidence["repository_answerable_questions"][0]["evidence_refs"] = []
        self.assertNotEqual(list(validator.iter_errors(answered_without_evidence)), [])

        new_task = copy.deepcopy(self.example)
        new_task["typed_exit"] = "new_task"
        new_task["consumer"] = {"kind": "workflow", "id": "guru-full-task-intake-chain"}
        new_task["source_actions"] = [{
            "action_id": "new_issue", "kind": "new_issue_draft",
            "target": {"repo": "example/guru-extension"},
            "payload": {"title": "Independent delivery", "body": "Reviewed scope"},
            "preimage_sha256": None, "payload_sha256": "0" * 64,
            "action_digest": "0" * 64, "status": "draft_ready",
            "mutation_evidence": None,
        }]
        self.assertEqual(list(validator.iter_errors(new_task)), [])
        for nested_field in ("target", "payload"):
            with self.subTest(nested_field=nested_field):
                unknown_nested = copy.deepcopy(new_task)
                unknown_nested["source_actions"][0][nested_field]["unexpected"] = True
                self.assertNotEqual(list(validator.iter_errors(unknown_nested)), [])

        github_action = copy.deepcopy(self.example)
        github_action["typed_exit"] = "refresh_context"
        github_action["consumer"] = {"kind": "skill", "id": "guru-sync-base"}
        github_action["source_actions"] = [{
            "action_id": "comment", "kind": "issue_comment",
            "target": {"repo": "example/guru-extension", "issue_number": 7},
            "payload": {"body": "Confirmed clarification."},
            "preimage_sha256": "1" * 64, "payload_sha256": "0" * 64,
            "action_digest": "0" * 64, "status": "executed",
            "mutation_evidence": {"source": "ai-reviewed-gh", "unexpected": True},
        }]
        self.assertNotEqual(list(validator.iter_errors(github_action)), [])
        github_action["source_actions"][0]["mutation_evidence"].pop("unexpected")
        self.assertEqual(list(validator.iter_errors(github_action)), [])

        refresh_without_disposition = copy.deepcopy(github_action)
        refresh_without_disposition["target_disposition"] = None
        self.assertNotEqual(
            list(validator.iter_errors(refresh_without_disposition)),
            [],
        )

        blocked = copy.deepcopy(self.example)
        blocked["typed_exit"] = "blocked"
        blocked["consumer"] = {"kind": "stop", "id": "requirements-clarification-blocked"}
        blocked["error"] = {"codes": ["semantic_gate_blocked"], "summary": "The gate is blocked."}
        self.assertNotEqual(list(validator.iter_errors(blocked)), [])
        blocked["ai_review_gate"]["status"] = "blocked"
        self.assertEqual(list(validator.iter_errors(blocked)), [])

        active_missing = copy.deepcopy(self.example)
        active_missing["invocation_context"] = {
            "kind": "active_task_scope_change", "caller": "active task", "task_locator": ".trellis/tasks/example"
        }
        self.assertNotEqual(list(validator.iter_errors(active_missing)), [])

        serialized = json.dumps(self.example, ensure_ascii=False)
        self.assertNotIn("/Users/", serialized)
        self.assertNotIn(".trellis/workspace/", serialized)
        self.assertNotIn(".trellis/.runtime/", serialized)

    def checklist_record(self, question_id, answer, *, status="complete"):
        return {
            "round_id": "reply_1_" + question_id,
            "question_id": question_id,
            "atomic_group_id": None,
            "atomic_group_reason": None,
            "category": "product_intent",
            "question": "Confirm the displayed recommendation for " + question_id,
            "answer_summary": answer,
            "answer_status": status,
            "authority_impact": "load_bearing",
            "authority_action_ids": [],
            "affected_contracts": ["requirements"],
            "opened_question_ids": [question_id],
            "closed_question_ids": [question_id] if status == "complete" else [],
        }

    def check_recorded_owner(self, owner):
        checked = self.command("check-requirements-clarification.sh", owner, "--input", "-")
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        return project_intermediate_receipt(json.loads(checked.stdout), self.package.parents[1] / "schemas")

    def test_one_checklist_reply_keeps_distinct_answered_question_records(self) -> None:
        owner = copy.deepcopy(self.example)
        owner["clarification_rounds"] = [
            self.checklist_record("empty", "The user accepted both displayed recommendations."),
            self.checklist_record("focus", "The same reply accepted retaining input focus."),
        ]
        recorded = self.record_owner(owner)
        self.assertEqual(self.check_recorded_owner(recorded)["typed_exit"], "clear")
        self.assertEqual(recorded["clarification_rounds"], owner["clarification_rounds"])
        self.assertEqual(recorded["open_questions"], [])
        self.assertTrue(all(row["atomic_group_id"] is None for row in recorded["clarification_rounds"]))

    def test_partial_checklist_reply_preserves_corrected_choice_and_open_item(self) -> None:
        owner = copy.deepcopy(self.example)
        owner["typed_exit"] = "blocked"
        owner["consumer"] = {"kind": "stop", "id": "requirements-clarification-blocked"}
        owner["ai_review_gate"].update(status="blocked", summary="Focus behavior remains unresolved.")
        owner["reason"] = "Only the empty-state choice is settled."
        owner["error"] = {"codes": ["semantic_gate_blocked"], "summary": "Focus behavior remains unresolved."}
        owner["clarification_rounds"] = [
            self.checklist_record("empty", "Use 'No matches' instead of the recommendation."),
            self.checklist_record("focus", "The user explicitly has not decided focus behavior.", status="partial"),
        ]
        owner["open_questions"] = ["focus"]
        recorded = self.record_owner(owner)
        self.assertEqual(self.check_recorded_owner(recorded)["typed_exit"], "blocked")
        self.assertEqual(recorded["open_questions"], ["focus"])
        self.assertEqual(recorded["clarification_rounds"][0]["answer_summary"],
                         "Use 'No matches' instead of the recommendation.")
        self.assertEqual(recorded["clarification_rounds"][1]["closed_question_ids"], [])

        invalid = self.authoring(recorded)
        invalid["clarification_rounds"][1]["closed_question_ids"] = ["focus"]
        rejected = self.command("record-requirements-clarification.sh", invalid,
                                "--mode", invalid["mode"], "--input", "-")
        self.assertNotEqual(rejected.returncode, 0, rejected.stdout + rejected.stderr)
        self.assertEqual(json.loads(rejected.stdout)["code"], "schema_mismatch")

    def test_unanswered_checklist_item_is_not_a_fabricated_reply(self) -> None:
        owner = copy.deepcopy(self.example)
        owner["typed_exit"] = "blocked"
        owner["consumer"] = {"kind": "stop", "id": "requirements-clarification-blocked"}
        owner["clarification_rounds"] = [self.checklist_record("empty", "Accept the empty-state wording.")]
        owner["ai_review_gate"].update(status="blocked", summary="The focus checklist item was asked but not answered.")
        owner["reason"] = "Focus choice has no answer record; dependent implementation remains paused."
        owner["error"] = {"codes": ["semantic_gate_blocked"], "summary": "Focus behavior has no user answer."}
        recorded = self.record_owner(owner)
        self.assertEqual(self.check_recorded_owner(recorded)["typed_exit"], "blocked")
        self.assertEqual([row["question_id"] for row in recorded["clarification_rounds"]], ["empty"])
        self.assertEqual(recorded["open_questions"], [])


    def test_action_bodies_allow_multiline_markdown_and_reject_controls(self) -> None:
        from jsonschema import Draft202012Validator

        schema = json.loads(
            (self.package / "schemas/requirements-clarification-6.0.schema.json").read_text(encoding="utf-8")
        )
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        markdown = "# Clarification\n\n- first\tvalue\r\n- second"

        def action_payload(kind: str, body: str) -> dict[str, object]:
            payload = copy.deepcopy(self.example)
            if kind == "new_issue_draft":
                payload["typed_exit"] = "new_task"
                payload["consumer"] = {"kind": "workflow", "id": "guru-full-task-intake-chain"}
                target = {"repo": "example/guru-extension"}
                action_body = {"title": "Independent delivery", "body": body}
                status = "draft_ready"
                preimage = None
            else:
                payload["typed_exit"] = "refresh_context"
                payload["consumer"] = {"kind": "skill", "id": "guru-sync-base"}
                target = {"repo": "example/guru-extension", "issue_number": 7}
                action_body = {"body": body}
                status = "pending"
                preimage = "1" * 64
            payload["source_actions"] = [{
                "action_id": "source_action", "kind": kind, "target": target,
                "payload": action_body, "preimage_sha256": preimage,
                "payload_sha256": "0" * 64, "action_digest": "0" * 64,
                "status": status, "mutation_evidence": None,
            }]
            return payload

        for kind in ("issue_comment", "issue_body_edit", "new_issue_draft"):
            with self.subTest(kind=kind, value="multiline_markdown"):
                self.assertEqual(list(validator.iter_errors(action_payload(kind, markdown))), [])
            for label, control in (("nul", "\x00"), ("other_c0", "\x01"), ("del", "\x7f")):
                with self.subTest(kind=kind, value=label):
                    self.assertNotEqual(
                        list(validator.iter_errors(action_payload(kind, markdown + control))),
                        [],
                    )

    def test_normal_scenario_scope_confirmation_is_closed_candidate_only_input(self) -> None:
        from jsonschema import Draft202012Validator

        schema = json.loads(
            (self.package / "schemas/public-normal-scenario-scope-confirmation-input.schema.json").read_text(
                encoding="utf-8"
            )
        )
        example = json.loads(
            (self.package / "examples/public-normal-scenario-scope-confirmation-input.json").read_text(
                encoding="utf-8"
            )
        )
        validator = Draft202012Validator(schema)
        self.assertEqual(list(validator.iter_errors(example)), [])
        profiles = {
            item["id"]: item
            for item in self.interface["public_contracts"]["input"]["profiles"]
        }
        self.assertIn("normal_scenario_scope_confirmation", profiles)
        self.assertEqual(
            profiles["normal_scenario_scope_confirmation"]["schema"]["path"],
            "schemas/public-normal-scenario-scope-confirmation-input-2.0.schema.json",
        )
        for field, value in (
            ("decisions", []),
            ("reasons", ["caller-classified"]),
            ("severity", "P0"),
            ("authorization", "confirmed"),
            ("result_locator", ".trellis/.runtime/qualification.json"),
        ):
            with self.subTest(field=field):
                invalid = copy.deepcopy(example)
                invalid[field] = value
                self.assertNotEqual(list(validator.iter_errors(invalid)), [])
        duplicate = copy.deepcopy(example)
        duplicate["candidate_refs"].append(duplicate["candidate_refs"][0])
        self.assertNotEqual(list(validator.iter_errors(duplicate)), [])
        empty = copy.deepcopy(example)
        empty["candidate_refs"] = []
        self.assertNotEqual(list(validator.iter_errors(empty)), [])

    def test_package_local_record_check_and_closed_json_error(self) -> None:
        record = self.command("record-requirements-clarification.sh", self.authoring(self.example), "--mode", "standalone", "--input", "-")
        self.assertEqual(record.returncode, 0, record)
        owner = project_intermediate_receipt(json.loads(record.stdout), self.package.parents[1] / "schemas")
        check = subprocess.run(
            [str(self.package / "scripts/check-requirements-clarification.sh"), "--json", "--input", "-", "--expected-result-sha256", owner["content_identity"]["result_sha256"]],
            input=json.dumps({"owner_result": owner, "owner_context": {"change_request": self.source_for(owner)}}), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertEqual(check.returncode, 0, check)
        self.assertEqual(project_intermediate_receipt(json.loads(check.stdout), self.package.parents[1] / "schemas")["typed_exit"], owner["typed_exit"])
        self.assertNotIn("guru_team_trellis", record.stdout + record.stderr + check.stdout + check.stderr)

        invalid = subprocess.run(
            [str(self.package / "scripts/check-requirements-clarification.sh"), "--json", "--input", "{"],
            text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertNotEqual(invalid.returncode, 0)
        self.assertEqual(json.loads(invalid.stdout)["code"], "invalid_json")
        self.assertNotIn("Traceback", invalid.stdout + invalid.stderr)

    def test_current_issue_blocked_conflict_retains_target_through_public_wrapper(self) -> None:
        # Shape/transport evidence only; native semantic fidelity is reviewed separately.
        for path in ("SKILL.md", "references/contract.md"):
            text = " ".join((self.package / path).read_text(encoding="utf-8").split())
            self.assertIn("Record only clarification rounds and answers that actually occurred", text)
            self.assertIn("unasked, or unanswered choices are not refused, deferred, or answered", text)
        contract = " ".join((self.package / "references/contract.md").read_text(encoding="utf-8").split())
        self.assertIn("`answer_status=refused` requires an actual user refusal", contract)
        self.assertIn("`clarification_rounds=[]`", contract)
        self.assertIn("`target_disposition=null` is not a blocked shortcut", contract)
        handoff = " ".join((self.package / "references/public-handoff.md").read_text(encoding="utf-8").split())
        self.assertIn("Only successful public invoke stdout is the final DTO", handoff)
        self.assertIn("Never hand-write a blocked DTO", handoff)
        public = json.loads((self.package / "examples/public-standard-intake-input.json").read_text())
        public["source_exit"] = "context_ready"
        snapshot = copy.deepcopy(public["duplicate_snapshot"])
        owner = copy.deepcopy(self.example)
        owner["mode"] = public["mode"]
        owner["invocation_context"]["kind"] = "initial_issue"
        owner["review_target"].update(
            kind="issue", issue_number=145, url=public["target_locator"], state="open",
            updated_at=snapshot["checked_at"], body_sha256=snapshot["authority_content_sha256"],
        )
        owner["target_disposition"].update(
            disposition="keep_current_open_issue",
            duplicate_query=snapshot["query"], duplicate_checked_at=snapshot["checked_at"],
            duplicate_facts_sha256=snapshot["facts_sha256"],
            decision_summary="The known open issue remains the target; the empty duplicate search does not resolve its scope conflict.",
        )
        reason = "The source requires incompatible delivery scopes; no priority choice or user answer is available."
        owner.update(
            typed_exit="blocked",
            consumer={"kind": "stop", "id": "requirements-clarification-blocked"},
            reason=reason,
            error={"codes": ["semantic_gate_blocked"], "summary": reason},
            confirmed_facts=[{
                "fact_id": "scope_conflict", "summary": reason,
                "evidence_refs": ["review_target.body_sha256"],
                "affected_contracts": ["requirements"],
            }],
            repository_answerable_questions=[],
            clarification_rounds=[],
            open_questions=[],
        )
        owner["ai_review_gate"].update(
            status="blocked", summary=reason, load_bearing_conclusions=[reason],
            findings=[{
                "finding_id": "scope_conflict", "severity": "P2", "status": "open",
                "summary": reason, "evidence_refs": ["review_target.body_sha256"],
            }],
        )
        recorded = self.record_owner(owner)
        self.assertEqual(recorded["clarification_rounds"], [])
        self.assertEqual(recorded["open_questions"], [])
        self.assertEqual(recorded["reason"], reason)
        self.assertEqual(recorded["ai_review_gate"], owner["ai_review_gate"])
        checked = self.command("check-requirements-clarification.sh", recorded, "--input", "-")
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        self.assertEqual(project_intermediate_receipt(json.loads(checked.stdout), self.package.parents[1] / "schemas")["typed_exit"], "blocked")
        self.assertEqual(recorded["target_disposition"]["disposition"], "keep_current_open_issue")
        self.assertEqual(recorded["target_disposition"]["duplicate_facts_sha256"], snapshot["facts_sha256"])
        transition = json.loads((self.package / "examples/public-clear-output-3.0.json").read_text())["transition"]
        for field in ("clarity_result_sha256", "target_content_sha256", "clarity", "target_disposition"):
            transition.pop(field)
        transition.update(stage="context_current", target_locator=public["target_locator"],
                          authority_content_sha256=snapshot["authority_content_sha256"])
        envelope = {"schema_version": "1.0", "public_input": public, "transition": transition,
                    "owner_context": {}, "owner_result": recorded}
        invoked = self.command("invoke.sh", envelope, "--invocation", "-")
        self.assertEqual(invoked.returncode, 0, invoked.stdout + invoked.stderr)
        self.assertEqual(json.loads(invoked.stdout), {"exit_id": "blocked"})
        self.assertEqual(public["duplicate_snapshot"], snapshot)

    def test_public_invoke_validates_checked_semantic_owner_output(self) -> None:
        from jsonschema import Draft202012Validator

        owner = self.authoring(json.loads((self.package / "examples/requirements-clarification.json").read_text()))
        owner["invocation_context"].update(kind="standalone_review", resume_target="guru-standalone-caller")
        owner = self.record_owner(owner)
        typed = json.loads((self.package / "examples/public-clear-output-3.0.json").read_text())
        transition = copy.deepcopy(typed["transition"])
        transition["stage"] = "context_current"
        transition["transition_id"] = "context_current:222222222222222222222222"
        transition["mode"] = "standalone"
        transition["target_locator"] = "#145"
        for field in ("clarity_result_sha256", "target_content_sha256", "clarity", "target_disposition"):
            transition.pop(field, None)
        public_input = {"resume_target": "guru-standalone-caller",
            "profile": "standalone_review",
            "source_exit": "start",
            "mode": "standalone",
            "target_locator": "#145",
            "continuation_id": "stage0-current",
        }
        invocation = {
            "schema_version": "1.0",
            "public_input": public_input,
            "transition": transition,
            "owner_context": {"change_request": self.source_for(owner)},
            "owner_result": owner,
        }
        schema = json.loads(
            (self.package.parents[1] / "consumers/workflow/stage0/invocations/semantic-owner.schema.json").read_text()
        )
        self.assertEqual(list(Draft202012Validator(schema).iter_errors(invocation)), [])
        result = subprocess.run(
            [str(self.package / "scripts/invoke.sh"), "--json", "--invocation", "-"],
            input=json.dumps(invocation), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertEqual(result.returncode, 0, result)
        output = json.loads(result.stdout)
        self.assertEqual(output["exit_id"], "clear")
        self.assertEqual(output["resume_target"], owner["invocation_context"]["resume_target"])
        self.assertEqual(output["continuation_id"], public_input["continuation_id"])
        self.assertEqual(output["transition"]["stage"], "clarity_current")
        self.assertEqual(output["transition"]["clarity_result_sha256"], owner["content_identity"]["result_sha256"])
        self.assertNotIn("typed_output", output)
        self.assertNotIn("Traceback", result.stdout + result.stderr)

        extra = copy.deepcopy(invocation)
        extra["typed_output"] = typed
        rejected = subprocess.run(
            [str(self.package / "scripts/invoke.sh"), "--json", "--invocation", "-"],
            input=json.dumps(extra), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("schema_mismatch", rejected.stdout)

        stale = copy.deepcopy(invocation)
        stale["public_input"]["target_locator"] = "#999"
        rejected = subprocess.run(
            [str(self.package / "scripts/invoke.sh"), "--json", "--invocation", "-"],
            input=json.dumps(stale), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("stale_identity", rejected.stdout)

        missing = copy.deepcopy(invocation)
        del missing["owner_context"]
        rejected = subprocess.run(
            [str(self.package / "scripts/invoke.sh"), "--json", "--invocation", "-"],
            input=json.dumps(missing), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("schema_mismatch", rejected.stdout)

    def test_active_scope_ready_and_historical_success_requires_fresh_producer(self) -> None:
        from jsonschema import Draft202012Validator

        owner = json.loads((self.package / "examples/requirements-clarification.json").read_text())
        owner["mode"] = "workflow"
        owner["invocation_context"] = {
            "kind": "active_task_scope_change",
            "caller": "active task scope clarification",
            "task_locator": ".trellis/tasks/current",
            "resume_target": "guru-review-branch",
        }
        owner["target_disposition"] = None
        owner["scope_proposals"] = [{
            "proposal_id": "active_scope_update",
            "scenario": "Keep the current task and accept the clarified scope.",
            "trigger_evidence": ["active-task:current"],
            "proposed_contracts": ["task scope"],
            "cost": "Narrow task-local planning refresh.",
            "alternatives": ["Return to the prior task scope."],
            "consequence_if_omitted": "The accepted clarification is not reflected in the active task.",
            "origin_requirement_status": "necessary_correctness",
            "optional_mechanism_origin": False,
            "decision": "accepted_current",
            "proposal_digest": "9" * 64,
        }]
        owner["active_task_evidence"] = {
            "task_locator": ".trellis/tasks/current",
            "github_authority_facts_sha256": "8" * 64,
            "planning_documents": [
                {"path": ".trellis/tasks/current/prd.md", "content_sha256": "6" * 64},
                {"path": ".trellis/tasks/current/design.md", "content_sha256": "5" * 64},
                {"path": ".trellis/tasks/current/implement.md", "content_sha256": "4" * 64},
            ],
            "decision_trail": None,
            "reentry_owners": ["guru-approve-task-plan", "guru-check-task", "guru-review-branch"],
        }
        historical = copy.deepcopy(owner)
        historical["schema_version"] = "3.0"
        historical.pop("source_content_sha256", None)
        historical_schema = json.loads((self.package / "schemas/requirements-clarification.schema.json").read_text())
        self.assertEqual([], list(Draft202012Validator(historical_schema).iter_errors(historical)))
        rejected = self.command("record-requirements-clarification.sh", self.authoring(historical),
                                "--mode", "workflow", "--input", "-")
        self.assertEqual(3, rejected.returncode, rejected.stdout + rejected.stderr)
        self.assertIn("Re-enter original Clarify", rejected.stdout)
        # Freshly authored fixture review; this is not a runtime conversion or AI semantic proof.
        owner["schema_version"] = "4.0"
        owner.pop("source_content_sha256", None)
        owner["typed_exit"] = "scope_ready"
        owner["revision_refs"] = ["https://github.com/example/project/issues/145#acceptance"]
        owner["source_selection"] = [{"locator": "https://github.com/example/project/issues/145",
                                    "section": "body/acceptance", "authority_kind": "requirement"}]
        del owner["active_task_evidence"]["planning_documents"]
        del owner["active_task_evidence"]["reentry_owners"]
        fresh_authoring = self.authoring(owner)
        owner = self.record_owner(owner)
        checked = self.command("check-requirements-clarification.sh", owner, "--input", "-")
        self.assertEqual(0, checked.returncode, checked.stdout + checked.stderr)
        for field, value in (("revision_refs", []), ("open_questions", ["unresolved"])):
            incomplete = copy.deepcopy(fresh_authoring)
            incomplete[field] = value
            rejected = self.command("record-requirements-clarification.sh", incomplete, "--mode", "workflow", "--input", "-")
            self.assertEqual(2, rejected.returncode, rejected.stdout + rejected.stderr)
        no_accepted = copy.deepcopy(fresh_authoring)
        no_accepted["scope_proposals"][0]["decision"] = "related"
        rejected = self.command("record-requirements-clarification.sh", no_accepted, "--mode", "workflow", "--input", "-")
        self.assertEqual(2, rejected.returncode, rejected.stdout + rejected.stderr)
        # Unrelated scope resumes the existing clear contract, with no planning prerequisites.
        no_accepted["typed_exit"] = "clear"
        no_accepted["revision_refs"] = []
        self.record_owner(no_accepted)
        typed = json.loads((self.package / "examples/public-clear-output-3.0.json").read_text())
        transition = copy.deepcopy(typed["transition"])
        transition["stage"] = "context_current"
        transition["transition_id"] = "context_current:222222222222222222222222"
        transition["mode"] = "workflow"
        transition["target_locator"] = "#145"
        for field in ("clarity_result_sha256", "target_content_sha256", "clarity", "target_disposition"):
            transition.pop(field, None)
        public_input = json.loads((self.package / "examples/public-active-task-scope-change-input.json").read_text())
        invocation = {
            "schema_version": "1.0",
            "public_input": public_input,
            "transition": transition,
            "owner_context": {"change_request": self.source_for(owner)},
            "owner_result": owner,
        }
        schema = json.loads(
            (self.package.parents[1] / "consumers/workflow/stage0/invocations/semantic-owner.schema.json").read_text()
        )
        self.assertEqual(list(Draft202012Validator(schema).iter_errors(invocation)), [])
        sys.path.insert(0, str(self.package.parent / "guru-create-delivery/tests"))
        from support import installed_fixture
        fixture = installed_fixture(self)
        record = fixture.projection.read_record()
        from runtime.task_lifecycle.branch_store import BranchBindingStore, TaskLifecycleKey
        from runtime.task_lifecycle.git_facts import inspect_repository
        subprocess.run(["git", "add", "."], cwd=fixture.root, check=True)
        subprocess.run(["git", "commit", "-qm", "active clarification fixture"], cwd=fixture.root, check=True)
        BranchBindingStore(inspect_repository(fixture.root)).establish(
            TaskLifecycleKey(record["id"], record["lifecycle_generation"]), "task")
        public_input.update(task_locator=fixture.task_ref, task_id=record["id"],
                            lifecycle_generation=record["lifecycle_generation"])
        owner["invocation_context"]["task_locator"] = fixture.task_ref
        owner["active_task_evidence"]["task_locator"] = fixture.task_ref
        owner = self.record_owner(owner)
        invocation["owner_result"] = owner
        result = subprocess.run(
            [sys.executable, "-m", "runtime.command", str(self.package), "invoke-guru-clarify-requirements", "--invocation", "-"],
            input=json.dumps(invocation), text=True, cwd=fixture.root,
            env={**os.environ, "PYTHONPATH": str(self.package.parents[1])},
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertEqual(result.returncode, 3, result)
        self.assertEqual(json.loads(result.stdout)["code"], "schema_mismatch")
        self.assertNotIn("Traceback", result.stdout + result.stderr)
        # Historical producer output is still a validation asset; it is not
        # mechanically given a key or admitted to the new Author runtime.
        historical = {"exit_id":"scope_ready", "mode":"workflow", "task_ref":public_input["task_locator"],
                      "source_selection":owner["source_selection"], "revision_refs":owner["revision_refs"]}
        consumer_schema = json.loads((self.package.parents[1] / "consumers/workflow/stage0/clarify-requirements-scope-ready-1.0.schema.json").read_text())
        self.assertEqual([], list(Draft202012Validator(consumer_schema).iter_errors(historical)))

        standalone = copy.deepcopy(invocation)
        standalone["public_input"] = {"resume_target": "guru-standalone-caller",
            "profile": "standalone_review",
            "source_exit": "start",
            "mode": "standalone",
            "target_locator": "#145",
            "continuation_id": "stage0-current",
        }
        standalone["transition"]["mode"] = "standalone"
        standalone["owner_result"] = historical
        standalone["owner_result"]["mode"] = "standalone"
        standalone["owner_result"]["invocation_context"] = {
            "kind": "standalone_review",
            "caller": "standalone requirements review",
            "task_locator": None,
            "resume_target": "guru-standalone-caller",
        }
        standalone["owner_result"]["scope_proposals"] = []
        standalone["owner_result"]["active_task_evidence"] = None
        rejected = subprocess.run(
            [str(self.package / "scripts/invoke.sh"), "--json", "--invocation", "-"],
            input=json.dumps(standalone), text=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertNotEqual(rejected.returncode, 0)
        self.assertEqual(json.loads(rejected.stdout)["code"], "schema_mismatch")
        self.assertNotIn("Traceback", rejected.stdout + rejected.stderr)

    def standalone_context_request(self):
        owner = copy.deepcopy(self.example)
        owner["invocation_context"].update(kind="standalone_review", resume_target="guru-standalone-caller")
        owner["typed_exit"] = "needs_context"
        owner["consumer"] = {"kind": "skill", "id": "guru-discover-change-context"}
        owner["context_evidence"] = {
            "status": "missing", "evidence_refs": ["current-session:missing"],
            "missing_reason": "The first standalone review has no Discovery context.",
        }
        owner["target_disposition"] = None
        owner = self.record_owner(owner)
        checked = self.command("check-requirements-clarification.sh", owner, "--input", "-")
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        transition = json.loads((self.package / "examples/public-needs-context-output.json").read_text())["transition"]
        transition.update(mode="standalone", transition_id="base_current:original-sync-result")
        return {
            "schema_version": "1.0",
            "public_input": {
                "profile": "standalone_review", "source_exit": "start", "mode": "standalone",
                "target_locator": "draft:standalone-review", "continuation_id": "standalone-current",
                "resume_target": "guru-standalone-caller",
            },
            "transition": transition, "owner_context": {}, "owner_result": owner,
        }

    def test_initial_standalone_needs_context_returns_base_to_discovery(self) -> None:
        from runtime.schema import validate_json

        invocation = self.standalone_context_request()
        for stage in ("base_current", "context_current"):
            with self.subTest(stage=stage):
                current = copy.deepcopy(invocation)
                current["transition"]["stage"] = stage
                result = self.command("invoke.sh", current, "--invocation", "-")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                output = json.loads(result.stdout)
                self.assertEqual(output["exit_id"], "needs_context")
                self.assertEqual(output["handoff_mode"], "standalone")
                self.assertEqual(output["return_identity"], {
                    key: invocation["public_input"][key]
                    for key in ("profile", "target_locator", "continuation_id", "resume_target")
                })
                if stage == "base_current":
                    self.assertEqual(output["transition"], invocation["transition"])
                else:
                    self.assertEqual(output["transition"]["stage"], "base_current")
                    self.assertEqual(output["transition"]["base"], invocation["transition"]["base"])
                contracts = self.interface["public_contracts"]
                projection = next(row for row in contracts["projections"] if row["id"] == "project_needs_context")
                consumer = next(row for row in contracts["consumer_inputs"] if row["id"] == projection["consumer_input_id"])
                seed = {row["target"]: output[row["source"]] for row in projection["mappings"] if row["source"] in output}
                contract = consumer["contract"]
                authoring = json.loads((self.package / contract["authoring_example"]["path"]).read_text())
                discovery = self.package.parent / "guru-discover-change-context"
                validate_json({**seed, **authoring}, discovery / "schemas/public-context-request-input.schema.json", "consumer")
                validate_json(output["transition"], self.package.parents[1] / consumer["transition"]["path"], "transition")

    def test_initial_standalone_base_cannot_supply_current_review_context(self) -> None:
        invocation = self.standalone_context_request()
        for label, change in (
            ("noninitial_source", lambda value: value["public_input"].update(source_exit="context_ready")),
            ("different_mode", lambda value: value["transition"].update(mode="workflow")),
            ("different_stage", lambda value: value["transition"].update(stage="clarity_current")),
        ):
            with self.subTest(label=label):
                current = copy.deepcopy(invocation)
                change(current)
                rejected = self.command("invoke.sh", current, "--invocation", "-")
                self.assertEqual(rejected.returncode, 3, rejected.stdout + rejected.stderr)
                self.assertEqual(json.loads(rejected.stdout)["code"], "stale_identity")
        owner = copy.deepcopy(self.example)
        owner["invocation_context"].update(kind="standalone_review", resume_target="guru-standalone-caller")
        invocation["owner_result"] = self.record_owner(owner)
        rejected = self.command("invoke.sh", invocation, "--invocation", "-")
        self.assertEqual(rejected.returncode, 3, rejected.stdout + rejected.stderr)
        self.assertEqual(json.loads(rejected.stdout)["field_path"], "transition")

    def test_needs_context_rejects_missing_or_malformed_base_as_json_command_error(self) -> None:
        owner = json.loads((self.package / "examples/requirements-clarification.json").read_text())
        owner["invocation_context"].update(kind="standalone_review", resume_target="guru-standalone-caller")
        owner["typed_exit"] = "needs_context"
        owner["consumer"] = {"kind": "skill", "id": "guru-discover-change-context"}
        owner["context_evidence"] = {"status": "missing", "evidence_refs": ["current-session:missing"], "missing_reason": "Base context is unavailable."}
        owner["target_disposition"] = None
        owner = self.record_owner(owner)
        public_input = {"resume_target": "guru-standalone-caller",
            "profile": "standalone_review",
            "source_exit": "start",
            "mode": "standalone",
            "target_locator": "#145",
            "continuation_id": "stage0-current",
        }
        base = {
            "source": "explicit",
            "selected_base": "main",
            "remote": "origin",
            "ordered_candidates": ["main"],
            "decision_head": "1" * 40,
            "local_base_head": "1" * 40,
            "remote_base_head": "1" * 40,
            "post_sync_resolution_sha256": "1" * 64,
        }

        def invoke(value: dict) -> subprocess.CompletedProcess[str]:
            return subprocess.run(
                [str(self.package / "scripts/invoke.sh"), "--json", "--invocation", "-"],
                input=json.dumps(value), text=True,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
            )

        for label, malformed_base in (
            ("missing_required_field", {key: value for key, value in base.items() if key != "selected_base"}),
            ("wrong_required_field_type", {**base, "post_sync_resolution_sha256": 7}),
            ("source_array", {**base, "source": ["explicit"]}),
            ("source_object", {**base, "source": {"kind": "explicit"}}),
        ):
            with self.subTest(label=label):
                invocation = {
                    "schema_version": "1.0",
                    "public_input": public_input,
                    "transition": {
                        "stage": "context_current",
                        "mode": "standalone",
                        "repo_locator": ".",
                        "base": malformed_base,
                    },
                    "owner_context": {"change_request": self.source_for(owner)},
                    "owner_result": owner,
                }
                rejected = invoke(invocation)
                self.assertNotEqual(rejected.returncode, 0)
                error = json.loads(rejected.stdout)
                self.assertEqual(error["code"], "stale_identity")
                self.assertEqual(error["field_path"], "transition.base")
                self.assertNotIn("Traceback", rejected.stdout + rejected.stderr)


    def test_minimal_authoring_and_full_result_are_identical(self):
        owner = self.record_owner(self.example)
        self.assertEqual(owner, self.example)
        full = self.command("record-requirements-clarification.sh", owner,
                            "--mode", "standalone", "--input", "-")
        self.assertEqual(full.returncode, 0, full.stdout)
        self.assertEqual(project_intermediate_receipt(json.loads(full.stdout), self.package.parents[1] / "schemas"), owner)

    def test_authoring_requires_semantic_shape_and_binds_proposals(self):
        proposal = {
            "proposal_id": "current_scope", "scenario": "Keep current scope",
            "trigger_evidence": ["current:scope"], "proposed_contracts": ["requirements"],
            "cost": "Small", "alternatives": ["Defer"],
            "consequence_if_omitted": "Scope is unclear",
            "origin_requirement_status": "explicit", "optional_mechanism_origin": False,
            "decision": "accepted_current",
        }
        source = self.authoring(self.example)
        source["scope_proposals"] = [proposal]
        variants = []
        for field in ("ai_review_gate", "typed_exit", "consumer", "source_actions", "review_target"):
            value = copy.deepcopy(source)
            del value[field]
            variants.append((field, value))
        for field in ("decision", "scenario"):
            value = copy.deepcopy(source)
            del value["scope_proposals"][0][field]
            variants.append((field, value))
        for field, malformed in (("source_actions", None), ("scope_proposals", {}),
                                 ("review_target", []), ("ai_review_gate", {"status": "passed"}),
                                 ("content_identity", {})):
            variants.append((field, {**source, field: malformed}))
        for label, value in variants:
            with self.subTest(label=label):
                result = self.command("record-requirements-clarification.sh", value,
                                      "--mode", "standalone", "--input", "-")
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(json.loads(result.stdout)["code"], "schema_mismatch")
                self.assertNotIn("Traceback", result.stdout + result.stderr)
        recorded = self.record_owner(source)
        unsigned = {key: value for key, value in proposal.items() if key != "proposal_digest"}
        encoded = json.dumps(unsigned, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n"
        self.assertEqual(recorded["scope_proposals"][0]["proposal_digest"],
                         hashlib.sha256(encoded.encode()).hexdigest())
        recorded["scope_proposals"][0]["scenario"] = "Updated scope scenario"
        stale = self.command("check-requirements-clarification.sh", recorded, "--input", "-")
        self.assertNotEqual(stale.returncode, 0)
        self.assertEqual(json.loads(stale.stdout)["field_path"], "input.scope_proposals.0.proposal_digest")

    def test_changed_content_rejects_old_bindings_in_record_and_check(self):
        owner = copy.deepcopy(self.example)
        source_body = "Reviewed requirement body\n\nCurrent acceptance criteria."
        updated_source_body = source_body + "\nAdditional accepted criterion."
        self.source["body"] = source_body
        owner["review_target"]["body_sha256"] = hashlib.sha256(source_body.encode()).hexdigest()
        owner["typed_exit"] = "new_task"
        owner["consumer"] = {"kind": "workflow", "id": "guru-full-task-intake-chain"}
        owner["source_actions"] = [{
            "action_id": "draft", "kind": "new_issue_draft",
            "target": {"repo": "example/guru-extension"},
            "payload": {"title": "Current title", "body": "Reviewed body\n\nSecond line"},
            "preimage_sha256": None, "status": "draft_ready", "mutation_evidence": None,
        }]
        owner = self.record_owner(owner)
        canonical = lambda value: hashlib.sha256(json.dumps(
            value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
        ).encode()).hexdigest()
        action = owner["source_actions"][0]
        self.assertEqual(action["payload_sha256"], canonical(action["payload"]))
        self.assertEqual(action["action_digest"], canonical({key: action[key] for key in (
            "action_id", "kind", "target", "payload", "preimage_sha256", "payload_sha256"
        )}))
        self.assertEqual(owner["content_identity"]["result_sha256"], canonical({
            key: value for key, value in owner.items() if key != "content_identity"
        }))
        variants = []
        for path, value in (
            (("reason",), "Updated scope reason"),
            (("review_target", "body_sha256"), hashlib.sha256(updated_source_body.encode()).hexdigest()),
            (("target_disposition", "decision_summary"), "Updated disposition"),
            (("source_actions", 0, "payload", "body"), "Updated body"),
            (("source_actions", 0, "target", "repo"), "example/another"),
        ):
            stale = copy.deepcopy(owner)
            current = stale
            for part in path[:-1]:
                current = current[part]
            current[path[-1]] = value
            variants.append(stale)
        for stale in variants:
            for script, args in (
                ("record-requirements-clarification.sh", ("--mode", "standalone")),
                ("check-requirements-clarification.sh", ()),
            ):
                with self.subTest(script=script, stale=stale):
                    result = self.command(script, stale, *args, "--input", "-")
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(json.loads(result.stdout)["code"], "stale_identity")
                    self.assertNotIn("Traceback", result.stdout + result.stderr)

    def test_invoke_checks_bindings_and_preserves_upstream_duplicate_token(self):
        public = json.loads((self.package / "examples/public-standard-intake-input.json").read_text())
        public["source_exit"] = "context_ready"
        snapshot = public["duplicate_snapshot"]
        snapshot["candidates"] = [{
            "repo": "example/guru-extension", "number": 9,
            "url": "https://github.com/example/guru-extension/issues/9",
            "updated_at": "2026-01-01T00:00:00Z", "facts_sha256": "8" * 64,
        }]
        owner = self.authoring(self.example)
        owner["mode"] = "workflow"
        disposition = owner["target_disposition"]
        disposition.update({
            "duplicate_query": snapshot["query"], "duplicate_checked_at": snapshot["checked_at"],
            "duplicate_facts_sha256": snapshot["facts_sha256"],
            "duplicate_candidates": [{**snapshot["candidates"][0], "identity": "#9", "state": "open",
                                      "decision": "rejected", "reason": "Different delivery goal"}],
        })
        owner = self.record_owner(owner)
        self.assertEqual(owner["target_disposition"]["duplicate_facts_sha256"], snapshot["facts_sha256"])
        self.assertEqual(owner["target_disposition"]["duplicate_candidates"][0]["facts_sha256"], "8" * 64)
        transition = json.loads((self.package / "examples/public-clear-output-3.0.json").read_text())["transition"]
        for field in ("clarity_result_sha256", "target_content_sha256", "clarity", "target_disposition"):
            transition.pop(field)
        transition.update(stage="context_current", target_locator=public["target_locator"],
                          authority_content_sha256=snapshot["authority_content_sha256"])
        envelope = {"schema_version": "1.0", "public_input": public,
                    "transition": transition, "owner_context": {}, "owner_result": owner}
        result = self.command("invoke.sh", envelope, "--invocation", "-")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["transition"]["target_disposition"]["duplicate_facts_sha256"],
                         snapshot["facts_sha256"])
        for label in ("content_changed", "snapshot_refreshed", "unrecorded_authoring"):
            stale = copy.deepcopy(envelope)
            if label == "content_changed":
                stale["owner_result"]["confirmed_facts"][0]["summary"] = "Updated source content"
            elif label == "snapshot_refreshed":
                refreshed = stale["public_input"]["duplicate_snapshot"]
                refreshed["query"] += " accepted criterion"
                refreshed["checked_at"] = "2026-01-01T00:05:00Z"
                unsigned_snapshot = {key: value for key, value in refreshed.items() if key != "facts_sha256"}
                refreshed["facts_sha256"] = hashlib.sha256(json.dumps(
                    unsigned_snapshot, sort_keys=True, separators=(",", ":"), ensure_ascii=False
                ).encode()).hexdigest()
            else:
                stale["owner_result"] = self.authoring(owner)
            rejected = self.command("invoke.sh", stale, "--invocation", "-")
            self.assertNotEqual(rejected.returncode, 0)
            self.assertEqual(json.loads(rejected.stdout)["code"],
                             "schema_mismatch" if label == "unrecorded_authoring" else "stale_identity")
            self.assertNotIn("Traceback", rejected.stdout + rejected.stderr)


if __name__ == "__main__":
    unittest.main()
