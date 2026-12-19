# D1 设计方案：分离初始 Gate 分类与已产出 typed exit 消费（Issue #1016）

- **Task / Delivery**：`issue-1016-reselect-mode-reentry` / `7024a143-48e2-4be8-a83b-44b641fb9833`
- **基线提交**：`main` @ `3c8340a07dfd98b16d9bd42253dc3b41d5b8cf35`
- **Architecture 判定**：`no_architecture_impact`（基线 `guru-trellis-architecture`，设计宪法 `guru-trellis-design-constitution-v1`）
- **RDT SSOT 判定**：`no_docs_update_needed`（经核实 `docs/requirements/current/` 不含过宽排除条款）

## 1. 核心设计原则（零新增机制）

将“初始无 Task 请求的分类”与“已产出 typed exit 的消费”解耦为两条互不冲突的单一职责规则：

1. **初始无 Task 请求由 Guru Team Gate 五路径分类**：
   - 路径①–④直接走对应入口，不调用 `guru-select-workflow-mode`；
   - 仅全新路径⑤（已决定修改受跟踪仓库文件或进入正式交付规划，且无活跃 Task、无仍有效模式选择）调用 `guru-select-workflow-mode`。
2. **已产出的 typed exit 始终直接交给其唯一声明消费者**：
   - `guru-create-issue:created`（建单并开工）-> 直接进入唯一消费者 `guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake`，不进入 `guru-select-workflow-mode`；
   - `guru-execute-task-free-change:reselect_mode`（自动 `task_free` 执行中范围或风险扩大）-> 直接重入唯一消费者 `guru-select-workflow-mode` 重新判断交付模式；
   - `guru-execute-task-free-change:explicit_choice_required`（显式 `task_free` 执行中范围或风险扩大）-> 留在 `guru-execute-task-free-change` 交互重入处理显式选择；
   - 仅建单且局部调查无法界定覆盖范围 -> 由 `guru-create-issue` 直接升级原完整调查链（`Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue`），不调用 `guru-select-workflow-mode`。

不新增 Skill、typed exit、Schema/DTO、状态字段、判断脚本或防御性机制。

## 2. 精确修改矩阵（4 份 canonical 合同，共 9 处）

| 文件 | 精确位置 | 修改要点 |
| --- | --- | --- |
| `trellis/workflows/guru-team/workflow.md` | L186–196（Guru Team Gate Lane 5） | 去除 `no already-established workflow exit (such as guru-create-issue:created)` 过宽限制；明确 Gate 负责初始无 Task 请求分类（全新 Lane 5 无活跃 Task 且无仍有效模式选择调用选择器），已产出 typed exit 始终直达唯一声明消费者（`created` 走 `guru-sync-base -> existing_issue_intake`，`reselect_mode` 重入选择器，`explicit_choice_required` 留执行方） |
| `trellis/workflows/guru-team/workflow.md` | L416（Phase Index `No current Task` 行） | 同步去除过宽 `no established workflow exit`，改为区分全新初始 Lane 5 调用选择器与已产出 typed exit 直达唯一声明消费者（保留 `created -> Sync -> existing_issue_intake`、显式标注 `reselect_mode` 合法重入选择器） |
| `trellis/workflows/guru-team/workflow.md` | L431（`[workflow-state:no_task]` 每轮注入段） | 同步更新为“全新初始 Lane 5 调用选择器；已产出 typed exit 直达其唯一声明消费者（`guru-create-issue:created` 走 `guru-sync-base`，`guru-execute-task-free-change:reselect_mode` 重入选择器）” |
| `trellis/workflows/guru-team/workflow.md` | L1061–1068（`### Caller entry details`） | 同步区分初始无 Task 请求与已产出 typed exit：`created` 直走 `guru-sync-base -> existing_issue_intake`，`reselect_mode` 重入 `guru-select-workflow-mode`，`explicit_choice_required` 留 `guru-execute-task-free-change`，全新 Lane 5 请求才由 Gate 初次调用选择器 |
| `trellis/workflows/guru-team/workflow.md` | L1299–1304（`### No-Task entry` Lane 5） | 同步去除过宽 `no established workflow exit`，明确适用于初始无 Task Lane 5 请求，已产出 typed exit 始终直达其唯一声明消费者 |
| `trellis/presets/guru-team/spec/workflow/workflow-contract.md` | L463–469（`Workflow mode selection and Phase 0`） | 同步分离初始 Gate 五路径分类与已产出 typed exit 消费，显式写出 `reselect_mode` 重入选择器与 `explicit_choice_required` 留在执行方 |
| `trellis/presets/guru-team/spec/workflow/workflow-contract.md` | L535–543（模式选择调用条件段） | 同上，去除过宽 `no already-established workflow exit`，保留 `created` 与仅建单升级规则并显式补充 `reselect_mode` 重入与 `explicit_choice_required` 留在执行方 |
| `trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md` | L19–45（入口适用边界） | 改为明确列出两类合法入口：① 全新初始无 Task Lane 5 请求（无活跃 Task 且无仍有效模式选择）；② `guru-execute-task-free-change:reselect_mode` 唯一声明消费者重入（与 L106–107 完全自洽）；并明确排除 Lanes 1–4、`guru-create-issue:created`、仅建单升级及 `explicit_choice_required` |
| `trellis/skills/guru-team/packages/guru-select-workflow-mode/references/contract.md` | L7–25（入口契约） | 删除 `Lanes 1–4 and established workflow exits remain strictly outside this entry` 一刀切表述；明确分离初始 Gate 分类与 typed-exit 消费（两类合法入口 + 明确排除项） |

