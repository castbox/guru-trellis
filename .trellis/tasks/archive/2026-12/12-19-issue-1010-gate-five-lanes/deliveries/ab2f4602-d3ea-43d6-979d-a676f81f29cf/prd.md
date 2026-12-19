# Delivery D1 需求：Guru Team 入口五路径分流与写作规范首读收窄 (#1010)

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-19-issue-1010-gate-five-lanes/prd.md`（`sha256:17402c776dec41c369a56f7f72786863dde7cd33f8766c9cbd804f2173815b78`）
- **DeliveryKey**：`task_id=issue-1010-gate-five-lanes`，`lifecycle_generation=0`，`delivery_id=ab2f4602-d3ea-43d6-979d-a676f81f29cf`
- **`planning_root`**：`deliveries/ab2f4602-d3ea-43d6-979d-a676f81f29cf`
- **`scope_ref.anchors`**：`["AC-01", "AC-02", "AC-03", "AC-04", "AC-05"]`

| 稳定标识 | Locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| `SRC-ISSUE-1010` | `castbox/guru-trellis#1010` | 行为要求 1–5、约束、验收 1–5 | 要求 | 本批全量单切片需求与可观察验收权威 |
| `SRC-TASK-PRD` | `.trellis/tasks/12-19-issue-1010-gate-five-lanes/prd.md` | §1–§8 | 要求 | 已接受整体范围与 `REQ-01`–`REQ-05`、`AC-01`–`AC-05` |
| `SRC-WORKFLOW` | `trellis/workflows/guru-team/workflow.md` | Gate、0.5、Phase Index、`[workflow-state:no_task]`、No-Task entry、`Manual Git/GitHub Operations` | 约定设计 | 全局路由 SSOT 及 Hook 注入来源 |
| `SRC-AGENTS` | `AGENTS.md` | §1、§2.1、§3、§7、§8 | 约定设计 | 上游 Trellis Hook 不修改边界与受管同步抗漂移边界 |
| `SRC-CONST` | `docs/architecture/00-foundation/design-constitution.md` | `guru-trellis-design-constitution-v1` | 约定设计 | 五项设计原则与最小必要复杂度准入 |

术语与整体 Task PRD §1 保持一致（无 Task 顶层路径 ①–⑤、路径 ③ 两层解耦、工程类实质输出 vs 纯事务短问答）。

## 2. 整体与本批目标、非目标

- **整体目标**：解决 Guru Team 无 Task 入口把探索/诊断、全仓扫描、独立外部运维和仅建 Issue 误拉入 `guru-select-workflow-mode` 的系统性摩擦，并免除纯事务短问答的首轮写作规范读盘。
- **本批独立交付目标（全量 D1）**：单次全量闭环覆盖整体需求 `REQ-01`–`REQ-05` 与全部 `AC-01`–`AC-05`，完成后无剩余业务切片。
- **本批排除项（承接整体非目标）**：
  - 不新增 `guru-*` Skill、typed exit、Schema/DTO 或关键词扫描器；
  - 不修改上游 Trellis hooks（`.agents/hooks/session-start.py` 等）；
  - 不批量修改 40 个 `trellis/skills/guru-team/packages/*/SKILL.md` 的写作规范首读说明；
  - 不削弱路径 ⑤ 既有质量门禁；不承担 `#1008` 投影白名单或 `v0.8.0` 断代重构；不顺带修复无关历史文本锁死测试的基线既有失败。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：尚无前序 Delivery（本批为首次全量 D1）。
