# D1 补齐验收失败归口、运行态证据分离与单一职责子代理协作规范 需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-14-976-acceptance-evidence-subagent/prd.md`（`sha256:5166e99396f8bdb4a6a889be34bbf752991b61ee5410ed1181764129a11da274`），本批 `scope_ref.anchors` 为 `REQ-01..REQ-05`、`AC-01..AC-04`。
- **DeliveryKey**：`{"task_id":"976-acceptance-evidence-subagent","lifecycle_generation":0,"delivery_id":"462672ec-3e81-4457-b9a2-b3758a0a7002"}`。
- **planning_root**：`deliveries/462672ec-3e81-4457-b9a2-b3758a0a7002`（相对 Task 根目录）。

| 标识 | Locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| SRC-01 | `https://github.com/castbox/guru-trellis/issues/976` | 全文及复审评论 `#issuecomment-7700747912` | 要求（Direct Source） | 本批唯一业务需求与排除项依据 |
| SRC-02 | `.trellis/tasks/12-14-976-acceptance-evidence-subagent/prd.md` | 第 1–8 节 | 已接受整体范围 | 本批承接 `REQ-01..REQ-05` 与 `AC-01..AC-04` |
| SRC-03 | `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` | `Failure attribution and infrastructure limits`、`Test And Validation Value`、`Validation Scope Ownership` | 约定设计约束 | 承载验收失败三类归口与因果驱动防空跑规范 |
| SRC-04 | `trellis/presets/guru-team/spec/workflow/workflow-contract.md` | `Phase 2 — Implementation and check`、`Docs SSOT And External Work Items`、`Validation` | 约定设计约束 | 承载运行态证据分离、跨平台单一职责独立上下文子代理协作规范 |
| SRC-05 | `trellis/workflows/guru-team/workflow.md` | `Phase 2: Execute`（`2.1 Implementation`） | 约定设计约束 | 承载 workflow 层子代理派工与委托入口规则 |
| SRC-06 | `docs/requirements/current/behavior-validation-method.md`、`docs/requirements/current/task-delivery-lifecycle.md` | `#735`/`#747`/`#826`/`#945`、`#779` 章节 | Canonical RDT authority | 核对复用边界与本轮 RDT delta 整合目标 |

核心术语沿用整体 PRD 第 1 节（Delivery、规划正文、运行态原始证据、单一职责子代理），并严格遵守 `clear-technical-writing.md` 对 `Task`/`Delivery`/`Check`/`Review` 概念的区分。

## 2. 整体与本批目标、非目标

