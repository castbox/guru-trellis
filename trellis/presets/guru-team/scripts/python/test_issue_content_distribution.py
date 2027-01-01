#!/usr/bin/env python3
"""Exercise the common Issue body through the real preset projection writer.

This checks installed bytes and readable links, not Agent writing quality.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

import test_apply_guru_team_trellis_preset as installer_tests


setUpModule = installer_tests.setUpModule
tearDownModule = installer_tests.tearDownModule


class IssueContentDistributionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = installer_tests.PlatformOverlayInstallerTest()
        self.fixture.setUp()
        self.addCleanup(self.fixture.tearDown)

    def checked_links(self, reader: Path) -> set[tuple[Path, str]]:
        text = reader.read_text(encoding="utf-8")
        links = set()
        for link in re.findall(r"\]\(([^)]+)\)", text):
            path, _, anchor = link.partition("#")
            target = (reader.parent / path).resolve() if path else reader.resolve()
            self.assertTrue(target.is_file(), f"{reader} -> {link}")
            if "#" in link:
                self.assert_heading(target, anchor, reader)
            links.add((target, anchor))

        # Workflow handoffs use code spans with repository-relative paths.
        for path, anchor in re.findall(r"`((?:\.trellis|trellis)/[^`\s]+\.md)#([^`]+)`", text):
            root = self.fixture.repo if path.startswith(".trellis/") else self.fixture.guru_root
            self.assert_heading(root / path, anchor, reader)
        return links

    def assert_heading(self, target: Path, anchor: str, reader: Path) -> None:
        # GitHub keeps hyphens and underscores and replaces each space separately.
        headings = re.findall(r"^#{1,6} +(.+)$", target.read_text(encoding="utf-8"), re.MULTILINE)
        slugs = {re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-") for title in headings}
        self.assertIn(anchor, slugs, f"{reader} -> {target}#{anchor}")

    def test_shared_body_and_entry_links_survive_install_and_reapply(self) -> None:
        from guru_platform_inventory import PLATFORM_FLAGS, selected_skill_roots

        repo = self.fixture.repo
        source = self.fixture.guru_root / "trellis/skills/guru-team/packages"
        clarify = "guru-clarify-requirements"
        body = Path(clarify) / "references/issue-content.md"
        review_body = Path(clarify) / "references/issue-review-comment.md"
        intake = Path("guru-review-change-request/references/issue-intake.md")
        scope = Path(clarify) / "references/scope-continuation.md"
        planning = Path("guru-author-task-plan/references/planning-body.md")
        candidate = Path("guru-author-task-plan/references/delivery-candidate-operations.md")
        design = Path("guru-author-task-plan/templates/delivery-design.md")
        content_readers = [review_body, intake, planning]
        example_assets = [
            Path(clarify) / "examples/issue-content" / kind / "process.md"
            for kind in ("brief", "detailed", "revision", "acceptance-boundary")
        ]
        owners = (
            clarify,
            "guru-review-change-request",
            "guru-create-issue",
        )
        for owner in owners:
            content_readers.append(Path(owner) / "SKILL.md")
            contract = Path(owner) / "references/contract.md"
            if (source / contract).exists():
                content_readers.append(contract)

        required_links = {
            Path("guru-review-change-request/SKILL.md"): [intake],
            Path("guru-clarify-requirements/SKILL.md"): [scope, review_body],
            Path("guru-clarify-requirements/references/contract.md"): [scope],
            Path("guru-create-issue/SKILL.md"): [review_body],
            Path("guru-author-task-plan/SKILL.md"): [
                candidate, Path("guru-author-task-plan/references/authoring.md"),
            ],
            Path("guru-author-task-plan/references/authoring.md"): [scope, candidate],
            Path("guru-create-task-commit/SKILL.md"): [candidate],
            Path("guru-create-task-commit/references/contract.md"): [candidate],
            body: [planning],
            scope: [planning, Path("guru-author-task-plan/templates/task-prd.md")],
            intake: [Path(clarify) / "references/standalone-issue-review.md"],
            design: [planning, candidate],
            candidate: [],
        }
        # Resolve the same decision and recovery links from each installed root.
        for package in ("guru-approve-task-plan", "guru-review-branch", "guru-maintain-architecture-baseline"):
            contract = Path(package) / "references/contract.md"
            required_links[Path(package) / "SKILL.md"] = [contract]
            required_links[contract] = []
        # Exercise each route in both the entry and the original reference.
        split_methods = {
            "guru-clarify-requirements": (
                "qualification-confirmation",
                "recorder-authoring",
                "public-handoff",
            ),
            "guru-author-task-plan": (
                "task-scope-requirements",
                "delivery-revisions",
                "planning-gate",
            ),
            "guru-review-branch": (
                "archived-review",
                "base-continuity",
                "promotion-reference-alignment",
                "planning-rollback",
                "recorder-and-exits",
                "scope-revision",
                "review-reentry",
            ),
            "guru-maintain-architecture-baseline": (
                "planning",
                "final-integration",
                "archived-sources",
                "nonplanning",
                "owner-result",
                "assessment-continuation",
            ),
        }
        maps = {}
        for package, topics in split_methods.items():
            entry = Path(package) / "SKILL.md"
            directory = entry.parent / "references"
            method = directory / ("authoring.md" if package == "guru-author-task-plan" else "contract.md")
            maps[entry] = method
            for topic in topics:
                target = directory / f"{topic}.md"
                required_links[entry].append(target)
                required_links[method].append(target)
                required_links[target] = []

        mechanism = Path("guru-maintain-architecture-baseline/references/adopted-mechanism-review.md")
        review_method = Path("guru-review-change/references/review-method.md")
        required_links[mechanism] = []
        required_links[review_method] = [mechanism]
        required_links[Path("guru-review-change/SKILL.md")] = [review_method]
        required_links[Path("guru-execute-task-free-change/SKILL.md")] = [
            Path("guru-execute-task-free-change/references/contract.md")
        ]
        branch = Path("guru-review-branch")
        branch_contract = branch / "references/contract.md"
        for reader in content_readers:
            required_links.setdefault(reader, []).append(body)

        # Both the full runtime tree and every declared discovery tree must
        # resolve the same cross-package reference after real installation.
        runtime_root = self.fixture.install_dst / "skills/packages"
        platform_roots = [repo / root for root in selected_skill_roots(PLATFORM_FLAGS)]
        roots = [runtime_root, *platform_roots]
        user_file = repo / "docs/local-project-notes.md"
        user_file.parent.mkdir(parents=True, exist_ok=True)
        user_bytes = b"# Project notes\r\nKeep the user's existing content.\r\n"
        user_file.write_bytes(user_bytes)

        def assert_readable_assets() -> None:
            for relative in example_assets:
                expected = (source / relative).read_bytes()
                self.assertTrue(expected, f"empty example asset: {relative}")
                self.assertEqual((runtime_root / relative).read_bytes(), expected)
                for root in platform_roots:
                    with self.subTest(projection=root, absent_example=relative):
                        self.assertFalse((root / relative).exists())

            for entry in ("workflow.md", "references/routing.md"):
                self.checked_links(self.fixture.workflow_src / entry)

            for root in roots:
                readers = required_links.copy()
                if root == runtime_root:
                    readers.update({example: [body] for example in example_assets})
                for relative, required in readers.items():
                    with self.subTest(projection=root, reader=relative):
                        reader = root / relative
                        expected = (source / relative).read_bytes()
                        self.assertTrue(expected, f"empty content asset: {relative}")
                        self.assertEqual(reader.read_bytes(), expected)
                        links = self.checked_links(reader)
                        targets = {target.relative_to(root.resolve()) for target, _ in links}
                        for target in required:
                            self.assertIn(target, targets, reader)
                        for target in targets:
                            self.assertEqual((root / target).read_bytes(), (source / target).read_bytes())
                        if relative in maps:
                            self.assertIn(((root / maps[relative]).resolve(), "reading-map"), links)
                        if relative == branch / "SKILL.md":
                            self.assertIn(((root / branch_contract).resolve(), "reading-map"), links)
                        if relative == branch_contract:
                            for anchor in ("review-execution-conditions", "bounded-continuity",
                                           "promotion-reference-alignment", "archived-review",
                                           "planning-rollback-and-recovery"):
                                self.assertIn((reader.resolve(), anchor), links)
                        if relative == intake:
                            self.assertNotIn("contract.md", {target.name for target in targets}, reader)
                            self.assertIn((reader.resolve(), "ten-readiness-dimensions"), links)

                reader = root / body
                process_paths = re.findall(
                    r"`(\.trellis/guru-team/skills/packages/[^`]+process\.md)`",
                    reader.read_text(encoding="utf-8"),
                )
                self.assertEqual(len(process_paths), 4)
                for target_rel in process_paths:
                    self.assertTrue((repo / target_rel).is_file(), target_rel)

            writing = Path("spec/workflow/clear-technical-writing.md")
            self.assertEqual(
                (repo / ".trellis" / writing).read_bytes(),
                (self.fixture.guru_root / "trellis/presets/guru-team" / writing).read_bytes(),
            )

        installed = self.fixture.install(set(PLATFORM_FLAGS))
        self.assertEqual(installed["skill_installed_validation"]["returncode"], 0)
        assert_readable_assets()
        repeated = self.fixture.install(set(PLATFORM_FLAGS))
        self.assertEqual(repeated["skill_installed_validation"]["returncode"], 0)
        assert_readable_assets()
        self.assertEqual(user_file.read_bytes(), user_bytes)
        self.assertEqual(
            [path for path in repo.rglob("*") if path.suffix in {".new", ".bak"}],
            [],
        )


if __name__ == "__main__":
    unittest.main()
