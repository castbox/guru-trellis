# D1 需求与交付切片说明（Issue #1016）

- **Task**：`issue-1016-reselect-mode-reentry`（`castbox/guru-trellis#1016`，`Refs #1013`、`Refs #1010`）
- **Delivery**：`7024a143-48e2-4be8-a83b-44b641fb9833`（唯一闭环切片 D1，覆盖全部 AC-01 ~ AC-04）
- **基线**：`main` @ `3c8340a07dfd98b16d9bd42253dc3b41d5b8cf35`

## 1. D1 交付边界

本次 D1 解决 #1013 合入复审发现的 P2 路由冲突：将“初始无 Task 请求的 Guru Team Gate 五路径分类”与“已产出 typed exit 直接交给其唯一声明消费者”清晰分离，消除排除全部 `established workflow exit` 导致的 `guru-execute-task-free-change:reselect_mode` 合法重入阻断，同时完整保留 `guru-create-issue:created` 不重入与仅建单升级不入选择器的既有规则。

### 具体修改范围

1. **4 份 canonical 合同**：
   - `trellis/workflows/guru-team/workflow.md`（Gate 路径⑤ L186–196、Phase Index 无 Task 路由行 L416）
   - `trellis/presets/guru-team/spec/workflow/workflow-contract.md`（L535–542）
   - `trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md`（L19–45，与 L106–107 对齐）
   - `trellis/skills/guru-team/packages/guru-select-workflow-mode/references/contract.md`（L7–25）
2. **2 组回归测试**：
   - `trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_contract.py`：移除过宽排除全部 `established workflow exit` 的断言；新增正向验证：初始无 Task 请求按 Gate 五路径分类、已产出 typed exit 直走唯一声明消费者（`guru-create-issue:created` 走 `guru-sync-base -> existing_issue_intake`、`guru-execute-task-free-change:reselect_mode` 合法重入 `guru-select-workflow-mode`、`explicit_choice_required` 留执行方）。
   - `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`：对齐更新后的 `workflow.md` Phase Index 路由文案，保留 4 平台真实消费字段与五路径完整覆盖断言。
3. **受管投影同步**：
   - 通过 `guru-upgrade-tools`（`local_candidate`）同步 dogfood 与 4 平台（Antigravity / Claude / Codex / Cursor）受管副本。

## 2. 验收标准映射

- **AC-01**：4 份 canonical 合同分离初始 Gate 分类与已产出 typed exit 消费，允许 `reselect_mode` 重入，保留 `created` 不重入与仅建单升级直走原调查链。
- **AC-02**：`guru-select-workflow-mode/tests/test_contract.py` 与 `test_no_task_breadcrumb.py` 准确覆盖全部 7 类分支与 4 平台真实消费字段，不再固化过宽排除措辞。
- **AC-03**：`guru-upgrade-tools` 同步完成且 `check-dogfood-overlay-drift.sh`、源码与已安装 `check-skill-packages.sh` 均通过。
- **AC-04**：零新增 Skill/Schema/DTO/状态/脚本，零负向防御设计，全部定向测试通过。

## 3. RDT 与架构边界判定

- **RDT SSOT**：经核实 `docs/requirements/current/` 不含过宽排除条款，本次 D1 选择 `no_docs_update_needed`。
- **Architecture Baseline**：本次不改变 Skill 公共边界、Schema、DTO、架构分层或治理规则，仅修复既有 `reselect_mode -> guru-select-workflow-mode` 路由声明与入口措辞的局部冲突，预期为 `no_architecture_impact`（交独立 Architecture 评审核验）。
