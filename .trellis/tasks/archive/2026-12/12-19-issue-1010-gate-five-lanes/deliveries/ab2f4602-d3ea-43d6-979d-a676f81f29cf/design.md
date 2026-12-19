# Delivery D1 设计：Guru Team 入口五路径分流与写作规范首读收窄 (#1010)

## 1. 设计目标、需求承接与内容基线

- **需求承接**：承接整体 Task PRD（`.trellis/tasks/12-19-issue-1010-gate-five-lanes/prd.md`）与本批 D1 PRD（`deliveries/ab2f4602-d3ea-43d6-979d-a676f81f29cf/prd.md`）全部 `REQ-01`–`REQ-05`、`SC-01`–`SC-06` 与 `AC-01`–`AC-05`。
- **内容基线与交付目标**：
  - Development baseline B：`main@40364cae77c470395903129b056552034e6fbea6`（经 `guru-sync-base` 同步确认）。
  - Planning H0：`40364cae77c470395903129b056552034e6fbea6`（工作分支 `codex/1010-gate-five-lanes`）。
  - PR 集成目标：`castbox/guru-trellis` `main`。
- **独立 Architecture `candidate_assessment` 结论**：
  - `exit_id=baseline_current`，`impact_kind=no_architecture_impact`；
  - `baseline_identity=guru-trellis-architecture`，`constitution_identity=guru-trellis-design-constitution-v1`，`freshness_identity=sha256:70d272d513efbf8cbf0807d3f5170bab4e17eab035031db868b29fd874804f42`；
  - 无需修改共享 `docs/architecture/**`、无需创建 contribution 或 ADR；全部方案严格落在既有扩展面与单写职责边界内。

## 2. 当前系统、边界与目标差额

本批为首次全量 D1，尚无前序 Delivery。

| 模块 / 权威文件 | 当前状态（事实） | 目标状态（计划） | 保持不变边界 |
| --- | --- | --- | --- |
| `trellis/workflows/guru-team/workflow.md` | Gate 将需求讨论/方案设计/规划一律归入 `change intent`；`0.5` 将 `discussion, draft-only work` 指向全链 Intake；`Phase Index`、`[workflow-state:no_task]` 与 `No-Task entry` 偏置调用 `guru-select-workflow-mode`；全局集成边界仅有 `### Manual Git/GitHub Operations`；`Phase Index` 要求所有输出前无差别读 `clear-technical-writing.md`。 | Gate 重构为 5 条互斥路径（保留显式维护与编排直入入口），加入“探索 → 交付”防抢跑跃迁规则；在 `## Global Integration Boundaries` 新增并列 `### Independent External Operations And Non-Code Ops` 并原位保留 `### Manual Git/GitHub Operations`；收窄 `0.5` `discussion, draft-only work` 口径；更新 `Phase Index`、`[workflow-state:no_task]`、`No-Task entry` 与 `### Caller entry details`（`trellis-continue:no_current_task` 回程）并收窄写作规范首读为工程类实质输出必读。 | 不改任何 `guru-skill-invoke` / `guru-skill-exit` 标记或路由图；保留 `### Manual Git/GitHub Operations` 三级标题、`#manual-gitgithub-operations` 锚点及全部 7 类操作核查表、自动链失败停止规则、双报告与已合并 PR 恢复；保留 `companion-scripts.md#reading-required-contracts-in-full` 在 `clear-technical-writing.md` 之前。 |
| `trellis/skills/guru-team/packages/guru-select-workflow-mode/{SKILL.md,references/contract.md}` | `SKILL.md` 第 33–39 行残留 pre-`#887` 建 Issue 须先选 `standard_intake` 冲突条款；入口描述包含泛化的需求讨论/功能设计/规划。 | 删除 pre-`#887` 建 Issue 冲突段落；明确仅服务路径 ⑤（仓库变更交付），明文排除路径 ①（探索/诊断/全仓扫描/咨询）、路径 ③（独立外部操作与非代码运维）与路径 ④（Issue 创建与修订）。 | 零修改 `interface.json`、`commands.json`、`schemas/*.json`、`runtime/*.py`、`evals/` 与 3 个 `typed_exit`（`standard_intake` / `task_free` / `blocked`）。 |
| `trellis/presets/guru-team/spec/workflow/workflow-contract.md` | 第 449–455、1118–1121 行沿用 `#250` 宽泛 `change intent` 描述。 | 同步收窄 `change intent` 至已拍板仓库变更交付（含明确交付目标下的暂缓写盘规划），与 `workflow.md` 5 路径 Gate 一致。 | 不改其它阶段合同与既有迁移说明。 |
| `trellis/presets/guru-team/spec/workflow/clear-technical-writing.md` & `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py` & `AGENTS.md` | §2、`GTW-009`、§5 与 `AGENTS_AI_FIRST_BLOCK` 要求无 Task 与一切对话首轮先读写作规范。 | 收窄首轮全量必读范围为工程说明、需求/设计/测试文档、代码改动解释与注释、审查报告、Issue、PR、任务产物与技术方案类输出；纯事务性短问答、简单事实查询与非研发通用短回复免除首轮强制读盘。 | 同会话复用、恢复/压缩重读、子 Agent 独立读取、`GTW-001`–`GTW-012` 稳定编号、前 6 条 `AGENTS_AI_FIRST_BLOCK` 原则标题及 40 个工程类 `guru-*` `SKILL.md` 均保持不变。 |
| 上游 Trellis hooks（`.agents/hooks/session-start.py` 等） | `<task-status>` 仍含“Simple conversation / small task asks only whether this turn should create a Trellis task”。 | **不修改上游 hook 文件**；由 Guru 合法控制的 `Phase Index` 与 `[workflow-state:no_task]` 在注入层显式压过旧建 Task 偏置。 | 严格遵守 `AGENTS.md §1 / §8`。 |

