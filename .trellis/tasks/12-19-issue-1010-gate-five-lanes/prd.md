# 重构 Guru Team 入口五路径分流并收窄写作规范首读范围 (#1010) 整体需求

## 1. 来源与术语

Direct Source：`castbox/guru-trellis#1010`（disposition：`exact_source`），代码基线 `main@40364cae77c470395903129b056552034e6fbea6`。

| 稳定标识 | Locator | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| `SRC-ISSUE-1010` | `https://github.com/castbox/guru-trellis/issues/1010` | 全部正文（背景、目标与范围、行为要求 1–5、约束、验收） | 要求 | 定义本 Task 唯一权威整体需求、非目标与验收边界 |
| `SRC-ISSUE-1010-REV` | `https://github.com/castbox/guru-trellis/issues/1010#issuecomment-7865674616` | 独立复核结论 | 证据 | 确认路径 ③ 两层解耦、40 个 Skill 不扩散改动及行为验收口径 |
| `SRC-WORKFLOW` | `trellis/workflows/guru-team/workflow.md` | `Guru Team Gate`、`0.5`、`Phase Index`、`[workflow-state:no_task]`、`No-Task entry`、`Manual Git/GitHub Operations` | 约定设计 | 约束全局入口、锚点 `#manual-gitgithub-operations` 兼容与 Hook 注入载体 |
| `SRC-AGENTS` | `AGENTS.md` | §1 官方 Trellis 优先、§2.1 诚实协作、§3 Skill-first、§7 抗漂移、§8 非 hack 扩展 | 约定设计 | 禁止修改上游 Trellis hooks；仅改 Guru canonical 源并同步受管投影 |
| `SRC-CLEAN` | `.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` | 6 项正向要求、9 类负向信号、四层边界 | 约定设计 | 严禁新增 Skill/DTO/Schema/关键词脚本或无依据防御设计 |

关键术语：
- **无 Task 顶层路径（路径 ①–⑤）**：在无当前活跃 Task 时，除既有显式维护与编排直入入口外，Guru Team Gate 对请求的 5 条互斥分类路径。
- **路径 ③ 两层解耦**：顶层定义通用独立外部操作与非代码运维四步边界，子层原位保留 `### Manual Git/GitHub Operations`（`#manual-gitgithub-operations`）专门承接 Git/GitHub 手动操作与自动链中断规则。
- **工程类实质输出 vs 纯事务短问答**：前者指工程说明、需求/设计/测试文档、代码改动解释与注释、审查报告、Issue、PR、任务产物与技术方案类输出；后者指简单事实查询、时间换算与非研发通用短回复。

## 2. 背景与问题

当前 `main@40364cae7` 的 Guru Team 无 Task 入口把绝大多数非闲聊请求压入 `guru-select-workflow-mode`（`task_free` / `standard_intake`），存在 5 个源码级缺口：

1. **探索与变更规划混为同一 `change intent`**：`trellis/workflows/guru-team/workflow.md` 与 `trellis/presets/guru-team/spec/workflow/workflow-contract.md` 把所有需求讨论、方案设计与规划（含暂缓写盘）一律归为 `change intent`，导致排查故障、询问“怎么修”、技术可行性对比和全仓专题只读扫描被迫进入变更流程；同时 `guru-qualify-root-cause/SKILL.md` 引用了“直接故障排查入口”，但 Gate 并未定义。
2. **模式选择器残留 pre-`#887` 建单冲突且无非变更退出**：`trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md` 仍残留“创建 Issue 须先选 `standard_intake`”的旧条款，与 `#887` 确立的 `guru-create-issue`（`issue_creation_direct`）冲突；且选择器仅输出 `standard_intake` / `task_free` / `blocked`，误入即锁死在重型前置链或 `task_free` worktree 约束中。
3. **`no_task` 注入文本未覆盖非变更路径并受上游 `<task-status>` 偏置影响**：`Phase Index` 与 `[workflow-state:no_task]` 每轮强调 `guru-select-workflow-mode`，未明确列出探索/诊断、全仓扫描与非代码运维免入选择器，也未在 Guru 规则层显式压过上游 `session-start.py` `<task-status>` 的“简单对话询问是否建 Trellis task”旧引导。
4. **非代码运维与全仓扫描缺少一等归属**：`### Manual Git/GitHub Operations` 仅面向 Git/GitHub 与自动链停止，未覆盖 AWS/K8s/数据库/远程配置/本地工具等独立外部操作；全仓专题扫描也易误触面向 diff/PR/指定文件的 `guru-review-change`。
5. **清晰技术写作规范对纯事务短问答无差别触发首读**：`clear-technical-writing.md`（`GTW-009`）、`workflow.md` `Phase Index` 与 `preset_managed_inventory.py` 受管 `AGENTS.md` 区块目前对所有短问答均要求先完整读盘。

