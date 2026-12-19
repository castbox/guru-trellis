# D1：修复 #1010 合入复审问题（建单路由冲突、五路径 Hook 与运维顺序测试、现行需求 SSOT）需求

## 1. 整体来源与术语

- 整体 `accepted_scope`：`.trellis/tasks/12-19-issue-1013-followup-routing-tests/prd.md`（`sha256:0f282b2f5b6e3de7c979fb4a2fc3dc7a61c3ad320d5714b0ce74943aed74ec07`）
- 当前 `delivery_key`：`{"task_id": "issue-1013-followup-routing-tests", "lifecycle_generation": 0, "delivery_id": "fbef0a08-b652-4af7-810b-390f51451d41"}`
- 当前 `planning_root`：`deliveries/fbef0a08-b652-4af7-810b-390f51451d41`，`anchors`：`AC-01`、`AC-02`、`AC-03`、`AC-04`

| 来源 | Locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| `SRC-01` | `https://github.com/castbox/guru-trellis/issues/1013` | 全文及评论 `IC_kwDOTMYmk88AAAAB1Pt9cA` | 要求（Direct Source） | 本批 4 项修复要求与验收边界 |
| `SRC-02` | `trellis/workflows/guru-team/references/routing.md` | `guru-issue-intake-base-router`（L1207–1224） | 约定设计约束 | 建单并开工保留 `created -> Sync -> existing_issue_intake` |
| `SRC-03` | `trellis/skills/guru-team/packages/guru-create-issue/interface.json` & `SKILL.md` | `external_exits.created`（L181–188）、`issue_creation_direct`（L55–61） | 约定设计约束 | 保留 `created -> guru-sync-base` 与仅建单升级完整 Intake |
| `SRC-04` | `.cursor/hooks/session-start.py` | L1065–1071 | 事实证据 | Cursor 消费顶层 `additional_context` |
| `SRC-05` | `docs/requirements/current/local-fix-intake.md` | `R819-04 / BEH819-BOUNDARY`（L57–63） | 现行 RDT SSOT | P3-01 对齐目标 |

## 2. 整体与本批目标、非目标

本批为全量单切片（Full Delivery），一次性覆盖整体 Task PRD 的全部 4 项要求（`AC-01`–`AC-04`），无拆分排除项：
- **目标**：消除建单与模式选择器的两处路由冲突（P2-01）、补齐真实 Hook 测试对 Cursor `additional_context` 与全部 5 路径的覆盖（P2-02）、经 RDT SSOT 同步更新 `docs/requirements/current/local-fix-intake.md` L61（P3-01）、对齐 `test_manual_git_fallback_contract.py` 入口导航与路径 ③ 顺序/写前确认断言（P3-02），并通过 `guru-upgrade-tools` 完成受管 dogfood 投影零漂移同步。
- **非目标**：不新增任何 `guru-*` Skill、typed exit、JSON Schema/DTO、脚本或文本扫描器；不修改上游 Trellis hook；不修改无关的既有基线历史统计断言。

## 3. 本批起点、前序结果、依赖与剩余责任

- **起点**：`main@292b8fce3b7d96c2f11c11b638066c33d57df1ec`（已包含 `#1010` 经 PR `#1011`/`#1012` 合入的完整内容）；无前序 Delivery。
- **依赖**：`guru-upgrade-tools`（`local_candidate` 针对本地上游 `Trellis/packages/cli`）用于受管 dogfood 同步；`guru-maintain-requirements-design-test-ssot` 用于 `docs/requirements/current/local-fix-intake.md` 同步。
- **剩余责任与 Completion 条件**：本批合并后无剩余代码切片；整项 Task Completion 需确认 `AC-01`–`AC-04` 及 `V-01`–`V-05` 全部满足且 PR 合入 `main`。

## 4. 本批调用方、场景与流程

- **SC-01（建单并开工）**：调用方在路径 ④ 完成 `guru-create-issue`（`issue_creation_direct`）建单与评论回读 → 产出 `created` → 直接交由 `guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake`，不重新进入 `guru-select-workflow-mode`。
- **SC-02（仅建单需完整调查）**：调用方在路径 ④ 局部调查无法定界 → 由 `guru-create-issue` 直接进入原有 `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue`，不调用 `guru-select-workflow-mode`。
- **SC-03（全新路径 ⑤ 仓库变更）**：调用方在无活跃 Task、无既有流程出口（非 `created` 后续）且无有效既有模式选择结果时，进入路径 ⑤ 调用 `guru-select-workflow-mode`。
- **SC-04（四平台真实 Hook 回归）**：执行 `.claude`/`.codex`/`.cursor`/`.agents` 真实 Hook；Cursor 读取顶层 `additional_context`，四平台均核对 Lane 1–Lane 5 各自职责与全新 Lane 5 模式选择条件。
- **SC-05（现行需求 SSOT 查阅）**：读取 `docs/requirements/current/local-fix-intake.md` L61，明确“已明确进入完整 Intake 的无 Issue 需求讨论与草稿编写”走标准调查/Clarify，未决定变更的探索/排障/方案对比/普通问答走路径 ①，合法 `standalone_request` / `no_issue` 正式交付保持不变。
- **SC-06（手动 Git 与外部运维测试）**：分别校验 `[workflow-state:no_task]` 的简短导航、`No-Task entry` 的 `missing context is not proof of no task`，以及路径 ③ 四步安全边界的严格顺序与写前确认正文。

