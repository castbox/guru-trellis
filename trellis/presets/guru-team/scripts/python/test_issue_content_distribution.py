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

    def test_shared_body_and_entry_links_survive_install_and_reapply(self) -> None:
        from guru_platform_inventory import PLATFORM_FLAGS, selected_skill_roots

        repo = self.fixture.repo
        source = self.fixture.guru_root / "trellis/skills/guru-team/packages"
        clarify = "guru-clarify-requirements"
        body = Path(clarify) / "references/issue-content.md"
        review_body = Path(clarify) / "references/issue-review-comment.md"
        platform_assets = [
            body,
            review_body,
            Path("guru-review-change-request/references/issue-intake.md"),
            Path("guru-author-task-plan/references/planning-body.md"),
        ]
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
            platform_assets.append(Path(owner) / "SKILL.md")
            contract = Path(owner) / "references/contract.md"
            if (source / contract).exists():
                platform_assets.append(contract)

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

            for root in roots:
                for relative in platform_assets:
                    with self.subTest(projection=root, asset=relative):
                        expected = (source / relative).read_bytes()
                        self.assertTrue(expected, f"empty content asset: {relative}")
                        self.assertEqual((root / relative).read_bytes(), expected)

                # Follow the entry links in the installed tree, including cross-package
                # TaskCommit -> Author and Author -> Clarify references.
                scope = Path(clarify) / "references/scope-continuation.md"
                candidate = Path("guru-author-task-plan/references/delivery-candidate-operations.md")
                for reader, target in (
                    ("guru-review-change-request/SKILL.md", Path("guru-review-change-request/references/issue-intake.md")),
                    ("guru-clarify-requirements/SKILL.md", scope),
                    ("guru-clarify-requirements/references/contract.md", scope),
                    ("guru-author-task-plan/references/authoring.md", scope),
                    ("guru-author-task-plan/SKILL.md", candidate),
                    ("guru-author-task-plan/references/authoring.md", candidate),
                    ("guru-create-task-commit/SKILL.md", candidate),
                    ("guru-create-task-commit/references/contract.md", candidate),
                ):
                    with self.subTest(projection=root, reader=reader, target=target):
                        entry = root / reader
                        links = re.findall(r"\]\(([^)#]+)(?:#[^)]+)?\)", entry.read_text(encoding="utf-8"))
                        resolved = {(entry.parent / link).resolve() for link in links}
                        self.assertIn((root / target).resolve(), resolved)
                        self.assertEqual((root / target).read_bytes(), (source / target).read_bytes())

                readers = [root / relative for relative in platform_assets]
                if root == runtime_root:
                    readers.extend(root / relative for relative in example_assets)
                for reader in readers:
                    links = re.findall(r"\]\(([^)]+)\)", reader.read_text(encoding="utf-8"))
                    content_links = [
                        link for link in links
                        if link.split("#", 1)[0].endswith("issue-content.md")
                    ]
                    if reader != root / body:
                        self.assertTrue(content_links, f"missing content locator: {reader}")
                    for link in content_links:
                        resolved = (reader.parent / link.split("#", 1)[0]).resolve()
                        self.assertEqual(resolved, (root / body).resolve())
                        self.assertEqual(resolved.read_bytes(), (source / body).read_bytes())

                for owner in (clarify, "guru-create-issue"):
                    reader=root/owner/"SKILL.md"
                    review_links=[link for link in re.findall(r"\]\(([^)]+)\)",reader.read_text()) if link.endswith("issue-review-comment.md")]
                    self.assertTrue(review_links)
                    for link in review_links:
                        self.assertEqual((reader.parent/link).resolve(),(root/review_body).resolve())

                # The common body's source-preservation dependency and runtime
                # example links must also resolve in each real projection.
                reader = root / body
                links = re.findall(r"\]\(([^)]+)\)", reader.read_text(encoding="utf-8"))
                planning_links = [
                    link for link in links
                    if link.split("#", 1)[0].endswith("planning-body.md")
                ]
                self.assertTrue(planning_links)
                for link in planning_links:
                    target = (reader.parent / link.split("#", 1)[0]).resolve()
                    expected = Path("guru-author-task-plan/references/planning-body.md")
                    self.assertEqual(target, (root / expected).resolve())
                    self.assertEqual(target.read_bytes(), (source / expected).read_bytes())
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