- **问题背景与整体目标**：见整体 PRD 第 2、3 节。按 `origin/main@cec9945db` 现状，三份 canonical 规范缺少验收失败三类职责归口与无新信息防空跑纪律、运行态大输出与规划正文的存放分离规则、以及跨平台单一职责与独立上下文子代理协作规范。
- **本批（D1）独立交付目标**：作为全量单一 Delivery，一次性交付全部 `REQ-01..REQ-05` 与 `AC-01..AC-04`，包括三份 canonical 规范修订、对应 RDT SSOT 增量整合、dogfood 副本与 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）投影同步及全部定向验证。
- **覆盖的整体要求**：全量覆盖 `REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`、`REQ-05` 与 `AC-01`–`AC-04`。
- **本批排除项（同整体非目标）**：不引入重跑次数预算、轮询时间阶梯、设备/写路径并发控制与排他锁、具体技术栈（如 Android/模拟器）预检兜底；不重复 `#779` 介入/冲突写交接与 `#945` 业务样本前检/同条件 suite 批次；不修改上游 `castbox/Trellis`；不新增 Skill、public DTO、schema 或生命周期阶段；不执行完整多平台 Throwaway installer 矩阵。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：无。D1 是本 Task 首个 Delivery，不存在前序已合并 Delivery。
- **本批起点**：发展基线 `B = cec9945db1194a4453a6c8d672c972aced066658`（`origin/main`），独立隔离分支 `feat/976-acceptance-evidence-subagent`，独立 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/976-acceptance-evidence-subagent`。
- **输入与依赖**：无外部上游或前置 Issue 依赖；`.gitignore` 已包含 `.trellis/.runtime/`；canonical 源文件与当前 dogfood 副本字节一致。
- **剩余责任与整体 Completion 条件**：D1 覆盖本 Task 100% 已接受范围，无预留后继切片。本批 PR 合并后，仍须由 `guru-review-task-completion` 对整体范围与最终验证证据完成独立判断，方可视为 Task Completion；Delivery 合并本身不等于 Task Completion。

## 4. 本批调用方、场景与流程

- **SC-D1-01（对应整体 SC-01 / REQ-01、REQ-02）**：
  - **调用方**：Phase 2 执行者、协调者及 Phase 3 独立审核/发布/完成评审者。
  - **前置条件**：已执行计划内验收，出现必需失败、可延期项或环境条件缺失，或需要决定是否重跑失败用例。
  - **触发动作**：查阅 `quality-guidelines.md` 决定归口与排查动作。
  - **处理行为**：按“必需验收失败 → Delivery 未完成并退回原修复 owner 在新构建回归；可独立延期项 → 经原 Clarify 归入后继 Delivery 或后续 Issue 且保留整体责任；环境/前置缺失 → 记为未验证并说明缺失条件且依赖验收不得通过”归口；当构建、输入与环境未变且无新诊断假设/观察目标时停止空跑，先分析既有日志与观察，不因单次环境/超时草率向产品代码注入诊断改动。
  - **可观察结果**：规范条文准确简洁，不含预算/阶梯/锁/特定栈兜底，与 `#735`/`#826`/`#945` 衔接一致。

- **SC-D1-02（对应整体 SC-02 / REQ-03）**：
  - **调用方**：Planning Author、Phase 2 执行者与 Check/Review 审核者。
  - **前置条件**：命令运行产生长输出、原始日志、截图或临时采集产物。
  - **触发动作**：落盘运行态产物并更新规划或报告文档。
  - **处理行为**：统一写入 gitignored 的 `.trellis/.runtime/guru-team/<task-id>/evidence/`；`prd.md`/`design.md`/`implement.md` 仅承载规范性需求、设计合同、必要结论与证据定位索引，不混入大体积原始输出，也不把索引当作长期验收证据；有直接 consumer 的原 gate 最小结果继续归原 owner。
  - **可观察结果**：`workflow-contract.md` 明确该分离合同，无新持久化账本或 DTO。

- **SC-D1-03（对应整体 SC-03 / REQ-04）**：
  - **调用方**：Antigravity（`invoke_subagent`/`send_message`）、Claude Code、Codex 与 `trellis channel` 下的主协调者及子代理。
  - **前置条件**：需要将实现、只读调查或独立审核拆交给子代理执行。
  - **触发动作**：派工、模型选择、读写资源分配、等待结果与阻塞通信。
  - **处理行为**：分离实现、只读调查与独立审核且实现者不审核自身候选；计划内自主完成、计划外按既有规则交回候选后结束；派工显式声明交付物、输入位置、改动范围、必要检查与退出条件；使用独立上下文（如 Codex `fork_turns=none`、Antigravity 原生独立子会话），按复杂度显式选择平台受支持模型且角色定义文件不硬编码模型；写操作与独占外部资源由单一执行者顺序持有而不设计并发抢锁，只读调查/审核自然并行；等待优先异步通知或平台有界等待且不高频空轮询；仅围绕真实阻塞、共同决策或结果交接通信。
  - **可观察结果**：`workflow-contract.md` 拥有完整规范细则，`workflow.md` 在 Phase 2.1 保留简洁入口约束与引用，不重复 `#779` 介入/冲突写细则。