## 3. 目标与非目标

### 整体目标与承担范围
1. 重构 `workflow.md` 无 Task 入口为职责单归属的 5 条互斥一等路径，保留既有显式维护与编排直入入口，确立“探索 → 交付”跃迁与防抢跑规则。
2. 收窄 `guru-select-workflow-mode` 仅服务路径 ⑤（仓库变更交付），删除 pre-`#887` 建 Issue 冲突条款。
3. 将路径 ③ 按单一职责拆为两层：顶层定义通用独立外部操作与非代码运维边界，子层原位保留 `### Manual Git/GitHub Operations`（`#manual-gitgithub-operations` 锚点及既有子契约不变）。
4. 更新 `Phase Index`、`[workflow-state:no_task]` 与 `No-Task entry`，清晰表达 5 路径分流并显式压过上游 `<task-status>` 的建 Task 偏置。
5. 在全局入口与规范本体（`clear-technical-writing.md`、`workflow.md`、`preset_managed_inventory.py` 与本仓 `AGENTS.md`）收窄 `clear-technical-writing.md` 首读范围为工程类实质输出必读、纯事务短问答免读。
6. 同步受影响的 canonical 源、dogfood 副本、受管平台投影与行为回归测试，实现整单单切片闭环交付。

### 明确非目标
- 不新增 `guru-*` Skill、不新增 typed exit、不修改 `guru-select-workflow-mode` 公共 JSON Schema/DTO，不引入关键词扫描/打分脚本或任何状态机、锁、账本、预算、兜底机制。
- 不修改上游 Trellis 源码或上游 hook 脚本（`.agents/hooks/session-start.py` 等）。
- 不批量修改 40 个 `trellis/skills/guru-team/packages/*/SKILL.md` 的写作规范首读说明。
- 不削弱路径 ⑤（仓库变更交付）的 worktree 隔离、Planning、Architecture、Check、Branch Review、Publication 与 Completion 质量门禁。
- 不打包修复无关历史文本锁死测试的基线既有失败，不承担 `#1008` 中的投影白名单、Skill 合并或 `v0.8.0` 断代重构。

## 4. 真实调用方、场景与流程

- **SC-01（探索、诊断与全仓专题扫描）**：
  - 调用方：业务仓或本仓用户在无 Task 会话发起故障排查、追问“怎么修”、方案可行性对比或全仓专题只读扫描。
  - 前置条件：无相关活跃 Task。
  - 触发动作：Agent 经 `Phase Index` / `[workflow-state:no_task]` 读取 Guru Team Gate。
  - 处理行为：命中路径 ①，直接只读执行（可按需派发只读子 Agent），不调用 `guru-select-workflow-mode` / `guru-sync-base` / `guru-discover-change-context` / `guru-clarify-requirements`，不受脏工作区或非变更分支阻塞。
  - 可观察结果：零仓库写入、零外部写副作用，直接产出事实、根因、扫描结果或方案对比。
- **SC-02（探索收敛后的防抢跑跃迁）**：
  - 调用方：路径 ① 刚产出方案对比后，用户仅回复简短方向（如“方案 A”、“按这个思路”），未指定落地形式。
  - 触发动作：Agent 判定跃迁条件。
  - 处理行为：禁止自动拉起 `standard_intake` 前置链；用一句话请用户选定落点（先建 Issue / `task-free` 局部改 / `standard_intake` 正式任务 / 非代码运维 / 仅留结论）。
  - 可观察结果：用户明确落地形式后再进入对应路径 ③ / ④ / ⑤。
- **SC-03（独立外部操作与非代码运维）**：
  - 调用方：用户要求操作云端资源（如 AWS）、K8s/容器/镜像、数据库/远程配置、本地工具或独立 Git/GitHub 操作。
  - 触发动作：命中路径 ③。
  - 处理行为：不调用 `guru-select-workflow-mode`；若命中仓库专项 Skill 则转专项 Skill；否则按顶层四步边界（只读核查 → 精确预览目标/命令/参数/影响与风险 → 当前对话显式确认 → 执行并回读验证）；独立 Git/GitHub 操作继续遵守原位保留的 `### Manual Git/GitHub Operations` 子契约。
  - 可观察结果：写操作前获得当前对话确认、严格脱敏、不隐式串联下一步且不伪造 Guru 生命周期门禁结果。
