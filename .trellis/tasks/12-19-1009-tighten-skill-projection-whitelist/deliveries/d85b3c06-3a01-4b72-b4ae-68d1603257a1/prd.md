# Delivery D1（全量）：收紧 preset 平台与运行时 Skill 投影白名单需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md`（由 `guru-clarify-requirements:task_scope_requirements_acceptance` 发布）
- **当前 Delivery 身份**：`task_id=issue-1009-skill-projection-whitelist`，`lifecycle_generation=0`，`delivery_id=d85b3c06-3a01-4b72-b4ae-68d1603257a1`，`delivery_profile=pull_request`
- **当前 `planning_root`**：`.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/deliveries/d85b3c06-3a01-4b72-b4ae-68d1603257a1`
- **当前 `scope_ref.anchors`**：`REQ-1`、`REQ-2`、`REQ-3`、`REQ-4`、`AC-1`、`AC-2`、`AC-3`、`AC-4`

| 稳定标识 | 可解析 locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| `SRC-TASK-PRD` | `.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md` | 全文（REQ-1..REQ-4、AC-1..AC-4） | 已接受整体需求 | 本批全量承接的 Task 需求权威 |
| `SRC-ISSUE-1009` | `https://github.com/castbox/guru-trellis/issues/1009` | 背景与问题、目标与范围、行为要求 1–4、验收与验证 | Direct Source / `design_constraint` | 原始需求与四项约定设计约束，具体落点在 D1 `design.md` 第 3 节唯一核对 |
| `SRC-ARCH-CONST` | `docs/architecture/00-foundation/design-constitution.md` | `guru-trellis-design-constitution-v1` | Architecture 权威 | 遵循最小必要复杂度、职责内聚与技术债务单向收敛 |
| `SRC-ARCH-CONTRACT` | `docs/architecture/06-governance/change-contract.md` | `guru-trellis-architecture-change-contract-v1` | Architecture 治理 | 本批候选评估、最终规划与提交后独立审查合同 |
| `SRC-RDT-CODEX` | `docs/requirements/current/codex-skill-distribution.md` | `R724-01`..`R724-06` | Repo 既有需求 | 约束 `.agents/skills/` 单一共享根与 `agents/openai.yaml` 保留 |

术语沿用根 `prd.md` 第 1 节定义（平台目录、运行时安装目录、离线评测资产）。

## 2. 整体与本批目标、非目标

本批为全量 Delivery D1（`full`），一次性闭环交付 Issue #1009 的全部四项要求，无拆片遗留：

1. **SSOT 平台白名单与安装态校验（REQ-1）**：将平台白名单投影规则与运行时包过滤规则唯一收口到 `trellis/skills/guru-team/runtime/installed.py`，由 `trellis/presets/guru-team/scripts/python/skill_file_projection.py` 直接复用；平台目录仅投影 `SKILL.md`、`references/**`、`templates/**`、`agents/**` 与 `interface.json` 声明的公共 `scripts/<wrapper>`；移除 3 个旧 `PLATFORM_PACKAGE_*` 特例清单并同步更新 `validate.py` 与过时单测。
2. **离线评测资产 source-only 减法与死分支清理（REQ-2）**：停止向业务仓分发 `packages/*/evals/`、`adapters/eval/**`、17 个 `skill-eval*.schema.json`、`runtime/eval_runner.py`、`discover-skill-evals.sh` 与 `run-skill-evals.sh`；删除脚本与 `eval_runner.py` 中的已安装模式回退死分支；在 `trellis/guru-team-extension.json` 标注 source-only 能力；收敛本仓验证脚本与测试为直接已安装运行时 smoke。
3. **41 个 Skill 文档权威路径统一（REQ-3）**：全量修正 canonical `SKILL.md` 与 `references/*.md` 中指向已移出平台目录资源的 Markdown 链接与反引号裸路径，按归属统一为 `.trellis/guru-team/skills/packages/<skill-id>/...` 或 `.trellis/guru-team/skills/consumers/...`，达到静态扫描零断链。
4. **已有仓库清理、受管 Spec 更新与本仓 dogfood 同步（REQ-4）**：沿用既有 `previous_manifest` 清理与本地修改冲突保护语义；更新规范文档并通过 `apply.sh --repo .` 同步 dogfood，确保无漂移并通过所有权与包校验。