## 5. 完整行为、条件与约束

1. **R1013-01（P2-01）**：同步更新 `trellis/workflows/guru-team/workflow.md`（`Guru Team Gate` Lane 4 & Lane 5、`Phase Index`、`[workflow-state:no_task]`、`0.5` L265–271 & L335–341）、`trellis/presets/guru-team/spec/workflow/workflow-contract.md`（L456–465 & L530–539）、`trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md` 及 `references/contract.md`。限定模式选择器仅服务于**全新**路径 ⑤（无活跃 Task、无既有流程出口如 `guru-create-issue:created`、无仍有效的既有模式选择结果）；显式写出建单并开工走 `created -> Sync -> existing_issue_intake`、仅建单升级完整调查直接走 `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> Create Issue`。来源约束处置见本批 `design.md` 第 3 节。
2. **R1013-02（P2-02）**：更新 `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`，`extract_context(output, platform)` 按平台解析消费字段（`cursor` 读顶层 `additional_context`，`agents` 读 `injectSteps[0].systemMessage.systemMessage`，`claude`/`codex` 读 `hookSpecificOutput.additionalContext`）；在 `SessionStart` 测试中对四平台断言全部 5 条路径（Lane 1–Lane 5）及仅全新 Lane 5 调用 `guru-select-workflow-mode`。
3. **R1013-03（P3-01）**：经 `guru-maintain-requirements-design-test-ssot` 更新 `docs/requirements/current/local-fix-intake.md` L61，消除与路径 ① 的口径冲突，同时保留合法 `standalone_request` / `no_issue` 正式交付与 `created -> Sync -> 先行复核`。
4. **R1013-04（P3-02）**：更新 `trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py`：
   - 对齐 `test_direct_consumers_reference_one_global_owner`：在 `[workflow-state:no_task]` 校验路径 ③ / Manual Git/GitHub 简短导航，在 `No-Task entry` 校验 `missing context is not proof of no task`（不改动 L109 既有基线与 `test_current_delivery_public_inventory_is_complete` 旧统计）；
   - 加强 `test_independent_external_ops_boundary_enforces_rules_and_delegates_git`：校验四步安全边界（Read-only inspection → Exact preview → Dialogue-local confirmation 写前确认正文与不持久化授权 → Execution and live readback 仅执行已确认操作与实时回读）的严格先后顺序，以及脱敏、不隐式串行、不宣称生命周期 gate pass 与 `#manual-gitgithub-operations` 委派。

## 6. 本批验收、验证方式与未决项

- `AC-01` / `V-02`：`guru-select-workflow-mode` `test_runtime.py` + `test_contract.py`（含建单并开工与仅建单升级完整调查边界断言）通过。
- `AC-02` / `V-01`：`test_no_task_breadcrumb.py` 4/4 通过（覆盖 Cursor `additional_context` 与全部 5 路径）。
- `AC-03` / `V-04`：`docs/requirements/current/local-fix-intake.md` 经 RDT SSOT 同步并与 `workflow.md` / `workflow-contract.md` 口径一致。
- `AC-04` / `V-03`：`test_manual_git_fallback_contract.py` 相关用例通过（导航/规则分离 + 四步顺序与写前确认正文）。
- `V-05`：`guru-upgrade-tools`、`check-dogfood-overlay-drift.sh`、`check-skill-packages.sh`（`source` + `installed`）、`test_active_task_continuation_integration.py`、`test_clear_technical_writing.py`、`git diff --check` 全部通过。
- **未决项**：无。

## 7. Canonical 引用与本轮差额

- **Requirements SSOT**：`docs/requirements/current/local-fix-intake.md`（`R819-04 / BEH819-BOUNDARY` L61）——存在真实口径差额（需按 P3-01 同步收窄）。
- **Design / Test / Workflow Canonical**：`trellis/workflows/guru-team/workflow.md`、`trellis/presets/guru-team/spec/workflow/workflow-contract.md`、`trellis/skills/guru-team/packages/guru-select-workflow-mode/{SKILL.md,references/contract.md,tests/test_contract.py}`、`trellis/skills/guru-team/tests/{test_no_task_breadcrumb.py,test_manual_git_fallback_contract.py}`——本轮差额如第 5 节。
- **Architecture Baseline**：`docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`——不涉及公共 Skill registry、`interface.json`、schema、typed exit、单写归属、ADR 或 GAP 变更，预期无架构基线影响（由独立 Architecture 审核确认）。