- **SC-04（Issue 创建与修订）**：
  - 调用方：用户要求“创建 Issue”、“建单并开工”或修订已有 Issue 正文。
  - 触发动作：命中路径 ④。
  - 处理行为：仅建 Issue 直入 `guru-create-issue`（`issue_creation_direct`）止于 `created`；建单并开工在建单回读后按既有入口进入路径 ⑤；已有 Issue 正文修订沿原 `guru-clarify-requirements` 修订契约执行；不绕道 `guru-select-workflow-mode` → `standard_intake`。
  - 可观察结果：无模式选择器冲突，直接进入对应原 owner。
- **SC-05（已拍板仓库变更交付，含暂缓写盘规划）**：
  - 调用方：用户明确要修改仓库跟踪文件或启动某需求/Issue 的正式研发规划（即便暂缓落盘写文件）。
  - 触发动作：命中路径 ⑤。
  - 处理行为：先执行既有活跃 Task / 未完结归档 / Reactivate 优先检查，无命中时调用 `guru-select-workflow-mode`（`task_free` vs `standard_intake`），全链尊重暂缓写盘约束。
  - 可观察结果：保留 `#250` 防绕过底线与全部下游质量门禁。
- **SC-06（写作规范首读收窄）**：
  - 调用方：用户在无 Task 会话提出纯事务短问答（如时间换算、简单事实查询）或工程实质输出请求（设计/需求/测试文档、代码改动说明、审查报告、Issue、PR、技术方案）。
  - 处理行为：纯事务短问答免除首轮强制读取 `clear-technical-writing.md`；首次生成工程类实质输出前完整读取并同会话复用，恢复/压缩及子 Agent 规则不变。
  - 可观察结果：全局规范、workflow `Phase Index` 与受管 `AGENTS.md` 区块表述一致。

## 5. 行为要求

- **REQ-01（Guru Team Gate 顶层 5 条互斥路径）**：对应 `SC-01`–`SC-05`、`SRC-ISSUE-1010` 行为要求 1。在 `workflow.md` 显式保留既有维护入口（`guru-upgrade-tools`、`guru-upgrade-installation`、`guru-maintain-legacy-task`）与显式按名调用编排入口（`guru-orchestrate-issue-dag`、`guru-orchestrate-issue-sequence`），其余无 Task 请求按路径 ①–⑤ 互斥分类；明确路径 ① 承接 `guru-qualify-root-cause` 的“直接故障排查入口”以及全仓专题只读扫描与路径 ② 定向审核的区分。
- **REQ-02（路径 ③ 两层解耦结构）**：对应 `SC-03`、`SRC-ISSUE-1010` 行为要求 2。顶层定义通用独立外部操作与非代码运维层（专项 Skill 优先 + 四步安全边界 + 脱敏 + 禁止隐式串联 + 不声明研发门禁通过）；子层原位保留 `### Manual Git/GitHub Operations` 标题与 `#manual-gitgithub-operations` 锚点及既有 Git/GitHub 7 类操作核查表、自动链失败停止规则、`Git/GitHub result` + `Workflow residue` 双报告与已合并 PR 恢复入口。
- **REQ-03（“探索 → 交付”跃迁与防抢跑）**：对应 `SC-01`、`SC-02`、`SC-05`、`SRC-ISSUE-1010` 行为要求 3。回答“为什么/现状/方案/怎么修/要不要做”留在路径 ①；方案收敛后用户简短回复方向未指定落地形式时禁止自动拉起 `standard_intake`，单句确认落点；明确修改仓库跟踪文件或启动正式立项规划（含暂缓写盘）必须进入路径 ⑤，禁止借路径 ① 写仓库文件或跳过质量门禁。
- **REQ-04（模式选择器、工作流与 `no_task` 去冲突）**：对应 `SC-01`–`SC-05`、`SRC-ISSUE-1010` 行为要求 4。删除 `guru-select-workflow-mode/SKILL.md` 建 Issue 须先选 `standard_intake` 的旧条款；在 `SKILL.md`、`references/contract.md` 与 `workflow-contract.md` 同步限定选择器仅服务路径 ⑤ 并明文排除路径 ① / ③ / ④；收窄 `workflow.md` 0.5 节 `discussion, draft-only work` 仅面向已进入完整 Intake 的草稿编写；更新 `Phase Index`、`[workflow-state:no_task]` 与 `No-Task entry`，清晰列出路径 ① / ② / ③ / ④ 不调用模式选择器并明确压过上游 `<task-status>` 的建 Task 旧引导。
- **REQ-05（收窄 `clear-technical-writing.md` 首读范围）**：对应 `SC-06`、`SRC-ISSUE-1010` 行为要求 5。同步更新 `trellis/presets/guru-team/spec/workflow/clear-technical-writing.md`（§2、`GTW-009`、§5）、`trellis/workflows/guru-team/workflow.md`（`Phase Index` 及相关续接引用）与 `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`（受管 `AGENTS.md` 区块及本仓 `AGENTS.md`）；工程类实质输出首次生成前必读（同会话复用、恢复/压缩重读、子 Agent 独立读取不变），纯事务性短问答免读；不批量改动 40 个工程类 `guru-*` `SKILL.md`。