本批保留根 `prd.md` 全部排除项：不改变 41 个 Skill ID/typed exits/业务 Schema/运行时 DTO 校验链路；不处理历史旧版本业务 Schema 清理、`.trellis/tasks/archive/` 迁移或 `SKILL_INTEGRATION_TEST_PATHS` 独立清理；不修改上游 Trellis 源码；不新增功能开关、兼容垫片或完整多平台 Throwaway 矩阵。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：本批为 Task 的首次交付（D1），尚无前序 Delivery。
- **开发基线（Development Base）**：`main`（同步基线提交 `40364cae77c470395903129b056552034e6fbea6`）。
- **当前起点与输入**：隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/12-19-1009-tighten-skill-projection-whitelist`，分支 `codex/1009-tighten-skill-projection-whitelist`，目标 PR 合并分支 `main`。
- **外部依赖**：无外部待交付依赖；本地已具备 Python 运行时、canonical 源码与测试工具链。
- **剩余责任与整体 Completion 关系**：本批为 `full` 交付，涵盖 Task 整体 `accepted_scope` 全部要求与 AC-1..AC-4；D1 合并并经 Completion 审核通过后，整个 Task 即满足 Completion 与 Issue #1009 Closure 条件，无后续 D2 遗留责任。

## 4. 本批调用方、场景与流程

本批完整承接根 `prd.md` 第 4 节的 4 个真实场景：

- **SC-1（新业务仓库安装）**：调用方通过 `apply.sh` 安装 preset → 安装器调用 `skill_file_projection.py`（复用 `runtime/installed.py` 纯规则函数）生成最小平台目录与不含 `tests/`/`evals/` 的运行时目录，并省略所有离线评测共享资产 → 安装态校验通过且平台公共 wrapper 可经 `launch.sh` 正常执行 DTO 校验。
- **SC-2（已有业务仓库升级清理）**：调用方在含匹配 `previous_manifest` 的旧仓库执行更新 → `apply_guru_team_trellis_preset.py` 沿用既有 `previous_manifest` 差集清理逻辑移除未改动的旧平台冗余文件、旧离线评测资产与遗留 `.agent/skills/` → 若旧冗余文件被用户手工修改，则安全保留该文件并报告冲突，其余未修改冗余文件正常清理。
- **SC-3（AI 跨平台读取与执行 Skill）**：AI 读取 `.agents/skills/`、`.claude/skills/` 或 `.cursor/skills/` 中的 `SKILL.md` / `references/*.md` → 所有 schema/example/consumer/interface 路径直接定位 `.trellis/guru-team/skills/packages/<id>/...` 或 `.trellis/guru-team/skills/consumers/...`，零断链；Codex 编排包保留 `agents/openai.yaml`。
- **SC-4（源码仓评测与本仓回归）**：源码仓运行 `discover-skill-evals.sh --mode source` 与 `run-skill-evals.sh --mode source`；兼容矩阵、Python 路由与运行时自检脚本在目标已安装仓仅执行直接运行时 smoke；本仓 dogfood 经 `apply.sh --repo .` 同步后通过漂移、所有权与单元测试校验。

## 5. 完整行为、条件与约束

1. **REQ-1 平台白名单与运行时过滤 SSOT**：
   - `trellis/skills/guru-team/runtime/installed.py` 导出单一权威规则函数（平台白名单过滤与运行时包过滤），`skill_file_projection.py` 直接导入复用，不保留第二份实现。
   - 平台白名单严格限定为：`SKILL.md`、`references/**`、`templates/**`、`agents/**` 及 `interface.json` 声明的公共 `scripts/<wrapper>`；显式排除 `schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json`、`commands.json`、`runtime/`、`tests/`、`errors/` 及非公共脚本。
   - 彻底移除 `PLATFORM_PACKAGE_REQUIRED_SCHEMA_PATHS`、`PLATFORM_PACKAGE_REQUIRED_PUBLIC_PATHS`、`PLATFORM_PACKAGE_PUBLIC_TEACHING_PATHS`；同步收紧 `validate.py` 的 `platform_root` 校验与白名单一致；删除或收敛过时的 `test_public_skill_examples.py`。
   - 约束：不因平台投影精简改变 `.trellis/guru-team/skills/packages/<id>/` 中的运行时必需资产（`runtime/`、`schemas/`、`examples/`、`consumers/`、`interface.json`、`commands.json`、`errors/`）。
2. **REQ-2 离线评测资产 source-only 减法与死分支清理**：
   - 运行时包过滤排除 `{"tests", "evals"}`；`installed.py` 对称校验已安装包不含 `evals/` 目录及文件（与 `#449` 禁止 `tests/` 一致）。
   - `apply_guru_team_trellis_preset.py`、`preset_managed_inventory.py` 与 `skill_runtime_inventory.py` 停止向业务仓分发 `adapters/eval/**`、17 个 `skill-eval*.schema.json`、`discover-skill-evals.sh`、`run-skill-evals.sh`、`runtime/eval_runner.py`。
   - `installed.py` 移除对已安装 `adapters` 的预期，并显式禁止业务仓残留 `skills/adapters/eval/` 与 `runtime/eval_runner.py`；`validate.py` 清晰分离源码仓完整内核清单（含 `eval_runner.py`）与业务仓已安装内核清单（不含 `eval_runner.py`）。
   - 删除 `discover-skill-evals.sh` 与 `run-skill-evals.sh` 中 `.trellis/guru-team` 已安装回退分支，删除 `eval_runner.py` 中 `--mode installed` 分支，在 `trellis/guru-team-extension.json` 标注 source-only 边界。
   - 更新 `verify_trellis_compatibility_matrix.py`（`_run_installed_smokes`）、`verify_throwaway_python_routing.py`、`verify-managed-python-runtime.sh`、`verify_installed_phase0_transcript.py` 与 `test_bytecode_hygiene.py`，解除对业务仓已安装 `evals/` 的耦合。
3. **REQ-3 Skill 文档路径统一**：
   - 全量改写 41 个 canonical Skill 包的 `SKILL.md` 与 `references/*.md` 中指向 `schemas/`、`examples/`、`consumers/`、`interface.json`、`commands.json` 等已移出平台目录资源的 Markdown 链接与反引号裸路径，包内统一改写为 `.trellis/guru-team/skills/packages/<skill-id>/...`，顶层共享统一改写为 `.trellis/guru-team/skills/consumers/...`。
   - 保留 `SKILL.md` 与 `references/*.md` 之间仍处于平台白名单内的合法相对引用（如 `[references/contract.md](references/contract.md)`、`[templates/...]`）。
4. **REQ-4 已有仓库清理、Spec 更新与 dogfood 同步**：
   - 沿用 `previous_manifest` 清理与本地修改冲突保护，不新增状态字段或清理机制。
   - 同步更新 `.trellis/spec/preset/installer.md`（本仓项目 Spec）、`trellis/presets/guru-team/spec/workflow/skill-package-contract.md` 与 `trellis/presets/guru-team/spec/workflow/companion-scripts.md` 中相关投影与 `evals/` 分发描述。
   - 执行 `trellis/presets/guru-team/scripts/bash/apply.sh --repo .` 同步 dogfood，确保无漂移。

来源约定设计（`SRC-ISSUE-1009-DESIGN`）的逐项处置与代码落点将在本批 `design.md` 第 3 节唯一维护。

## 6. 本批验收、验证方式与未决项

本批直接承接根 `prd.md` 第 7 节的全部 4 项验收标准（`AC-1`、`AC-2`、`AC-3`、`AC-4`）：

- `AC-1`：代表性干净临时仓库安装验证（白名单平台目录、无离线评测资产、`check-skill-packages.sh --mode installed --json` 通过、至少 1 个平台公共 wrapper DTO 校验正常）。
- `AC-2`：模拟已有仓库升级清理验证（无冲突全量自动移除旧平台冗余 `.json`/旧离线评测/遗留 `.agent/skills/` 且校验通过；1 处本地手工修改安全保留并报冲突、其余未改冗余移除）。
- `AC-3`：全量 41 个 Skill 的 `SKILL.md` 与 `references/*.md` 静态断链扫描（Markdown 链接与反引号裸路径均零断链且全部目标存在）。
- `AC-4`：源码仓 `discover-skill-evals.sh --mode source` / `run-skill-evals.sh --mode source` 定向抽样通过；本仓 `apply.sh --repo .`、`check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh`（source + installed）及受影响单元测试全绿。

实际未决项：无阻塞未决项。

## 7. Canonical 引用与本轮差额

| Authority 类别 | 命中 locator 与章节 | 本轮实际差额 / 影响判断 |
| --- | --- | --- |
| Requirement | `docs/requirements/current/codex-skill-distribution.md`（`R724-01`..`R724-06`） | **遵循且无冲突**：继续保留 `.agents/skills/` 共享根、`agents/openai.yaml` 及 `previous_manifest` 清理/冲突保护语义；平台投影集合按 Issue #1009 收窄为最小白名单，待评估是否需同步更新该文档或保留在受管 Spec 中。 |
| Design | `docs/design/current/codex-skill-distribution.md`（对应设计） | **遵循且无冲突**：沿用既有 `previous_manifest` 清理机制与平台发现根，不新增清理状态或兼容路径。 |
| Test | `docs/test/current/codex-skill-distribution.md`（对应测试边界） | **遵循且无冲突**：延续“1 个代表性 clean 安装 + 升级/冲突保护验证、不扩张全平台矩阵”的测试边界。 |
| Architecture | `docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`、`docs/architecture/01-current/system.md`、`docs/architecture/03-domains/ownership.md` | **纯减法与单一真值收敛**：将双份黑名单收敛至 `runtime/installed.py` 单一白名单并将离线 `evals/` 收归 source-only，不改变公共 Skill 协议、工作流阶段或任务生命周期状态机；具体架构影响等级交独立 Architecture `candidate_assessment` 判定。 |
| Managed & Repo Specs | `.trellis/spec/preset/installer.md`、`trellis/presets/guru-team/spec/workflow/skill-package-contract.md`、`trellis/presets/guru-team/spec/workflow/companion-scripts.md` | **需同步更新**：更新平台白名单投影定义、运行时 `evals/` 排除规则及 `discover-skill-evals` / `run-skill-evals` source-only 说明。 |
