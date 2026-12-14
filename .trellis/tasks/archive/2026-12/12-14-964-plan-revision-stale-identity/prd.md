# 规划局部修订后按受影响边界定向刷新评审并精确报告 stale_identity 整体需求

## 1. 来源与术语

| 标识 | Locator | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| SRC-1 | `https://github.com/castbox/guru-trellis/issues/964` | 全文（背景与问题、职责归属与角色边界、目标与行为、验收与验证、范围与排除项） | 要求（Direct Source） | 本 Task 的唯一业务与验收权威来源；其中“职责归属与角色边界”同时为规范性约定设计约束 |
| SRC-2 | `https://github.com/castbox/guru-trellis/issues/964#issuecomment-7670129060` | 审核评论 | 证据 | 记录 Issue 创建审核背景，明确“减少正式接口适配中的重复规划和评审，具体失效原因需在当前工作流中复核” |
| SRC-3 | `trellis/workflows/guru-team/references/routing.md` | `#guru-task-plan-ready-router`、`#mandatory-architecture-stage-routing` | 证据（当前实现） | 核对当前 `plan_ready` 无条件进入 `final_plan` 的路由定义 |
| SRC-4 | `trellis/workflows/guru-team/workflow.md` | Phase 1 规划与修订路由表（含 L1118 `Freshly invoke`） | 证据（当前实现） | 核对当前 `final_plan` 缺失或过期表述及 SSOT 分层边界 |
| SRC-5 | `trellis/skills/guru-team/packages/guru-approve-task-plan/runtime/check.py`、`runtime/invoke.py` | `run()` 校验与 `CommandError("stale_identity", ...)` | 证据（当前实现） | 核对当前 `check.py` 合并报 `artifact`、`invoke.py` 合并报 `planning_paths` 的精确位置 |
| SRC-6 | `trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md`、`references/authoring.md` | 修订路径分流与 `plan_ready` 出口说明 | 证据（当前实现） | 核对 Author 语义分流与路由合同的一致性 |
| SRC-7 | `trellis/skills/guru-team/packages/guru-approve-task-plan/SKILL.md`、`references/contract.md` | `final_plan` 消费边界与 `stale_identity` 校验说明 | 证据（当前实现） | 核对 Approval 重读、新鲜度校验与路由合同的一致性 |
| SRC-8 | `.trellis/spec/workflow/workflow-contract.md` | `#candidate-applicability-and-coverage`、`#ssot-boundary` | 约定设计（仓库规范） | 约束独立审查者延续、覆盖复用与全局 workflow SSOT 边界 |
| SRC-9 | `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md` | 独立审查者延续与 `final_plan` 绑定合同 | 约定设计（仓库规范） | 确认审查者延续与覆盖复用细则由 Architecture 包合同独占，不复制到 `workflow.md` |

术语说明：

- **Task**：整体 accepted scope 的任务身份与生命周期。
- **Delivery**：Task 内一个选定的交付切片及其结果。
- **修订路径**：`guru-author-task-plan` 的 `delivery_approval_revision`、`delivery_content_revision` 与 `delivery_delivery_plan_revision` 三个修订 profile。
- **既有合法 `final_plan` 输出**：同一 `task_ref + delivery_key` 的有效 `guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=planning, planning_purpose=final_plan)` `baseline_current` 输出，其 `freshness_identity`（以及 `impact_kind=architecture_impact` 时的 `contribution_locator`/`contribution_identity`）与当前文件一致。

## 2. 背景与问题

