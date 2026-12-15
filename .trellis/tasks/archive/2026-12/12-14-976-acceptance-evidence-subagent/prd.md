# 补齐验收失败归口、运行态证据分离与单一职责子代理协作规范 整体需求

## 1. 来源与术语

| 标识 | 可解析 Locator | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| SRC-01 | `https://github.com/castbox/guru-trellis/issues/976` | 完整正文（背景与来源、目标与范围、行为要求、约束依赖、验收与验证、实际未决项） | 要求（Direct Source） | 定义本 Task 整体需求、排除边界与可观察验收 |
| SRC-02 | `https://github.com/castbox/guru-trellis/issues/976#issuecomment-7700747912` | 复审收敛评论（基线 `main@3111b6d74`） | 历史 / 复核事实 | 确认已移除预算/阶梯/并发锁/特定栈兜底，收敛为三项通用规范 |
| SRC-03 | `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` | `Test And Validation Value`、`Failure attribution and infrastructure limits`、`Validation Scope Ownership` | 约定设计约束 | 现有验证与失败归因规范落点，避免与 `#735`/`#747`/`#826`/`#945` 重复 |
| SRC-04 | `trellis/presets/guru-team/spec/workflow/workflow-contract.md` | `Phase 2 — Implementation and check`、`Docs SSOT And External Work Items`、`Platform And Ownership Boundary` | 约定设计约束 | 现有 Phase 2 委托、证据边界与平台投影合同落点，避免与 `#779` 重复 |
| SRC-05 | `trellis/workflows/guru-team/workflow.md` | `Phase 2: Execute`（`2.1 Implementation`）及 `Human artifacts` | 约定设计约束 | 现有 workflow 运行合同落点，承载子代理协作与委托引用 |
| SRC-06 | `AGENTS.md` | 第 1、2、2.1、6、7、10、12 节 | 约定设计约束 | 规范 Markdown 与脚本分层、诚实协作、canonical/dogfood 同步与验证范围 |
| SRC-07 | `https://github.com/castbox/guru-trellis/issues/734` | `### R3 失败分类、长命令与设备` 及验收复核发现（基线 `origin/main@b87c24257461109d611225a2159049a0890bf759`） | 要求（Post-acceptance 续接来源） | 定义 gen-1 补齐的两条 `#734` R3 正常非防御条款、运行态证据命名空间纠偏及直接编辑文件内 3→4 平台 dogfood 措辞更新 |

术语说明：
- **Delivery**：Task 内选定的独立交付切片；Delivery 合并不等于 Task 整体完成（Task Completion）。
- **规划正文**：Task/Delivery 下的 `prd.md`、`design.md`、`implement.md` 等规范性计划文档，不承载原始大体积运行输出。
- **运行态原始证据**：验证或排查过程中产生的长命令输出、原始日志、截图与临时采集结果，统一置于 gitignored 的 `.trellis/.runtime/guru-team/evidence/<task-id>/`（gen-1 由原 `<task-id>/evidence/` 纠偏以避免与 `.trellis/.runtime/guru-team/` 下顶级控制子目录命名空间冲突）。
- **单一职责子代理**：每次派工仅承担一项明确职责（实现、只读调查或独立审核之一）并使用独立上下文执行的子代理，适用于原生子代理与 `trellis channel`。

## 2. 背景与问题

按基线 `origin/main@cec9945db`（较 Issue 核对点 `main@3111b6d74` 仅新增 `#945` 归档与验证观察，三份目标规范未变）核对，仓库已通过 `#735`、`#747`、`#779`、`#826`、`#945` 建立了委托介入与冲突写入交接、测试价值与实验选择、业务样本前检与同条件 suite 批次等合同，但在以下三处仍缺少简洁、通用、跨平台的职责边界：

1. **验收失败后的职责归口与无新信息重复空跑纪律缺失**：`quality-guidelines.md` 虽区分了行为失败与设施失败，但未明确“必需验收失败 / 可独立延期项 / 环境或前置条件缺失”的三类职责归口，也未明确当构建、输入与环境均未变化且无新诊断假设或观察目标时不得重复运行同一失败用例，且不得因单次环境或超时现象草率向产品代码注入诊断改动。
2. **大体积运行态原始输出与规划正文边界缺失**：`workflow-contract.md` 未规定长命令输出、原始日志、截图和临时采集结果统一写入 gitignored 的 `.trellis/.runtime/guru-team/<task-id>/evidence/`，导致运行态大输出容易混入 `prd.md`/`design.md`/`implement.md` 或以索引冒充长期验收证据。
3. **跨平台单一职责与独立上下文子代理派工约定缺失**：`workflow-contract.md` 与 `workflow.md` 尚未对所有支持平台（含 Antigravity、Claude Code、Codex 与 `trellis channel`）补齐单一职责解耦、显式独立上下文派工（不隐式继承主会话历史、按复杂度显式选模型且角色文件不硬编码模型）、顺序独占写/外部资源与事件驱动等待约定。