## 3. 回归测试矩阵（2 组测试文件）

1. **`trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_contract.py`**：
   - 移除 L266 / L282–283 / L306–307 固化过宽排除措辞的断言；
   - 新增负向反回归断言：`assertNotIn("no already-established workflow exit", ...)`、`assertNotIn("no established workflow exit", ...)`、`assertNotIn("Lanes 1–4 and established workflow exits remain strictly outside this entry", ...)`；
   - 显式正向验证 4 份 canonical 文档共同声明：
     - 初始无 Task 请求按 Gate 五路径分类，全新 Lane 5 调用选择器；
     - 已产出 typed exit 直达唯一声明消费者；
     - `guru-create-issue:created` 走 `guru-sync-base -> guru-issue-intake-base-router -> existing_issue_intake` 且不重入选择器；
     - 仅建单无法界定覆盖范围由 `guru-create-issue` 直接升级原调查链，不调用选择器；
     - `guru-execute-task-free-change:reselect_mode` 合法重入 `guru-select-workflow-mode`（且与 `guru-execute-task-free-change/interface.json`、`routing.md` L66 一致）；
     - `guru-execute-task-free-change:explicit_choice_required` 留在执行方处理显式选择。
2. **`trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`**：
   - 更新 L102（`[workflow-state:no_task]` 每轮 Hook 注入）与 L128（4 平台 `SessionStart` 消费字段中的 `Phase Index` `No current Task` 行），对齐新文案并显式验证 `reselect_mode` 合法重入与 `created` 直走 `guru-sync-base`，继续按平台实际消费字段（Cursor `additional_context` 等）验证五路径完整覆盖。

## 4. 受管投影同步与防漂移

- 在 worktree 中通过 `guru-upgrade-tools`（`preview.sh -> prepare.sh -> invoke.sh`，`dependency_mode=local_candidate`，`selected_platforms=["antigravity","claude","codex","cursor"]`，`guru_decisions=[]`）将 canonical 源同步至本仓库 dogfood（`.trellis/workflow.md`、`.trellis/spec/workflow/workflow-contract.md`、`.trellis/guru-team/skills/packages/guru-select-workflow-mode/**` 及 4 平台受管投影）。
- 运行 `check-dogfood-overlay-drift.sh`、源码与已安装 `check-skill-packages.sh` 确认零漂移。

## 5. 执行与验证顺序（严格遵循 `ARCH-GOV-008`）

1. 修改 4 份 canonical 合同源文件（共 9 处精确变更）；
2. （如涉及共享 RDT 改动则准备隔离 RDT contribution；本次判定 `no_docs_update_needed`，跳过）；
3. 更新 2 组回归测试文件（`test_contract.py`、`test_no_task_breadcrumb.py`）；
4. 通过 `guru-upgrade-tools` 同步 dogfood 与 4 平台受管投影；
5. 执行完整定向工程验证（合同/runtime/Hook 回归单测 + 漂移检查 + 源码与已安装 Skill 包检查 + `git diff --check` + 过宽措辞零残留 grep 核验）；
6. （如涉及共享 RDT 改动则在工程验证通过后执行提交前 `RDT final_integration`；本次 `no_docs_update_needed`，无需整合）；
7. 执行 `guru-create-task-commit` 固定候选提交，随后进入独立两波三视角 Branch Review、Publication、Merge、Completion、Closure、Finish 与 Cleanup。
