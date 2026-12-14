# D1：规划局部修订定向路由、精确 stale_identity 诊断与 final_plan 延续对齐需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：Task `964-plan-revision-stale-identity`（`lifecycle_generation=0`），权威文件 `.trellis/tasks/12-14-964-plan-revision-stale-identity/prd.md`。
- **当前 Delivery 身份**：`delivery_key={"task_id":"964-plan-revision-stale-identity","lifecycle_generation":0,"delivery_id":"faed1923-f2f5-471a-be48-6fbfd314e4d6"}`，`planning_root=deliveries/faed1923-f2f5-471a-be48-6fbfd314e4d6`，`scope_ref.anchors=["REQ-1","REQ-2","REQ-3","REQ-4","REQ-5","AC-1","AC-2","AC-3","AC-4"]`。

| 标识 | Locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| SRC-1 | `https://github.com/castbox/guru-trellis/issues/964` | 全文 | 要求（Direct Source）+ 约定设计约束（职责归属与角色边界） | 本批唯一业务需求与职责边界权威来源 |
| SRC-2 | `.trellis/tasks/12-14-964-plan-revision-stale-identity/prd.md` | §1–§8（`REQ-1`–`REQ-5`、`AC-1`–`AC-4`） | 要求（已接受整体 Task PRD） | 本批全量承接的整体需求定义 |
| SRC-3 | `trellis/workflows/guru-team/references/routing.md` | `#guru-task-plan-ready-router`（L946–950） | 证据（当前实现） | 改造 `plan_ready` 修订路径薄路由分流 |
| SRC-4 | `trellis/workflows/guru-team/workflow.md` | Phase 1 路由说明与局部路由表（含 L1118） | 证据（当前实现） | 对齐 `plan_ready` 修订路径与 `final_plan` 延续表述 |
| SRC-5 | `trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md`、`references/authoring.md` | `plan_ready` 出口与修订路径分流 | 证据（当前实现） | 对齐 Author 合同与薄路由分流边界 |
| SRC-6 | `trellis/skills/guru-team/packages/guru-approve-task-plan/SKILL.md`、`references/contract.md`、`runtime/check.py`、`runtime/invoke.py`、`errors/catalog.json` | 校验逻辑、合同与错误目录 | 证据（当前实现） | 细化 `stale_identity` 精确 `field_path` 诊断并对齐合同 |
| SRC-7 | `.trellis/spec/workflow/workflow-contract.md` | `#candidate-applicability-and-coverage`、`#ssot-boundary` | 约定设计（仓库规范） | 约束 SSOT 分层与独立审查者延续边界 |
| SRC-8 | `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md` | 独立审查者延续与 `final_plan` 绑定合同 | 约定设计（仓库规范） | 确认 Architecture 独占审查者延续判定细则 |

术语沿用整体 Task PRD §1 定义（`Task`、`Delivery`、修订路径、既有合法 `final_plan` 输出）。

## 2. 整体与本批目标、非目标

