"""Declarative managed-spec, shared-schema, legacy-hash, and block inventories for the Guru Team preset."""

from __future__ import annotations

from pathlib import Path


LEGACY_OVERLAY_ENTRY_PATHS = frozenset({
    ".agent/workflows/guru-finish-work.md",
})
LEGACY_OVERLAY_PREFIXES = (
    Path(".agent"),
)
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
- **清晰技术写作**：首次生成工程类实质文本（工程说明、需求/设计/测试文档、代码改动解释与注释、审查报告、Issue、PR、任务产物与技术方案等）前，完整读取 `.trellis/spec/workflow/clear-technical-writing.md` 并在原职责范围内执行；纯事务性短问答、简单事实查询与非研发通用短回复免除首轮强制读盘。适用于产生上述工程类输出的无 Task、正式 Task、task-free、独立外部/Git/GitHub 操作、恢复会话和子 Agent；同会话内已有完整未截断正文时直接复用。读取成功前只输出短句进度或具体缺失诊断，说明当前动作或缺失项，不作未经验证的结论。文件缺失或读取失败时暂停受影响正文；恢复后完整读取并继续原请求，不新增审批。子 Agent 不假设继承；完整且未截断的原生注入可直接使用，否则自行完整读取同一文件。
{AGENTS_AI_FIRST_END_MARKER}
"""