- **本批起点**：已同步基线 `main@40364cae77c470395903129b056552034e6fbea6`，隔离工作树 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/issue-1010-gate-five-lanes`，分支 `codex/1010-gate-five-lanes`。
- **外部依赖**：无跨仓或外部服务新增依赖；依赖本仓既有 `apply.sh`、`check-dogfood-overlay-drift.sh` 与受影响 Python `unittest` 套件。
- **剩余责任与整体 Completion 条件**：本批为全量 D1；当 D1 通过独立两波三视角 Branch Review、PR 合入 `main` 且整单 `guru-review-task-completion` 验证 `AC-01`–`AC-05` 全部满足时，整项 Task 可完成收口。

## 4. 本批调用方、场景与流程

本批完整承接 Task PRD §4 全部 6 个真实调用方场景：
- **SC-01（探索、调研、故障排查与全仓专题扫描）**：无 Task 会话中用户排查故障、追问“怎么修”、对比技术方案或要求全仓只读扫描 → Gate 命中路径 ①，直接只读执行（可按需使用只读子 Agent），不进 `guru-select-workflow-mode` / `Sync` / `Discovery` / `Clarify`，不受脏工作区或非变更分支阻塞，零仓库写入、零外部写副作用。
- **SC-02（探索收敛后的防抢跑跃迁）**：路径 ① 产出方案对比后，用户仅回复简短方向（如“方案 A”、“按这个思路”）未指定落地形式 → 禁止自动拉起 `standard_intake`，单句请用户确认落点（建 Issue / `task-free` / `standard_intake` / 非代码运维 / 仅留结论）。
- **SC-03（独立外部操作与非代码运维）**：用户要求执行云端基础设施、K8s/容器/镜像、数据库/远程配置、本地工具或独立 Git/GitHub 操作 → 命中路径 ③，不进 `guru-select-workflow-mode`；优先命中仓库专项 Skill，否则执行四步安全边界（只读核查 → 精确预览 → 当前对话写副作用确认 → 执行并回读验证）；独立 Git/GitHub 操作继续沿原位保留的 `### Manual Git/GitHub Operations` 子契约执行。
- **SC-04（Issue 创建与修订）**：仅建 Issue → 路径 ④ 直入 `guru-create-issue`（`issue_creation_direct`）止于 `created`；建单并开工 → 建单回读后进路径 ⑤；已有 Issue 正文修订 → 沿原 `guru-clarify-requirements` 修订契约；均不绕道 `guru-select-workflow-mode` → `standard_intake`。
- **SC-05（已拍板仓库变更交付，含暂缓写盘规划）**：明确要修改仓库跟踪文件或明确启动正式研发交付规划（即便暂缓落盘写文件）→ 命中路径 ⑤，经既有活跃 Task / 未完结归档 / Reactivate 优先检查后调用 `guru-select-workflow-mode`，全链尊重暂缓写盘约束。
- **SC-06（纯事务短问答 vs 工程实质输出）**：纯事务短问答免除首轮强制读取 `clear-technical-writing.md`；工程/文档/代码/Issue/PR/方案/评审类实质输出在首次生成前完整读取该规范（同会话复用、恢复/压缩后重读与子 Agent 独立读取不变）。

## 5. 完整行为、条件与约束

1. **REQ-01（五路径互斥 Gate）**：在 `trellis/workflows/guru-team/workflow.md` 保留显式维护（`guru-upgrade-tools`、`guru-upgrade-installation`、`guru-maintain-legacy-task`）与显式按名调用编排（`guru-orchestrate-issue-dag`、`guru-orchestrate-issue-sequence`）直入入口；其余无 Task 请求按路径 ①–⑤ 互斥分流；明文闭合 `guru-qualify-root-cause` 声明的“直接故障排查入口”与“全仓专题只读扫描（路径 ①）vs 定向变更/实现审核（路径 ②）”边界。
2. **REQ-02（路径 ③ 两层解耦）**：在 `trellis/workflows/guru-team/workflow.md` 全局集成边界中，顶层定义通用独立外部操作与非代码运维边界（专项 Skill 优先 + 四步安全边界 + 严格脱敏 + 禁止隐式串联写操作 + 不声明研发门禁通过）；子层原位保留 `### Manual Git/GitHub Operations` 标题与 `#manual-gitgithub-operations` 锚点及全部既有 Git/GitHub 7 类操作核查表、自动链失败停止规则、`Git/GitHub result` + `Workflow residue` 双报告与已合并 PR 恢复入口。
3. **REQ-03（跃迁与防抢跑）**：停留在“为什么 / 现状 / 方案 / 怎么修 / 要不要做”留在路径 ①；收敛后简短方向回复单句确认落点不抢跑；明确修改仓库跟踪文件或启动正式立项规划（含暂缓写盘）必须进入路径 ⑤，禁止借路径 ① 写仓库文件或跳过质量门禁。
4. **REQ-04（去冲突与 `no_task` 对齐）**：删除 `trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md` 中 pre-`#887` 建 Issue 须先选 `standard_intake` 条款；在该 `SKILL.md`、`references/contract.md` 与 `trellis/presets/guru-team/spec/workflow/workflow-contract.md` 同步限定模式选择器仅适用于路径 ⑤，明文排除路径 ① / ③ / ④；收窄 `workflow.md` 0.5 节 `discussion, draft-only work` 仅面向已明确进入完整 Intake 的草稿编写；更新 `Phase Index`、`[workflow-state:no_task]` 与 `No-Task entry`，明确列出路径 ①–④ 不调用模式选择器并覆盖上游 `<task-status>` 建 Task 旧引导。
5. **REQ-05（写作规范首读收窄）**：同步更新 `trellis/presets/guru-team/spec/workflow/clear-technical-writing.md`（§2、`GTW-009`、§5）、`trellis/workflows/guru-team/workflow.md`（`Phase Index` 及续接引用）与 `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`（受管 `AGENTS.md` 区块及本仓 `AGENTS.md`）；工程类实质输出必读，纯事务短问答免读；不批量修改 40 个 `guru-*` `SKILL.md`。
6. 来源设计承诺的唯一处置见本批 `design.md` §3。