## 3. 目标与非目标

**整体目标与承担范围：**
1. 在 canonical `trellis/presets/guru-team/spec/workflow/quality-guidelines.md`、`trellis/presets/guru-team/spec/workflow/workflow-contract.md` 与 `trellis/workflows/guru-team/workflow.md` 中补齐上述三项简洁通用的规范。
2. 保持与 `#735`、`#747`、`#779`、`#826`、`#945` 既有合同衔接一致，无重复或矛盾，遵循 `clear-technical-writing.md`。
3. 同步受影响的 dogfood 副本（`.trellis/spec/workflow/`、`.trellis/workflow.md`）与 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）投影，并通过 package、upstream-ownership、reapply、dogfood-drift 与零 sidecar 检查。
4. 在单一独立 Delivery 合并后，若全部验收项与验证证据成立，本 Task 满足整体 Completion。

**明确非目标（严格排除）：**
- 不设计重跑次数预算（如固定重跑上限）、轮询时间阶梯（如固定分钟退避序列）、设备/写路径并发控制或排他锁协议。
- 不堆砌具体技术栈（如 Android/模拟器）的基础设施预检兜底（通用环境与样本就绪已由 `quality-guidelines.md` 既有条款覆盖）。
- 不重复 `#779` 已落地的委托介入与冲突写入交接、`#945` 已落地的业务样本前检与同条件 suite 批次。
- 不修改上游 `castbox/Trellis`，不新增 Skill、public DTO、schema 字段或生命周期阶段。
- 不扩大为完整多平台 Throwaway installer 矩阵（按 `Validation Scope Ownership` 属专门矩阵/发布门禁职责）。

## 4. 真实调用方、场景与流程

### SC-01：验收失败归口与因果驱动排查
- **调用方**：Phase 2 实施协调者、验证执行者及 Phase 3 独立审核/发布/完成评审者。
- **前置条件**：已执行计划内验收并出现失败或环境前置缺失。
- **触发动作**：根据失败性质决定归口及是否继续重跑或修改代码。
- **处理行为**：
  1. 若为必需验收失败，判定当前 Delivery 未完成，退回原修复 owner 修复并在新构建上回归验证。
  2. 若为可独立延期项，经原 `guru-clarify-requirements` 归入后继 Delivery 或后续 Issue，保留整体责任。
  3. 若为环境或前置条件缺失，记录为“未验证”并说明缺失条件，依赖该条件的验收不得通过。
  4. 若构建、输入与环境均未变化且无新的诊断假设或观察目标，停止重复空跑同一失败用例；先基于已有日志与观察定位归因，不因单次环境或超时现象草率向产品代码注入诊断改动。
- **可观察结果**：`quality-guidelines.md` 明确承载三类归口与因果纪律，无重跑次数预算或栈特定预检兜底。

### SC-02：运行态原始证据写入与规划正文分离
- **调用方**：Planning Author、Phase 2 执行者、Check/Branch Review 审核者。
- **前置条件**：产生长命令输出、原始日志、截图或临时采集结果，同时维护 `prd.md`/`design.md`/`implement.md` 或 gate 结果。
- **触发动作**：存放运行态原始输出并记录规划正文或结论。
- **处理行为**：将大体积运行态输出统一写入 gitignored 的 `.trellis/.runtime/guru-team/<task-id>/evidence/`；`prd.md`/`design.md`/`implement.md` 只承载规范性需求、设计合同、必要结论与证据定位索引，不混入原始大日志，也不以索引冒充长期验收证据；原 gate 有直接 consumer 的最小结果仍按原 owner 保存。
- **可观察结果**：`workflow-contract.md` 明确该存放边界与索引语义，不新增持久化证据账本或 DTO。