- **SC-D1-04（对应整体 SC-04 / REQ-05）**：
  - **调用方**：本仓实施者与校验脚本。
  - **前置条件**：三份 canonical 文件及 RDT delta 更新完成。
  - **触发动作**：同步 `.trellis/workflow.md`，执行 preset `apply.sh --repo .`，运行全部受影响检查。
  - **可观察结果**：canonical/dogfood 一致，4 默认平台（`antigravity`/`claude`/`codex`/`cursor`）投影一致，`check-skill-packages.sh`（source & installed）、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh` 及零 sidecar 扫描均通过。

## 5. 完整行为、条件与约束

1. **REQ-01 & REQ-02（`quality-guidelines.md`）**：
   - 在 `Failure attribution and infrastructure limits` 小节内直接补齐三类验收失败职责归口与因果驱动防空跑原则。
   - 必需验收失败：当前 Delivery 未完成，退回原修复 owner 修复并在新构建上回归验证。
   - 可独立延期项：通过原 `guru-clarify-requirements` 归入后继 Delivery 或后续 Issue，保留整体责任，不得静默丢弃。
   - 环境或前置条件缺失：记为未验证并写明缺失条件，依赖该条件的验收不得通过。
   - 因果纪律：仅当构建、输入、环境至少一项变化，或存在新的明确诊断假设与观察目标时，才重复运行此前失败的同一用例；否则停止空跑，先依据既有日志与观察归因，不得因单次环境波动或超时草率向产品代码注入诊断改动。
   - 严禁加入重跑次数上限、轮询时间阶梯、并发排他锁或特定栈（如 Android/模拟器）预检兜底。
2. **REQ-03（`workflow-contract.md`）**：
   - 在 `Phase 2 — Implementation and check` 与/或相邻证据边界处明确运行态原始证据与规划正文分离：
     - 长命令输出、原始日志、截图和临时采集结果统一写入 gitignored 的 `.trellis/.runtime/guru-team/<task-id>/evidence/`。
     - `prd.md`、`design.md`、`implement.md` 只承载规范性需求、设计合同、必要结论与证据定位索引，不混入原始大日志，也不以定位索引冒充长期验收证据。
     - 原 gate 中存在直接 consumer 的最小结果仍由其原 owner 按原合同保存；不新增公共证据账本或 DTO。
3. **REQ-04（`workflow-contract.md` 与 `workflow.md`）**：
   - `workflow-contract.md` 的 `Phase 2 — Implementation and check` 补齐“单一职责与独立上下文子代理协作”规范，与既有 `#779`（委托后自主推进、介入条件、冲突写入暂停与恢复）平滑衔接且不重复：
     - 单一职责解耦：实现、只读调查、独立审核分离；实现者不得审核自己编写的候选；计划内自主完成，计划外按既有规则交回候选后结束。
     - 显式独立派工：显式给出目标交付物、输入位置、改动范围、必要检查与退出条件；使用独立上下文（不隐式继承主会话历史，如 Codex `fork_turns=none`、Antigravity 原生独立子会话）；按任务复杂度显式选择平台受支持模型，角色定义文件不硬编码模型。
     - 顺序独占与事件驱动：写操作与独占外部资源（如测试设备）按单一执行者顺序持有，不设计多写代理并发写或抢锁调度；只读调查/审核自然并行；等待优先异步完成通知或平台有界等待，不高频空轮询；仅围绕真实阻塞、共同决策或结果交接通信。
     - 平台中性：同时适用于原生子代理（含 Antigravity `invoke_subagent`/`send_message`、Claude Code、Codex）与 `trellis channel`。
   - `workflow.md` 的 `Phase 2.1 Implementation` 以精简条款声明单一职责与独立上下文派工要求并引用 `workflow-contract.md#phase-2--implementation-and-check`，避免复制长段规则，同时保持 `trellis/workflows/guru-team/workflow.md` 与 `.trellis/workflow.md` 字节一致。
