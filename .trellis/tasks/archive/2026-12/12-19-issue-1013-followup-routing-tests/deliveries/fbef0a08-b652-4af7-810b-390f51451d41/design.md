# D1：修复 #1010 合入复审问题设计方案

## 1. 设计目标、需求承接与内容基线

- **需求承接**：完整承接 D1 `prd.md` 与整体 `accepted_scope` 的 `AC-01`–`AC-04`（`R1013-01`–`R1013-04`、`SC-01`–`SC-06`）。
- **内容基线**：`B = 292b8fce3b7d96c2f11c11b638066c33d57df1ec`（`main` 最新同步提交，已包含 `#1010` 经 PR `#1011`/`#1012` 合入的全部内容）；Planning H0 与 PR 目标基线均为 `main`。
- **Architecture 权威与候选评估**：
  - 基线权威：`docs/architecture/README.md`（`guru-trellis-architecture`）、`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`）、`docs/architecture/06-governance/change-contract.md`。
  - 独立 `candidate_assessment` 正式结论：`exit_id = baseline_current`，`impact_kind = no_architecture_impact`（`freshness_identity: sha256:2659809f84a8834fbc22a05fbe8b4eb5219d511a637ccc18e012270ad0acd7c3`），确认零新增 Skill/exit/schema/脚本、零架构基线改动，仅需按 RDT 单写 owner（`guru-maintain-requirements-design-test-ssot`）以 `delta_first` 更新 `docs/requirements/current/local-fix-intake.md`。

## 2. 当前系统、边界与目标差额

- **起点与前序**：本批为单切片全量 Delivery（D1），无前序 Delivery。
- **当前差额与目标状态**：
  1. **P2-01（路由口径冲突）**：
     - 现状：`workflow.md`（L174、L182–184、L207–208、L267–268、L335–341、L394、L409、L1039–1042、L1266–1270）、`workflow-contract.md`（L459–465、L530–539）与 `guru-select-workflow-mode/{SKILL.md,references/contract.md}` 笼统要求“未绑定活跃 Task 的路径 ⑤”调用 `guru-select-workflow-mode`，且要求“初始完整 Intake 均先经 selector”，与 `guru-create-issue:created -> guru-sync-base -> existing_issue_intake` 及 `guru-create-issue` 局部定界不足直进完整调查发生冲突。
     - 目标：将 `guru-select-workflow-mode` 精确收窄为**全新的路径 ⑤ 仓库变更请求**（无活跃 Task、无既有流程出口如 `guru-create-issue:created`、无仍有效的既有模式选择结果）；明确建单并开工由 `guru-create-issue:created` 直进 `guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake`；明确仅建单因局部无法定界升级完整调查时，由 `guru-create-issue` 直接进入原有 `Sync -> Discovery -> Clarify -> proposed_draft Readiness -> guru-create-issue`，不调用 `guru-select-workflow-mode`。
  2. **P2-02（真实 Hook 测试覆盖与 Cursor 字段）**：
     - 现状：`test_no_task_breadcrumb.py` L37–40 对 Cursor 读取 `hookSpecificOutput.additionalContext`（而非 `.cursor/hooks/session-start.py` L1065–1071 实际供 Cursor 消费的顶层 `additional_context`）；L110–126 仅检查 Lane 1 与 Lane 5。
     - 目标：`extract_context(output, platform)` 按平台显式分派读取（`"cursor"` 直接读顶层 `output["additional_context"]`，禁止静默回退；`"agents"` 读 `injectSteps[0]["systemMessage"]["systemMessage"]`；`"claude"`/`"codex"` 读 `hookSpecificOutput["additionalContext"]`）；`SessionStart` 断言覆盖全部 5 条路径（Lane 1–Lane 5）及仅全新 Lane 5 模式选择条件。
  3. **P3-01（现行 RDT SSOT 残留旧句）**：
     - 现状：`docs/requirements/current/local-fix-intake.md` L61 仍写“无Issue讨论仍经原标准调查/Clarify；只讨论或草稿在对应结果结束”。
     - 目标：经 `guru-maintain-requirements-design-test-ssot` 收窄为“已明确进入完整 Intake 的无 Issue 需求讨论与草稿编写仍经原标准调查/Clarify；只讨论或草稿在对应结果结束；未决定变更的探索、排障、全仓盘点、方案对比与普通问答直接走 Gate 路径 ① 只读执行”，完整保留合法 `standalone_request` / `no_issue` 正式交付与 `created -> Sync -> 先行复核`。配对 `docs/design/current/local-fix-intake.md` 与 `docs/test/current/local-fix-intake.md` 已核实无冲突旧句，不作冗余改动。
  4. **P3-02（手动 Git 与外部运维契约测试）**：
     - 现状：`test_manual_git_fallback_contract.py` L122 在 `[workflow-state:no_task]` 检查已迁至 `No-Task entry`（`workflow.md` L1265）的 `missing context is not proof of no task`；路径 ③ 顶层测试仅检查子串出现，未验证四步顺序与写前确认正文。
     - 目标：拆分 `[workflow-state:no_task]` 导航检查与 `### No-Task entry` 规则检查（不改动 L109 既有基线断言与 `test_current_delivery_public_inventory_is_complete` 历史计数）；在 `test_independent_external_ops_boundary_enforces_rules_and_delegates_git` 中通过严格索引顺序校验四步边界（Read-only inspection < Exact preview < Dialogue-local confirmation 写前确认正文与不持久化授权 < Execution and live readback 仅执行已确认操作与实时回读），并校验脱敏、不隐式串行、不宣称生命周期 gate pass 与 `#manual-gitgithub-operations` 委派。
