# D1：修复 #1010 合入复审问题实施与验证计划

## 1. 输入与引用

- 整体 `accepted_scope`：`.trellis/tasks/12-19-issue-1013-followup-routing-tests/prd.md`
- 本批 PRD 与设计：`deliveries/fbef0a08-b652-4af7-810b-390f51451d41/prd.md`、`design.md`（来源设计处置唯一矩阵见 `design.md` 第 3 节）
- 独立候选架构评估：`baseline_current` / `no_architecture_impact`（`freshness_identity: sha256:2659809f84a8834fbc22a05fbe8b4eb5219d511a637ccc18e012270ad0acd7c3`）
- 必要规范：`.trellis/spec/workflow/clear-technical-writing.md`、`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`、`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`、`.agents/skills/guru-maintain-requirements-design-test-ssot/SKILL.md`
- 起点：`main@292b8fce3b7d96c2f11c11b638066c33d57df1ec`，无前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块 / Owner | 实际文件 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- | --- |
| `S-01` | D1 激活 | Workflow & Mode Selector Canonical | `trellis/workflows/guru-team/workflow.md`（L171–186、L202–216、L265–271、L335–341、L394、L409、L1039–1042、L1266–1270）、`trellis/presets/guru-team/spec/workflow/workflow-contract.md`（L456–465、L530–539）、`trellis/skills/guru-team/packages/guru-select-workflow-mode/{SKILL.md,references/contract.md}` | 精确收窄 `guru-select-workflow-mode` 至“全新路径 ⑤（无活跃 Task、无既有流程出口如 `guru-create-issue:created`、无仍有效模式选择）”；明确建单并开工走 `created -> Sync -> existing_issue_intake`、仅建单无法定界升级直接走 `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> Create Issue` | 四处文件全文口径一致，无自相矛盾句式 |
| `S-02` | `S-01` | RDT SSOT Owner（`guru-maintain-requirements-design-test-ssot`） | `docs/requirements/current/local-fix-intake.md`（L61） | 经 `guru-maintain-requirements-design-test-ssot` 完整读取与审核，按 `delta_first` 整合更新 L61 并回读确认，明确仅已进入完整 Intake 的无 Issue 需求讨论/草稿走标准调查/Clarify，普通探索/排障/对比/问答直接走路径 ①，保留 `standalone_request` / `no_issue` 正式交付 | `guru-maintain-requirements-design-test-ssot` 正式返回通过，L61 与 `workflow.md` 一致 |
| `S-03` | `S-01` | 回归测试 | `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`、`trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_contract.py`、`trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py` | （1）`extract_context(output, platform)` 对 Cursor 显式读取顶层 `additional_context` 无静默回退，`SessionStart` 断言覆盖 Lane 1–Lane 5 及全新 Lane 5 模式选择条件；（2）`test_contract.py` 增加建单并开工（`created -> Sync`）与仅建单升级完整调查不经模式选择器的正向与极性断言；（3）`test_manual_git_fallback_contract.py` 拆分 `[workflow-state:no_task]` 导航检查与 `No-Task entry` 的 `missing context is not proof of no task` 检查，并在路径 ③ 测试中用索引先后顺序断言四步安全边界与写前确认正文 | 定向测试全部通过且反证有效 |
| `S-04` | `S-01`, `S-03` | 受管同步 Owner（`guru-upgrade-tools`） | `.trellis/workflow.md`、`.trellis/spec/workflow/workflow-contract.md`、四平台 `guru-select-workflow-mode` 投影、`.trellis/guru-team/extension.json`、`.trellis/.template-hashes.json` | 在隔离 worktree 中以 `dependency_mode=local_candidate` 执行 `guru-upgrade-tools` 的 `preview.sh -> prepare.sh -> invoke.sh` 同步全部受管 dogfood 副本与投影 | 返回 `tools_upgraded`，0 漂移、0 sidecar |
| `S-05` | `S-02`, `S-03`, `S-04` | 工程验证与提交准备 | 上述全部变更文件 | 顺序运行 `V-01`–`V-05` 全部命令与 `git diff --check`，通过 `guru-create-task-commit` 生成固定本地提交并交独立双波三视角 Branch Review | 全部测试/检查通过，进入独立复审 |

## 3. 验证入口、输入与预期观察