历史背景来自 [创作者中心 #654](https://github.com/castbox/guru_ai_roleplay/issues/654) 的规划修订现场：架构评审通过后曾触发评审结果过期与重复评审。该历史现场仅作为问题来源背景，不作为当前 `main` 的根因断言。

经核对当前 `main`（commit `3111b6d74b2b98144bf3d06ec8d097a87ac70b27`，已合入 #679、#822、#899、#944、#960），规划局部修订与新鲜度校验链路仍存在三处明确缺口：

1. **修订路径的 `plan_ready` 路由未区分“已有有效 `final_plan`”与“需重跑 `final_plan`”：** `guru-approve-task-plan/runtime/invoke.py` 将 `architecture_assessment.freshness_identity` 绑定到 `design.md` 原文字节 SHA256，并将 `reviewed_content_sha256` 绑定到三份规划文件（`prd.md`、`design.md`、`implement.md`）。但 `guru-task-plan-ready-router`（`trellis/workflows/guru-team/references/routing.md:946-950`）及相关合同（`workflow.md`、`authoring.md`、`guru-author-task-plan/SKILL.md`、`guru-approve-task-plan/SKILL.md` 与 `references/contract.md`）均无条件要求所有 Author `plan_ready` 先经过相邻的新一次 Architecture `final_plan` 再进入 Approval。当 Author 在修订路径仅完成未触及 `design.md` 与架构贡献的纯执行或等效修订，且当前已持有匹配的合法 `final_plan` 输出时，流程仍被迫重复执行 `final_plan`。
2. **`guru-approve-task-plan` 的 `stale_identity` 失配字段不够精确：** `runtime/check.py`（L34–45）将 `task_ref`、`delivery_key`、`planning_paths`、`reviewed_content_sha256` 四类失配合并报为单一 `field_path="artifact"`；`runtime/invoke.py`（L27）将 `planning_paths` 与 `reviewed_content_sha256` 失配合并报为 `field_path="planning_paths"`。两处均无法直接指出精确的客观失配字段。
3. **`workflow.md` 局部路由措辞与 step-local 延续合同存在张力：** `trellis/workflows/guru-team/workflow.md`（L1118）对 `final_plan` 缺失或过期路由写为 `Freshly invoke original Architecture final_plan 3.0`。该表述在字面上易被误读为必须新启全新审查者，与 `guru-maintain-architecture-baseline` 及 `workflow-contract.md` 的独立审查者延续规则不一致。

## 3. 目标与非目标

### 整体目标

1. 保持 `guru-task-plan-ready-router` 为薄路由，按既有 `final_plan` 输出自带的客观标识分流 `plan_ready`，消除纯执行或未触及 `design.md`/架构贡献的局部修订中不必要的 `final_plan` 重复执行。
2. 统一并细化 `guru-approve-task-plan` 中 `runtime/check.py` 与 `runtime/invoke.py` 的 `stale_identity` 客观失配字段诊断，精准报告具体失配字段与修复提示。
3. 按 SSOT 分层对齐 `trellis/workflows/guru-team/workflow.md` 中 `final_plan` 缺失或过期的延续调用表述，不复制 step-local 审查者选择细则。
4. 同步受管副本与声明平台投影，并通过定向测试与漂移检查验证全部交付结果。

### 承担范围

- 仅限 `castbox/guru-trellis` 仓库的工作流/Skill 合同、受管投影、`guru-approve-task-plan` 诊断逻辑与定向测试。

### 非目标与明确排除项

- **已覆盖的既有能力不在本单范围：** 当前 `main`（已合入 #679、#822、#899、#944、#960）已覆盖的跨会话续接、`delivery_selection` / `delivery_creation` 区分、后继差异规划与旧 Mock 失效边界。
- **明确排除的防御性设计：** 基于诚实人机协作的正常路径直接设计，不引入并发控制、同步锁、分布式锁、幂等重放协议、审核账本、摘要缓存、逐文件 hash 持久化、调用预算或轮次守卫、基础设施失败兜底或自动重试框架，也不新增审批层或绕过新鲜度校验的后门。
- **跨仓与独立性边界：** 不修改 `castbox/guru_ai_roleplay`，不实施 #654，不修改 Trellis 上游源码；独立于 #734 与 #945，互不阻塞。
- **验证边界：** 不扩展为完整多平台安装、升级或发布矩阵，也不要求与本单改动无关的双会话端到端演练或固定耗时/节省比例门槛。

### 整体完成责任

- 本 Task 计划通过单一全量 Delivery（D1）完成全部目标；D1 合并并完成 Task Completion 审核后即可进入 Closure、Finish 与 Cleanup。

## 4. 真实调用方、场景与流程

| 场景 ID | 调用方 | 前置条件 | 触发动作 | 处理行为 | 可观察结果 |
| --- | --- | --- | --- | --- | --- |
| SC-1 | Phase 1 规划修订路由（`guru-task-plan-ready-router`）与 Approval（`guru-approve-task-plan`） | 当前处于修订路径（`delivery_approval_revision`、`delivery_content_revision` 或 `delivery_delivery_plan_revision`），已持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出；仅修改 `implement.md`（或未改变 `design.md` 及适用 contribution 字节的修订） | Author 返回 `plan_ready` | `guru-task-plan-ready-router` 核对客观标识（同 `task_ref + delivery_key`、`freshness_identity` 以及 `impact_kind=architecture_impact` 时的 `contribution_locator`/`contribution_identity`）仍与当前文件一致，直接投影至 `guru-approve-task-plan:delivery_revision_reentry`；Approval 重读当前三份规划文件与架构基线/宪法，完成审查与校验 | 不重复执行 `final_plan`；`guru-approve-task-plan` 校验通过并产出新的 `planning_result_id` |
| SC-2 | Phase 1 初次规划或 `design.md`/contribution 发生字节变化时的规划路由 | 初次 `delivery_solution_planning`，或修订路径中 `design.md`/适用 contribution 发生任何字节变化（含等效措辞），或当前缺少匹配的合法 `final_plan` 输出 | Author 返回 `plan_ready`；或调用方错误沿用旧 `final_plan` 输出进入 Approval | `guru-task-plan-ready-router` 将其投影至原 Architecture `final_plan`；若错误沿用旧 `final_plan` 输出调用 `guru-approve-task-plan/runtime/invoke.py`，脚本校验 `design.md` 字节 SHA256 失配 | 正常路由进入 Architecture `final_plan`；沿用旧 `final_plan` 调用 Approval 时返回 `stale_identity`（退出码 `3`，`field_path="architecture_assessment"`） |
| SC-3 | `guru-approve-task-plan` 校验命令（`check-planning-approval.sh` / `runtime/check.py`） | 任务存在已记录的 `planning-approval.json` 私有检查点，其中 `task_ref`、`delivery_key`、`planning_paths` 或 `reviewed_content_sha256` 之一与当前实时事实失配 | 执行 `check-planning-approval` | `runtime/check.py` 按项独立校验上述四个字段，遇到首个失配项立即抛出 `CommandError("stale_identity", <精确字段名>, <修复提示>, 3)` | 退出码为 `3`，错误 `code="stale_identity"`，`field_path` 精确为 `task_ref`、`delivery_key`、`planning_paths` 或 `reviewed_content_sha256`（不再合并报为 `artifact`），并附明确修复提示 |
| SC-4 | `guru-approve-task-plan` 公共调用（`invoke.sh` / `runtime/invoke.py`） | 调用 `invoke.py` 校验 `owner_result` 与当前规划文件集合，其中 `planning_paths` 或 `reviewed_content_sha256` 失配 | 执行 `invoke.sh` | `runtime/invoke.py` 将 `planning_paths` 与 `reviewed_content_sha256` 拆开校验，分别抛出对应 `field_path` 的 `stale_identity` 错误（保留既有 `architecture_assessment`、`owner_result` 等精确字段） | 退出码为 `3`，错误 `code="stale_identity"`，`field_path` 精确区分 `planning_paths` 与 `reviewed_content_sha256`，并附明确修复提示 |
| SC-5 | 规划执行/审核 AI 读取 `workflow.md` 局部路由表 | 当前 `final_plan` 缺失或过期，AI 按 `workflow.md` 路由表定位下一步 | 读取 `workflow.md` 中 `final_plan` 缺失或过期路由条目 | 条目不再使用易误导为“必须新启审查者”的 `Freshly` 措辞，而是指明按 `guru-maintain-architecture-baseline` 既有独立延续与覆盖复用合同调用原 Architecture `final_plan`，不在 `workflow.md` 复制 step-local 细则 | 路由表述与 `guru-maintain-architecture-baseline/references/contract.md` 及 `workflow-contract.md#candidate-applicability-and-coverage` 一致，符合 SSOT 分层 |

## 5. 行为要求

- **REQ-1（职责归属与角色边界，来源 SRC-1、SRC-8）：**
  - `guru-author-task-plan`（Author）独占修订语义分流：任何实质需求、设计、机制或架构贡献变化返回 `requirements_ready`（回 `candidate_assessment`）；仅纯执行修复或无需求/架构语义变化的等效修订返回 `plan_ready`。Author 不判定架构基线是否有效，不跳过 Approval。
  - `guru-task-plan-ready-router`（薄路由）仅按既有 `final_plan` 输出自带的客观标识做薄投影；不评审规划语义，不修改 `plan_ready` public DTO，不重读架构基线/宪法，不替 Architecture 或 Approval 判断合规性。
  - `guru-maintain-architecture-baseline`（Architecture）独占架构影响、`final_plan` 绑定与独立审查者延续/覆盖复用判断；`workflow.md` 不复制其审查者选择细则。
  - `guru-approve-task-plan`（Approval）独占三份规划文件整体可实施性批准；始终重读当前规划文件、架构基线、设计宪法与变更合同，并由确定性脚本精确校验和报告 `stale_identity` 失配字段；脚本不判断“哪些评审结论受影响”，不持久化逐文件 hash。
- **REQ-2（`plan_ready` 修订路径薄路由分流，来源 SRC-1、SC-1、SC-2）：**
  - 当 `plan_ready` 来自修订路径（`delivery_approval_revision`、`delivery_content_revision` 或 `delivery_delivery_plan_revision`），且当前已持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出，且该输出的 `freshness_identity`（以及 `impact_kind=architecture_impact` 时附带的 `contribution_locator`/`contribution_identity`）仍与当前文件一致时，`guru-task-plan-ready-router` 直接将该既有输出投影至 `guru-approve-task-plan:delivery_revision_reentry`。
  - 在初次 `delivery_solution_planning`、`design.md` 或适用 contribution 发生任何字节变化（含等效措辞），或当前缺少匹配的合法 `final_plan` 输出时，`guru-task-plan-ready-router` 继续进入 Architecture `final_plan`。
  - 不修改 `plan_ready` public schema；不弱化 Approval 的重读要求与确定性校验。
  - 对齐 `trellis/workflows/guru-team/references/routing.md`、`trellis/workflows/guru-team/workflow.md`、`trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md`、`references/authoring.md`、`trellis/skills/guru-team/packages/guru-approve-task-plan/SKILL.md` 与 `references/contract.md`。
- **REQ-3（`guru-approve-task-plan` 精确 `stale_identity` 诊断，来源 SRC-1、SC-3、SC-4）：**
  - `runtime/check.py` 逐项校验 `task_ref`、`delivery_key`、`planning_paths`、`reviewed_content_sha256`；任一项失配时返回 `stale_identity`（退出码 `3`）及对应的精确 `field_path` 与修复提示，不再合并报为 `artifact`。
  - `runtime/invoke.py` 将 `planning_paths` 与 `reviewed_content_sha256` 拆开校验；失配时分别返回对应的精确 `field_path` 与修复提示，并保留 `architecture_assessment`、`owner_result` 等既有精确字段。
  - 确定性脚本只报告机器可判定的失配字段；受影响的评审结论与重审范围仍由原 AI 语义 owner 对照实际改动判断。
- **REQ-4（`workflow.md` `final_plan` 延续措辞对齐，来源 SRC-1、SRC-8、SRC-9、SC-5）：**
  - 更新 `trellis/workflows/guru-team/workflow.md` 中 `final_plan` 缺失或过期路由的表述，去除易误导为“必须新启审查者”的 `Freshly` 措辞，改为按 `guru-maintain-architecture-baseline` 既有独立延续与覆盖复用合同调用原 Architecture `final_plan`。
  - 不在 `workflow.md` 复制 step-local 审查者选择细则；具体判定条件继续由 `guru-maintain-architecture-baseline/references/contract.md` 与 `workflow-contract.md#candidate-applicability-and-coverage` 独占维护。
- **REQ-5（canonical 同步与受管投影一致，来源 SRC-1、AGENTS.md §7）：**
  - 所有变更先落 canonical 位置，再通过原安装/同步职责方同步 dogfood 副本（`.trellis/workflow.md`、`.trellis/guru-team/**`、`.agents/skills/**` 等）及声明平台投影，确保无漂移。

## 6. 约束与依赖

- **Public API 与 schema 兼容约束：** 不修改 `guru-author-task-plan` 的 `plan_ready` public schema；`guru-approve-task-plan` 既有 `stale_identity` 退出码 `3` 与错误码结构保持不变，仅细化 `field_path` 与修复提示，需在 Planning 阶段核对 `commands.json`、error catalog 与现有测试断言的兼容细节。
- **无新增持久化约束：** 不新增逐文件 hash 持久化、审核账本、摘要缓存或新公共输出字段。
- **安装与同步约束：** 按 AGENTS.md §7，改动 canonical 位置后通过原安装职责方同步 dogfood 与声明平台投影，不手工拼补受管副本。
- **外部依赖：** 依赖本仓库既有 Python 测试运行环境与 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`；无外部服务、数据库或上游 Trellis 源码变更依赖。

## 7. 可观察验收与验证方式

| AC ID | 对应要求 / 场景 | 验证入口与输入 | 预期可观察结果 | 适用证据边界 |
| --- | --- | --- | --- | --- |
| AC-1 | REQ-1、REQ-2 / SC-1、SC-2 | `guru-approve-task-plan` 自动化单元测试：场景 A 仅修改 `implement.md` 且 `design.md` 未变，沿用匹配的 `final_plan` 输出进入 `delivery_revision_reentry`；场景 B 修改 `design.md` 后沿用旧 `final_plan` 输出进入 `delivery_revision_reentry` | 场景 A 校验通过并产出新的 `planning_result_id`；场景 B 返回 `stale_identity`（退出码 `3`，`field_path="architecture_assessment"`） | 自动化包测试 + 人工/AI 逐文件核对 `routing.md`、`workflow.md`、`authoring.md`、`guru-author-task-plan/SKILL.md` 及 `guru-approve-task-plan`（`SKILL.md` 与 `references/contract.md`）合同一致 |
| AC-2 | REQ-3 / SC-3、SC-4 | `guru-approve-task-plan` 单元测试：分别构造 `check.py` 的 `task_ref`、`delivery_key`、`planning_paths`、`reviewed_content_sha256` 失配，以及 `invoke.py` 的 `planning_paths`、`reviewed_content_sha256` 失配 | 六种失配均返回退出码 `3`、`code="stale_identity"` 及各自精确的 `field_path` 与明确修复提示 | `guru-approve-task-plan` 单元测试执行结果 |
| AC-3 | REQ-4 / SC-5 | 检查 `trellis/workflows/guru-team/workflow.md` 与受管副本 `.trellis/workflow.md` 中 `final_plan` 缺失或过期路由条目 | 已去除 `Freshly` 措辞，指向原 Architecture `final_plan` 的既有独立延续与覆盖复用合同，且未在 `workflow.md` 复制 step-local 审查者选择细则 | diff 核对与 canonical/dogfood 字节一致检查 |
| AC-4 | REQ-5 | 通过原安装职责方同步 dogfood 与声明平台投影后，执行 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 及受影响包定向测试 | 漂移检查与受影响包定向测试全部通过 | 定向同步与回归验证；不扩展为完整多平台安装/升级/发布矩阵 |

## 8. 实际未决项

当前无阻塞开工的产品需求未决项。`check.py` 与 `invoke.py` 精确 `field_path` 命名与既有错误目录、测试的兼容细节在 Delivery Planning 阶段按包合同核对并落地。
