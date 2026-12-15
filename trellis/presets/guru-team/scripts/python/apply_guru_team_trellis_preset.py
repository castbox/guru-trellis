#!/usr/bin/env python3
"""Apply Guru team Trellis companion assets to a project repository."""

from __future__ import annotations

import argparse
import filecmp
import hashlib
import json
import os
import stat
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_MODULE_DIR = Path(__file__).resolve().parent
if str(SCRIPT_MODULE_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_MODULE_DIR))

from guru_platform_inventory import (
    DEFAULT_PLATFORM_FLAGS,
    PLATFORM_BY_FLAG,
    PLATFORM_FLAGS,
    all_skill_roots,
    select_platforms,
    selected_skill_roots,
    validate_manifest_inventory,
)
from skill_file_projection import (
    skill_package_source_files, skill_package_installed_files, skill_platform_public_files,
)
from platform_projection_contract import DESCRIPTORS_BY_FLAG
from validate_upstream_ownership import validate_repository as validate_upstream_ownership_repository
from delivery_installation import require_delivery_installation, diagnose_delivery_installation, require_tools_maintenance_installation
from managed_python_runtime import ensure_managed_python_runtime, raise_managed_runtime_error
from managed_text_eol import canonical_bytes, equivalent_lf, prepare_attributes


EXTENSION_MANIFEST = Path("trellis/guru-team-extension.json")
WORKFLOW_MARKETPLACE = "gh:castbox/guru-trellis/trellis"
WORKFLOW_TEMPLATE = "guru-team"
DEFAULT_DOGFOOD_PLATFORMS = DEFAULT_PLATFORM_FLAGS
GURU_OVERLAY_ENTRY_PATHS = {
    flag: Path(descriptor["entry_path"])
    for flag, descriptor in DESCRIPTORS_BY_FLAG.items()
}
PLATFORM_OVERLAY_PREFIXES = {
    flag: (Path(path.parts[0]),)
    for flag, path in GURU_OVERLAY_ENTRY_PATHS.items()
}
LEGACY_OVERLAY_ENTRY_PATHS = frozenset({
    ".agent/workflows/guru-finish-work.md",
})
LEGACY_OVERLAY_PREFIXES = (
    Path(".agent"),
)
GURU_OVERLAY_SCHEMA_VERSION = "1.0"
INSTALLED_EXTENSION_SCHEMA_VERSION = "2.0"
INSTALLED_EXTENSION_KEYS = {
    "schema_version",
    "extension",
    "installed_at",
    "source",
    "install",
    "skill_packages",
    "overlays",
    "notes",
}
GURU_OVERLAY_REMOVAL_SIDECAR = (
    "Guru Team platform selection no longer manages this entry. Review the "
    "preserved local file, remove it or migrate its content, then delete this "
    "sidecar and reapply the preset.\n"
).encode("utf-8")
SKILL_INTEGRATION_TEST_PATHS = (
    Path("tests/test_finish_family_integration.py"),
    Path("tests/test_delivery_family_integration.py"),
)
CURRENT_SKILL_SHARED_SCHEMAS = frozenset({
    "production-contract-manifest-5.0.schema.json",
    "production-contract-manifest-6.0.schema.json",
    "production-contract-manifest-4.0.schema.json",
    "production-contract-manifest-3.0.schema.json",
    "production-contract-manifest-2.0.schema.json",
    "production-contract-manifest.schema.json",
    "skill-eval-adapter-request-3.0.schema.json",
    "skill-eval-adapter-request-2.0.schema.json",
    "skill-eval-adapter-request.schema.json",
    "skill-eval-adapter-response-3.0.schema.json",
    "skill-eval-adapter-response-2.0.schema.json",
    "skill-eval-adapter-response.schema.json",
    "skill-eval-control-map-1.0.schema.json",
    "skill-eval-human-feedback.schema.json",
    "skill-eval-native-trace.schema.json",
    "skill-eval-run-4.0.schema.json",
    "skill-eval-run-5.0.schema.json",
    "skill-eval-run-3.0.schema.json",
    "skill-eval-run-2.0.schema.json",
    "skill-eval-run.schema.json",
    "skill-eval-semantic-grading.schema.json",
    "skill-evals-2.0.schema.json",
    "skill-evals.schema.json",
    "skill-interface-1.3.schema.json",
    "skill-interface-1.4.schema.json",
    "skill-interface-1.5.schema.json",
    "skill-interface-1.6.schema.json",
    "skill-interface-1.7.schema.json",
    "skill-interface-1.8.schema.json",
    "skill-interface-1.9.schema.json",
    "skill-interface-1.10.schema.json",
    "skill-registry-1.3.schema.json",
    "skill-registry-1.4.schema.json",
    "skill-registry-1.5.schema.json",
    "skill-registry.schema.json",
    "skill-commands.schema.json",
    "skill-commands-1.1.schema.json",
    "intermediate-command-receipt-1.0.schema.json",
    "skill-error-catalog.schema.json",
})
from skill_runtime_inventory import (
    SKILL_RUNTIME_KERNEL_PATHS,
)


def _guru_temporary_directory(entry_id: str):
    """Load the installed/source shared lifecycle owner for this checkout."""
    candidates = (
        Path.cwd() / ".trellis/guru-team/runtime",
        Path.cwd() / "trellis/skills/guru-team/runtime",
    )
    for runtime_root in candidates:
        if (runtime_root / "temporary_lifecycle.py").is_file():
            runtime_text = str(runtime_root)
            if runtime_text not in sys.path:
                sys.path.insert(0, runtime_text)
            from temporary_lifecycle import temporary_directory

            return temporary_directory(entry_id)
    raise RuntimeError("Guru temporary lifecycle runtime is unavailable")
ALWAYS_OVERLAY_PREFIXES = (Path(".trellis/agents"),)
CODEX_DISPATCH_HEADER = """#-------------------------------------------------------------------------------
# Codex (dispatch behavior)
#-------------------------------------------------------------------------------
# Codex-only knob; other platforms ignore it. Default ("auto") dispatches
# trellis-implement / trellis-check / trellis-research sub-agents. Codex's
# native SubagentStart hook injects task context when trusted, and child-side
# loading remains the fallback. Set "inline" only as an explicit downgrade or
# debug mode where the main Codex agent edits and checks directly.
"""
MANAGED_CONFIG = Path("config-template.yml")
MANAGED_SPEC_PATHS = (
    (
        Path("trellis/presets/guru-team/spec/workflow/clear-technical-writing.md"),
        Path(".trellis/spec/workflow/clear-technical-writing.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md"),
        Path(".trellis/spec/workflow/clean-design-and-anti-defensive-policy.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/review-sufficiency.md"),
        Path(".trellis/spec/workflow/review-sufficiency.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/issue-orchestration.md"),
        Path(".trellis/spec/workflow/issue-orchestration.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/bootstrap-repository-ssot.md"),
        Path(".trellis/spec/workflow/bootstrap-repository-ssot.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/task-delivery-migration.md"),
        Path(".trellis/spec/workflow/task-delivery-migration.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/task-delivery-early-draft-migration.md"),
        Path(".trellis/spec/workflow/task-delivery-early-draft-migration.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/causal-completion-semantics.md"),
        Path(".trellis/spec/workflow/causal-completion-semantics.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/requirements-design-test-ssot.md"),
        Path(".trellis/spec/workflow/requirements-design-test-ssot.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/semantic-retrieval.md"),
        Path(".trellis/spec/workflow/semantic-retrieval.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/subtraction-first-compatibility.md"),
        Path(".trellis/spec/workflow/subtraction-first-compatibility.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/workflow-contract.md"),
        Path(".trellis/spec/workflow/workflow-contract.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/skill-package-contract.md"),
        Path(".trellis/spec/workflow/skill-package-contract.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/data-contracts.md"),
        Path(".trellis/spec/workflow/data-contracts.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/companion-scripts.md"),
        Path(".trellis/spec/workflow/companion-scripts.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/quality-guidelines.md"),
        Path(".trellis/spec/workflow/quality-guidelines.md"),
    ),
    (
        Path("trellis/presets/guru-team/spec/workflow/quality-guidelines-historical.md"),
        Path(".trellis/spec/workflow/quality-guidelines-historical.md"),
    ),
)
MANAGED_SOURCE_PATHS = (
    (
        Path("trellis/presets/guru-team/MIGRATION-900.md"),
        Path(".trellis/guru-team/MIGRATION-900.md"),
    ),
    (
        Path("trellis/presets/guru-team/MIGRATION-850.md"),
        Path(".trellis/guru-team/MIGRATION-850.md"),
    ),
    (
        Path("trellis/presets/guru-team/source/trellis-source.json"),
        Path(".trellis/guru-team/trellis-source.json"),
    ),
    (
        Path("trellis/presets/guru-team/MIGRATION-794.md"),
        Path(".trellis/guru-team/MIGRATION-794.md"),
    ),
    (
        Path("trellis/presets/guru-team/MIGRATION-812.md"),
        Path(".trellis/guru-team/MIGRATION-812.md"),
    ),
    (
        Path("trellis/presets/guru-team/MIGRATION-811.md"),
        Path(".trellis/guru-team/MIGRATION-811.md"),
    ),
)
MANAGED_ASSET_PATHS = [
    Path("config-template.yml"),
    Path("references/routing.md"),
    Path("references/legacy.md"),
    Path("schemas/finish-summary.schema.json"),
    Path("scripts/bash/check-env.sh"),
    Path("scripts/bash/version.sh"),
    Path("scripts/bash/check-task-checkout-boundary.sh"),
    Path("scripts/bash/construct-delivery-candidate.sh"),
    Path("scripts/bash/read-continuation-context.sh"),
    Path("scripts/bash/check-skill-packages.sh"),
    Path("scripts/bash/discover-skill-contract.sh"),
    Path("scripts/bash/discover-skill-evals.sh"),
    Path("scripts/bash/run-skill-evals.sh"),
    Path("scripts/bash/run-skill-command.sh"),
    Path("scripts/bash/run-package-command.sh"),
    Path("scripts/bash/invoke-stage0-skill.sh"),
    Path("scripts/bash/sync-base.sh"),
    Path("scripts/bash/check-base-sync.sh"),
    Path("scripts/bash/preview-change-context-history.sh"),
    Path("scripts/bash/record-context-discovery.sh"),
    Path("scripts/bash/check-context-discovery.sh"),
    Path("scripts/bash/record-requirements-clarification.sh"),
    Path("scripts/bash/check-requirements-clarification.sh"),
    Path("scripts/bash/record-change-request-review.sh"),
    Path("scripts/bash/check-change-request-review.sh"),
    Path("scripts/bash/resolve-human-artifacts.sh"),
    Path("scripts/bash/record-planning-approval.sh"),
    Path("scripts/bash/check-planning-approval.sh"),
    Path("scripts/bash/record-phase2-check.sh"),
    Path("scripts/bash/check-phase2-check.sh"),
    Path("scripts/bash/execute-extension-verification.sh"),
    Path("scripts/bash/record-extension-verification.sh"),
    Path("scripts/bash/check-extension-verification.sh"),
    Path("scripts/bash/invoke-extension-verification.sh"),
    Path("scripts/bash/record-agent-recovery.sh"),
    Path("scripts/bash/check-agent-recovery.sh"),
    Path("scripts/bash/prepare-task-commit.sh"),
    Path("scripts/bash/check-commit-messages.sh"),
    Path("scripts/bash/create-task-commit.sh"),
    Path("scripts/bash/review-branch.sh"),
    Path("scripts/bash/check-review-gate.sh"),
]
LEGACY_MANAGED_ASSET_HASHES = {
    Path("scripts/bash/record-contract-wording-review.sh"): frozenset({"d352b349d39502feb198191c54f16ab00eee438b36171e04045cf577bf4674ec"}),
    Path("scripts/bash/check-contract-wording-review.sh"): frozenset({"8d752a46dd642a6a05d35e3e6b222f3d0a02543b35987908a56c62ce04c84a8f"}),
    Path("scripts/bash/check-finalization-gate.sh"): frozenset({
        "8bf8108a140dd83b85c76e6d11e60ed8456bd6ccfcf44e14e4d65729c8e0b197",
        "959f0aa5990ea800f9eaba37a2d40ec86578bb8e1a58e1fd5a8ed730f5ba796e",
    }),
    Path("scripts/bash/check-task-pr-merge.sh"): frozenset({
        "91ce5e69b0841dddeae0bedd2bfbce8c99dd5b6b993942c69dc6bc5c1f99edf7",
        "ca9900158e2f48c8543ed0f2ba44c15528c8f0543a81dd941a1ad4a84732e217",
    }),
    Path("scripts/bash/check-task-publication-review.sh"): frozenset({
        "26b3f45d0e24e9867b4ff4a311af8160bdf769e012e9ae7fd7dd5881b8e29e2e",
        "c2762acd60a1c0d6de9118e5072e7f59a5e222a4b9f75315a173f52f1fce4b03",
    }),
    Path("scripts/bash/check-task-workspace-result.sh"): frozenset({
        "3304fa906eccd1feaf758d6b9fa16db0fa4cc3f59dc83bef0ef65049a04f7e69",
        "6852d320cdbd9aa1d192a6ead8ddb0c0e16861011b162e5d69de7a5869d7fb15",
    }),
    Path("scripts/bash/check-workspace-boundary.sh"): frozenset({
        "22979f4cae8de720622e9333b107446d077eaba62d6dacbaefa0c6a673175ac4",
        "3612b2bdd8e573a6c0aa41aa5d83e58bec6fafbb959add92029971e6cac34ffa",
        "66860d6399c1382e89f03674af1733cdd11a1244591e46e21821d3a6c52523b9",
        "af4d7784c8130613d680a1c9a427980b62b0287baf33f6e1292001ca88221ddd",
        "a8353c5101e2950a33809792fc4b32cc8c46d86b4d5949ff2ea21cb8890d950b",
    }),
    Path("scripts/bash/create-task-workspace.sh"): frozenset({
        "68c7c911d06ee2682da559222b54c047c7db66f6225021d39ec87d666e323ea8",
        "68d96fba68c2e1c80fb12f421735f29aa8776fd7a3fd878016230618d99fee4a",
    }),
    Path("scripts/bash/execute-finalization-transition.sh"): frozenset({
        "1d147b611010689cef44d829fe9fdba1cd6089ba5da55d92679e9073170b0c7e",
        "5f0533a4c6f6972fefa21fef13112911f546683affb21ef33f20dfd7d60f5e56",
    }),
    Path("scripts/bash/execute-task-pr-merge.sh"): frozenset({
        "133f90c6976323c128c34d961286474daa8d3c09f38e8ad15f4d4426f474a78d",
        "a4695234b19068baf36355ab5cfa31e34dd07b597907be9d1de8cdccc6d394b3",
    }),
    Path("scripts/bash/finish-work.sh"): frozenset({
        "03c3f27a78fcf9d7d1bc99091d29e5f2eebc8dcf8639e2a71f50f2d0595d3f2f",
        "452736976f8d574368b82bf4628a2710b1699c61acaac7c2af1ef8356c7c81ad",
        "5f9e0e96eba8c6f64e6cdd1f5b1e874132fc7a56849f84d580e2c16316654bc9",
        "8b64867c85600696ff4682653dc724a37a636281f17d211184a458f4c64f7d3a",
        "ec9b266e86a9176fae6bf3ac5e48954140c16db32056e3a50d4092e13445246c",
    }),
    Path("scripts/bash/invoke-task-pr-merge.sh"): frozenset({
        "2befbe0e20ac14bd90f89f4ff73a048c0732e37d5a74663a6defb75165d11626",
        "c8b47c1fbdff4b92d10c691f48a0f7e6b9f2067543971a6b26bc1d975657280e",
    }),
    Path("scripts/bash/prepare-task.sh"): frozenset({
        "b6fc1155e9ae3253df42b39451132336df2c05d39da768dea94c833c3ff6164b",
        "3b6c3cb98c524088b2dd8e59208bdf28b5a10c064284b5dc21105ec6ee959349",
        "91bcd128090ce4257efdf73401181e3ec801673d6a5fe2d1696b6e8fb4c84d3e",
        "ae98b7a6edbc717c66ae83e635406d8b1ddce02bc542291d58e4f0d221fbb3a8",
    }),
    Path("scripts/bash/preview-finalization.sh"): frozenset({
        "409299c777b4a53d4a3daf5efca581d464c5c071d1826baa38390643802d37ca",
        "1145d440e5270fe22176ca24ab2c64cf5338a369ee09174031bbf3495b235ae6",
    }),
    Path("scripts/bash/preview-task-pr-merge.sh"): frozenset({
        "630c5b42773732d44f45db23589f01df8e67178eb92cb4c7acd0f8e95991130b",
        "e54730048964784600b3e33e61155722b2756d98c1c32ac6a3f7de86342aee92",
    }),
    Path("scripts/bash/record-finalization-gate.sh"): frozenset({
        "768118e0184b8ff08c87a312b287a31be9a61f062fb826e797cea6ea105cf0bc",
        "1f13024ea82c27b09223685f747be78fa25397eb2aeacda176b898765f75f3db",
    }),
    Path("scripts/bash/record-task-pr-merge.sh"): frozenset({
        "c5e8d69a5c8e87a7a7ded864b8a3c97fdab5f8c5e8a8ea8ee17c7f8bf2beb4cc",
        "f94855ab939100d64c11cd054c5cb042e04588973f1e75bd0ee5da5e264c0238",
    }),
    Path("scripts/bash/record-task-publication-review.sh"): frozenset({
        "489d1fc91724a863d181aab44efabd9068dba07fee1a112286730cb04e3d5ff5",
        "37a0c591941de09288fac384a93ae5f61f24e26ebf96c57a5b8dcea7eb01f149",
    }),
    Path("scripts/bash/record-task-workspace-plan.sh"): frozenset({
        "cefc9df7d1b0bcab01a0c5b5cb059aac932b69f5eb19a867cce8097e349b6c81",
        "ef34b8b4eacae395f806d2bdcd950f4fda764dc284c84dde7e019dd2ced91f93",
    }),
    Path("scripts/bash/start-task.sh"): frozenset({
        # Managed copies before and after the #419 interpreter routing update.
        "d842e3dca026b3dd0de8189de13ed8d87e3daa7ea7b7845c7a447b0add98b6fc",
        "4fcfaa03a183f1d8bf895be45badf12c7dfcb741782af6a8de94c19768c79270",
        "10a373883ab9624c8dea947d2ecc217bdbf4abd03ac57d5cdaaba635a4fdb5bb",
        "4bfeaf80b13dfef4cef5f914128256055af48a7c9ad7a69221b4c801cb683f20",
        "efcb582ba52b91642b27588b96586d7299c88be74bda62d0a04f48184f7077b0",
    }),
    Path("scripts/python/guru_team_trellis.py"): frozenset({
        # v0.6.5-guru.5, the required Issue #195 upgrade baseline.
        "c9ac793cbf02cbffa5b77e207a0c0de39fada462361d788388827798756ce9da",
        # The live main baseline from which the Issue #195 worktree was created.
        "78fb34e209c7b87eecdb515929b726dab160399001f3deed582eaaa9bcb90377",
    }),
}
LEGACY_MANAGED_ASSET_REMOVAL_SIDECAR = (
    "This former Guru Team managed runtime is obsolete after the package-local "
    "Skill runtime migration. The installed bytes do not match a known managed "
    "baseline. Review and preserve any local changes, remove the obsolete file, "
    "then delete this sidecar and reapply the preset.\n"
).encode("utf-8")
ENGLISH_LANGUAGE_RULES = (
    "**Language**: All documentation must be written in **English**.",
    "**Language**: All documentation should be written in **English**.",
)
CHINESE_LANGUAGE_RULE = (
    "**Language**: 业务项目人类可读文档默认使用**中文**；"
    "命令、路径、代码符号、配置键、GitHub keyword 等 literal token 可保留英文。"
)
RUNTIME_GITIGNORE_MARKER = "# Guru Team local runtime cache"
RUNTIME_GITIGNORE_RULE = ".trellis/.runtime/"
AGENTS_AI_FIRST_START_MARKER = "<!-- guru-team-ai-first-principles:start -->"
AGENTS_AI_FIRST_END_MARKER = "<!-- guru-team-ai-first-principles:end -->"
AGENTS_AI_FIRST_BLOCK = f"""{AGENTS_AI_FIRST_START_MARKER}
## Guru Team AI-first 原则

- **AI-first，不模拟人类审批流**：AI 直接读取 live authority、规划、diff、测试和前序最终结果完成语义判断，不制造 assignment、handoff、签字或审批链。
- **只保留不可重新推导且有直接 consumer 的最小结果**：活动 checkpoint 默认 owner-private、短生命周期，consumer 完成后即删除。
- **任何阶段都不持久化用户授权信息或授权过程**：授权只存在于当前对话，不进入 tracked、ignored-runtime、gate、handoff、checkpoint、archive、schema 或 public DTO。
- **Digest 不是 workflow authority**：digest 只服务一个局部确定性 consumer，不绑定用户授权、semantic approval、跨 Skill handoff 或全链 freshness。
- **交互只服务真实选择和副作用**：只有真实选择、scope/authority 变化或 Git/GitHub 副作用才询问；mapped exit、stale/re-entry/reprepare/recovery 自动承接。
- **语义门禁与持久化解耦**：AI 语义门禁仍然必需；recorder/checker 不得替代判断，也不得为留下证明制造 tracked dirty。
- **必需正文读取方法**：首次读取必需长文前，先读取 `.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full` 小节；不先读整本文件。当前上下文已有完整且适用的小节时复用。
- **清晰技术写作**：首次生成实质文本前，完整读取 `.trellis/spec/workflow/clear-technical-writing.md` 并在原职责范围内执行。适用于无 Task、正式 Task、task-free、独立操作、恢复会话和子 Agent。读取成功前只输出短句进度或具体缺失诊断，说明当前动作或缺失项，不作未经验证的结论。文件缺失或读取失败时暂停实质文本；恢复后完整读取并继续原请求，不新增审批。子 Agent 不假设继承；完整且未截断的原生注入可直接使用，否则自行完整读取同一文件。
{AGENTS_AI_FIRST_END_MARKER}
"""