- **不改边界**：不修改上游 Trellis hooks、不新增 Skill/exit/schema/脚本、不触碰无关历史基线测试。

## 3. 来源设计处置（唯一）

| 来源 Locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `trellis/skills/guru-team/packages/guru-create-issue/interface.json`（`external_exits.created` L181–188） | `created` 的唯一公开消费者为 `guru-sync-base` | `retain` | `workflow.md`（Lane 4/Lane 5/L207/L340）、`workflow-contract.md`（L456–465、L530–539）、`guru-select-workflow-mode/{SKILL.md,references/contract.md}` | 建单并开工直接沿既有公共出口流转，避免二次进入模式选择器 | 消除场景 A 绕过 `existing_issue_intake` 风险 | 无需修改上游 `interface.json` |
| `trellis/workflows/guru-team/references/routing.md`（`guru-issue-intake-base-router` L1207–1224） | `Sync` 产出进入 `guru-issue-intake-base-router`，已选 Issue（含建单并开工）进 `existing_issue_intake` | `retain` | 同上 | 保持现有公开图与单写路由一致 | 与 `#887`/`#819` 路由图完全闭合 | 无需修改 `routing.md` |
| `trellis/skills/guru-team/packages/guru-create-issue/SKILL.md`（`issue_creation_direct` L55–61） | 局部无法定界时升级进入完整 Intake | `retain` | `workflow.md`（Lane 4、L265–271、L335–341）、`workflow-contract.md`（L456–465）、`guru-select-workflow-mode/{SKILL.md,references/contract.md}` | 允许 `guru-create-issue` 直接进入既有完整调查链，不再与“禁止模式选择”和“完整 Intake 先模式选择”冲突 | 消除场景 B 三重冲突 | 无需修改 `guru-create-issue/SKILL.md` |

## 4. 模块、职责与设计取舍

- **全局工作流控制面（`trellis/workflows/guru-team/workflow.md`）**：独占五路径分流边界与跨 Skill 衔接文字，明确“全新路径 ⑤”作为模式选择器前提，明确建单并开工与仅建单升级完整调查的既有去向。
- **共享工作流规约（`trellis/presets/guru-team/spec/workflow/workflow-contract.md`）**：与 `workflow.md` 同步表述，保持单一职责、零重复脚本。
- **模式选择 Skill（`trellis/skills/guru-team/packages/guru-select-workflow-mode/{SKILL.md,references/contract.md}`）**：精确声明仅适用于全新路径 ⑤（排除 Lanes 1–4、已有活跃 Task、已有流程出口 `guru-create-issue:created`、仅建单升级完整调查以及仍有效的既有模式选择）。
- **RDT 需求 SSOT（`docs/requirements/current/local-fix-intake.md`）**：由原 RDT owner（`guru-maintain-requirements-design-test-ssot`）以 `delta_first` 路径完成任务贡献与提交前 `final_integration` 整合。
- **回归测试（`test_no_task_breadcrumb.py`、`guru-select-workflow-mode/tests/test_contract.py`、`test_manual_git_fallback_contract.py`）**：直接观测真实 Hook 消费字段与合同正文顺序/极性，不引入新扫描器或配置键值固化。
- **受管同步（`guru-upgrade-tools`）**：同步 dogfood 副本与四平台投影，保持零漂移。
- **反防御核对**：遵循 `clean-design-and-anti-defensive-policy.md`，采用最短直接文本收窄与行为测试补强，清零全部 9 类负向信号。