## 6. 约束与依赖

- **架构与零 hack 约束**：严格遵守 `AGENTS.md §1 / §2.1 / §3 / §7 / §8`；只改 canonical 源并通过受管同步工具同步 dogfood 与多平台投影，不修改上游 Trellis hooks。
- **公共 API 与引用兼容**：`guru-select-workflow-mode` 公共输入/输出 Schema 与 3 个 `typed_exit`（`standard_intake`、`task_free`、`blocked`）保持零破坏；保留 `#manual-gitgithub-operations` 锚点及 `references/routing.md`、`guru-create-task-commit/SKILL.md` 与平台 overlay 的全部既有引用。
- **关联依赖**：与 `#1008` 互补无阻塞；在 `main@40364cae7` 独立闭环交付。

## 7. 可观察验收与验证方式

- **AC-01（真实 Hook 注入行为，对应 REQ-01 / REQ-03 / REQ-04）**：更新并运行 `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`，通过真实 `session-start.py` 与 `inject-workflow-state.py` 观察注入文本，验证 `Phase Index` 与 `[workflow-state:no_task]` 清晰覆盖 5 路径分流、非变更路径不诱导调用 `guru-select-workflow-mode` 且显式压过建 Task 偏置。
- **AC-02（模式选择器去冲突与公共契约兼容，对应 REQ-04）**：检查 `guru-select-workflow-mode/SKILL.md`、`references/contract.md`、`workflow.md` 与 `workflow-contract.md` 已删除 pre-`#887` 建 Issue 冲突且明文排除路径 ① / ③ / ④；运行 `guru-select-workflow-mode/tests/test_contract.py` 与 `test_runtime.py`，验证 3 个 `typed_exit` 与公共 DTO 契约零破坏。
- **AC-03（路径 ③ 两层解耦与引用完整性，对应 REQ-02）**：运行 `trellis/skills/guru-team/tests/test_manual_git_fallback_contract.py`（更新以反映路径 ③ 顶层与子层解耦及当前 `[workflow-state:no_task]` 结构，同时保持对 `### Manual Git/GitHub Operations` 全部 7 类操作、自动链失败停止、双报告与 `#manual-gitgithub-operations` 引用的强断言）并验证 `references/routing.md`、`guru-create-task-commit/SKILL.md` 与平台 overlay 无断链。
- **AC-04（写作规范首读收窄一致性，对应 REQ-05）**：核对 `clear-technical-writing.md`、`workflow.md` `Phase Index`、`preset_managed_inventory.py` 与 `AGENTS.md` 表述一致且未改动 40 个 `guru-*` `SKILL.md`（除本单显式范围的 `guru-select-workflow-mode` 外）；运行 `trellis/skills/guru-team/tests/test_active_task_continuation_integration.py` 与受管同步相关单测验证通过。
- **AC-05（受管同步与零漂移，对应 REQ-01–REQ-05）**：执行适用受管同步入口并运行 `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 及 `git diff --check`，验证 canonical、dogfood 与多平台投影零漂移。

证据边界：本单通过确定性 Hook 注入测试、包合约与运行时单测及受管同步/漂移校验验证规则交付；真实业务仓多模型线上会话行为与完整多平台 Release Throwaway 矩阵不在本单验收范围内（按 `Validation Scope Ownership` 如实记录未验证边界）。

## 8. 实际未决项

无。整体需求与验收边界均已明确，可进入 `scope_requirements_ready` 与原 Clarify `accept_scope`。