def now_iso() -> str:
    explicit = os.environ.get("GURU_TEAM_INSTALLED_AT")
    if explicit is not None:
        try:
            parsed = datetime.fromisoformat(explicit.replace("Z", "+00:00"))
        except ValueError as exc:
            raise SystemExit(
                "GURU_TEAM_INSTALLED_AT must be one timezone-aware ISO-8601 timestamp."
            ) from exc
        if parsed.tzinfo is None:
            raise SystemExit(
                "GURU_TEAM_INSTALLED_AT must be one timezone-aware ISO-8601 timestamp."
            )
        return (
            parsed.astimezone(timezone.utc)
            .replace(microsecond=0)
            .isoformat()
            .replace("+00:00", "Z")
        )
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def run_git(args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            ["git", *args],
            cwd=cwd,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
    except OSError as exc:
        return subprocess.CompletedProcess(["git", *args], 127, "", str(exc))


def repo_root_from_args(value: str | None) -> Path:
    root = Path(value or os.getcwd()).resolve()
    if not (root / ".trellis").is_dir():
        raise SystemExit(f"Target repo does not contain .trellis/: {root}")
    return root


def guru_root_from_script() -> Path:
    return Path(__file__).resolve().parents[5]


def load_extension_manifest(guru_root: Path) -> dict[str, Any]:
    manifest_path = guru_root / EXTENSION_MANIFEST
    try:
        payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SystemExit(f"Missing Guru Team extension manifest: {manifest_path}") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid Guru Team extension manifest JSON: {manifest_path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise SystemExit(f"Guru Team extension manifest must be a JSON object: {manifest_path}")
    for key in ["schema_version", "extension_id", "version", "workflow_template_id"]:
        if not str(payload.get(key) or "").strip():
            raise SystemExit(f"Guru Team extension manifest missing required field: {key}")
    return payload


def run_upstream_ownership_validator(guru_root: Path) -> dict[str, Any]:
    payload = validate_upstream_ownership_repository(
        guru_root,
        validate_installed=False,
    )
    if payload.get("status") != "ok":
        first_error = next(iter(payload.get("errors") or []), {})
        code = str(first_error.get("code") or "ownership_validation_failed")
        path = str(first_error.get("path") or "unknown")
        raise SystemExit(
            "Canonical upstream ownership validation failed before preset mutation: "
            f"{code} {path}"
        )
    return payload


def is_mutable_ref(ref: str | None, exact_tag: str | None) -> bool | None:
    if not ref:
        return None
    if exact_tag and ref == exact_tag:
        return False
    if ref == "HEAD":
        return True
    return not re_full_hex(ref)


def re_full_hex(value: str) -> bool:
    return len(value) == 40 and all(ch in "0123456789abcdefABCDEF" for ch in value)


def source_provenance(guru_root: Path) -> dict[str, Any]:
    top_proc = run_git(["rev-parse", "--show-toplevel"], guru_root)
    if top_proc.returncode != 0:
        return {
            "repo": None,
            "ref": None,
            "commit": None,
            "tree_state": "archive",
            "is_mutable_ref": None,
        }

    git_root = Path(top_proc.stdout.strip()).resolve()
    remote_proc = run_git(["remote", "get-url", "origin"], git_root)
    commit_proc = run_git(["rev-parse", "HEAD"], git_root)
    dirty_proc = run_git(["status", "--short"], git_root)

    commit = commit_proc.stdout.strip() if commit_proc.returncode == 0 else None
    ref = commit if isinstance(commit, str) and re_full_hex(commit) else None
    tree_state = "dirty" if dirty_proc.returncode == 0 and dirty_proc.stdout.strip() else "clean"
    if dirty_proc.returncode != 0:
        tree_state = "unknown"

    return {
        "repo": remote_proc.stdout.strip() if remote_proc.returncode == 0 and remote_proc.stdout.strip() else None,
        "ref": ref,
        "commit": commit,
        "tree_state": tree_state,
        "is_mutable_ref": is_mutable_ref(ref, None),
    }


def extension_summary(manifest: dict[str, Any], source: dict[str, Any]) -> dict[str, Any]:
    tested = manifest.get("tested") if isinstance(manifest.get("tested"), dict) else {}
    return {
        "extension_id": manifest.get("extension_id"),
        "version": manifest.get("version"),
        "workflow_template_id": manifest.get("workflow_template_id"),
        "target_trellis_cli": manifest.get("target_trellis_cli"),
        "tested_trellis_cli": tested.get("trellis_cli") if isinstance(tested.get("trellis_cli"), list) else [],
        "source_repo": source.get("repo"),
        "source_ref": source.get("ref"),
        "source_commit": source.get("commit"),
        "source_tree_state": source.get("tree_state"),
        "source_is_mutable_ref": source.get("is_mutable_ref"),
    }


def build_installed_extension_manifest(
    manifest: dict[str, Any],
    source: dict[str, Any],
    result: dict[str, Any],
) -> dict[str, Any]:
    managed_assets = sorted(
        (set(result["installed"]) - {".trellis/guru-team/config.yml"})
        | set(result["unchanged"])
        | set(result["updated_managed"])
        | set(result["replaced_overlays"])
        | {".trellis/guru-team/extension.json"}
    )
    return {
        "schema_version": INSTALLED_EXTENSION_SCHEMA_VERSION,
        "extension": manifest,
        "installed_at": now_iso(),
        "source": source,
        "install": {
            "selected_platforms": result["platforms"],
            "managed_assets": managed_assets,
            "managed_asset_hashes": result["managed_asset_hashes"],
            "new_copies": result["new_copies"],
            "managed_backups": result["managed_backups"],
            "workflow_marketplace": WORKFLOW_MARKETPLACE,
            "workflow_template": WORKFLOW_TEMPLATE,
        },
        "skill_packages": result["skill_packages"],
        "overlays": {
            key: result["overlays"][key]
            for key in (
                "schema_version",
                "status",
                "selected_platforms",
                "files",
                "removals",
                "conflicts",
                "sidecars",
            )
        },
        "notes": (
            "This file records deterministic install provenance for the Guru Team Trellis extension. "
            "source.commit and source.tree_state describe the extension source observed at apply time; "
            "they are not a claim that this installed manifest is contained in that commit. "
            "Upgrade and rollback judgment belongs to AI/human review."
        ),
    }


def retain_previous_manifest_for_noop(
    previous: dict[str, Any] | None,
    candidate: dict[str, Any],
    result: dict[str, Any],
) -> dict[str, Any]:
    if previous is None:
        return candidate

    # Removal provenance is durable install history, not a no-op marker. Keep
    # it when another managed asset changes during the same reapply.
    candidate = json.loads(json.dumps(candidate))
    for section_name in ("skill_packages", "overlays"):
        previous_section = previous.get(section_name)
        candidate_section = candidate.get(section_name)
        if not isinstance(previous_section, dict) or not isinstance(candidate_section, dict):
            continue
        previous_removals = previous_section.get("removals")
        candidate_removals = candidate_section.get("removals")
        if not isinstance(previous_removals, list) or not isinstance(candidate_removals, list):
            continue
        known_paths = {
            item.get("path")
            for item in candidate_removals
            if isinstance(item, dict) and isinstance(item.get("path"), str)
        }
        current_paths = {
            item.get("path")
            for item in candidate_section.get("files", [])
            if isinstance(item, dict) and isinstance(item.get("path"), str)
        }
        candidate_section["removals"] = candidate_removals + [
            item
            for item in previous_removals
            if isinstance(item, dict)
            and isinstance(item.get("path"), str)
            and item["path"] not in known_paths
            and item["path"] not in current_paths
        ]

    mutating_actions = {
        "installed",
        "updated_managed",
        "replaced_overlay",
        "removed_managed",
    }
    if any(
        result.get(key)
        for key in (
            "installed",
            "updated_managed",
            "replaced_overlays",
            "new_copies",
            "managed_backups",
        )
    ):
        return candidate
    for section_name in ("skill_packages", "overlays"):
        section = result.get(section_name)
        if not isinstance(section, dict):
            return candidate
        if any(section.get(key) for key in ("removals", "conflicts", "sidecars")):
            return candidate
        if any(
            isinstance(item, dict) and item.get("action") in mutating_actions
            for item in section.get("files", [])
        ):
            return candidate
    for key in ("agents_principles", "codex_dispatch", "runtime_gitignore", "text_attributes"):
        item = result.get(key)
        if isinstance(item, dict) and item.get("action") not in {"unchanged", "checked"}:
            return candidate
    language_guidance = result.get("language_guidance")
    if isinstance(language_guidance, dict) and language_guidance.get("updated_paths"):
        return candidate

    def stable_install_state(payload: dict[str, Any]) -> dict[str, Any]:
        stable = json.loads(json.dumps(payload))
        stable.pop("installed_at", None)
        stable.pop("source", None)
        for section_name in ("skill_packages", "overlays"):
            section = stable.get(section_name)
            if not isinstance(section, dict):
                continue
            files = section.get("files")
            if isinstance(files, list):
                for item in files:
                    if isinstance(item, dict):
                        item.pop("action", None)
            section.pop("removals", None)
        return stable

    return previous if stable_install_state(candidate) == stable_install_state(previous) else candidate


def write_installed_extension_manifest(dst: Path, payload: dict[str, Any]) -> str:
    path = dst / "extension.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return path.name


def ensure_executable(path: Path) -> None:
    path.chmod(path.stat().st_mode | 0o755)


def load_previous_installed_manifest(dst: Path) -> dict[str, Any] | None:
    path = dst / "extension.json"
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Installed extension manifest is not valid current JSON: {path}") from exc
    if (
        not isinstance(payload, dict)
        or set(payload) != INSTALLED_EXTENSION_KEYS
        or payload.get("schema_version") != INSTALLED_EXTENSION_SCHEMA_VERSION
    ):
        raise SystemExit(f"Installed extension manifest does not match the current contract: {path}")
    return payload


def previous_skill_hashes(
    manifest: dict[str, Any] | None,
) -> tuple[dict[str, str], set[str], bool, set[str]]:
    if manifest is None:
        return {}, set(), True, set()
    skill_packages = manifest.get("skill_packages")
    if skill_packages is None:
        return {}, set(), True, set()
    required_fields = {
        "schema_version", "status", "canonical_registry_sha256", "registry_schema_version",
        "active_ids", "selected_platforms", "packages", "files", "removals",
        "conflicts", "sidecars",
    }
    if (
        not isinstance(skill_packages, dict)
        or set(skill_packages) != required_fields
        or skill_packages.get("schema_version") != "1.0"
        or not isinstance(skill_packages.get("packages"), list)
        or not isinstance(skill_packages.get("removals"), list)
    ):
        return {}, set(), False, set()
    status = skill_packages.get("status")
    conflicts = skill_packages.get("conflicts")
    sidecars = skill_packages.get("sidecars")
    clean = status == "ok" and conflicts == [] and sidecars == []
    recovering_backups = (
        status == "conflict"
        and conflicts == []
        and isinstance(sidecars, list)
        and bool(sidecars)
    )
    if not clean and not recovering_backups:
        return {}, set(), False, set()
    files = skill_packages.get("files")
    if not isinstance(files, list):
        return {}, set(), False, set()
    hashes: dict[str, str] = {}
    paths: set[str] = set()
    valid = True
    for item in files:
        if not isinstance(item, dict):
            valid = False
            continue
        path = item.get("path")
        digest = item.get("sha256")
        if (
            not isinstance(path, str)
            or not path
            or path.startswith("/")
            or ".." in Path(path).parts
            or path in paths
        ):
            valid = False
            continue
        paths.add(path)
        if not isinstance(digest, str) or not re_full_hex_digest(digest):
            valid = False
            continue
        hashes[path] = digest
    recoverable_sidecars: set[str] = set()
    if recovering_backups:
        for sidecar in sidecars:
            relative = Path(sidecar) if isinstance(sidecar, str) else None
            if (
                relative is None
                or not sidecar.endswith(".bak")
                or sidecar.startswith("/")
                or ".." in relative.parts
                or relative.as_posix() != sidecar
                or sidecar in recoverable_sidecars
                or sidecar[:-4] not in paths
            ):
                valid = False
                continue
            recoverable_sidecars.add(sidecar)
    return hashes, paths, valid, recoverable_sidecars


def previous_overlay_hashes(
    manifest: dict[str, Any] | None,
    canonical_hashes: dict[str, str],
) -> tuple[dict[str, str], set[str], bool, set[str]]:
    """Read the exact current overlay provenance contract."""

    if manifest is None:
        return {}, set(), True, set()

    overlays = manifest.get("overlays")
    required_fields = {
        "schema_version",
        "status",
        "selected_platforms",
        "files",
        "removals",
        "conflicts",
        "sidecars",
    }
    valid = (
        isinstance(overlays, dict)
        and set(overlays) == required_fields
        and overlays.get("schema_version") == GURU_OVERLAY_SCHEMA_VERSION
        and isinstance(overlays.get("files"), list)
        and isinstance(overlays.get("removals"), list)
        and isinstance(overlays.get("conflicts"), list)
        and isinstance(overlays.get("sidecars"), list)
    )
    if not isinstance(overlays, dict):
        return {}, set(), False, set()

    selected = overlays.get("selected_platforms")
    if (
        not isinstance(selected, list)
        or any(not isinstance(item, str) or item not in PLATFORM_FLAGS for item in selected)
        or selected != sorted(set(selected))
    ):
        valid = False

    hashes: dict[str, str] = {}
    paths: set[str] = set()
    files = overlays.get("files") if isinstance(overlays.get("files"), list) else []
    for item in files:
        if not isinstance(item, dict):
            valid = False
            continue
        path = item.get("path")
        digest = item.get("sha256")
        source = item.get("source")
        executable = item.get("executable")
        action = item.get("action")
        if (
            set(item) != {"path", "source", "sha256", "executable", "action"}
            or not isinstance(path, str)
            or (path not in canonical_hashes and path not in LEGACY_OVERLAY_ENTRY_PATHS)
            or path in paths
            or not isinstance(source, str)
            or source != f"trellis/presets/guru-team/overlays/{path}"
            or not isinstance(digest, str)
            or not re_full_hex_digest(digest)
            or not isinstance(executable, bool)
            or action not in {"installed", "unchanged", "updated_managed"}
        ):
            valid = False
            continue
        paths.add(path)
        hashes[path] = digest

    status = overlays.get("status")
    conflicts = overlays.get("conflicts")
    sidecars = overlays.get("sidecars")
    clean = status == "ok" and conflicts == [] and sidecars == []
    recovering_backups = (
        status == "conflict"
        and conflicts == []
        and isinstance(sidecars, list)
        and bool(sidecars)
    )
    if not clean and not recovering_backups:
        valid = False

    recoverable_sidecars: set[str] = set()
    if recovering_backups:
        for sidecar in sidecars:
            relative = Path(sidecar) if isinstance(sidecar, str) else None
            if (
                relative is None
                or not sidecar.endswith(".bak")
                or sidecar.startswith("/")
                or ".." in relative.parts
                or relative.as_posix() != sidecar
                or sidecar in recoverable_sidecars
                or sidecar[:-4] not in paths
            ):
                valid = False
                continue
            recoverable_sidecars.add(sidecar)
    return hashes, paths, valid, recoverable_sidecars


def re_full_hex_digest(value: str) -> bool:
    return len(value) == 64 and all(ch in "0123456789abcdef" for ch in value)


def lexical_repo_relative(repo: Path, target: Path) -> Path:
    repo_abs = Path(os.path.abspath(repo))
    target_abs = Path(os.path.abspath(target))
    try:
        relative = target_abs.relative_to(repo_abs)
    except ValueError as exc:
        raise ValueError("target is outside the repository boundary") from exc
    if not relative.parts or any(part in {"", ".", ".."} for part in relative.parts):
        raise ValueError("target has an unsafe repository-relative path")
    return relative


def lstat_repo_path(repo: Path, target: Path) -> tuple[Path, os.stat_result | None, str | None]:
    try:
        relative = lexical_repo_relative(repo, target)
    except ValueError as exc:
        return Path(), None, str(exc)
    current = Path(os.path.abspath(repo))
    for index, part in enumerate(relative.parts):
        current /= part
        try:
            current_stat = current.lstat()
        except FileNotFoundError:
            return relative, None, None
        except OSError:
            return relative, None, "path component cannot be inspected"
        if stat.S_ISLNK(current_stat.st_mode):
            return relative, current_stat, "path contains a symlink component"
        if index < len(relative.parts) - 1 and not stat.S_ISDIR(current_stat.st_mode):
            return relative, current_stat, "path ancestor is not a directory"
    return relative, current_stat, None


def ensure_safe_repo_parents(repo: Path, target: Path) -> Path:
    relative = lexical_repo_relative(repo, target)
    current = Path(os.path.abspath(repo))
    for part in relative.parts[:-1]:
        current /= part
        try:
            current_stat = current.lstat()
        except FileNotFoundError:
            current.mkdir(mode=0o755)
            current_stat = current.lstat()
        if stat.S_ISLNK(current_stat.st_mode) or not stat.S_ISDIR(current_stat.st_mode):
            raise ValueError("target ancestor is not a real directory")
    return relative


def write_safe_repo_file(repo: Path, path: Path, content: bytes, mode: int) -> None:
    ensure_safe_repo_parents(repo, path)
    _, current_stat, error = lstat_repo_path(repo, path)
    if error:
        raise ValueError(error)
    if current_stat is not None and not stat.S_ISREG(current_stat.st_mode):
        raise ValueError("target is not a regular file")
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags, mode)
    with os.fdopen(fd, "wb") as handle:
        handle.write(content)
    path.chmod(mode)


def skill_conflict(
    path: str,
    reason: str,
    *,
    sidecar: str | None = None,
    previous_managed_sha256: str | None = None,
) -> dict[str, Any]:
    payload = {
        "path": path,
        "reason": reason,
        "remediation": "Review the preserved local path and sidecar, then remove the conflict before reapplying the preset.",
    }
    if sidecar:
        payload["sidecar"] = sidecar
    if previous_managed_sha256:
        payload["previous_managed_sha256"] = previous_managed_sha256
    return payload


def copy_provenance_managed(
    source: Path,
    target: Path,
    repo: Path,
    previous_hashes: dict[str, str],
    provenance_valid: bool,
) -> dict[str, Any]:
    try:
        relative_path = lexical_repo_relative(repo, target)
    except ValueError:
        return {"action": "conflict", "path": "<outside-repo>", "reason": "outside_repo_boundary"}
    relative = relative_path.as_posix()
    canonical = canonical_bytes(source)
    canonical_hash = hashlib.sha256(canonical).hexdigest()
    executable = bool(source.stat().st_mode & 0o100)
    target_mode = 0o755 if executable else 0o644

    def write_target(path: Path, content: bytes) -> None:
        write_safe_repo_file(repo, path, content, target_mode)

    _, target_stat, target_error = lstat_repo_path(repo, target)
    if target_error:
        return {"action": "conflict", "path": relative, "reason": "unsafe_path_boundary"}
    if target_stat is None:
        try:
            write_target(target, canonical)
        except ValueError:
            return {"action": "conflict", "path": relative, "reason": "unsafe_path_boundary"}
        return {"action": "installed", "path": relative, "sha256": canonical_hash, "executable": executable}
    if not stat.S_ISREG(target_stat.st_mode):
        sidecar = target.with_name(f"{target.name}.new")
        try:
            write_target(sidecar, canonical)
            sidecar_path = lexical_repo_relative(repo, sidecar).as_posix()
        except ValueError:
            sidecar_path = None
        return {
            "action": "conflict", "path": relative, "sha256": canonical_hash,
            "executable": executable, "sidecar": sidecar_path,
            "reason": "target_not_regular_file",
        }
    current = target.read_bytes()
    previous_hash = previous_hashes.get(relative) if provenance_valid else None
    normalized = equivalent_lf(current, source, previous_hash)
    current_hash = hashlib.sha256(normalized).hexdigest()
    if current_hash == canonical_hash:
        if normalized != current:
            write_target(target, normalized)
            return {"action": "updated_managed", "path": relative, "sha256": canonical_hash, "executable": executable}
        if stat.S_IMODE(target_stat.st_mode) != target_mode:
            target.chmod(target_mode)
            return {
                "action": "updated_managed", "path": relative,
                "sha256": canonical_hash, "executable": executable,
            }
        return {"action": "unchanged", "path": relative, "sha256": canonical_hash, "executable": executable}
    previous_hash = previous_hashes.get(relative)
    if provenance_valid and previous_hash and current_hash == previous_hash:
        backup = target.with_name(f"{target.name}.bak")
        try:
            write_safe_repo_file(repo, backup, current, target_stat.st_mode & 0o777)
            write_target(target, canonical)
        except ValueError:
            return {"action": "conflict", "path": relative, "reason": "unsafe_sidecar_boundary"}
        return {
            "action": "updated_managed", "path": relative, "sha256": canonical_hash,
            "executable": executable, "sidecar": backup.relative_to(repo).as_posix(),
            "previous_managed_sha256": previous_hash,
        }
    sidecar = target.with_name(f"{target.name}.new")
    try:
        write_target(sidecar, canonical)
    except ValueError:
        return {"action": "conflict", "path": relative, "reason": "unsafe_sidecar_boundary"}
    return {
        "action": "conflict", "path": relative, "sha256": canonical_hash,
        "executable": executable, "sidecar": sidecar.relative_to(repo).as_posix(),
        "reason": "unknown_local_edit" if provenance_valid else "invalid_provenance",
        "previous_managed_sha256": previous_hash,
    }


def skill_registry_entries(skills_root: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    try:
        registry = json.loads((skills_root / "registry.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit("Canonical Guru Team skill registry is missing or invalid.") from exc
    if not isinstance(registry, dict) or not isinstance(registry.get("skills"), list):
        raise SystemExit("Canonical Guru Team skill registry has an invalid structure.")
    entries = [entry for entry in registry["skills"] if isinstance(entry, dict)]
    if len(entries) != len(registry["skills"]):
        raise SystemExit("Canonical Guru Team skill registry contains a non-object entry.")
    return registry, entries


SKILL_MANAGED_ROOTS = (
    Path(".trellis/guru-team/skills"),
    Path(".trellis/guru-team/runtime"),
    *all_skill_roots(),
)


LEGACY_CODEX_SKILL_ROOT = Path(".codex/skills")
LEGACY_ANTIGRAVITY_SKILL_ROOT = Path(".agent/skills")
LEGACY_SKILL_ROOTS = (
    LEGACY_CODEX_SKILL_ROOT,
    LEGACY_ANTIGRAVITY_SKILL_ROOT,
)


def legacy_skill_root(relative: Path) -> Path | None:
    for root in LEGACY_SKILL_ROOTS:
        if (
            root in relative.parents
            and len(relative.parts) > len(root.parts) + 1
            and relative.parts[len(root.parts)].startswith("guru-")
        ):
            return root
    return None


def legacy_skill_path(relative: Path) -> bool:
    return legacy_skill_root(relative) is not None


def legacy_codex_skill_path(relative: Path) -> bool:
    return legacy_skill_root(relative) == LEGACY_CODEX_SKILL_ROOT


def _legacy_skill_files_for_root(repo: Path, root: Path) -> set[Path]:
    return {
        path.relative_to(repo)
        for package in (repo / root).glob("guru-*")
        if package.is_dir() and not package.is_symlink()
        for path in package.rglob("*")
        if path.is_file() or path.is_symlink()
    }


def _legacy_skill_directories_for_root(repo: Path, root: Path) -> set[Path]:
    return {
        path.relative_to(repo)
        for package in (repo / root).glob("guru-*")
        if package.is_dir() and not package.is_symlink()
        for path in (package, *package.rglob("*"))
        if path.is_dir() and not path.is_symlink()
    }


def legacy_codex_skill_files(repo: Path) -> set[Path]:
    return _legacy_skill_files_for_root(repo, LEGACY_CODEX_SKILL_ROOT)


def legacy_codex_skill_directories(repo: Path) -> set[Path]:
    return _legacy_skill_directories_for_root(repo, LEGACY_CODEX_SKILL_ROOT)


def legacy_skill_files(repo: Path) -> set[Path]:
    files: set[Path] = set()
    for root in LEGACY_SKILL_ROOTS:
        files.update(_legacy_skill_files_for_root(repo, root))
    return files


def legacy_skill_directories(repo: Path) -> set[Path]:
    directories: set[Path] = set()
    for root in LEGACY_SKILL_ROOTS:
        directories.update(_legacy_skill_directories_for_root(repo, root))
    return directories


def skill_path_is_managed(relative: Path) -> bool:
    return any(relative == root or root in relative.parents for root in SKILL_MANAGED_ROOTS)


def prune_empty_managed_skill_parents(repo: Path, path: Path) -> None:
    relative = lexical_repo_relative(repo, path)
    managed_root = next((root for root in SKILL_MANAGED_ROOTS if root in relative.parents), None)
    legacy_root = legacy_skill_root(relative)
    if legacy_root is not None:
        managed_root = legacy_root
    if managed_root is None:
        return
    current = path.parent
    repo_root = Path(os.path.abspath(repo))
    stop = repo_root if legacy_root == LEGACY_ANTIGRAVITY_SKILL_ROOT else repo_root / managed_root
    while current != stop and stop in current.parents:
        _, current_stat, error = lstat_repo_path(repo, current)
        if error:
            return
        if current_stat is None:
            current = current.parent
            continue
        if not stat.S_ISDIR(current_stat.st_mode):
            return
        try:
            current.rmdir()
        except OSError:
            return
        current = current.parent


def prune_empty_activated_skill_removals(repo: Path, result: dict[str, Any]) -> None:
    retired_roots: set[Path] = set()
    active_ids = set(result.get("skill_packages", {}).get("active_ids", []))
    for removal in result.get("skill_packages", {}).get("removals", []):
        relative = Path(removal["path"])
        if removal.get("action") != "removed_managed" and not (
            removal.get("action") == "already_missing" and legacy_skill_path(relative)
        ):
            continue
        target = repo / relative
        if (skill_path_is_managed(relative) or legacy_skill_path(relative)) and not target.exists():
            prune_empty_managed_skill_parents(repo, target)
            for root in (*all_skill_roots(), *LEGACY_SKILL_ROOTS, Path(".trellis/guru-team/skills/packages")):
                if root not in relative.parents:
                    continue
                skill_id = relative.relative_to(root).parts[0]
                if skill_id.startswith("guru-") and skill_id not in active_ids and root not in LEGACY_SKILL_ROOTS:
                    retired_roots.add(Path(os.path.abspath(repo)) / root / skill_id)
                break
    for removal in result.get("overlays", {}).get("removals", []):
        if removal.get("action") != "removed_managed":
            continue
        target = repo / Path(removal["path"])
        if not target.exists():
            prune_empty_overlay_parents(repo, target)

    # A previous removal may have stopped at a sibling that was removed later.
    for skill_root in retired_roots:
        if not skill_root.is_dir() or skill_root.is_symlink():
            continue
        directories = sorted(
            (path for path in skill_root.rglob("*") if path.is_dir()),
            key=lambda path: len(path.parts),
            reverse=True,
        )
        for directory in (*directories, skill_root):
            try:
                directory.rmdir()
            except OSError:
                pass


def prune_empty_unselected_skill_projections(
    repo: Path, platforms: set[str]
) -> None:
    selected_roots = set(selected_skill_roots(platforms))
    for root in SKILL_MANAGED_ROOTS:
        if root in selected_roots or root == Path(".trellis/guru-team/skills"):
            continue
        absolute_root = Path(os.path.abspath(repo)) / root
        for skill_root in sorted(
            absolute_root.glob("guru-*"),
            key=lambda path: len(path.parts),
            reverse=True,
        ):
            directories = sorted(
                (path for path in skill_root.rglob("*") if path.is_dir()),
                key=lambda path: len(path.parts),
                reverse=True,
            )
            for directory in (*directories, skill_root):
                try:
                    directory.rmdir()
                except OSError:
                    pass


def remove_stale_skill_path(
    repo: Path,
    relative_text: str,
    previous_hashes: dict[str, str],
    provenance_valid: bool,
) -> tuple[dict[str, Any] | None, dict[str, Any] | None, str | None]:
    relative = Path(relative_text)
    if not (skill_path_is_managed(relative) or (legacy_skill_path(relative) and relative_text in previous_hashes)):
        return None, skill_conflict(relative_text, "previous_path_outside_skill_roots"), None
    target = Path(os.path.abspath(repo)) / relative
    checked_relative, target_stat, error = lstat_repo_path(repo, target)
    if error or checked_relative != relative:
        return None, skill_conflict(relative_text, "unsafe_stale_path_boundary"), None
    if target_stat is None:
        if legacy_skill_path(relative):
            prune_empty_managed_skill_parents(repo, target)
        return {"path": relative_text, "action": "already_missing"}, None, None
    if not stat.S_ISREG(target_stat.st_mode):
        return None, skill_conflict(relative_text, "stale_target_not_regular_file"), None
    current_hash = hashlib.sha256(target.read_bytes()).hexdigest()
    previous_hash = previous_hashes.get(relative_text)
    if provenance_valid and previous_hash and current_hash == previous_hash:
        target.unlink()
        prune_empty_managed_skill_parents(repo, target)
        return {
            "path": relative_text,
            "action": "removed_managed",
            "previous_managed_sha256": previous_hash,
        }, None, None
    sidecar = target.with_name(f"{target.name}.new")
    removal_notice = (
        "Guru Team managed removal requested. Review the adjacent preserved local file, "
        "remove it or migrate its content, then delete this sidecar and reapply the preset.\n"
    ).encode("utf-8")
    try:
        write_safe_repo_file(repo, sidecar, removal_notice, 0o644)
        sidecar_relative = lexical_repo_relative(repo, sidecar).as_posix()
    except ValueError:
        sidecar_relative = None
    reason = "stale_unknown_local_edit" if provenance_valid else "stale_invalid_provenance"
    return None, skill_conflict(
        relative_text,
        reason,
        sidecar=sidecar_relative,
        previous_managed_sha256=previous_hash,
    ), sidecar_relative


def run_skill_package_validator(
    repo: Path,
    guru_root: Path,
    mode: str,
    python: Path | None = None,
) -> dict[str, Any]:
    runtime_root = (
        guru_root / "trellis/skills/guru-team"
        if mode == "source"
        else repo / ".trellis/guru-team"
    )
    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(runtime_root) + (
        os.pathsep + environment["PYTHONPATH"]
        if environment.get("PYTHONPATH")
        else ""
    )
    proc = subprocess.run(
        [str(python or sys.executable), "-m", "runtime.validate", "--json", "--mode", mode, "--root", str(repo)],
        cwd=repo,
        env=environment,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    raw = proc.stdout.strip() or proc.stderr.strip()
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        payload = {"status": "failed", "mode": mode, "facts": {}, "errors": ["skill package validator returned invalid JSON"]}
    if not isinstance(payload, dict):
        payload = {"status": "failed", "mode": mode, "facts": {}, "errors": ["skill package validator returned a non-object payload"]}
    payload["returncode"] = proc.returncode
    return payload


def install_skill_packages(
    repo: Path,
    guru_root: Path,
    dst: Path,
    platforms: set[str],
    previous_manifest: dict[str, Any] | None,
    *, legacy_codex_hashes: dict[str, str] | None = None,
) -> dict[str, Any]:
    canonical_root = guru_root / "trellis/skills/guru-team"
    registry, entries = skill_registry_entries(canonical_root)
    previous_hash_map, previous_paths, provenance_valid, recoverable_sidecars = previous_skill_hashes(
        previous_manifest
    )
    for path, digest in (legacy_codex_hashes or {}).items():
        if not legacy_codex_skill_path(Path(path)) or not re_full_hex_digest(digest):
            raise SystemExit("Invalid predecessor Codex Skill provenance")
        previous_hash_map[path] = digest
        previous_paths.add(path)
    pending_recovery_sidecars: list[str] = []
    if provenance_valid:
        for sidecar_text in sorted(recoverable_sidecars):
            sidecar = Path(os.path.abspath(repo)) / Path(sidecar_text)
            checked_relative, sidecar_stat, sidecar_error = lstat_repo_path(repo, sidecar)
            if (
                sidecar_error
                or checked_relative.as_posix() != sidecar_text
                or (sidecar_stat is not None and not stat.S_ISREG(sidecar_stat.st_mode))
            ):
                provenance_valid = False
                pending_recovery_sidecars = []
                break
            if sidecar_stat is not None:
                pending_recovery_sidecars.append(sidecar_text)
    active_entries = [entry for entry in entries if entry.get("state") == "active"]
    active_ids = sorted(str(entry.get("id")) for entry in active_entries)
    source_files: list[tuple[Path, Path]] = [
        (canonical_root / "registry.json", Path("registry.json")),
    ]
    for relative in SKILL_INTEGRATION_TEST_PATHS:
        integration_test = canonical_root / relative
        if not integration_test.is_file() or integration_test.is_symlink():
            raise SystemExit(
                f"Canonical Skill integration test is missing or unsafe: {relative}"
            )
        source_files.append((integration_test, relative))
    for shared_root_name in ("schemas", "adapters", "contracts"):
        shared_root = canonical_root / shared_root_name
        if shared_root.is_dir():
            for source in skill_package_source_files(shared_root):
                if (
                    shared_root_name == "schemas"
                    and source.name not in CURRENT_SKILL_SHARED_SCHEMAS
                ):
                    continue
                source_files.append((source, source.relative_to(canonical_root)))
    consumer_root = canonical_root / "consumers"
    if consumer_root.is_dir():
        for source in skill_package_source_files(consumer_root):
            source_files.append((source, source.relative_to(canonical_root)))
    packages: list[dict[str, Any]] = []
    for entry in active_entries:
        skill_id = str(entry["id"])
        package_root = canonical_root / str(entry["package"])
        package_files = skill_package_installed_files(package_root)
        for source in package_files:
            source_files.append((source, source.relative_to(canonical_root)))
        interface_path = canonical_root / str(entry["interface"])
        tree_hash = hashlib.sha256()
        for source in package_files:
            rel = source.relative_to(package_root).as_posix()
            tree_hash.update(rel.encode("utf-8") + b"\0" + source.read_bytes() + b"\0")
        packages.append({
            "id": skill_id,
            "interface_sha256": hashlib.sha256(interface_path.read_bytes()).hexdigest(),
            "tree_sha256": tree_hash.hexdigest(),
        })

    records: list[dict[str, Any]] = []
    removals: list[dict[str, Any]] = []
    conflicts: list[dict[str, Any]] = []
    sidecars: list[str] = list(pending_recovery_sidecars)

    if not provenance_valid:
        conflicts.append(skill_conflict(
            ".trellis/guru-team/extension.json",
            "invalid_previous_provenance",
        ))

    def install_one(source: Path, target: Path) -> None:
        result = copy_provenance_managed(source, target, repo, previous_hash_map, provenance_valid)
        if result["action"] == "conflict":
            sidecar = result.get("sidecar")
            conflict = skill_conflict(
                result["path"],
                str(result.get("reason") or "skill_install_conflict"),
                sidecar=str(sidecar) if sidecar else None,
                previous_managed_sha256=result.get("previous_managed_sha256"),
            )
            conflicts.append(conflict)
            if sidecar:
                sidecars.append(str(sidecar))
            return
        record = {
            "path": result["path"],
            "source": source.relative_to(guru_root).as_posix(),
            "sha256": result["sha256"],
            "executable": result["executable"],
            "action": result["action"],
        }
        records.append(record)
        if result.get("sidecar"):
            sidecars.append(str(result["sidecar"]))

    desired_files: list[tuple[Path, Path]] = []
    installed_root = dst / "skills"
    for source, relative in source_files:
        desired_files.append((source, installed_root / relative))
    runtime_root = canonical_root / "runtime"
    if runtime_root.is_dir():
        for relative in SKILL_RUNTIME_KERNEL_PATHS:
            source = runtime_root / relative
            if not source.is_file() or source.is_symlink():
                raise SystemExit(f"Missing canonical Skill runtime kernel file: {source}")
            desired_files.append((source, dst / "runtime" / relative))

    destination_roots = selected_skill_roots(platforms)
    for entry in active_entries:
        skill_id = str(entry["id"])
        supported = set(entry.get("supported_platforms") or [])
        package_root = canonical_root / str(entry["package"])
        package_files = skill_platform_public_files(package_root)
        for target_root in destination_roots:
            root_platforms = {
                flag
                for flag in platforms
                if target_root in PLATFORM_BY_FLAG[flag].skill_roots
            }
            if "shared" not in supported and not root_platforms.intersection(supported):
                continue
            for source in package_files:
                desired_files.append((source, repo / target_root / skill_id / source.relative_to(package_root)))

    desired_paths = {
        lexical_repo_relative(repo, target).as_posix()
        for _, target in desired_files
    }
    source_by_target = {
        lexical_repo_relative(repo, target).as_posix(): source
        for source, target in desired_files
    }
    recovered_sidecars: set[str] = set()
    for sidecar_text in pending_recovery_sidecars:
        target_text = sidecar_text[:-4]
        source = source_by_target.get(target_text)
        target = repo / target_text
        sidecar = repo / sidecar_text
        if (
            source is not None
            and target.is_file()
            and not target.is_symlink()
            and sidecar.is_file()
            and not sidecar.is_symlink()
            and target.read_bytes() == source.read_bytes()
        ):
            sidecar.unlink()
            recovered_sidecars.add(sidecar_text)
    sidecars = [path for path in sidecars if path not in recovered_sidecars]
    for source, target in desired_files:
        install_one(source, target)
    for relative in sorted(legacy_skill_files(repo)):
        if relative.as_posix() not in previous_paths | desired_paths:
            reason = (
                "unmanaged_legacy_codex_skill"
                if legacy_codex_skill_path(relative)
                else "unmanaged_legacy_antigravity_skill"
            )
            conflicts.append(skill_conflict(relative.as_posix(), reason))
    # A complete replacement must exist before any legacy projection is retired.
    projection_ready = not conflicts and not sidecars
    for stale_path in sorted(previous_paths - desired_paths):
        stale_relative = Path(stale_path)
        if legacy_skill_path(stale_relative) and not projection_ready:
            reason = (
                "legacy_codex_replacement_incomplete"
                if legacy_codex_skill_path(stale_relative)
                else "legacy_antigravity_replacement_incomplete"
            )
            conflicts.append(skill_conflict(stale_path, reason))
            continue
        removal, conflict, sidecar = remove_stale_skill_path(
            repo,
            stale_path,
            previous_hash_map,
            provenance_valid,
        )
        if removal:
            removals.append(removal)
        if conflict:
            conflicts.append(conflict)
        if sidecar:
            sidecars.append(sidecar)
    prune_empty_unselected_skill_projections(repo, platforms)
    for legacy_root, conflict_reason in (
        (LEGACY_CODEX_SKILL_ROOT, "legacy_codex_projection_remaining"),
        (LEGACY_ANTIGRAVITY_SKILL_ROOT, "legacy_antigravity_projection_remaining"),
    ):
        if legacy_root not in destination_roots:
            for package in sorted((repo / legacy_root).glob("guru-*")):
                conflicts.append(skill_conflict(package.relative_to(repo).as_posix(), conflict_reason))

    status = "ok" if provenance_valid and not conflicts and not sidecars else "conflict"
    return {
        "schema_version": "1.0",
        "status": status,
        "canonical_registry_sha256": hashlib.sha256((canonical_root / "registry.json").read_bytes()).hexdigest(),
        "registry_schema_version": registry.get("schema_version"),
        "active_ids": active_ids,
        "selected_platforms": sorted(platforms),
        "packages": packages,
        "files": records,
        "removals": removals,
        "conflicts": conflicts,
        "sidecars": sorted(sidecars),
    }


def ensure_runtime_gitignore(repo: Path) -> dict[str, str]:
    path = repo / ".gitignore"
    original = path.read_text(encoding="utf-8") if path.exists() else ""
    lines = original.splitlines()
    if RUNTIME_GITIGNORE_RULE in {line.strip() for line in lines}:
        return {"action": "unchanged", "path": ".gitignore", "rule": RUNTIME_GITIGNORE_RULE}
    separator = "" if not original or original.endswith("\n\n") else ("\n" if original.endswith("\n") else "\n\n")
    path.write_text(f"{original}{separator}{RUNTIME_GITIGNORE_MARKER}\n{RUNTIME_GITIGNORE_RULE}\n", encoding="utf-8")
    return {"action": "updated" if original else "installed", "path": ".gitignore", "rule": RUNTIME_GITIGNORE_RULE}


def render_agents_ai_first_principles(content: bytes | None) -> bytes:
    """Render the owned block without reading or writing the target checkout."""
    try:
        original = content.decode("utf-8") if content is not None else ""
    except UnicodeDecodeError as exc:
        raise SystemExit("Target AGENTS.md must be valid UTF-8") from exc

    start_count = original.count(AGENTS_AI_FIRST_START_MARKER)
    end_count = original.count(AGENTS_AI_FIRST_END_MARKER)
    if start_count == 0 and end_count == 0:
        separator = "" if not original or original.endswith("\n\n") else ("\n" if original.endswith("\n") else "\n\n")
        updated = f"{original}{separator}{AGENTS_AI_FIRST_BLOCK}"
    else:
        if start_count != 1 or end_count != 1:
            raise SystemExit("Target AGENTS.md contains malformed or duplicate Guru Team AI-first markers")
        lines = original.splitlines(keepends=True)
        start_indexes = [
            index
            for index, line in enumerate(lines)
            if line.rstrip("\r\n") == AGENTS_AI_FIRST_START_MARKER
        ]
        end_indexes = [
            index
            for index, line in enumerate(lines)
            if line.rstrip("\r\n") == AGENTS_AI_FIRST_END_MARKER
        ]
        if len(start_indexes) != 1 or len(end_indexes) != 1 or start_indexes[0] >= end_indexes[0]:
            raise SystemExit("Target AGENTS.md contains malformed or out-of-order Guru Team AI-first markers")
        start_index = start_indexes[0]
        end_index = end_indexes[0]
        current_block = "".join(lines[start_index : end_index + 1])
        if current_block == AGENTS_AI_FIRST_BLOCK:
            return original.encode("utf-8")
        updated = "".join(lines[:start_index]) + AGENTS_AI_FIRST_BLOCK + "".join(lines[end_index + 1 :])

    return updated.encode("utf-8")


def ensure_agents_ai_first_principles(repo: Path) -> dict[str, str]:
    path = repo / "AGENTS.md"
    exists = path.exists() or path.is_symlink()
    if exists:
        try:
            path_stat = path.lstat()
        except OSError as exc:
            raise SystemExit(f"Cannot inspect target AGENTS.md: {exc}") from exc
        if not stat.S_ISREG(path_stat.st_mode):
            raise SystemExit("Target AGENTS.md must be a regular file")
        original = path.read_bytes()
    else:
        original = None
    updated = render_agents_ai_first_principles(original)
    if updated == original:
        action = "unchanged"
    else:
        path.write_bytes(updated)
        action = "updated" if exists else "installed"
    return {"action": action, "path": "AGENTS.md", "marker": AGENTS_AI_FIRST_START_MARKER}


def path_has_prefix(path: Path, prefix: Path) -> bool:
    return path == prefix or prefix in path.parents


def overlay_selected(relative: Path, platforms: set[str]) -> bool:
    matching_platforms = {
        platform
        for platform, entry_path in GURU_OVERLAY_ENTRY_PATHS.items()
        if entry_path == relative
    }
    if matching_platforms:
        return bool(matching_platforms.intersection(platforms))
    if any(path_has_prefix(relative, prefix) for prefix in ALWAYS_OVERLAY_PREFIXES):
        return True
    selected_prefixes = [
        prefix
        for platform in sorted(platforms)
        for prefix in PLATFORM_OVERLAY_PREFIXES.get(platform, ())
    ]
    return any(path_has_prefix(relative, prefix) for prefix in selected_prefixes)


def platform_capability_sets(
    manifest: dict[str, Any],
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    validate_manifest_inventory(manifest)
    return PLATFORM_FLAGS, DEFAULT_DOGFOOD_PLATFORMS


def selected_platforms(
    platforms: list[str] | None,
    supported: tuple[str, ...] = PLATFORM_FLAGS,
    default: tuple[str, ...] = DEFAULT_DOGFOOD_PLATFORMS,
) -> set[str]:
    return select_platforms(platforms, supported, default)


def leading_spaces(value: str) -> int:
    return len(value) - len(value.lstrip(" "))


def strip_inline_comment(value: str) -> str:
    return value.split("#", 1)[0].strip().strip("\"'")


def ensure_codex_dispatch_mode(repo: Path) -> dict[str, str | None]:
    """Materialize the Guru Team Codex default in project .trellis/config.yaml.

    Explicit `dispatch_mode: inline` is a user downgrade and is preserved.
    Missing, commented-out, legacy-alias, or invalid values are updated to `auto` so
    Codex can satisfy the independent Branch Review Gate path by default.
    """

    config_path = repo / ".trellis/config.yaml"
    if not config_path.exists():
        config_path.parent.mkdir(parents=True, exist_ok=True)
        config_path.write_text(f"{CODEX_DISPATCH_HEADER}codex:\n  dispatch_mode: auto\n", encoding="utf-8")
        return {"action": "installed", "path": ".trellis/config.yaml", "previous": None, "mode": "auto"}

    original = config_path.read_text(encoding="utf-8")
    lines = original.splitlines()
    codex_index: int | None = None
    codex_indent = 0
    dispatch_index: int | None = None
    dispatch_value: str | None = None

    for index, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped == "codex:":
            codex_index = index
            codex_indent = leading_spaces(line)
            continue
        if codex_index is not None:
            indent = leading_spaces(line)
            if indent <= codex_indent:
                break
            if stripped.startswith("dispatch_mode:"):
                dispatch_index = index
                dispatch_value = strip_inline_comment(stripped.split(":", 1)[1])
                break

    if dispatch_value in {"auto", "inline"}:
        return {
            "action": "unchanged",
            "path": ".trellis/config.yaml",
            "previous": dispatch_value,
            "mode": dispatch_value,
        }

    if dispatch_index is not None:
        indent = " " * leading_spaces(lines[dispatch_index])
        previous = dispatch_value or None
        lines[dispatch_index] = f"{indent}dispatch_mode: auto"
        updated = "\n".join(lines).rstrip() + "\n"
        config_path.write_text(updated, encoding="utf-8")
        return {"action": "updated", "path": ".trellis/config.yaml", "previous": previous, "mode": "auto"}

    if codex_index is not None:
        insert_at = codex_index + 1
        child_indent = " " * (codex_indent + 2)
        while insert_at < len(lines):
            line = lines[insert_at]
            if line.strip() and not line.lstrip().startswith("#") and leading_spaces(line) <= codex_indent:
                break
            insert_at += 1
        lines.insert(insert_at, f"{child_indent}dispatch_mode: auto")
        updated = "\n".join(lines).rstrip() + "\n"
        config_path.write_text(updated, encoding="utf-8")
        return {"action": "updated", "path": ".trellis/config.yaml", "previous": None, "mode": "auto"}

    separator = "" if original.endswith("\n") or not original else "\n"
    addition = f"{separator}\n{CODEX_DISPATCH_HEADER}codex:\n  dispatch_mode: auto\n"
    config_path.write_text(original.rstrip() + addition, encoding="utf-8")
    return {"action": "updated", "path": ".trellis/config.yaml", "previous": None, "mode": "auto"}


def copy_managed(source: Path, target: Path) -> dict[str, str]:
    canonical = canonical_bytes(source)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        target.write_bytes(canonical)
        return {"path": str(target), "action": "installed"}
    current = target.read_bytes()
    if current == canonical:
        return {"path": str(target), "action": "unchanged"}
    if equivalent_lf(current, source) == canonical:
        target.write_bytes(canonical)
        return {"path": str(target), "action": "updated_managed"}
    backup = target.with_name(f"{target.name}.bak")
    shutil.copyfile(target, backup)
    target.write_bytes(canonical)
    return {"path": str(target), "action": "updated_managed", "backup": str(backup)}


def copy_managed_spec(
    source: Path,
    target: Path,
    repo: Path,
    previous_manifest: dict[str, Any] | None,
) -> dict[str, str]:
    relative = target.relative_to(repo).as_posix()
    previous_hashes = {}
    previous_backups: set[str] = set()
    if isinstance(previous_manifest, dict):
        install = previous_manifest.get("install")
        if isinstance(install, dict) and isinstance(install.get("managed_asset_hashes"), dict):
            previous_hashes = install["managed_asset_hashes"]
        if isinstance(install, dict) and isinstance(install.get("managed_backups"), list):
            previous_backups = {
                value for value in install["managed_backups"] if isinstance(value, str)
            }
    if target.exists() and equivalent_lf(target.read_bytes(), source) == canonical_bytes(source):
        backup = target.with_name(f"{target.name}.bak")
        backup_relative = backup.relative_to(repo).as_posix()
        if backup_relative in previous_backups:
            if backup.exists():
                if backup.is_symlink() or not backup.is_file():
                    return {"path": str(target), "action": "conflict", "sidecar": str(backup)}
                backup.unlink()
            target.write_bytes(canonical_bytes(source))
            return {"path": str(target), "action": "updated_managed"}
        return copy_managed(source, target)
    if not target.exists():
        return copy_managed(source, target)
    previous_hash = previous_hashes.get(relative)
    current_hash = hashlib.sha256(equivalent_lf(target.read_bytes(), source, previous_hash)).hexdigest()
    if isinstance(previous_hash, str) and re_full_hex_digest(previous_hash) and current_hash == previous_hash:
        return copy_managed(source, target)
    sidecar = target.with_name(f"{target.name}.new")
    sidecar.parent.mkdir(parents=True, exist_ok=True)
    sidecar.write_bytes(canonical_bytes(source))
    return {"path": str(target), "action": "conflict", "sidecar": str(sidecar)}


def remove_legacy_managed_assets(
    repo: Path,
    dst: Path,
    previous_manifest: dict[str, Any] | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[str]]:
    removals: list[dict[str, Any]] = []
    conflicts: list[dict[str, Any]] = []
    sidecars: list[str] = []
    prior_install = previous_manifest.get("install") if isinstance(previous_manifest, dict) else None
    prior_assets = prior_install.get("managed_assets") if isinstance(prior_install, dict) else None
    prior_hashes = prior_install.get("managed_asset_hashes") if isinstance(prior_install, dict) else None
    for relative, known_hashes in LEGACY_MANAGED_ASSET_HASHES.items():
        target = dst / relative
        relative_target = lexical_repo_relative(repo, target)
        if isinstance(prior_assets, list) and isinstance(prior_hashes, dict) and relative_target.as_posix() in prior_assets:
            prior_hash = prior_hashes.get(relative_target.as_posix())
            if isinstance(prior_hash, str) and re_full_hex_digest(prior_hash):
                known_hashes = known_hashes | {prior_hash}
        checked_relative, target_stat, error = lstat_repo_path(repo, target)
        if error or checked_relative != relative_target:
            conflicts.append(skill_conflict(relative_target.as_posix(), "unsafe_legacy_path_boundary"))
            continue
        if target_stat is None:
            continue
        if not stat.S_ISREG(target_stat.st_mode):
            conflicts.append(skill_conflict(relative_target.as_posix(), "legacy_target_not_regular_file"))
            continue
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        if digest in known_hashes:
            target.unlink()
            removals.append({
                "path": relative_target.as_posix(),
                "action": "removed_managed",
                "previous_managed_sha256": digest,
            })
            continue
        sidecar = target.with_name(f"{target.name}.new")
        try:
            _, sidecar_stat, sidecar_error = lstat_repo_path(repo, sidecar)
            if sidecar_error or (sidecar_stat is not None and not stat.S_ISREG(sidecar_stat.st_mode)):
                raise ValueError("unsafe legacy sidecar")
            if sidecar_stat is None:
                write_safe_repo_file(repo, sidecar, LEGACY_MANAGED_ASSET_REMOVAL_SIDECAR, 0o644)
            sidecar_relative = lexical_repo_relative(repo, sidecar).as_posix()
        except ValueError:
            sidecar_relative = None
        conflicts.append(skill_conflict(
            relative_target.as_posix(),
            "legacy_unknown_local_edit",
            sidecar=sidecar_relative,
            previous_managed_sha256=digest,
        ))
        if sidecar_relative:
            sidecars.append(sidecar_relative)
    return removals, conflicts, sidecars


def prune_empty_overlay_parents(repo: Path, path: Path) -> None:
    relative = lexical_repo_relative(repo, path)
    is_legacy = any(prefix in relative.parents for prefix in LEGACY_OVERLAY_PREFIXES)
    platform_root = next(
        (
            prefix
            for prefixes in (*PLATFORM_OVERLAY_PREFIXES.values(), LEGACY_OVERLAY_PREFIXES)
            for prefix in prefixes
            if prefix in relative.parents
        ),
        None,
    )
    if platform_root is None:
        return
    current = path.parent
    repo_root = Path(os.path.abspath(repo))
    stop = repo_root if is_legacy else repo_root / platform_root
    while current != stop and stop in current.parents:
        _, current_stat, error = lstat_repo_path(repo, current)
        if error or current_stat is None or not stat.S_ISDIR(current_stat.st_mode):
            return
        try:
            current.rmdir()
        except OSError:
            return
        current = current.parent


def remove_stale_overlay_path(
    repo: Path,
    relative_text: str,
    previous_hashes: dict[str, str],
    provenance_valid: bool,
    canonical_hashes: dict[str, str],
) -> tuple[dict[str, Any] | None, dict[str, Any] | None, str | None]:
    if relative_text not in canonical_hashes and relative_text not in LEGACY_OVERLAY_ENTRY_PATHS:
        return None, skill_conflict(relative_text, "previous_path_outside_overlay_inventory"), None
    relative = Path(relative_text)
    target = Path(os.path.abspath(repo)) / relative
    checked_relative, target_stat, error = lstat_repo_path(repo, target)
    if error or checked_relative != relative:
        return None, skill_conflict(relative_text, "unsafe_stale_path_boundary"), None
    if target_stat is None:
        return {"path": relative_text, "action": "already_missing"}, None, None
    if not stat.S_ISREG(target_stat.st_mode):
        return None, skill_conflict(relative_text, "stale_target_not_regular_file"), None

    current_hash = hashlib.sha256(target.read_bytes()).hexdigest()
    previous_hash = previous_hashes.get(relative_text)
    if provenance_valid and previous_hash is not None and current_hash == previous_hash:
        target.unlink()
        prune_empty_overlay_parents(repo, target)
        return {
            "path": relative_text,
            "action": "removed_managed",
            "previous_managed_sha256": previous_hash,
        }, None, None

    sidecar = target.with_name(f"{target.name}.new")
    try:
        write_safe_repo_file(repo, sidecar, GURU_OVERLAY_REMOVAL_SIDECAR, 0o644)
        sidecar_relative = lexical_repo_relative(repo, sidecar).as_posix()
    except ValueError:
        sidecar_relative = None
    reason = "stale_unknown_local_edit" if provenance_valid else "stale_invalid_provenance"
    return None, skill_conflict(
        relative_text,
        reason,
        sidecar=sidecar_relative,
        previous_managed_sha256=previous_hash,
    ), sidecar_relative


def language_guidance_targets(repo: Path, *, tools_only: bool = False) -> list[Path]:
    if tools_only:
        return []
    targets: set[Path] = set()
    spec_root = repo / ".trellis/spec"
    if spec_root.is_dir():
        targets.update(path for path in spec_root.rglob("*.md") if path.is_file())

    bootstrap_root = repo / ".trellis/tasks/00-bootstrap-guidelines"
    if bootstrap_root.is_dir():
        targets.update(path for path in bootstrap_root.rglob("*.md") if path.is_file())

    return sorted(targets)


def normalize_business_doc_language_guidance(repo: Path, *, tools_only: bool = False) -> dict[str, Any]:
    checked_paths: list[str] = []
    updated_paths: list[dict[str, Any]] = []
    replacement_count = 0

    for path in language_guidance_targets(repo, tools_only=tools_only):
        rel_path = path.relative_to(repo).as_posix()
        checked_paths.append(rel_path)
        try:
            original = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        updated = original
        path_replacements = 0
        for english_rule in ENGLISH_LANGUAGE_RULES:
            occurrences = updated.count(english_rule)
            if occurrences:
                updated = updated.replace(english_rule, CHINESE_LANGUAGE_RULE)
                path_replacements += occurrences

        if path_replacements:
            path.write_text(updated, encoding="utf-8")
            replacement_count += path_replacements
            updated_paths.append({"path": rel_path, "replacements": path_replacements})

    return {
        "action": "updated" if replacement_count else "checked",
        "rule": "business-project-human-readable-docs-default-chinese",
        "replacement": CHINESE_LANGUAGE_RULE,
        "checked_paths": checked_paths,
        "updated_paths": updated_paths,
        "replacement_count": replacement_count,
        "scope": [
            ".trellis/spec/**/*.md",
            ".trellis/tasks/00-bootstrap-guidelines/**/*.md",
        ],
    }


TRANSACTION_IGNORED_ROOTS = (
    Path(".git"),
    Path(".trellis/.developer"),
    Path(".trellis/.runtime"),
    Path(".trellis/workspace"),
)

MANAGED_TRANSACTION_SAFETY_MARGIN = 1.20
MANAGED_TRANSACTION_FIXED_MARGIN_BYTES = 1024 * 1024


def transaction_path_ignored(relative: Path) -> bool:
    return (
        any(relative == root or root in relative.parents for root in TRANSACTION_IGNORED_ROOTS)
        or bool({"__pycache__", ".pytest_cache"}.intersection(relative.parts))
        or relative.suffix in {".pyc", ".pyo"}
    )


def _manifest_paths(manifest: dict[str, Any] | None) -> set[Path]:
    """Project only paths already owned by a prior installed manifest."""
    paths: set[Path] = set()
    if not isinstance(manifest, dict):
        return paths
    install = manifest.get("install")
    if isinstance(install, dict):
        for key in ("managed_assets", "new_copies", "managed_backups"):
            values = install.get(key)
            if isinstance(values, list):
                paths.update(Path(value) for value in values if isinstance(value, str))
    for section_name in ("skill_packages", "overlays"):
        section = manifest.get(section_name)
        if not isinstance(section, dict):
            continue
        files = section.get("files")
        if isinstance(files, list):
            paths.update(
                Path(item["path"])
                for item in files
                if isinstance(item, dict) and isinstance(item.get("path"), str)
            )
        for key in ("sidecars",):
            values = section.get(key)
            if isinstance(values, list):
                paths.update(Path(value) for value in values if isinstance(value, str))
        removals = section.get("removals")
        if isinstance(removals, list):
            paths.update(
                Path(item["path"])
                for item in removals
                if isinstance(item, dict) and isinstance(item.get("path"), str)
            )
    return {path for path in paths if not path.is_absolute() and ".." not in path.parts}


def managed_transaction_paths(
    repo: Path,
    dst: Path,
    platforms: set[str],
    previous_manifest: dict[str, Any] | None,
    source_projections: dict[Path, Path] | None = None,
    *, tools_only: bool = False,
) -> set[Path]:
    """Return the bounded file inventory used by the staging transaction.

    The inventory is intentionally assembled from canonical declarations and the
    prior installed manifest. It never walks the target repository.
    """
    paths: set[Path] = {
        Path("AGENTS.md"),
        Path(".gitattributes"),
        Path(".gitignore"),
        Path(".trellis/config.yaml"),
        # The workflow marketplace owns this file; validation reads it while
        # preset activation still leaves its bytes outside the preset manifest.
        Path(".trellis/workflow.md"),
        lexical_repo_relative(repo, dst / "config.yml"),
        lexical_repo_relative(repo, dst / "extension.json"),
    }
    projections = source_projections or managed_source_projections(
        repo,
        dst,
        platforms,
    )
    paths.update(projections)
    paths.update(_manifest_paths(previous_manifest))
    paths.update(legacy_skill_files(repo))
    paths.update(lexical_repo_relative(repo, dst / relative) for relative in LEGACY_MANAGED_ASSET_HASHES)
    # Preserve the existing bounded language-guidance behavior without opening
    # the transaction to arbitrary repository documentation.
    paths.update(
        lexical_repo_relative(repo, path)
        for path in language_guidance_targets(repo, tools_only=tools_only)
    )
    return {path for path in paths if not transaction_path_ignored(path)}


def managed_source_projections(
    repo: Path,
    dst: Path,
    platforms: set[str],
) -> dict[Path, Path]:
    """Return each deterministic managed target and the source bytes it projects."""
    source_root = guru_root_from_script()
    workflow_source_root = source_root / "trellis/workflows/guru-team"
    projections: dict[Path, Path] = {}

    def add(source: Path, target: Path) -> None:
        relative = lexical_repo_relative(repo, target)
        existing = projections.get(relative)
        if existing is not None and existing != source:
            raise SystemExit(f"Conflicting managed source projection: {relative.as_posix()}")
        projections[relative] = source

    for source_relative, target_relative in MANAGED_SPEC_PATHS + MANAGED_SOURCE_PATHS:
        add(source_root / source_relative, repo / target_relative)
    for relative in MANAGED_ASSET_PATHS:
        add(workflow_source_root / relative, dst / relative)
    add(workflow_source_root / MANAGED_CONFIG, dst / "config.yml")

    overlay_root = source_root / "trellis/presets/guru-team/overlays"
    for relative in GURU_OVERLAY_ENTRY_PATHS.values():
        if overlay_selected(relative, platforms):
            add(overlay_root / relative, repo / relative)

    canonical_root = source_root / "trellis/skills/guru-team"
    _, entries = skill_registry_entries(canonical_root)
    installed_sources = [canonical_root / "registry.json"] + [
        canonical_root / relative for relative in SKILL_INTEGRATION_TEST_PATHS
    ]
    for shared_root_name in ("schemas", "adapters", "contracts", "consumers"):
        shared_root = canonical_root / shared_root_name
        if not shared_root.is_dir():
            continue
        for source in skill_package_source_files(shared_root):
            if (
                shared_root_name == "schemas"
                and source.name not in CURRENT_SKILL_SHARED_SCHEMAS
            ):
                continue
            installed_sources.append(source)
    active_entries = [entry for entry in entries if entry.get("state") == "active"]
    for entry in active_entries:
        package_root = canonical_root / str(entry["package"])
        installed_sources.extend(skill_package_installed_files(package_root))
    for source in installed_sources:
        add(source, dst / "skills" / source.relative_to(canonical_root))
    for relative in SKILL_RUNTIME_KERNEL_PATHS:
        add(canonical_root / "runtime" / relative, dst / "runtime" / relative)

    destination_roots = selected_skill_roots(platforms)
    for entry in active_entries:
        skill_id = str(entry["id"])
        package_root = canonical_root / str(entry["package"])
        supported = set(entry.get("supported_platforms") or [])
        for target_root in destination_roots:
            root_platforms = {
                flag
                for flag in platforms
                if target_root in PLATFORM_BY_FLAG[flag].skill_roots
            }
            if "shared" not in supported and not root_platforms.intersection(supported):
                continue
            for source in skill_platform_public_files(package_root):
                add(
                    source,
                    repo / target_root / skill_id / source.relative_to(package_root),
                )
    return projections


def materialize_managed_preimage(
    repo: Path,
    staging_repo: Path,
    inventory: set[Path],
) -> dict[str, Any]:
    """Copy only declared target preimages and report deterministic byte facts."""
    staged_bytes = 0
    staged_files = 0
    for relative in sorted(inventory, key=lambda value: value.as_posix()):
        source = repo / relative
        if not source.exists() and not source.is_symlink():
            continue
        checked_relative, source_stat, error = lstat_repo_path(repo, source)
        if error or checked_relative != relative or source_stat is None:
            raise SystemExit(f"Unsafe managed transaction path: {relative.as_posix()}")
        target = staging_repo / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if stat.S_ISLNK(source_stat.st_mode):
            target.symlink_to(os.readlink(source))
        elif stat.S_ISREG(source_stat.st_mode):
            shutil.copyfile(source, target)
            target.chmod(stat.S_IMODE(source_stat.st_mode))
            staged_files += 1
            staged_bytes += source_stat.st_size
        else:
            raise SystemExit(f"Managed transaction target must be regular or symlink: {relative.as_posix()}")
    # Keep empty legacy directories visible to the original staging validator.
    # They add no managed file claim and are never recursively removed.
    for relative in legacy_skill_directories(repo):
        (staging_repo / relative).mkdir(parents=True, exist_ok=True)
    return {"file_count": staged_files, "bytes": staged_bytes}


def preflight_managed_transaction(
    temporary_root: Path,
    repo: Path,
    inventory: set[Path],
    source_projections: dict[Path, Path],
) -> dict[str, Any]:
    logical_bytes = 0
    for relative in inventory:
        path = repo / relative
        if path.is_file() and not path.is_symlink():
            logical_bytes += path.stat().st_size
    source_bytes = 0
    for target, source in source_projections.items():
        if target not in inventory:
            raise SystemExit(f"Managed source projection is outside inventory: {target.as_posix()}")
        if not source.is_file() or source.is_symlink():
            raise SystemExit(f"Managed source projection is missing or unsafe: {source}")
        source_bytes += source.stat().st_size
    estimated_peak = int((logical_bytes + source_bytes) * MANAGED_TRANSACTION_SAFETY_MARGIN) + MANAGED_TRANSACTION_FIXED_MARGIN_BYTES
    available = shutil.disk_usage(temporary_root).free
    result = {
        "strategy": "managed_paths",
        "temporary_root": str(temporary_root),
        "managed_file_count": len(inventory),
        "managed_bytes": logical_bytes,
        "source_bytes": source_bytes,
        "source_projection_count": len(source_projections),
        "estimated_peak_bytes": estimated_peak,
        "safety_margin": MANAGED_TRANSACTION_SAFETY_MARGIN,
        "available_bytes": available,
        "cleanup": "temporary_lifecycle",
    }
    if available < estimated_peak:
        raise SystemExit(json.dumps({"code": "insufficient_managed_staging_space", **result}, sort_keys=True))
    return result


def staged_transaction_bytes(staging_repo: Path, result: dict[str, Any]) -> dict[str, int]:
    """Measure the bounded transaction output before activation."""
    staged_file_count = 0
    staged_bytes = 0
    for path in staging_repo.rglob("*"):
        if path.is_file() and not path.is_symlink():
            staged_file_count += 1
            staged_bytes += path.stat().st_size

    def path_bytes(paths: list[Any], suffix: str) -> int:
        total = 0
        for value in paths:
            if not isinstance(value, str) or not value.endswith(suffix):
                continue
            path = staging_repo / value
            if path.is_file() and not path.is_symlink():
                total += path.stat().st_size
        return total

    sidecar_paths: list[Any] = list(result.get("new_copies", []))
    for section_name in ("skill_packages", "overlays"):
        section = result.get(section_name)
        if isinstance(section, dict):
            sidecar_paths.extend(section.get("sidecars", []))
    return {
        "staged_file_count": staged_file_count,
        "staged_bytes": staged_bytes,
        "backup_bytes": path_bytes(result.get("managed_backups", []), ".bak"),
        "sidecar_bytes": path_bytes(sidecar_paths, ".new"),
    }


def staged_file_matches_target(staged: Path, target: Path) -> bool:
    try:
        staged_stat = staged.lstat()
        target_stat = target.lstat()
    except FileNotFoundError:
        return False
    if not stat.S_ISREG(staged_stat.st_mode) or not stat.S_ISREG(target_stat.st_mode):
        if stat.S_ISLNK(staged_stat.st_mode) and stat.S_ISLNK(target_stat.st_mode):
            return os.readlink(staged) == os.readlink(target)
        return False
    return (
        stat.S_IMODE(staged_stat.st_mode) == stat.S_IMODE(target_stat.st_mode)
        and filecmp.cmp(staged, target, shallow=False)
    )


def activate_staged_repository(staging_repo: Path, repo: Path, managed_paths: set[Path]) -> None:
    staged_files = {
        relative for relative in managed_paths
        if (staging_repo / relative).is_file() or (staging_repo / relative).is_symlink()
    }
    target_files = {
        relative for relative in managed_paths
        if (repo / relative).is_file() or (repo / relative).is_symlink()
    }
    writes = sorted(
        (
            relative
            for relative in staged_files
            if relative not in target_files
            or not staged_file_matches_target(staging_repo / relative, repo / relative)
        ),
        key=lambda relative: (
            relative == Path(".trellis/guru-team/extension.json"),
            relative.as_posix(),
        ),
    )
    removals = sorted(target_files - staged_files, key=lambda relative: relative.as_posix())

    for relative in removals:
        _, target_stat, error = lstat_repo_path(repo, repo / relative)
        if error or target_stat is None or not stat.S_ISREG(target_stat.st_mode):
            raise SystemExit(f"Cannot activate staged removal for non-regular path: {relative.as_posix()}")
    for relative in writes:
        staged = staging_repo / relative
        staged_stat = staged.lstat()
        if not stat.S_ISREG(staged_stat.st_mode):
            raise SystemExit(f"Cannot activate staged non-regular path: {relative.as_posix()}")
        _, target_stat, error = lstat_repo_path(repo, repo / relative)
        if error or (target_stat is not None and not stat.S_ISREG(target_stat.st_mode)):
            raise SystemExit(f"Cannot activate staged path across an unsafe target: {relative.as_posix()}")

    for relative in removals:
        (repo / relative).unlink()
    for relative in writes:
        staged = staging_repo / relative
        mode = stat.S_IMODE(staged.stat().st_mode)
        write_safe_repo_file(repo, repo / relative, staged.read_bytes(), mode)

    target_directories = sorted(
        {
            (repo / relative).parent
            for relative in removals
        },
        key=lambda path: len(path.parts),
        reverse=True,
    )
    for path in target_directories:
        try:
            path.rmdir()
        except OSError:
            continue


def materialize_staged_conflict_sidecars(
    staging_repo: Path,
    repo: Path,
    result: dict[str, Any],
) -> None:
    sidecars = {
        str(path)
        for path in result.get("new_copies", [])
        if isinstance(path, str) and path.endswith(".new")
    }
    skill_packages = result.get("skill_packages")
    if isinstance(skill_packages, dict):
        sidecars.update(
            str(path)
            for path in skill_packages.get("sidecars", [])
            if isinstance(path, str) and path.endswith(".new")
        )
    overlays = result.get("overlays")
    if isinstance(overlays, dict):
        sidecars.update(
            str(path)
            for path in overlays.get("sidecars", [])
            if isinstance(path, str) and path.endswith(".new")
        )
    for sidecar_text in sorted(sidecars):
        relative = Path(sidecar_text)
        if relative.is_absolute() or ".." in relative.parts:
            raise SystemExit(f"Invalid staged conflict sidecar path: {sidecar_text}")
        staged = staging_repo / relative
        try:
            staged_stat = staged.lstat()
        except FileNotFoundError as exc:
            raise SystemExit(f"Missing staged conflict sidecar: {sidecar_text}") from exc
        if not stat.S_ISREG(staged_stat.st_mode):
            raise SystemExit(f"Staged conflict sidecar is not a regular file: {sidecar_text}")
        _, existing_stat, error = lstat_repo_path(repo, repo / relative)
        if error or (existing_stat is not None and not stat.S_ISREG(existing_stat.st_mode)):
            raise SystemExit(f"Cannot preserve conflict sidecar across an unsafe target: {sidecar_text}")
        if existing_stat is not None:
            continue
        write_safe_repo_file(
            repo,
            repo / relative,
            staged.read_bytes(),
            stat.S_IMODE(staged_stat.st_mode),
        )
def managed_backup_recovery_candidate(result: dict[str, Any]) -> bool:
    sections = [result.get("skill_packages"), result.get("overlays")]
    if any(not isinstance(section, dict) for section in sections):
        return False
    sidecars: list[str] = []
    has_conflict_status = False
    for section in sections:
        assert isinstance(section, dict)
        section_sidecars = section.get("sidecars")
        if (
            section.get("status") not in {"ok", "conflict"}
            or section.get("conflicts") != []
            or not isinstance(section_sidecars, list)
        ):
            return False
        if section.get("status") == "conflict":
            has_conflict_status = True
        sidecars.extend(section_sidecars)
    return (
        has_conflict_status
        and bool(sidecars)
        and len(sidecars) == len(set(sidecars))
        and all(isinstance(path, str) and path.endswith(".bak") for path in sidecars)
    )


def validate_staged_graph_without_recovery_backups(
    staging_repo: Path,
    guru_root: Path,
    result: dict[str, Any],
    python: Path,
) -> dict[str, Any]:
    if not managed_backup_recovery_candidate(result):
        return result["skill_installed_validation"]
    manifest_path = staging_repo / ".trellis/guru-team/extension.json"
    original_manifest = manifest_path.read_bytes()
    manifest = json.loads(original_manifest)
    sections = [manifest["skill_packages"], manifest["overlays"]]
    sidecars = sorted({
        str(path)
        for section in sections
        for path in section["sidecars"]
    })
    recovery_root = staging_repo.parent / "recovery-sidecars"
    moved: list[tuple[Path, Path]] = []
    try:
        recovery_root.mkdir()
        for index, sidecar_text in enumerate(sidecars):
            sidecar = staging_repo / sidecar_text
            checked_relative, sidecar_stat, error = lstat_repo_path(staging_repo, sidecar)
            if (
                error
                or checked_relative.as_posix() != sidecar_text
                or sidecar_stat is None
                or not stat.S_ISREG(sidecar_stat.st_mode)
            ):
                return {
                    "status": "failed",
                    "mode": "installed",
                    "facts": {},
                    "errors": ["recoverable managed backup inventory is invalid"],
                    "returncode": 2,
                }
            parked = recovery_root / str(index)
            sidecar.replace(parked)
            moved.append((parked, sidecar))
        for section in sections:
            section["status"] = "ok"
            section["sidecars"] = []
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        return run_skill_package_validator(staging_repo, guru_root, "installed", python)
    finally:
        manifest_path.write_bytes(original_manifest)
        for parked, sidecar in reversed(moved):
            sidecar.parent.mkdir(parents=True, exist_ok=True)
            parked.replace(sidecar)


def install_assets(
    src: Path,
    dst: Path,
    repo: Path,
    platforms: set[str] | None = None,
    *,
    migration_preserved_paths: set[str] | None = None,
    legacy_codex_hashes: dict[str, str] | None = None,
    python: str | None = None,
    checkout_local: bool = False,
    tools_only: bool = False,
    tools_maintenance: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if not src.is_dir():
        raise SystemExit(f"Missing source directory: {src}")

    guru_root = guru_root_from_script()
    if tools_only:
        if tools_maintenance is None:
            raise SystemExit("tools-only projection requires the actual applied public tools operation")
        delivery_support = require_tools_maintenance_installation(Path(os.path.abspath(repo)), tools_maintenance)
    else:
        delivery_support = require_delivery_installation(guru_root, Path(os.path.abspath(repo)))
    upstream_ownership_validation = run_upstream_ownership_validator(guru_root)
    repo = Path(os.path.abspath(repo))
    python_runtime = ensure_managed_python_runtime(repo, guru_root, activate=False, python=python, **({"checkout_local": True} if checkout_local else {}))
    managed_python = Path(str(python_runtime.get("interpreter") or ""))
    if not managed_python.is_file() or not os.access(managed_python, os.X_OK):
        raise_managed_runtime_error(str(python_runtime.get("runtime_identity") or "") or None)
    source_validation = run_skill_package_validator(guru_root, guru_root, "source", managed_python)
    if source_validation.get("returncode") != 0:
        raise SystemExit("Canonical Guru Team skill package validation failed before preset mutation.")
    dst_relative = lexical_repo_relative(repo, dst)
    with _guru_temporary_directory("preset_staging") as temporary:
        temporary_root = Path(temporary)
        staging_repo = temporary_root / "repo"
        previous_manifest = load_previous_installed_manifest(dst)
        source_projections = managed_source_projections(
            repo,
            dst,
            platforms or set(DEFAULT_DOGFOOD_PLATFORMS),
        )
        managed_paths = managed_transaction_paths(
            repo,
            dst,
            platforms or set(DEFAULT_DOGFOOD_PLATFORMS),
            previous_manifest,
            source_projections,
            tools_only=tools_only,
        )
        preflight = preflight_managed_transaction(
            temporary_root,
            repo,
            managed_paths,
            source_projections,
        )
        staging_repo.mkdir(parents=True, exist_ok=True)
        preimage = materialize_managed_preimage(repo, staging_repo, managed_paths)
        text_attributes = prepare_attributes(repo, staging_repo, set(source_projections) | {dst_relative / "extension.json"})
        result = _install_assets_in_place(
            src,
            staging_repo / dst_relative,
            staging_repo,
            platforms,
            source_validation=source_validation,
            text_attributes=text_attributes,
            upstream_ownership_validation=upstream_ownership_validation,
            managed_python=managed_python,
            migration_preserved_paths=migration_preserved_paths or set(),
            legacy_codex_hashes=legacy_codex_hashes,
            tools_only=tools_only,
        )
        result["text_attributes"] = text_attributes
        result["python_runtime"] = python_runtime
        result["delivery_support"] = delivery_support
        result["managed_transaction"] = {
            **preflight,
            "preimage_file_count": preimage["file_count"],
            "preimage_bytes": preimage["bytes"],
            **staged_transaction_bytes(staging_repo, result),
            "cleanup": "temporary_lifecycle",
        }
        skill_packages = result["skill_packages"]
        overlays = result["overlays"]
        installed_validation = result["skill_installed_validation"]
        activation_ready = (
            skill_packages["status"] == "ok"
            and overlays["status"] == "ok"
            and installed_validation.get("returncode") == 0
        )
        activation_validation = (
            installed_validation
            if activation_ready
            else validate_staged_graph_without_recovery_backups(
                staging_repo,
                guru_root,
                result,
                managed_python,
            )
        )
        result["skill_activation_validation"] = activation_validation
        recoverable_activation_ready = (
            managed_backup_recovery_candidate(result)
            and activation_validation.get("returncode") == 0
        )
        if activation_ready or recoverable_activation_ready:
            activation_paths = set(managed_paths)
            activation_paths.update(
                Path(path)
                for path in result.get("installed", [])
                + result.get("unchanged", [])
                + result.get("updated_managed", [])
                + result.get("replaced_overlays", [])
                + result.get("new_copies", [])
                + result.get("managed_backups", [])
            )
            for section_name in ("skill_packages", "overlays"):
                section = result.get(section_name)
                if isinstance(section, dict):
                    activation_paths.update(
                        Path(item["path"])
                        for item in section.get("files", [])
                        if isinstance(item, dict) and isinstance(item.get("path"), str)
                    )
                    activation_paths.update(
                        Path(item["path"])
                        for item in section.get("removals", [])
                        if isinstance(item, dict) and isinstance(item.get("path"), str)
                    )
                    activation_paths.update(
                        Path(path)
                        for path in section.get("sidecars", [])
                        if isinstance(path, str)
                    )
            activation_paths.update(
                Path(item["path"])
                for item in result.get("language_guidance", {}).get("updated_paths", [])
                if isinstance(item, dict) and isinstance(item.get("path"), str)
            )
            activate_staged_repository(staging_repo, repo, activation_paths)
            prune_empty_activated_skill_removals(repo, result)
            prune_empty_unselected_skill_projections(
                repo, platforms or set(DEFAULT_DOGFOOD_PLATFORMS)
            )
            activated_runtime = ensure_managed_python_runtime(repo, guru_root, activate=True, python=python, **({"checkout_local": True} if checkout_local else {}))
            if activated_runtime.get("runtime_identity") != python_runtime.get("runtime_identity"):
                raise_managed_runtime_error(str(python_runtime.get("runtime_identity") or "") or None)
        else:
            materialize_staged_conflict_sidecars(staging_repo, repo, result)
        return result


def _install_assets_in_place(
    src: Path,
    dst: Path,
    repo: Path,
    platforms: set[str] | None = None,
    *,
    source_validation: dict[str, Any],
    upstream_ownership_validation: dict[str, Any],
    managed_python: Path,
    text_attributes: dict[str, str] | None = None,
    migration_preserved_paths: set[str] | None = None,
    legacy_codex_hashes: dict[str, str] | None = None,
    tools_only: bool = False,
) -> dict[str, Any]:
    guru_root = guru_root_from_script()
    previous_manifest = load_previous_installed_manifest(dst)
    dst.mkdir(parents=True, exist_ok=True)

    legacy_removals, legacy_conflicts, legacy_sidecars = remove_legacy_managed_assets(
        repo, dst, previous_manifest
    )
    installed: list[str] = []
    unchanged: list[str] = []
    new_copies: list[str] = []
    replaced_overlays: list[str] = []
    updated_managed: list[str] = []
    managed_backups: list[str] = []
    managed_spec_conflicts: list[dict[str, str]] = []
    managed_spec_sidecars: list[str] = []
    managed_asset_hashes: dict[str, str] = {}
    for source_relative, target_relative in MANAGED_SPEC_PATHS + MANAGED_SOURCE_PATHS:
        result = copy_managed_spec(
            guru_root / source_relative,
            repo / target_relative,
            repo,
            previous_manifest,
        )
        rel_path = Path(result["path"]).relative_to(repo).as_posix()
        if result["action"] == "installed":
            installed.append(rel_path)
            managed_asset_hashes[rel_path] = hashlib.sha256((repo / target_relative).read_bytes()).hexdigest()
        elif result["action"] == "unchanged":
            unchanged.append(rel_path)
            managed_asset_hashes[rel_path] = hashlib.sha256((repo / target_relative).read_bytes()).hexdigest()
        elif result["action"] == "updated_managed":
            updated_managed.append(rel_path)
            managed_asset_hashes[rel_path] = hashlib.sha256((repo / target_relative).read_bytes()).hexdigest()
            backup = result.get("backup")
            if backup:
                managed_backups.append(Path(backup).relative_to(repo).as_posix())
        elif result["action"] == "conflict":
            sidecar = Path(result["sidecar"]).relative_to(repo).as_posix()
            new_copies.append(sidecar)
            managed_spec_sidecars.append(sidecar)
            managed_spec_conflicts.append({
                "path": rel_path,
                "reason": "unknown_local_spec_edit",
                "sidecar": sidecar,
            })
    from migration_companion_assets import install_companions, collect_companion_results, ensure_companion_modes

    preserved = migration_preserved_paths or set()
    companion_results = install_companions(
        src, dst, repo, MANAGED_ASSET_PATHS, previous_manifest, preserved, copy_managed, copy_managed_spec,
    )
    collect_companion_results(
        repo, companion_results, installed, unchanged, updated_managed,
        managed_backups, new_copies, managed_spec_sidecars, managed_spec_conflicts,
    )

    target_config = dst / "config.yml"
    if not target_config.exists():
        target_config.write_bytes(canonical_bytes(src / MANAGED_CONFIG))
        installed.append(target_config.relative_to(repo).as_posix())

    ensure_companion_modes(dst, repo, MANAGED_ASSET_PATHS, preserved, companion_results, ensure_executable)

    selected = platforms or set(DEFAULT_DOGFOOD_PLATFORMS)
    skill_packages = install_skill_packages(repo, guru_root, dst, selected, previous_manifest, legacy_codex_hashes=legacy_codex_hashes)
    skill_packages["conflicts"].extend(managed_spec_conflicts)
    skill_packages["sidecars"] = sorted(set(skill_packages["sidecars"] + managed_spec_sidecars))
    skill_packages["removals"].extend(legacy_removals)
    skill_packages["conflicts"].extend(legacy_conflicts)
    skill_packages["sidecars"] = sorted(set(
        skill_packages["sidecars"] + legacy_sidecars
    ))
    if skill_packages["conflicts"] or skill_packages["sidecars"]:
        skill_packages["status"] = "conflict"
    overlays = install_overlays(repo, guru_root, selected, previous_manifest)
    installed.extend(overlays["installed"])
    unchanged.extend(overlays["unchanged"])
    new_copies.extend(overlays["new_copies"])
    replaced_overlays.extend(overlays["replaced_overlays"])
    updated_managed.extend(overlays["updated_managed"])
    managed_backups.extend(overlays["managed_backups"])
    agents_principles = ensure_agents_ai_first_principles(repo)
    codex_dispatch = ensure_codex_dispatch_mode(repo)
    runtime_gitignore = ensure_runtime_gitignore(repo)
    language_guidance = normalize_business_doc_language_guidance(repo, tools_only=tools_only)

    result = {
        "installed": installed,
        "unchanged": unchanged,
        "new_copies": new_copies,
        "replaced_overlays": replaced_overlays,
        "updated_managed": updated_managed,
        "managed_backups": managed_backups,
        "managed_asset_hashes": managed_asset_hashes,
        "agents_principles": agents_principles,
        "text_attributes": text_attributes,
        "codex_dispatch": codex_dispatch,
        "runtime_gitignore": runtime_gitignore,
        "language_guidance": language_guidance,
        "platforms": sorted(selected),
        "skill_packages": skill_packages,
        "overlays": overlays,
        "skill_source_validation": source_validation,
        "upstream_ownership_validation": upstream_ownership_validation,
    }
    manifest = load_extension_manifest(guru_root)
    source = source_provenance(guru_root)
    installed_manifest = build_installed_extension_manifest(manifest, source, result)
    installed_manifest = retain_previous_manifest_for_noop(
        previous_manifest,
        installed_manifest,
        result,
    )
    write_installed_extension_manifest(dst, installed_manifest)
    rel_extension = (dst / "extension.json").relative_to(repo).as_posix()
    result["extension_manifest"] = rel_extension
    result["guru_team_extension"] = extension_summary(manifest, source)
    result["skill_installed_validation"] = run_skill_package_validator(
        repo,
        guru_root,
        "installed",
        managed_python,
    )
    return result


def install_overlays(
    repo: Path,
    guru_root: Path,
    platforms: set[str],
    previous_manifest: dict[str, Any] | None,
) -> dict[str, Any]:
    overlay_root = guru_root / "trellis/presets/guru-team/overlays"
    installed: list[str] = []
    unchanged: list[str] = []
    new_copies: list[str] = []
    replaced_overlays: list[str] = []
    updated_managed: list[str] = []
    managed_backups: list[str] = []
    if not overlay_root.is_dir():
        raise SystemExit("Canonical Guru Team overlay root is missing.")

    canonical_sources = sorted(
        path
        for path in overlay_root.rglob("*")
        if path.is_file()
        and not path.is_symlink()
        and "__pycache__" not in path.relative_to(overlay_root).parts
        and path.suffix not in {".pyc", ".pyo"}
    )
    canonical_by_path = {
        source.relative_to(overlay_root).as_posix(): source
        for source in canonical_sources
    }
    expected_paths = {
        path.as_posix() for path in GURU_OVERLAY_ENTRY_PATHS.values()
    }
    if set(canonical_by_path) != expected_paths:
        raise SystemExit(
            "Canonical Guru Team overlay inventory must match the pinned platform descriptors."
        )
    canonical_hashes = {
        relative: hashlib.sha256(source.read_bytes()).hexdigest()
        for relative, source in canonical_by_path.items()
    }
    (
        previous_hashes,
        previous_paths,
        provenance_valid,
        recoverable_sidecars,
    ) = previous_overlay_hashes(previous_manifest, canonical_hashes)

    pending_recovery_sidecars: list[str] = []
    if provenance_valid:
        for sidecar_text in sorted(recoverable_sidecars):
            sidecar = Path(os.path.abspath(repo)) / Path(sidecar_text)
            checked_relative, sidecar_stat, sidecar_error = lstat_repo_path(repo, sidecar)
            if (
                sidecar_error
                or checked_relative.as_posix() != sidecar_text
                or (sidecar_stat is not None and not stat.S_ISREG(sidecar_stat.st_mode))
            ):
                provenance_valid = False
                pending_recovery_sidecars = []
                break
            if sidecar_stat is not None:
                pending_recovery_sidecars.append(sidecar_text)

    records: list[dict[str, Any]] = []
    removals: list[dict[str, Any]] = []
    conflicts: list[dict[str, Any]] = []
    sidecars: list[str] = list(pending_recovery_sidecars)
    managed_backups.extend(pending_recovery_sidecars)
    if not provenance_valid:
        conflicts.append(
            skill_conflict(
                ".trellis/guru-team/extension.json",
                "invalid_previous_overlay_provenance",
            )
        )

    desired_paths = {
        relative
        for relative in canonical_by_path
        if overlay_selected(Path(relative), platforms)
    }
    recovered_sidecars: set[str] = set()
    for sidecar_text in pending_recovery_sidecars:
        target_text = sidecar_text[:-4]
        source = canonical_by_path.get(target_text)
        target = repo / target_text
        sidecar = repo / sidecar_text
        if (
            target_text in desired_paths
            and source is not None
            and target.is_file()
            and not target.is_symlink()
            and sidecar.is_file()
            and not sidecar.is_symlink()
            and target.read_bytes() == source.read_bytes()
        ):
            sidecar.unlink()
            recovered_sidecars.add(sidecar_text)
    sidecars = [path for path in sidecars if path not in recovered_sidecars]
    managed_backups = [path for path in managed_backups if path not in recovered_sidecars]
    for relative in sorted(desired_paths):
        source = canonical_by_path[relative]
        relative = source.relative_to(overlay_root)
        target = repo / relative
        result = copy_provenance_managed(
            source,
            target,
            repo,
            previous_hashes,
            provenance_valid,
        )
        rel_path = str(result["path"])
        if result["action"] == "conflict":
            sidecar = result.get("sidecar")
            conflicts.append(
                skill_conflict(
                    rel_path,
                    str(result.get("reason") or "overlay_install_conflict"),
                    sidecar=str(sidecar) if sidecar else None,
                    previous_managed_sha256=result.get("previous_managed_sha256"),
                )
            )
            if sidecar:
                sidecars.append(str(sidecar))
                if str(sidecar).endswith(".new"):
                    new_copies.append(str(sidecar))
            continue

        record = {
            "path": rel_path,
            "source": source.relative_to(guru_root).as_posix(),
            "sha256": result["sha256"],
            "executable": result["executable"],
            "action": result["action"],
        }
        records.append(record)
        if result["action"] == "installed":
            installed.append(rel_path)
        elif result["action"] == "unchanged":
            unchanged.append(rel_path)
        elif result["action"] == "updated_managed":
            updated_managed.append(rel_path)
        if result.get("sidecar"):
            sidecar = str(result["sidecar"])
            sidecars.append(sidecar)
            managed_backups.append(sidecar)

    for stale_path in sorted(previous_paths - desired_paths):
        removal, conflict, sidecar = remove_stale_overlay_path(
            repo,
            stale_path,
            previous_hashes,
            provenance_valid,
            canonical_hashes,
        )
        if removal:
            removals.append(removal)
        if conflict:
            conflicts.append(conflict)
        if sidecar:
            sidecars.append(sidecar)
            new_copies.append(sidecar)

    status = "ok" if provenance_valid and not conflicts and not sidecars else "conflict"
    return {
        "schema_version": GURU_OVERLAY_SCHEMA_VERSION,
        "status": status,
        "selected_platforms": sorted(platforms),
        "files": records,
        "removals": removals,
        "conflicts": conflicts,
        "sidecars": sorted(set(sidecars)),
        "installed": installed,
        "unchanged": unchanged,
        "new_copies": new_copies,
        "replaced_overlays": replaced_overlays,
        "updated_managed": updated_managed,
        "managed_backups": managed_backups,
    }


def main() -> int:
    guru_root = guru_root_from_script()
    manifest = load_extension_manifest(guru_root)
    supported_platforms, default_platforms = platform_capability_sets(manifest)
    parser = argparse.ArgumentParser(description="Apply Guru team Trellis preset")
    parser.add_argument("--repo", help="Target repository root. Defaults to current directory.")
    parser.add_argument("--python", default=None, help="Interpreter command or path; defaults to current PATH python3. Explicit selection never falls back.")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--version", action="store_true", help="Print the Guru Team extension version from the canonical manifest and exit.")
    parser.add_argument(
        "--platform",
        action="append",
        choices=supported_platforms,
        help=("Platform projection to install. Repeat to select multiple platforms. "
              f"Defaults to {' + '.join(default_platforms)}."),
    )
    args = parser.parse_args()

    if args.version:
        print(str(manifest["version"]))
        return 0

    repo = repo_root_from_args(args.repo)
    platforms = selected_platforms(
        args.platform,
        supported_platforms,
        default_platforms,
    )
    src = guru_root / "trellis/workflows/guru-team"
    dst = repo / ".trellis/guru-team"
    result = install_assets(src, dst, repo, platforms, python=args.python)

    payload: dict[str, Any] = {
        "status": (
            "ok"
            if result["skill_packages"]["status"] == "ok"
            and result["overlays"]["status"] == "ok"
            and result["skill_installed_validation"].get("returncode") == 0
            else "conflict"
        ),
        "repo": str(repo),
        "platforms": result["platforms"],
        "installed": result["installed"],
        "unchanged": result["unchanged"],
        "new_copies": result["new_copies"],
        "replaced_overlays": result["replaced_overlays"],
        "updated_managed": result["updated_managed"],
        "managed_backups": result["managed_backups"],
        "managed_transaction": result["managed_transaction"],
        "agents_principles": result["agents_principles"],
        "text_attributes": result["text_attributes"],
        "codex_dispatch": result["codex_dispatch"],
        "runtime_gitignore": result["runtime_gitignore"],
        "language_guidance": result["language_guidance"],
        "extension_manifest": result["extension_manifest"],
        "guru_team_extension": result["guru_team_extension"],
        "skill_packages": result["skill_packages"],
        "overlays": result["overlays"],
        "skill_source_validation": result["skill_source_validation"],
        "upstream_ownership_validation": result["upstream_ownership_validation"],
        "skill_installed_validation": result["skill_installed_validation"],
        "skill_activation_validation": result["skill_activation_validation"],
        "python_runtime": result["python_runtime"],
        "config": ".trellis/guru-team/config.yml",
        "workflow_marketplace": WORKFLOW_MARKETPLACE,
        "public_workflow_marketplace": WORKFLOW_MARKETPLACE,
        "workflow_template": WORKFLOW_TEMPLATE,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if (
        result["skill_packages"]["status"] != "ok"
        or result["overlays"]["status"] != "ok"
        or result["skill_installed_validation"].get("returncode") != 0
    ):
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