### SC-03：跨平台单一职责、独立上下文子代理派工与协作
- **调用方**：主协调者（Antigravity、Claude Code、Codex 或 `trellis channel` 场景）与受委派子代理。
- **前置条件**：主协调者需要委派实现、只读调查或独立审核子任务。
- **触发动作**：主协调者构造子代理派工输入、选择模型并等待子代理完成或协作。
- **处理行为**：
  1. 按单一职责分离实现、只读调查与独立审核；实现者不审核自己编写的候选；计划内工作在委派边界内自主完成，计划外发现按既有规则交回候选后结束。
  2. 显式提供目标交付物、输入位置、改动范围、必要检查与退出条件；使用独立上下文（不隐式继承主会话历史，如 Codex `fork_turns=none`、Antigravity 原生独立子会话）；按任务复杂度显式选择平台受支持模型，角色定义文件不硬编码模型。
  3. 写操作与独占外部资源由单一执行者顺序持有，不设计多写代理并发写或抢锁调度；只读调查与审核自然并行；等待时优先异步完成通知或平台有界等待，不高频空轮询；仅围绕真实阻塞、共同决策或结果交接通信。
- **可观察结果**：`workflow-contract.md` 与 `workflow.md` 清晰落位该跨平台约定且不重复 `#779` 介入/冲突写交接细则。

### SC-04：Canonical 修订、Dogfood 同步与 4 默认平台投影校验
- **调用方**：本仓实施者与安装/漂移校验脚本。
- **前置条件**：三份 canonical 文件已修订。
- **触发动作**：同步 dogfood 工作流与 preset 托管文件，并运行受影响校验。
- **处理行为**：同步 `.trellis/workflow.md` 并通过 preset reapply 同步 `.trellis/spec/workflow/` 与 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）受管投影；校验无漂移、无残留 `.new`/`.bak` sidecar、包校验与上游归属校验全部通过。
- **可观察结果**：canonical 与 dogfood 字节一致，4 平台投影与 drift/ownership/package/sidecar 检查全部通过。

## 5. 行为要求

- **REQ-01（验收失败职责归口，来源 SRC-01，对应 SC-01）**：在 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` 中明确三类验收失败归口：
  1. 必需验收失败：当前 Delivery 未完成，退回原修复 owner，在新构建上回归验证。
  2. 可独立延期项：经原 Clarify 归入后继 Delivery 或后续 Issue，保留整体责任。
  3. 环境或前置条件缺失：记为“未验证”并说明缺失条件，依赖它的验收不得通过。
- **REQ-02（因果驱动验证与防空跑，来源 SRC-01，对应 SC-01）**：在同一 `quality-guidelines.md` 区域明确：当构建、输入与环境均未变化且没有新的诊断假设或观察目标时，不重复运行同一次失败用例；先基于已有日志与观察定位归因，不因单次环境或超时现象草率向产品代码注入诊断改动。不得引入重跑次数预算或具体技术栈预检兜底。
- **REQ-03（运行态原始证据与规划正文分离，来源 SRC-01，对应 SC-02）**：在 `trellis/presets/guru-team/spec/workflow/workflow-contract.md` 中明确：长命令输出、原始日志、截图和临时采集结果统一写入 gitignored 的 `.trellis/.runtime/guru-team/<task-id>/evidence/`；`prd.md`、`design.md`、`implement.md` 只承载规范性需求、设计合同、必要结论与证据定位索引，不把原始大日志混入规划正文，也不以索引冒充长期验收证据；原 gate 有直接 consumer 的最小结果仍按原 owner 保存。
- **REQ-04（单一职责与独立上下文子代理协作，来源 SRC-01，对应 SC-03）**：在 `trellis/presets/guru-team/spec/workflow/workflow-contract.md` 与 `trellis/workflows/guru-team/workflow.md` 中补齐跨平台子代理协作规范：
  1. 单一职责解耦：实现、只读调查、独立审核分离，实现者不审核自己写的候选；计划内自主完成，计划外按既有规则交回候选后结束。
  2. 显式独立派工：显式给出目标交付物、输入位置、改动范围、必要检查与退出条件；使用独立上下文（不隐式继承主会话历史，如 Codex `fork_turns=none`、Antigravity 原生独立子会话）；按任务复杂度显式选择平台受支持模型，角色定义文件不硬编码模型。
  3. 顺序独占与事件驱动：写操作与独占外部资源由单一执行者顺序持有，不设计多写代理并发写或抢锁调度；只读调查/审核自然并行；等待优先异步完成通知或平台有界等待，不高频空轮询；仅围绕真实阻塞、共同决策或结果交接通信。
  4. 平台中性：同时适用于原生子代理（含 Antigravity `invoke_subagent`/`send_message`、Claude Code、Codex）与 `trellis channel`。
  5. 与 `#779` 既有委托介入、冲突写入交接条款衔接而不重复；`workflow.md` 保持精简入口与引用，避免与 `workflow-contract.md` 重复堆砌长段规则。
