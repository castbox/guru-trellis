# Delivery D1：双宿主 DAG 编排适配与启动阻塞解除 — 实施与验证计划

## 1. 输入与引用

- **整体范围**：`.trellis/tasks/12-13-965-dual-host-dag-orchestration/prd.md`（`accepted_scope`）
- **本批需求与设计**：本目录 `prd.md`、`design.md`（含第 3 节唯一来源设计处置矩阵）
- **实测回写基线**：`castbox/ai-chat-roleplay-backend@de239e4b9` 与 `fb91f7e25`
- **规范引用**：`.trellis/spec/workflow/clear-technical-writing.md`、`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`

## 2. 有依赖顺序的步骤与文件责任

1. **S1（更新 Canonical 共享编排 SSOT）**
   - 责任文件：`trellis/presets/guru-team/spec/workflow/issue-orchestration.md`
   - 改动行为：按 `design.md` 第 3 节回写双宿主声明、本地启动放行与远端副作用挂起边界、Antigravity 本地 Task 创建直发、Confirmation While Independent Work Remains 的 Antigravity 链接与定时监督、双宿主模型/执行模式解析、Preflight/环境就绪表、`Antigravity Host Adapter`（`ConversationService/CreateConversation`、`GetConversation`、`ListConversations`、沙箱重试、禁止 `invoke_subagent` 替代与禁止探测未文档化 RPC）、观测循环与安全收尾。
   - 完成观察：完整保留 Codex 现有条款及 `guru-orchestrate-issue-sequence` 兼容性。

2. **S2（更新 Canonical `guru-orchestrate-issue-dag` 包）**
   - 依赖：S1
   - 责任文件：
     - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/SKILL.md`
     - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/references/dag-contract.md`
     - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/interface.json`
     - `trellis/skills/guru-team/packages/guru-orchestrate-issue-dag/tests/forward-cases.md`（仅同步受启动放行策略影响的 E3 用例描述）
   - 改动行为：按 `design.md` 第 3 节更新双宿主描述、Preflight 外部硬前置部分挂起规则、DAG Observation 双宿主观测、多仓绑定字段、参数说明与 `interface.json` `description`/`entry_preconditions[0]`；确保 `SKILL.md` frontmatter 与 `interface.json` 字节一致。
   - 完成观察：`validate_interface_contract` 与 `validate_instruction_package` 通过。

3. **S3（更新定向包测试）**
   - 依赖：S2
   - 责任文件：`trellis/skills/guru-team/tests/test_instruction_only_packages.py`
   - 改动行为：核对既有 4 个测试并新增面向 `guru-orchestrate-issue-dag` 与 `issue-orchestration.md` 双宿主适配与启动放行合同的定向断言，验证 Codex/Sequence 兼容与 Interface 1.9 不变。

4. **S4（同步 Dogfood 副本与 `.agents/skills/` 投影）**
   - 依赖：S2
   - 责任文件：`.trellis/spec/workflow/issue-orchestration.md`、`.trellis/guru-team/skills/packages/guru-orchestrate-issue-dag/`、`.agents/skills/guru-orchestrate-issue-dag/`
   - 改动行为：通过仓库既有受管同步路径（优先调用 `apply.sh --repo .` 或受管安装同步逻辑，若因旧 Task 阻塞则按仓库受管规则精确同步受影响文件并核验）更新 dogfood 与 `.agents/skills/guru-orchestrate-issue-dag/`，确保与 canonical 字节一致且无 `.new`/`.bak` 残留。

5. **S5（提交前 Docs SSOT 整合）**
   - 依赖：S1–S4
   - 责任文件：`docs/requirements/current/issue-orchestration.md`、`docs/design/current/issue-orchestration.md`、`docs/test/current/issue-orchestration.md`
   - 改动行为：由原 RDT owner 在本地提交前更新双宿主适配与启动阻塞解除的现状差额并读回确认。

## 3. 验证入口、输入与预期观察

- **V1（Instruction-Only 包与双宿主契约测试）**：
  - 命令：`bash .trellis/guru-team/runtime/resolve-python.sh . .trellis/guru-team/runtime -m unittest trellis/skills/guru-team/tests/test_instruction_only_packages.py`
  - 预期观察：全部用例通过，证明 AC-1 与 AC-3。
- **V2（Dogfood 漂移与字节一致性检查）**：
  - 命令：`bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 及 `diff -u` 对比 canonical 与 dogfood/`.agents/skills/guru-orchestrate-issue-dag/`
  - 预期观察：返回 0 且 0 差异，证明 AC-2。
- **V3（受影响 Preset / 平台投影测试）**：
  - 命令：`bash .trellis/guru-team/runtime/resolve-python.sh . .trellis/guru-team/runtime -m unittest trellis/presets/guru-team/scripts/python/test_dogfood_platform_selection.py trellis/presets/guru-team/scripts/python/test_codex_shared_skill_migration.py`
  - 预期观察：全部通过，证明 AC-3 无回归。
- **未验证边界**：不执行完整多平台 Throwaway installer 矩阵；不执行真实跨仓 Antigravity Live 编排端到端回放。

## 4. 停止条件与适用回退点

- 若 `validate_instruction_package` 或 `check-dogfood-overlay-drift.sh` 失败，停止并定位具体契约或投影漂移，不绕过门禁。
- 若发现需要修改 `skill-interface-1.9.schema.json` 或改变 `guru-orchestrate-issue-sequence` 合同，停止并回到 Clarify，不擅自扩张范围。
- 本批无数据迁移或外部发布副作用，本地工作区可直接用 `git checkout -- <path>` 回退单文件改动。

## 5. Delivery Policy（唯一）

- **Policy**：`full`
- **说明**：本 Delivery D1 全量覆盖 Issue #965 全部 accepted scope（AC-1、AC-2、AC-3），无延期到后续 Delivery 的功能或临时限制。D1 完成独立 Branch Review、PR 合并及 Task Completion 审查后，整体 Task 闭环。

## 6. Docs SSOT Plan（唯一）

- **Strategy**：`delta_update_before_commit`
- **命中 Canonical 引用与差额**：
  - `docs/requirements/current/issue-orchestration.md`：补充双宿主（Codex / Antigravity）支持、模型/模式参数放行与 Preflight 部分挂起/本地启动放行要求。
  - `docs/design/current/issue-orchestration.md`：补充 Antigravity `ConversationService` 独立顶层会话适配器、观测循环与安全收尾设计。
  - `docs/test/current/issue-orchestration.md`：补充双宿主契约与包测试覆盖范围及未验证边界说明。
  - Architecture Baseline：`no_architecture_impact`，不产生 Architecture contribution 或 ADR 变更。
- **原 Writer 与晋升时点**：在 Phase 2 实施与工程检查完成后、Phase 3 本地 `TaskCommit` 前，由原 RDT owner 写入并读回；随本次提交进入独立 `guru-review-branch` 完整审核。