## 6. 本批验收、验证方式与未决项

- **AC-01（对应 REQ-01 / REQ-03 / REQ-04）**：更新并执行 `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`，通过真实 `session-start.py` 与 `inject-workflow-state.py` 注入输出验证 `Phase Index` 与 `[workflow-state:no_task]` 覆盖 5 路径分流、非变更路径不诱导调用 `guru-select-workflow-mode` 且显式压过建 Task 偏置。
- **AC-02（对应 REQ-04）**：核对 `guru-select-workflow-mode/SKILL.md`、`references/contract.md`、`workflow.md` 与 `workflow-contract.md` 已删除 pre-`#887` 建 Issue 冲突且明文排除路径 ① / ③ / ④；运行 `guru-select-workflow-mode/tests/test_contract.py` 与 `test_runtime.py`，确认 3 个 `typed_exit` 与公共 DTO 契约零破坏。
- **AC-03（对应 REQ-02）**：运行 `trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py` 与 `test_434_workflow_prose.py` 适用用例，确认路径 ③ 两层解耦清晰、既有 Git/GitHub 7 类操作边界与双报告规范保持、且 `#manual-gitgithub-operations` 锚点及 `references/routing.md`、`guru-create-task-commit/SKILL.md` 与平台 overlay 无断链。
- **AC-04（对应 REQ-05）**：核对 `clear-technical-writing.md`、`workflow.md` `Phase Index`、`preset_managed_inventory.py` 与本仓 `AGENTS.md` 表述一致，且未扩散改动 40 个 `guru-*` `SKILL.md`（除本单显式范围的 `guru-select-workflow-mode`）；运行 `trellis/skills/guru-team/tests/test_active_task_continuation_integration.py` 与受管同步相关单测通过。
- **AC-05（对应 REQ-01–REQ-05）**：通过适用受管同步入口同步 dogfood 与平台投影，并运行 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 与 `git diff --check` 验证零漂移。
- **实际未决项**：无。

## 7. Canonical 引用与本轮差额

| Authority / 文档 | Locator | 本轮差额或无影响依据 |
| --- | --- | --- |
| Design Constitution | `docs/architecture/00-foundation/design-constitution.md` | 无修改；本轮遵守 `cohesion-change-isolation`、`minimum-necessary-complexity`、`debt-one-way-convergence`（零新增 Skill/DTO/Schema，原位删除 pre-`#887` 冲突）。 |
| Issue 审核、评论与开工复核 | `docs/architecture/03-domains/issue-review-intake.md` | 无架构拓扑变化；本轮清除 `guru-select-workflow-mode` 对 `#887` 直入建单的文案冲突，与该单元 `#887` 定义保持一致。 |
| 当前步骤上下文与出口查询 | `docs/architecture/03-domains/workflow-context.md` | 无接口与提取边界变化；`Phase Index` 与 `[workflow-state:no_task]` 继续沿原提取机制由上游 hook 注入。 |
| RDT（`required-contract-reading` / `issue-content` / `local-fix-intake`） | `docs/requirements/current/required-contract-reading.md`、`docs/requirements/current/issue-content.md`、`docs/requirements/current/local-fix-intake.md` | 本轮属于工作流入口分流与规范首读边界的局部规约收敛，不新增公共 Skill/Schema/协议接口；是否需要任务级知识贡献将在 Architecture 独立评估后确认（预期无架构基线变更，`no_architecture_impact` / `no_docs_update_needed` 或按评估结果处理）。 |