## 5. 接口与数据

无新增或变更的公共 API、Skill `interface.json`、JSON Schema、DTO、typed exit 或持久化字段。全部改动落在既有 Markdown 控制面、RDT 需求正文、测试与受管投影中：
- 既有公开路由：`guru-create-issue:created -> guru-sync-base -> guru-issue-intake-base-router -> guru-review-change-request:existing_issue_intake`（原样保留）。
- 既有模式选择入口：`fresh Lane 5 (no active Task, no established workflow exit, no valid existing mode selection) -> guru-select-workflow-mode -> standard_intake | task_free | blocked`（仅收窄文字触发条件）。

## 6. 执行顺序、正常分支与结构化错误返回

单一直接线性路径，无新增状态机或协调层：
1. 编辑 canonical 文本（`workflow.md`、`workflow-contract.md`、`guru-select-workflow-mode/{SKILL.md,references/contract.md}`）。
2. 按 `guru-maintain-requirements-design-test-ssot` 的 `delta_first` 流程编写任务隔离 RDT 贡献并执行提交前 `final_integration` 更新 `docs/requirements/current/local-fix-intake.md` L61 并回读核对。
3. 更新三份测试文件（`test_no_task_breadcrumb.py`、`guru-select-workflow-mode/tests/test_contract.py`、`test_manual_git_fallback_contract.py`）。
4. 通过 `guru-upgrade-tools` 同步 dogfood 副本及四平台投影（0 漂移、0 sidecar）。
5. 顺序执行定向测试、漂移与包检查；任一项失败则立即停止并修正对应源点。

## 7. 真实兼容、事务衔接与切片集成（按需）

单一直接路径完成，无需额外迁移、恢复或兼容层。`#manual-gitgithub-operations` 锚点、`guru-create-issue:created` 消费者与 `standalone_request` / `no_issue` 正式交付均原样兼容保留。

## 8. 验证设计

| 验证 ID | 对应要求 / AC | 测试层 | 入口与输入 | 预期观察 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| `V-01` | `R1013-02` / `AC-02` | 真实 Hook 集成测试 | `test_no_task_breadcrumb.py`（Claude/Codex/Cursor/Antigravity） | 4/4 OK；Cursor 直接消费顶层 `additional_context`；四平台 `SessionStart` 校验 Lane 1–Lane 5 与全新 Lane 5 模式选择条件 | 证明本地真实 Hook 注入行为，不替代线上多模型遵循率 |
| `V-02` | `R1013-01` / `AC-01` | 包运行时 + 合同回归 | `guru-select-workflow-mode` `test_runtime.py` + `test_contract.py`（14 项含新增 P2-01 场景 A/B 断言） | 18/18 OK；删去“全新路径 ⑤”限制或恢复建单冲突即失败 | 静态与包契约回归（排除既有 `#792` L143 基线历史失败） |
| `V-03` | `R1013-04` / `AC-04` | 合同顺序与边界回归 | `test_manual_git_fallback_contract.py`（3 核心 + 导航/No-Task 拆分 + 路径 ③ 四步顺序与写前确认正文）+ `test_434` 路径路由 | 对应测试全部通过；顺序颠倒或缺失写前确认正文可稳定失败 | 静态合同回归（不触动 `L109` 与 `L124–138` 既有基线） |
| `V-04` | `R1013-03` / `AC-03` | RDT SSOT 审核与一致性 | `guru-maintain-requirements-design-test-ssot` 整合回读 + 独立复审 | `docs/requirements/current/local-fix-intake.md` L61 与 `workflow.md` 零冲突且保留 `no_issue` 正式交付 | 权威文档一致性 |
| `V-05` | `R1013-01`–`R1013-04` | 受管投影与安装回归 | `guru-upgrade-tools`、`check-dogfood-overlay-drift.sh`、`check-skill-packages.sh`（`source` + `installed`）、`test_active_task_continuation_integration.py`、`test_clear_technical_writing.py`、`git diff --check` | 0 漂移、0 sidecar，全套通过 | `local_candidate` 下 `formal_fork_source_lock` 与完整 Release Throwaway 矩阵属未验证边界 |

## 9. Canonical 引用、本轮差额与实际未决项

- **RDT SSOT 差额**：`docs/requirements/current/local-fix-intake.md`（L61）——经 `guru-maintain-requirements-design-test-ssot`（`delta_first`）在本地提交前整合至共享正文并回读验证。
- **Architecture Baseline**：无差额（`no_architecture_impact`，不创建空 contribution 或 ADR）。
- **未决项**：无。