1. **`V-01`（真实四平台 Hook 测试）**：
   - 命令：`PYTHONPATH=trellis/skills/guru-team "$PY" -m unittest -v trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`
   - 预期：4/4 OK，覆盖 Cursor 顶层 `additional_context`、Claude/Codex `hookSpecificOutput.additionalContext`、Antigravity `injectSteps[0].systemMessage.systemMessage` 与全部 5 条路径。
2. **`V-02`（模式选择器运行时与 P2-01 路由边界测试）**：
   - 命令：`PYTHONPATH=trellis/skills/guru-team:trellis/skills/guru-team/packages/guru-select-workflow-mode/tests "$PY" -m unittest -v test_runtime <test_contract 14 项含 P2-01 新增断言>`
   - 预期：18/18 OK（排除既有 `#792` 基线历史失败行 143）。
3. **`V-03`（手动 Git 与外部运维测试）**：
   - 命令：`PYTHONPATH=trellis/skills/guru-team:trellis/skills/guru-team/tests "$PY" -m unittest -v test_manual_git_fallback_contract.<3 核心 + 新增/对齐用例> test_434_workflow_prose.WorkflowLifecycleProseTest.test_phase_and_manual_routes_do_not_reintroduce_old_chain`
   - 预期：全部通过，且验证 `[workflow-state:no_task]`、`No-Task entry` 与路径 ③ 四步顺序/写前确认正文。
4. **`V-04`（RDT SSOT 核验）**：
   - 命令：`guru-maintain-requirements-design-test-ssot` 整合与回读 `docs/requirements/current/local-fix-intake.md` L61。
   - 预期：正式通过，无旧口径残留，`no_issue` 正式交付完整保留。
5. **`V-05`（受管投影、漂移、安装与续接回归）**：
   - 命令：`test_active_task_continuation_integration.py`、`test_clear_technical_writing.py`（配合 `GURU_UPSTREAM_DELIVERY_SCRIPTS`）、`check-dogfood-overlay-drift.sh --repo "$WT2"`、`check-skill-packages.sh --root "$WT2" --mode source` & `--mode installed`、`git diff --check`。
   - 预期：全通过，0 漂移、0 sidecar。
- **未验证边界**：`local_candidate` 下的 `formal_fork_source_lock`、真实多模型线上会话路由遵循率、真实外部云端/K8s 写操作，以及由专门 Release Gate 承担的完整多平台 Throwaway 升级矩阵不在本单验证范围内。

## 4. 停止条件与适用回退点

- 任一 `V-01`–`V-05` 失败、`guru-upgrade-tools` 产生 `.new`/`.bak` 或冲突、或 `guru-maintain-requirements-design-test-ssot` 发现共享 RDT 冲突时，立即停止提交并回到最早受影响源点修正。
- 本批不涉及数据库/外部部署迁移，本地回退点为隔离分支 `codex/1013-followup-routing-tests` 起点 `292b8fce3b7d96c2f11c11b638066c33d57df1ec`；验证全部通过后停止追加实验并进入正式提交与独立复审。

## 5. Delivery Policy（唯一）

- **Policy**：`full`（单切片全量交付）。
- **覆盖与完成条件**：本切片一次性完整覆盖 Issue `#1013` 的全部 4 项要求（`AC-01`–`AC-04`）与 5 项验证（`V-01`–`V-05`），不留延期代码切片；需通过独立双波三视角 Branch Review、远端 `Targeted native CI` 并合入 `main` 后，由整项 Task Completion 判定整体完成。
- **临时限制**：无。

## 6. Docs SSOT Plan（唯一）

- **Strategy**：`delta_first`
- **受影响持久权威与实际差额**：`docs/requirements/current/local-fix-intake.md`（`R819-04 / BEH819-BOUNDARY` L61 残留的旧“无Issue讨论仍经原标准调查/Clarify”与 `#1010` 路径 ① 冲突；配对 `docs/design/current/local-fix-intake.md` 与 `docs/test/current/local-fix-intake.md` 经核实无冲突旧句，无需改动）。
- **原 Writer 与晋升时点**：由原 RDT SSOT owner（`guru-maintain-requirements-design-test-ssot`）在本地 `guru-create-task-commit` 之前完成任务差额核对与 `final_integration` 整合及回读验证，随后随同一固定候选提交进入独立 committed Branch Review。
- **Architecture Baseline**：`no_architecture_impact`（无 `docs/architecture/**` 改动，不创建空 contribution 或 ADR）。