## 3. 来源设计处置（唯一）

| 来源 Locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `castbox/guru-trellis#1010` 行为要求 1 | 无 Task 入口分为 5 条互斥路径并保留显式维护与编排直入入口 | `retain` | `workflow.md` `Guru Team Gate`、`Phase Index`、`[workflow-state:no_task]`、`No-Task entry` | 解决非开发会话首轮误入变更流程的核心需求 | 无公共 API 破坏 | 无 |
| `castbox/guru-trellis#1010` 行为要求 2 & `workflow.md#manual-gitgithub-operations` | 路径 ③ 拆为通用独立外部运维层 + 原位保留 `### Manual Git/GitHub Operations` | `retain` | `workflow.md` `## Global Integration Boundaries` 新增并列 `### Independent External Operations And Non-Code Ops`，紧接保留原位 `### Manual Git/GitHub Operations` | 消除非代码运维与 Git/Task 生命周期混杂，同时保证 `test_manual_git_fallback_contract.py`、`test_434_workflow_prose.py`、`routing.md`、overlay 100% 兼容 | 零断链，原 7 类 Git/GitHub 边界完整保留 | 无 |
| `castbox/guru-trellis#1010` 行为要求 3 | “探索 → 交付”防抢跑规则与 `#250` 已拍板暂缓写盘底线保留 | `retain` | `workflow.md` `Guru Team Gate`、`workflow-contract.md`、`guru-select-workflow-mode/{SKILL.md,references/contract.md}` | 兼顾探索不抢跑与防绕过正式门禁 | 明确两类“先不写文件”的语义边界 | 无 |
| `castbox/guru-trellis#1010` 行为要求 4 & `#887` | 删除 `guru-select-workflow-mode/SKILL.md` pre-`#887` 建 Issue 旧条款并压过 `<task-status>` 偏置 | `retain` | `guru-select-workflow-mode/SKILL.md` 删除 L33–39；同步更新 `references/contract.md`、`workflow.md` `0.5`/`Phase Index`/`[workflow-state:no_task]`/`No-Task entry`/`Caller entry details` | 消除 `#887` 后遗留的规范内打架 | 仅建 Issue 直达 `guru-create-issue` | 无 |
| `castbox/guru-trellis#1010` 行为要求 5 & `#153`/`#944` | 收窄 `clear-technical-writing.md` 首读至工程类实质输出、纯事务短问答免读，不扩散改 40 个 `guru-*` `SKILL.md` | `retain` | `clear-technical-writing.md`（§2、`GTW-009`、§5）、`workflow.md`（`Phase Index`、`[trellis-continuation]`、`Caller entry details`）、`preset_managed_inventory.py`、`AGENTS.md` | 消除纯事务短问答首轮读盘开销，保留工程类输出质量护栏且满足 `test_clear_technical_writing.py` 顺序约束 | 40 个工程类 Skill 不受扩散改动 | 无 |
| `AGENTS.md §1 / §8` | 不修改上游 Trellis hooks | `retain` | 不触碰 `.agents/.claude/.codex/.cursor/hooks/*.py` | 避免被 `trellis update` 覆盖并遵守官方扩展边界 | `<task-status>` 偏置由 `Phase Index` + `[workflow-state:no_task]` 显式覆盖 | 可选后续另提上游 Trellis Issue |

## 4. 模块、职责与设计取舍