4. **REQ-05（同步与分发）**：
   - 保持 38 个 active packages、187 exits、114 commands、36 mandatory workflow invocations 与 180 external exits 不变（不增删任何 `guru-skill-invoke` / `guru-skill-exit` marker）。
   - 同步 canonical 到 dogfood 与 4 个默认平台投影，确保无漂移、无 `.new`/`.bak` sidecar。
5. **来源设计处置引用**：本批约定设计约束的逐项处置与落点由本批 `design.md` 第 3 节唯一维护，本文不复制矩阵。

## 6. 本批验收、验证方式与未决项

| AC ID | 对应要求 / 场景 | 验证入口与输入 | 预期可观察结果 |
| --- | --- | --- | --- |
| AC-01 | REQ-01、REQ-02 / SC-D1-01 | 读取 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` 完整 diff 与上下文 | 三类验收失败归口与防空跑/日志归因/不草率注入诊断改动条款清晰完整；无预算/阶梯/锁/特定栈兜底；与 `#735`/`#826`/`#945` 无重复矛盾 |
| AC-02 | REQ-03 / SC-D1-02 | 读取 `trellis/presets/guru-team/spec/workflow/workflow-contract.md` 完整 diff 及 `.gitignore` | `.trellis/.runtime/guru-team/<task-id>/evidence/` 存放边界、规划正文边界、索引非长期证据、原 gate 归原 owner 条款清晰完整；`.gitignore` 覆盖 `.trellis/.runtime/` |
| AC-03 | REQ-04 / SC-D1-03 | 读取 `workflow-contract.md` 与 `workflow.md` 完整 diff 及上下文 | 覆盖单一职责解耦、显式独立上下文派工、按复杂度选模型且角色文件不硬编码、顺序独占写/资源与事件驱动等待、跨平台中性；与 `#779` 无重复矛盾；无新 Skill/DTO/生命周期 |
| AC-04 | REQ-05 / SC-D1-04 | 在隔离 worktree 运行 `apply.sh --repo .`、`check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh --repo . --json`、`check-dogfood-overlay-drift.sh --repo .`、相关 unittest 及递归 `.new`/`.bak` 扫描 | 全部校验通过，canonical/dogfood 与 4 默认平台投影一致，零 sidecar |

未决项：无。

## 7. Canonical 引用与本轮差额

| Authority | Locator 与章节 | 本轮实际差额 / 影响 |
| --- | --- | --- |
| Requirements SSOT | `docs/requirements/current/behavior-validation-method.md`（R735/R747/R826/R945）、`docs/requirements/current/task-delivery-lifecycle.md`（R779） | 有增量差额：新增 `#976` 对应的验收失败归口与防空跑要求（归属 `behavior-validation-method.md`）以及运行态证据分离与单一职责子代理协作要求（归属 `task-delivery-lifecycle.md`），经 `delta_first` 在本地提交前由原 RDT owner 整合与回读 |
| Design SSOT | `docs/design/current/behavior-validation-method.md`、`docs/design/current/task-delivery-lifecycle.md` | 有增量差额：记录 `#976` 在 `quality-guidelines.md`、`workflow-contract.md`、`workflow.md` 中的精确合同落点与去重边界，随 RDT delta 一并整合 |
| Test SSOT | `docs/test/current/behavior-validation-method.md`、`docs/test/current/task-delivery-lifecycle.md` | 有增量差额：记录 `#976` 规范审查、分发与 4 平台投影/漂移/sidecar 验证用例与未验证边界 |
| Architecture Baseline | `docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md` | 初步评估无架构边界变化（不新增 Skill、public DTO、schema、状态 authority、生命周期阶段或跨层接口，仅在既有 Markdown 合同与托管 spec 中补充规范 prose）；最终影响判定交由独立 Architecture subagent 执行 `candidate_assessment` 与 `final_plan` 确认 |