- **REQ-05（分发、投影与抗漂移同步，来源 SRC-01/SRC-06，对应 SC-04）**：同步 canonical 至 dogfood 副本及 `antigravity`/`claude`/`codex`/`cursor` 4 个默认平台投影，完成 reapply、drift、upstream-ownership、skill-package 及零 sidecar 检查。
- **REQ-06（gen-1 运行态原始证据路径命名空间纠偏，来源 SRC-07）**：将 `trellis/presets/guru-team/spec/workflow/workflow-contract.md`、`trellis/workflows/guru-team/workflow.md`（及对应 dogfood 副本与 RDT `docs/{requirements,design,test}/current/task-delivery-lifecycle.md`）中的运行态原始证据路径统一修改为 `.trellis/.runtime/guru-team/evidence/<task-id>/`，结构上与 `.trellis/.runtime/guru-team/` 下顶级控制子目录（`python/`、`owner-checkpoints/`、`task-commit-plans/`、`tools-upgrade/`、`evals/` 等，按 `ARCH-CUR-045` 均属合法 `TaskId`）完全隔离，并移除不可强制执行的文字防碰撞警告。
- **REQ-07（gen-1 补齐 `#734` R3 两条正常非防御条款，来源 SRC-07）**：在 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md#failure-attribution-and-infrastructure-limits`（及对应 dogfood 副本与 RDT `docs/{requirements,design,test}/current/behavior-validation-method.md`）中补齐两条简洁规范条款（严禁引入重跑预算、轮询阶梯或并发锁）：（a）查看既有日志与观察后仍无法分类的验收失败，作为可能产品故障交回原 owner 继续有界诊断，并说明预计投入；（b）真正修复测试设施机制本身的改动保留其适用正确性与根因判断，不得按文件路径一律豁免。
- **REQ-08（gen-1 更新直接编辑文件内陈旧 3 平台 dogfood 措辞，来源 SRC-07）**：将本次直接编辑的两份文件中陈旧的 3 平台 dogfood 措辞——`workflow-contract.md`（`the guru-trellis dogfood set is Claude, Codex, and Cursor` 与 `three-platform dogfood drift`）与 `quality-guidelines.md`（`Codex/Claude/Cursor equality` 与 `three-platform dogfood`）及对应 dogfood 副本——统一更新为当前 4 平台 dogfood 集合（`Antigravity, Claude, Codex, and Cursor` / `four-platform dogfood`，与 `ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 及 `ARCH-DOM-020` 一致）。

## 6. 约束与依赖

- **规范复用与去重约束**：复用 `#735`、`#747`、`#779`、`#826`、`#945` 既有合同，不得复制已有段落或引入私有参数耦合。
- **架构与公共 API 约束**：不新增 Skill、public DTO、schema、recorder 或生命周期阶段；不修改上游 `castbox/Trellis` 拥有路径。
- **语言与写作约束**：三份目标文件现有正文均为英文，遵循 `clear-technical-writing.md`（GTW-001..GTW-012），在公共扩展源码中保持既有英文规范风格与准确清晰的表达；Task 人类可读规划文档与审查报告使用中文。
- **隔离工作区约束**：仅在专属隔离 git worktree 与分支内操作，不修改共享主 checkout。
- **外部依赖**：无上游 `castbox/Trellis` 或其他 Issue 前置依赖；`.gitignore` 已包含 `.trellis/.runtime/`，无需额外 `.gitignore` 改动（实施时复核）。

## 7. 可观察验收与验证方式