1. **全局路由模块（`trellis/workflows/guru-team/workflow.md`）**：
   - 独占无工具初始分类、5 条互斥路径边界、防抢跑跃迁规则、`Phase Index` 与 `[workflow-state:no_task]` 注入文本，以及 `## Global Integration Boundaries` 中路径 ③ 的两层结构。
   - **关键设计取舍（采纳独立 Architecture 建议）**：在 `## Global Integration Boundaries` 中，将通用独立外部操作与非代码运维层设为独立三级标题 `### Independent External Operations And Non-Code Ops` 置于 `### Manual Git/GitHub Operations` 之前，而不降级或改写 `### Manual Git/GitHub Operations` 的标题层级与既有文本。理由：`test_manual_git_fallback_contract.py` 与 `test_434_workflow_prose.py` 均按 `\n### ` 切割该小节，并列 `###` 既实现职责解耦，又 100% 保持原位锚点与测试兼容。
   - **同步收口 `### Caller entry details`（L964–974）**：当 `trellis-continue` 返回 `no_current_task` 时，回程明确遵守 `[workflow-state:no_task]` 的 5 路径分流，只对路径 ⑤ 的新仓库变更调用 `guru-select-workflow-mode`，不再把普通非变更请求拉进选择器。
2. **模式选择器文档模块（`trellis/skills/guru-team/packages/guru-select-workflow-mode/{SKILL.md,references/contract.md}`）**：
   - 减法优先：直接删除 `SKILL.md` 第 33–39 行 pre-`#887` 建 Issue 旧条款，不做兼容补丁或条件叠床。
   - 入口边界与 `workflow.md` 路径 ⑤ 精确对齐，明文排除路径 ① / ③ / ④。
3. **共享工作流与写作规范模块（`trellis/presets/guru-team/spec/workflow/{workflow-contract.md,clear-technical-writing.md}`、`preset_managed_inventory.py`、`AGENTS.md`）**：
   - 保持单一 canonical 源；`AGENTS_AI_FIRST_BLOCK` 仅修订最后一条“清晰技术写作”条目，完整保留前 6 条原则标题与 `companion-scripts.md#reading-required-contracts-in-full` 位于 `clear-technical-writing.md` 之前的顺序（满足 `test_clear_technical_writing.py` 与 `test_apply_guru_team_trellis_preset.py`）。
4. **受管投影与同步模块（`apply.sh` + dogfood 副本）**：
   - 改动 canonical 源后通过 `trellis/presets/guru-team/scripts/bash/apply.sh --repo .`（在当前隔离 worktree 根目录执行）同步 `.trellis/workflow.md`、`.trellis/spec/workflow/{workflow-contract.md,clear-technical-writing.md}`、`.trellis/guru-team/skills/packages/guru-select-workflow-mode/`、各平台 `guru-select-workflow-mode` 投影与 `AGENTS.md`，禁止手工逐份拷贝制造漂移。
   - 注意：`apply.sh --repo .` 若因本 worktree 已有本 Task 目录触发旧 Task 检查或 sidecar，需核查实际行为并按 `AGENTS.md §7` 选择合法受管同步方式（先观察，不绕过门禁）。

## 5. 接口与数据

本批不新增、不修改任何公共 API、JSON Schema、DTO 字段、typed exit、命令参数或持久化文件格式：
- `guru-select-workflow-mode` 保持 `public-input-initial.schema.json` 与 3 个出口 `standard_intake`、`task_free`、`blocked`（仅 `{"exit_id": ...}`）。
- `session-start.py` 继续提取 `## Phase Index` 至 `## Phase 1: Plan`；`inject-workflow-state.py` 继续提取 `[workflow-state:no_task]`。
- `preset_managed_inventory.py` 继续通过 `AGENTS_AI_FIRST_START_MARKER` / `AGENTS_AI_FIRST_END_MARKER` 原位更新 `AGENTS.md`。

## 6. 执行顺序、正常分支与结构化错误返回

单一直接线性路径完成（纯文档/规范/受管投影/单测改动，无运行时状态机、锁、并发控制、缓存、账本、预算或加解密机制）：
1. 修订 canonical 规范与工作流文件（`workflow.md`、`guru-select-workflow-mode/{SKILL.md,references/contract.md}`、`workflow-contract.md`、`clear-technical-writing.md`、`preset_managed_inventory.py`）。
2. 通过受管同步入口将 canonical 同步到 dogfood 副本（`.trellis/workflow.md`、`.trellis/spec/workflow/*`、`.trellis/guru-team/skills/packages/guru-select-workflow-mode/*`、平台投影及 `AGENTS.md`），确认无 `.new`/`.bak` 残留。
3. 更新并运行行为验证测试（`test_no_task_breadcrumb.py`、`guru-select-workflow-mode/tests/test_contract.py` 与 `test_runtime.py`、`test_manual_git_fallback_contract.py`、`test_434_workflow_prose.py`、`test_active_task_continuation_integration.py`、`test_clear_technical_writing.py`、`test_apply_guru_team_trellis_preset.py`）。
4. 运行 `check-dogfood-overlay-drift.sh` 与 `git diff --check` 确认零漂移。