- **问题背景与整体目标**：解决当前 `main`（`3111b6d74b2b98144bf3d06ec8d097a87ac70b27`）在规划局部修订与新鲜度校验中的三处缺口：修订路径 `plan_ready` 无条件重跑 `final_plan`、`guru-approve-task-plan` 的 `stale_identity` 失配字段合并过粗、以及 `workflow.md` 中 `Freshly invoke` 措辞与独立审查者延续规则存在张力。
- **本批（全量 D1）独立交付目标**：一次性交付全部 `REQ-1`–`REQ-5` 与 `AC-1`–`AC-4`，涵盖 canonical 工作流/Skill 合同更新、`guru-approve-task-plan` `runtime/check.py` 与 `runtime/invoke.py` 精确 `stale_identity` 诊断、自动化单元测试、受管 dogfood 与声明平台投影同步及漂移验证。
- **本批排除项与整体非目标**：保留整体 Task PRD §3 全部非目标与明确排除的防御性设计；不修改 `plan_ready` public schema；不引入逐文件 hash 持久化、锁、账本、缓存、预算守卫或后门；不修改 `castbox/guru_ai_roleplay` 或上游 Trellis 源码；不扩展为完整多平台安装/升级/发布矩阵。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序结果**：本批为 Task 首个全量切片（D1），尚无前序 Delivery 交付结果。
- **本批起点与输入**：基于同步后的 `main`（`3111b6d74b2b98144bf3d06ec8d097a87ac70b27`）及已接受的整体 Task PRD，在独立工作树 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/964-plan-revision-stale-identity`（分支 `feat/964-plan-revision-stale-identity`）内开展。
- **依赖与边界**：依赖本仓库既有 `guru-approve-task-plan` 测试夹具与原安装同步入口；不依赖 #734 或 #945。
- **剩余责任与整体 Completion 条件**：本批为全量交付，无拆分留给后续 Delivery 的功能项；D1 通过独立 Branch Review 并合并至 `main`，且 Task Completion 核验全部 `REQ-1`–`REQ-5` 与 `AC-1`–`AC-4` 后即满足整体完成条件。

## 4. 本批调用方、场景与流程

| 场景 ID | 调用方 | 前置条件 | 触发动作 | 处理行为 | 可观察结果 |
| --- | --- | --- | --- | --- | --- |
| D1-SC-1 | `guru-task-plan-ready-router` 与 `guru-approve-task-plan` | 修订路径（`delivery_approval_revision` / `delivery_content_revision` / `delivery_delivery_plan_revision`），已持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出，且仅修订 `implement.md`（`design.md` 及适用 contribution 字节未变） | Author 返回 `plan_ready` | 路由核对既有 `final_plan` 输出的 `task_ref`、`delivery_key`、`freshness_identity`（及 `impact_kind=architecture_impact` 时的 `contribution_locator`/`contribution_identity`）与当前文件一致，直接投影至 `guru-approve-task-plan:delivery_revision_reentry`；Approval 重读三份规划文件与架构基线/宪法并完成审批 | 不重复调用 `final_plan`；Approval 校验通过并产出新的 `planning_result_id` |
| D1-SC-2 | `guru-task-plan-ready-router` 与 `guru-approve-task-plan` | 初次 `delivery_solution_planning`；或修订路径中 `design.md`/适用 contribution 字节发生变化；或缺少匹配的合法 `final_plan` 输出 | Author 返回 `plan_ready`；或调用方携带旧 `final_plan` 进入 `guru-approve-task-plan/runtime/invoke.py` | 路由将 `plan_ready` 投影至原 Architecture `final_plan`；若直接携带旧 `final_plan` 调用 `invoke.py`，脚本比对 `design.md` 字节 SHA256 失败 | 路由进入 Architecture `final_plan`；旧 `final_plan` 调用 Approval 时返回退出码 `3`、`code="stale_identity"`、`field_path="architecture_assessment"` |
| D1-SC-3 | `guru-approve-task-plan/runtime/check.py` 调用方 | 私有检查点 `planning-approval.json` 中 `task_ref`、`delivery_key`、`planning_paths` 或 `reviewed_content_sha256` 之一失配 | 执行 `check-planning-approval.sh` | 按项依次独立校验 `task_ref`、`delivery_key`、`planning_paths`、`reviewed_content_sha256`，首个失配即抛出精确 `field_path` 的 `stale_identity` | 返回退出码 `3`、`code="stale_identity"`，`field_path` 精确为失配字段名（非 `artifact`），并附明确修复提示 |
| D1-SC-4 | `guru-approve-task-plan/runtime/invoke.py` 调用方 | `owner_result` 与当前规划文件的 `planning_paths` 或 `reviewed_content_sha256` 失配 | 执行 `invoke.sh` | 将 `planning_paths` 与 `reviewed_content_sha256` 拆开校验，保留既有 `owner_result` 与 `architecture_assessment` 校验 | 返回退出码 `3`、`code="stale_identity"`，`field_path` 精确为 `planning_paths` 或 `reviewed_content_sha256`，并附明确修复提示 |
| D1-SC-5 | 读取 `workflow.md` 路由表的执行/审核 AI | 当前 `final_plan` 缺失或过期 | 读取 `workflow.md` 局部路由表 | 路由条目去掉 `Freshly` 措辞，指明按 `guru-maintain-architecture-baseline` 既有独立延续与覆盖复用合同调用原 Architecture `final_plan`，不复制 step-local 细则 | 与 Architecture 合同及 `workflow-contract.md` 一致 |

## 5. 完整行为、条件与约束

1. **职责边界约束（对应 `REQ-1`）**：完整保留 Issue #964 四角色独占职责表，具体设计落点在后续 D1 `design.md` §3（唯一来源设计处置）逐项落地。
2. **`plan_ready` 修订路径薄路由（对应 `REQ-2`）**：
   - 仅当同时满足四项客观条件时，才直接投影至 `guru-approve-task-plan:delivery_revision_reentry`：
     1. `plan_ready` 来自修订路径（`delivery_approval_revision`、`delivery_content_revision` 或 `delivery_delivery_plan_revision`）；
     2. 当前已持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出；
     3. 该输出的 `freshness_identity` 仍与当前 `design.md` 原文字节一致；
     4. 当 `impact_kind=architecture_impact` 时，其 `contribution_locator`/`contribution_identity` 仍与当前 contribution 文件一致。
   - 其余任一情形（初次 `delivery_solution_planning`、`design.md` 或适用 contribution 发生任何字节变化（含等效措辞）、缺少匹配合法 `final_plan` 输出）均投影至 Architecture `final_plan`。
   - 同步更新 `routing.md`、`workflow.md`、`guru-author-task-plan/SKILL.md`、`references/authoring.md`、`guru-approve-task-plan/SKILL.md` 与 `references/contract.md`。不改 `plan_ready` public schema；不弱化 Approval 重读与确定性校验。
3. **`stale_identity` 精确字段报告（对应 `REQ-3`）**：
   - `runtime/check.py` 拆分为独立判断，按固定顺序检查 `task_ref` → `delivery_key` → `planning_paths` → `reviewed_content_sha256`，分别返回退出码 `3`、`code="stale_identity"`、对应精确 `field_path` 及具体修复提示。
   - `runtime/invoke.py` 将 `owner["planning_paths"] != paths` 与 `owner["reviewed_content_sha256"] != file_set(repo, paths)` 拆开，分别返回 `field_path="planning_paths"` 与 `field_path="reviewed_content_sha256"`（保留 `owner_result`、`architecture_assessment` 等既有精确字段）。
   - 确定性脚本不判断受影响评审结论，不持久化逐文件 hash。
4. **`workflow.md` `final_plan` 延续措辞（对应 `REQ-4`）**：
   - 将 `trellis/workflows/guru-team/workflow.md` L1118 的 `Freshly invoke original Architecture final_plan 3.0` 更新为按 `guru-maintain-architecture-baseline` 既有独立延续与覆盖复用合同调用原 Architecture `final_plan` 3.0；不复制 step-local 审查者选择细则。
5. **受管同步约束（对应 `REQ-5`）**：
   - 所有改动先改 canonical 源，再通过原安装职责方同步 dogfood 与声明平台投影（`antigravity`、`claude`、`codex`、`cursor`），并验证无漂移。

## 6. 本批验收、验证方式与未决项

| AC ID | 对应要求 / 场景 | 验证入口与输入 | 预期观察结果 |
| --- | --- | --- | --- |
| D1-AC-1 | REQ-1、REQ-2 / D1-SC-1、D1-SC-2 | `guru-approve-task-plan` 单元测试：仅改 `implement.md` 沿用匹配 `final_plan` 进入 `delivery_revision_reentry`；改 `design.md` 沿用旧 `final_plan` 进入 `delivery_revision_reentry`；并逐文件核对六份合同文档 | 仅改 `implement.md` 时校验通过并产出新 `planning_result_id`；改 `design.md` 时返回 `stale_identity`（exit `3`，`field_path="architecture_assessment"`）；六份合同一致 |
| D1-AC-2 | REQ-3 / D1-SC-3、D1-SC-4 | `guru-approve-task-plan` 单元测试：分别构造 `check.py` 的 4 类失配与 `invoke.py` 的 2 类失配 | 全部返回 exit `3`、`code="stale_identity"` 及各自精确 `field_path` 与具体修复提示 |
| D1-AC-3 | REQ-4 / D1-SC-5 | 检查 canonical 与 dogfood `workflow.md` | 去除 `Freshly` 措辞，指向原 Architecture 延续合同，未复制 step-local 细则，且 canonical/dogfood 字节一致 |
| D1-AC-4 | REQ-5 | 同步 dogfood 与声明平台投影后运行 `check-dogfood-overlay-drift.sh` 及受影响包测试 | 漂移检查与定向测试全部通过 |

**未决项**：无阻塞开工的产品需求未决项。关于 `docs/architecture/01-current/system.md`、`docs/architecture/06-governance/change-contract.md` 及 `docs/requirements|design|test/current/task-delivery-lifecycle.md` 是否需本轮同步更新，将由独立 Architecture `candidate_assessment` 与后续方案设计阶段按权威边界确认。

## 7. Canonical 引用与本轮差额

| 权威体系 | 命中 Locator 与章节 | 本轮实际差额或无影响依据 |
| --- | --- | --- |
| Architecture Baseline | `docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/01-current/system.md`（L305 规划修订与 `final_plan` 路由）、`docs/architecture/06-governance/change-contract.md`（L9、L42、L57） | 命中 `plan_ready` → `final_plan` → `Approval` 路由边界描述；本批在修订路径且 `design.md`/contribution 字节未变时允许薄路由直接投影既有合法 `final_plan` 至 `Approval:delivery_revision_reentry`，不改 `final_plan` 的 `candidate_assessment` 分离边界、不改 schema/DTO、不弱化 Approval 重读；是否需要更新 `system.md`/`change-contract.md` 待独立 Architecture `candidate_assessment` 裁定 |
| RDT Requirements | `docs/requirements/current/task-delivery-lifecycle.md`（L38、L245） | 命中规划完成后 `final_plan` 进入 Approval 及 `delivery_content_revision` 等义修订规则；本批落地其修订路径按客观标识复用既有合法 `final_plan` 并精确报告 `stale_identity`，设计阶段确认是否以 `delta_first` 同步该当前知识单元 |
| RDT Design | `docs/design/current/task-delivery-lifecycle.md` | 与上述 Requirements 对应的设计单元；设计阶段核对是否需同步差额 |
| RDT Test | `docs/test/current/task-delivery-lifecycle.md` | 与上述 Design 对应的测试单元；设计阶段核对是否需同步定向验证项 |