| AC ID | 对应要求 / 场景 | 验证入口与输入 | 预期可观察结果 | 适用证据边界 |
| --- | --- | --- | --- | --- |
| AC-01 | REQ-01、REQ-02 / SC-01 | 人工与独立审核读取 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md` 完整变更及上下文 | 完整承载三类验收失败归口与“无新信息不空跑、先日志归因、不草率改产品代码”纪律；无重跑次数预算、轮询阶梯、并发锁或特定栈预检兜底；与 `#826`/`#945` 无重复或矛盾 | 规范语义由 AI 独立审核判断，静态检查不替代语义审核 |
| AC-02 | REQ-03 / SC-02 | 人工与独立审核读取 `trellis/presets/guru-team/spec/workflow/workflow-contract.md` 完整变更及上下文 | 明确长输出/原始日志/截图/临时采集落入 gitignored 的 `.trellis/.runtime/guru-team/<task-id>/evidence/`，规划正文只放规范性内容/结论/定位索引且索引不冒充长期证据，原 gate 最小结果归原 owner | 静态验证 `.gitignore` 覆盖 `.trellis/.runtime/`；规范语义由独立审核判断 |
| AC-03 | REQ-04 / SC-03 | 人工与独立审核读取 `trellis/presets/guru-team/spec/workflow/workflow-contract.md` 与 `trellis/workflows/guru-team/workflow.md` 完整变更及上下文 | 完整覆盖单一职责解耦、显式独立上下文派工、按复杂度显式选模型且角色文件不硬编码、顺序独占写/资源与事件驱动等待、跨平台中性（Antigravity/Claude Code/Codex/`trellis channel`）；与 `#779` 无重复或冲突；无新增 Skill/DTO/生命周期 | 规范语义由独立审核判断；不声称已执行真实多平台端到端 Agent 对比实验 |
| AC-04 | REQ-05 / SC-04 | 在隔离 worktree 运行 `check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、preset `apply.sh --repo .`（或确认 reapply 幂等）及递归 `.new`/`.bak` sidecar 扫描 | canonical 与 dogfood 字节一致，4 默认平台（`antigravity`/`claude`/`codex`/`cursor`）投影一致，所有脚本退出码 0 且零 `.new`/`.bak` 残留 | 按 `Validation Scope Ownership` 属普通规范变更，不执行完整多平台 Throwaway installer 矩阵（记为明确未验证边界） |
| AC-05 | REQ-06 / gen-1 P2-1 | 读取 `workflow-contract.md`、`workflow.md`（canonical 与 dogfood）及 RDT `task-delivery-lifecycle.md` 完整 diff | 运行态原始证据路径统一为 `.trellis/.runtime/guru-team/evidence/<task-id>/`，已移除不可强制执行的碰撞警告，`.gitignore`/`reviewed_content.py`/installer 排除规则继续完整覆盖 | 规范语义由独立审核确认 |
| AC-06 | REQ-07 / gen-1 P2-2 | 读取 `quality-guidelines.md#failure-attribution-and-infrastructure-limits`（canonical 与 dogfood）及 RDT `behavior-validation-method.md` 完整 diff | 完整包含“仍无法分类时作为可能产品故障交原 owner 有界诊断并说明预计投入”及“测试设施机制本身修复保留适用正确性与根因判断、不按文件路径豁免”两条条款，零预算/阶梯/锁扩张 | 规范语义由独立审核确认 |
| AC-07 | REQ-08、REQ-05 / gen-1 P2-3 | 读取 `workflow-contract.md`、`quality-guidelines.md`（canonical 与 dogfood）目标行并运行 `guru-upgrade-tools` 同步与包/所有权/漂移/sidecar 校验 | 4 处陈旧 3 平台 dogfood 措辞全部更新为 4 平台（`Antigravity, Claude, Codex, and Cursor` / `four-platform dogfood`），canonical/dogfood/4 平台投影零漂移、零 sidecar | 按 `Validation Scope Ownership` 不扩为完整多平台 Throwaway 矩阵 |

> **历史代际说明**：generation 0（Delivery D1，PR `#980`，合并提交 `cec3a54dba33965256d3bae07655d347e5aa3df3`，簿记 PR `#982` 合并提交 `fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`）已交付 `REQ-01..REQ-05` 与 `AC-01..AC-04`。generation 1 经 `guru-reactivate-task` 在 `origin/main@b87c24257461109d611225a2159049a0890bf759` 重激活，承接 `REQ-06..REQ-08`、`AC-05..AC-07` 及受影响的 `REQ-05`/`AC-04` 同步验证。

## 8. 实际未决项

无。Issue #976 已明确全部三项规范内容、非目标排除项与验收标准，无待用户拍板的产品或范围问题。