## 7. 真实兼容、事务衔接与切片集成（按需）

单一直接路径完成，无需新增兼容层、迁移脚本或状态恢复机制。既有外部消费者兼容点已在设计中通过原位保留直接满足：
- `#manual-gitgithub-operations` 锚点及 `### Manual Git/GitHub Operations` 正文原位保留，确保 `references/routing.md`、`guru-create-task-commit/SKILL.md`、平台 overlay 与既有单测零破坏；
- `AGENTS_AI_FIRST_BLOCK` 沿既有起止 marker 原位更新，已安装业务仓升级时平滑替换不产生 sidecar 冲突。

## 8. 验证设计

对照 `quality-guidelines.md#test-and-validation-value`（读至 `## Validation Scope Ownership` 前），本批验证全部基于真实入口与可观察消费者行为，不锁死无关配置值或私有实现：

| 验证 ID | 对应 AC / REQ | 测试层与入口 | 预期可观察结果 | 证据边界 |
| --- | --- | --- | --- | --- |
| `V-01` | `AC-01` (`REQ-01/03/04`) | 真实平台 hook 注入测试：`python3 -m unittest trellis/skills/guru-team/tests/test_no_task_breadcrumb.py` | 经真实 `session-start.py`（Claude/Cursor/Antigravity）与 `inject-workflow-state.py`（Claude/Codex/Antigravity）注入后，`Phase Index` 与 `[workflow-state:no_task]` 明确覆盖 5 路径、路径 ①–④ 不调用 `guru-select-workflow-mode`、压过 `<task-status>` 建 Task 偏置，且 dogfood 与 canonical 字节一致。 | 确定性 hook 注入行为；不替代多模型线上真实对话。 |
| `V-02` | `AC-02` (`REQ-04`) | 包合约与运行时单测：`python3 -m unittest trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_contract.py trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_runtime.py` | pre-`#887` 建 Issue 冲突已删除、路径 ①/③/④ 明文排除、3 个 `typed_exit` 与公共 DTO 全部通过。 | 确定性包合约与 runtime 行为。 |
| `V-03` | `AC-03` (`REQ-02`) | 全局手工操作与工作流单测：`python3 -m unittest trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py` + `test_434_workflow_prose.py`（核实 `test_phase_and_manual_routes_do_not_reintroduce_old_chain`） + 静态引用检查 | 顶层通用外部运维层与原位 `### Manual Git/GitHub Operations` 职责清晰分离，7 类 Git/GitHub 边界、双报告与 `#manual-gitgithub-operations` 引用零断链。 | 确定性合同与引用验证；不执行真实 AWS/K8s 运维。 |
| `V-04` | `AC-04` (`REQ-05`) | 写作规范安装与续接单测：`python3 -m unittest trellis/presets/guru-team/scripts/python/test_clear_technical_writing.py trellis/skills/guru-team/tests/test_active_task_continuation_integration.py` + `git diff --name-only` 核查未改动 40 个 `guru-*` `SKILL.md`（仅含 `guru-select-workflow-mode`） | 写作规范首读收窄在 `clear-technical-writing.md`、`workflow.md`、`preset_managed_inventory.py`、`AGENTS.md` 四处完全一致，`companion-scripts.md#reading-required-contracts-in-full` 顺序校验与全平台安装/reapply 全部通过。 | 确定性安装与续接提取验证。 |
| `V-05` | `AC-05` (`REQ-01`–`05`) | 受管同步与漂移检查：`bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` + `git diff --check` | canonical、dogfood 与四平台受管投影零漂移、无空白/冲突错误。 | 本仓同步与漂移验证；完整多平台 Release Throwaway 矩阵属专门 Release Gate Issue 职责。 |

## 9. Canonical 引用、本轮差额与实际未决项

- **Canonical 引用与差额**：已核对 `docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`、`docs/architecture/03-domains/issue-review-intake.md` 与 `docs/architecture/03-domains/workflow-context.md`；独立 `candidate_assessment` 已判定 `impact_kind=no_architecture_impact`，本批不创建 Architecture contribution 或 ADR，不修改共享 `docs/architecture/**` 或 `docs/requirements|design|test/**`。
- **实际未决项**：无。
