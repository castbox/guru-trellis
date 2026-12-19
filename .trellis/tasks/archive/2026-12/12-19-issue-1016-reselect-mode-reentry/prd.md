# Task 需求说明：修复 #1013 合入复审问题（Issue #1016）

- **来源 Issue**：`castbox/guru-trellis#1016`（`exact_source`，`Refs #1013`、`Refs #1010`）
- **基线提交**：`main` @ `3c8340a07dfd98b16d9bd42253dc3b41d5b8cf35`
- **交付切片规划**：单次完整闭环交付 `D1`（4 份 canonical 合同 + 2 组回归测试 + 受管投影同步）。

## 1. 问题与目标

PR #1014 为阻止 `guru-create-issue:created` 重入模式选择器，将 `guru-select-workflow-mode` 的入口限制为“无任何已建立 workflow exit（`no already-established workflow exit`）”，并在 `guru-select-workflow-mode/references/contract.md` 声明 `Lanes 1–4 and established workflow exits remain strictly outside this entry`，同时在 `test_contract.py` 固化了该断言。

该限制过宽，与 `guru-execute-task-free-change:reselect_mode` 的合法重入合同冲突：当自动选择 `task_free` 的执行发现范围或风险扩大时，执行方停止剩余写入并返回 `reselect_mode`，其唯一声明消费者（`guru-execute-task-free-change/interface.json`、`routing.md` L66、`guru-select-workflow-mode/SKILL.md` L106–107）是 `guru-select-workflow-mode`。

**核心目标**：清晰分离**初始无 Task 请求的 Gate 五路径分类**与**已产出 typed exit 的消费**——初始无 Task 请求按 Gate 五路径分类，已产出的 typed exit 始终直接交给其唯一声明消费者。

## 2. 完整路由分支要求

| 场景 | 正确行为 |
| --- | --- |
| 全新路径⑤仓库变更请求（无活跃 Task、无仍有效模式选择） | 调用 `guru-select-workflow-mode` |
| 已存在仍有效的模式选择 | 复用既有选择 |
| 建单并开工，产出 `guru-create-issue:created` | 直接交唯一消费者 `guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake`，不进入模式选择器 |
| 仅建单且局部调查无法界定范围 | 由 `guru-create-issue` 直接升级原调查链（`Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue`），不调用模式选择器 |
| 自动 `task_free` 执行中范围或风险扩大，产出 `guru-execute-task-free-change:reselect_mode` | 直接交唯一消费者 `guru-select-workflow-mode` 重新判断交付模式 |
| 显式 `task_free` 执行中范围或风险扩大，产出 `guru-execute-task-free-change:explicit_choice_required` | 留在 `guru-execute-task-free-change` 处理显式用户选择 |
| 已有相关活跃 Task | 进入原生命周期 |

## 3. 修改与验收标准（AC-01 ~ AC-04）

- **AC-01**：以下 4 份 canonical 合同明确分离初始无 Task 请求 Gate 分类与已产出 typed exit 消费，不再出现排除全部 `established workflow exit` 的过宽限制，保留 `guru-create-issue:created` 不重入和仅建单升级不入选择器，并明确允许 `guru-execute-task-free-change:reselect_mode` 合法重入 `guru-select-workflow-mode`：
  - `trellis/workflows/guru-team/workflow.md`
  - `trellis/presets/guru-team/spec/workflow/workflow-contract.md`
  - `trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md`
  - `trellis/skills/guru-team/packages/guru-select-workflow-mode/references/contract.md`
- **AC-02**：`trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_contract.py` 移除过宽排除断言，改为正向验证初始 Gate 分类与 typed-exit 消费分离（显式覆盖 `reselect_mode` 合法重入、`created` 走 `guru-sync-base`、`explicit_choice_required` 留执行方）；`trellis/skills/guru-team/tests/test_no_task_breadcrumb.py` 保持与更新后 `workflow.md` Phase Index 一致，并继续按 4 平台实际消费字段覆盖五路径分流。
- **AC-03**：经 `guru-upgrade-tools` 完成本仓库 dogfood 与 4 平台（Antigravity / Claude / Codex / Cursor）受管投影同步，`check-dogfood-overlay-drift.sh`、源码与已安装 `check-skill-packages.sh` 均通过。
- **AC-04**：不新增 Skill、Schema、DTO、状态字段或判断脚本；不引入九类负向防御设计；定向验证测试全绿。

## 4. 明确非目标与验证边界

- 不回改已归档的 #1013 历史任务文档；本次与后续 D1 规划严格按 `ARCH-GOV-008` 排列步骤（工程验证在提交前知识集成之前）。
- 已核实 `docs/requirements/current/` 与 `trellis/presets/guru-team/overlays/` 不包含过宽排除条款，本次选择 `no_docs_update_needed`，不修改 RDT 现行需求文档或 overlay 模板。
- 本次属局部合同与测试修正，执行定向测试、漂移与 Skill 包验证，不执行全平台 Throwaway 安装矩阵。
