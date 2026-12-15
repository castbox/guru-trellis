# 补齐新增责任归属边界、独立交付建议与切片职责纯粹性 整体需求

## 1. 来源与术语

| 标识 | 可解析 locator | 章节 / 条款 | 来源角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| SRC-01 | `https://github.com/castbox/guru-trellis/issues/975` | 背景与来源、目标与范围、行为要求、约束、依赖与来源、验收与验证 | 要求（Direct Source） | 本 Task 唯一需求权威，定义三组待补齐的 step-local 语义判据、明确非目标与验收边界 |
| SRC-02 | `https://github.com/castbox/guru-trellis/issues/975#issuecomment-7700732355` | 复审确认评论 | 要求（有效补充） | 确认移除冗余新出口 `scope_too_large`、`QA-` 前缀硬拦截与固定数字硬阈值，复用既有 `scope_revision_required` / `clarify_scope` 与 `#778` 归属流转 |
| SRC-03 | `.trellis/spec/workflow/workflow-contract.md` | `#interaction-budget` | 约定设计（design_constraint） | 规范真实选择询问与明确既有委托的承接边界 |
| SRC-04 | `trellis/skills/guru-team/packages/guru-clarify-requirements/references/contract.md` | `## Delivery scope revision` | 历史事实 / 现状基准 | `#778` 已落地的新增范围归属判断合同 |
| SRC-05 | `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` | `## Solution writing and complete positive capability`、`### Public implementation operations` | 历史事实 / 现状基准 | `#778` 已落地的 Delivery PRD、唯一 Policy 与实施返工承接合同 |
| SRC-06 | `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` | `## 正向行为与判断`、`## 公共出口与唯一 consumer` | 历史事实 / 现状基准 | 既有 Delivery Creation 语义判断与 4 个公开出口（`created`、`scope_revision_required`、`selection_required`、`blocked`） |

核心术语沿用 `.trellis/spec/workflow/clear-technical-writing.md` 与当前仓库合同：

- **Task**：整体 `accepted_scope` 的任务身份与生命周期。
- **Delivery**：Task 内一个独立选定的交付切片；同一 Task 下的多个 Delivery 保持独立职责与规划目录。
- **既有缺口（pre-existing gap）**：实施期间在当前切片或相关代码中发现的、早于本轮需求或不属于当前独立小改动的已知缺陷或未闭环缺口。
- **专项 QA Delivery**：仅承担独立参数扫描矩阵或专项 QA 巡检的独立交付切片，不替代功能片自身必需的验收。

## 2. 背景与问题

本 Task 承接 `#734` 中范围归属与切片边界的核心诉求，在 `#778` 已落地 Clarify/Author 新增范围归属的基础上，补齐剩余三处 step-local 语义判断边界（经核对 `origin/main@cec9945db1194a4453a6c8d672c972aced066658` 与 Issue 基线 `3111b6d74` 之间三份目标合同无变更）：

1. **新增责任归属缺少“不设默认”与防规避判据**：`guru-clarify-requirements/references/contract.md`（`Delivery scope revision`）已区分原合同修复、立即替换与可独立后置能力，但未明确“不能仅因修复后可观察行为变化就认定新增需求”“不能把新能力改写进旧锚点来免除归属判断”，也未明确确认为本 Task 新增责任时交需求方选择归属“当前 Delivery / 后继 Delivery”**不设默认**，且笼统的“不要问我 / 按首选方案”不覆盖真实新需求歧义与范围选择。
2. **带旧缺口切片缺少独立交付建议与既有缺口处置规则**：`guru-clarify-requirements` 与 `guru-author-task-plan` 尚未定义：当前片处于 `checking`、`blocked` 或带有已知缺口时，面对不依赖旧缺口修复且可独立验收的新改动，应主动提出单独交付建议且不静默扩大为旧缺口修复；以及实施中发现既有缺口时，先说明影响、投入和是否阻断本次交付再交需求方选择“现在处理 / 后继片 / 后续 Issue”，且阻断必需验收的缺口不能靠延期措辞放行。
3. **切片创建与返工缺少职责纯粹性与拆分/QA 切片判据**：`guru-create-delivery/references/contract.md` 与 `guru-author-task-plan/references/authoring.md` 尚未明确按独立用户旅程、依赖关系、兼容性与验收边界评估切片纯粹性、给出含每片职责/顺序/理由的拆分建议或强耦合保留理由、将独立参数扫描矩阵或专项 QA 巡检归为独立 QA Delivery（同时保留功能自身必需验收在功能片），并明确复用既有 `scope_revision_required`（Creation）与 `clarify_scope`（Author）。

## 3. 目标与非目标

**整体目标与承担范围：**

1. 在 `guru-clarify-requirements`、`guru-author-task-plan` 与 `guru-create-delivery` 的 canonical step-local 合同中补齐上述三组语义判断边界，与 `#778` 及 `workflow-contract.md#interaction-budget` 衔接一致，不重复规则。
2. 同步受影响的 dogfood 安装副本及 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）投影，并通过受影响 package/runtime 测试与 reapply/drift/sidecar 检查。

**明确非目标（不承担）：**

1. 不新增 `guru-create-delivery` 公开出口（如 `scope_too_large`），不新增 `QA-` 前缀硬拦截或固定数量硬上限；职责混杂复用既有 `scope_revision_required` 与 Author `clarify_scope`。
2. 不重复 `#778` 已定义的后继片 Policy/phase 流转细节；不新增切片生命周期、分配台账、`qa_matrix` profile、DTO 字段或授权记录。
3. 不承担验收执行、子代理协作规范或上游 `castbox/Trellis` 改动。

## 4. 真实调用方、场景与流程

| 场景 ID | 调用方 | 前置条件 | 触发动作 | 处理行为 | 可观察结果 |
| --- | --- | --- | --- | --- | --- |
| SC-01 | 执行 Clarify 范围修订的 AI Agent | 存在活跃 Task 与已接受需求/行为/验收合同及当前 Delivery | 实施期间收到新输入（修复请求、措辞修正或新能力要求） | 以当前已接受合同为基准区分同片缺陷修复/等义措辞修正与超出原合同的新能力；禁止仅凭可观察行为变化或改写旧锚点扭曲归属；确认为本 Task 新增责任时交需求方在“当前 Delivery / 后继 Delivery”间明确选择且不设默认，区分笼统免问与具体委托 | 归属判断边界明确；无默认归属、无旧锚点规避，结果沿 `#778` 原路径承接 |
| SC-02 | 执行 Clarify / Author 的 AI Agent | 当前 Delivery 处于 `checking`、`blocked` 或带有已知缺口 | 出现不依赖旧缺口修复且具备独立验收的新改动 | 主动向需求方提出单独交付建议；确认后沿 `#778` 既有 Clarify/Author/Creation 路径处理，不静默扩大为修复旧缺口 | 新改动获得清晰单独交付路径，原切片与旧缺口边界不被静默混杂 |
| SC-03 | 执行 Clarify / Author 的 AI Agent | 实施中发现既有缺口 | 评估既有缺口对当前交付的影响 | 先说明缺口影响、投入与是否阻断本次交付，再交需求方选择“现在处理 / 后继片 / 后续 Issue”；若缺口阻断当前必需验收，禁止用延期措辞放行 | 既有缺口处置透明可核；阻断性缺口不会被延期措辞绕过 |
| SC-04 | 执行 Creation / Author 的 AI Agent | 进入 Delivery Creation 或同片范围返工 | 评估当前候选切片的范围与验收边界 | 按独立用户旅程、依赖关系、兼容性与验收边界判断切片纯粹性；多旅程或明显过宽时先给拆分建议（每片职责、顺序、理由）再询问需求方，强耦合则说明保留理由；独立参数扫描矩阵/专项 QA 巡检归为独立 QA Delivery，功能必需验收留在功能片；需重订范围时 Creation 经 `scope_revision_required` 回 Clarify，Author 经 `clarify_scope` 回 Clarify | 切片职责纯粹性规则落地，复用既有公开出口，零新增 API/schema/台账 |
| SC-05 | 仓库维护者 / 平台工具运行方 | canonical step-local 合同已更新 | 通过原安装/工具路径同步并校验投影与包测试 | 同步 dogfood 与 `antigravity`、`claude`、`codex`、`cursor` 4 个默认平台投影，运行受影响包测试与 drift/reapply/sidecar 检查 | 4 个默认平台及安装副本与 canonical 字节一致，无漂移与遗留 sidecar，既有包/runtime 测试全部通过 |

## 5. 行为要求

- **REQ-01（新增责任归属边界，Owner：`guru-clarify-requirements`，关联 SC-01 / SRC-01）**：
  - 实施期间出现新输入时，以当前已接受的需求、行为与验收合同为基准，区分“恢复原合同的缺陷修复 / 等义措辞修正（走原同片返工）”与“超出原合同的新能力（走新增责任归属）”。
  - 不能仅因修复后可观察行为变化就认定为新增需求。
  - 不能通过把新能力改写进旧锚点来免除归属判断。
  - 确认为本 Task 新增责任时，必须交由需求方明确选择归属“当前 Delivery”或“后继 Delivery”，**不设默认**。
  - 此前笼统的“不要问我 / 按首选方案”不覆盖真实的新需求歧义与范围选择；明确具体的既有委托仍按 `.trellis/spec/workflow/workflow-contract.md#interaction-budget` 承接。
- **REQ-02（带旧缺口切片上的独立交付建议与既有缺口处置，Owner：`guru-clarify-requirements` / `guru-author-task-plan`，关联 SC-02、SC-03 / SRC-01）**：
  - 当当前 Delivery 处于 `checking`、`blocked` 或带有已知缺口，且新改动不依赖旧缺口修复并具备独立验收条件时，主动向需求方提出单独交付建议；经需求方确认后，沿 `#778` 既有 Clarify / Author / Creation 路径处理，不得静默扩大为旧缺口修复。
  - 实施中发现既有缺口时，必须先向需求方说明其影响、预估投入和是否阻断本次交付，再交由需求方在“现在处理 / 后继片 / 后续 Issue”中选择。
  - 真正阻断当前切片必需验收的缺口，不得以延期措辞（如“放后继片”或“另开 Issue”）放行当前交付。
- **REQ-03（切片职责纯粹性与拆分建议，Owner：`guru-create-delivery` / `guru-author-task-plan`，关联 SC-04 / SRC-01、SRC-02）**：
  - 在 Delivery Creation 或同片范围返工时，原 owner 按**独立用户旅程、依赖关系、兼容性与验收边界**判断切片是否纯粹。
  - 若同一切片包含多个可独立验收交付的业务旅程，或预计范围明显过宽，原 owner 先评估并给出拆分建议（列明每片职责、顺序与理由），再询问需求方；若确因强耦合无法独立交付，明确说明保留在同一切片的理由。
  - 独立的参数扫描矩阵或专项 QA 巡检归为独立 QA Delivery，不与功能交付混在同一切片；同时，功能自身必需验收仍留在功能片，不得通过切分 QA 片规避功能完成条件。
  - 发现切片职责混杂需要重订范围时，Creation 通过既有 `scope_revision_required` 返回原 Clarify，Author 同片返工通过既有 `clarify_scope` 处理；不新增公开出口、schema、DTO 字段或台账。
- **REQ-04（分发与四默认平台投影一致，关联 SC-05 / SRC-01）**：
  - 改动必须落在 canonical 源码位置，并通过合法工具/安装路径同步 dogfood 与 4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）投影。
  - 受影响 package/runtime 测试、canonical/dogfood 一致性、4 默认平台投影校验、reapply/drift 与 sidecar 检查均须通过。

## 6. 约束与依赖

- **公共 API 零破坏约束**：直接复用 `#778` 既有 Clarify/Author 归属流转、`guru-create-delivery` 既有 4 个公开出口（`created`、`scope_revision_required`、`selection_required`、`blocked`）及 Author 既有 `clarify_scope`；不修改任何 JSON Schema、Interface 版本、typed exit、DTO 字段或运行时脚本行为。
- **协作与边界约束**：遵守 `AGENTS.md` §2.1 诚实协作假设，不引入防御性硬拦截、前缀规则、固定阈值或授权持久化；遵守 `.trellis/spec/workflow/clear-technical-writing.md` 与 `workflow-contract.md#interaction-budget`。
- **外部依赖**：无上游 `castbox/Trellis` 依赖，无其他未完成子 Issue 前置，独立可交付。

## 7. 可观察验收与验证方式

| AC ID | 对应要求 / 场景 | 验证入口与输入 | 预期可观察结果 | 适用证据边界 |
| --- | --- | --- | --- | --- |
| AC-01 | REQ-01、REQ-02、REQ-03 / SC-01..SC-04 | 阅读修改后的 canonical 合同文件（`guru-clarify-requirements/references/contract.md`、`guru-author-task-plan/references/authoring.md`、`guru-create-delivery/references/contract.md`）及受影响 `interface.json` / `schemas/` diff | 三组语义判据完整落位且按原 owner 分工承接；与 `#778` 及 `Interaction Budget` 衔接一致，无重复规则；`interface.json`、公开出口、DTO 字段与生命周期零新增 | 静态合同与 diff 审核证明合同定义与接口约束满足；不宣称替代真实多轮 Agent 在线行为实验 |
| AC-02 | REQ-04 / SC-05 | 在本隔离 worktree 运行受影响三包测试（`guru-clarify-requirements/tests`、`guru-author-task-plan/tests`、`guru-create-delivery/tests`）、`check-dogfood-overlay-drift.sh`、canonical 与 dogfood 及 `antigravity`/`claude`/`codex`/`cursor` 四默认平台投影逐文件字节比对、reapply/工具更新及 `.new`/`.bak` sidecar 检查 | 全部包/runtime 单元测试通过；dogfood drift 检查通过；四默认平台受影响投影与 canonical 字节一致且无未处理 `.new`/`.bak` sidecar | 证明源码、dogfood 与四默认平台投影分发一致及包级回归通过；完整多平台 throwaway 升级/Release 矩阵按 `AGENTS.md` §6 属独立门禁范围，不在本普通 Issue 宣称覆盖 |

## 8. 实际未决项

无。所有需求、非目标、接口边界与验收要求均已由 live Issue `#975` 及其复审评论 `IC_kwDOTMYmk88AAAAByv_Zww` 明确确定；无未决产品选择或外部依赖阻塞。

---

## 9. 第 1 代续作范围（`lifecycle_generation=1`，#734 验收复审 P3 修复）

第 0 代（Delivery `25024d80-194f-4963-8a34-f261ac8d9f5e`，PR `#979` merge commit `620b5b0b7b0bc8375ded7412788013474950d919`，簿记归档 PR `#981`）已完成 `REQ-01..REQ-04` 与 `AC-01..AC-02` 的首轮交付，源 Issue `#975` 已以 `CLOSED / COMPLETED` 闭环（本代保持关闭，不重开；PR 仅使用 `Refs #975`）。

在 `#734` 整体验收复审后，基于最新基线 `origin/main@f8f5a415fe53c4e73208bebe6b35902ce6addbe9`（已含 `#976` 第 1 代合入），本 Task 激活第 1 代承接两项 P3 收敛需求与受管同步验证：

### 第 1 代来源补充

| 标识 | 可解析 locator | 章节 / 条款 | 来源角色 | 第 1 代用途 |
| --- | --- | --- | --- | --- |
| SRC-07 | `https://github.com/castbox/guru-trellis/issues/975`（及第 0 代交付 PR `#979`） | `#734` 验收复审后第 1 代续作要求（P3-1、P3-2） | 要求（当前续作范围） | 明确消除 `authoring.md` 与 `guru-create-delivery/references/contract.md` 的重复切片纯度规则，并补齐 `#778`/`#975` 持久规则的 RDT Current Unit 承接 |
| SRC-08 | `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` | 现行 Current 单元（含 `#976` 第 1 代更新） | 现状基准 | P3-2 通过原 RDT owner 整合的目标共享单元；必须完整保留 `#976` 第 1 代 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新，不回退任何既有条目 |

### 第 1 代行为要求

- **REQ-05（P3-1 切片纯度单 SSOT 收敛，Owner：`guru-author-task-plan` / `guru-create-delivery`）**：
  - 将 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`（约 L219–229）中重复复述的 3 条切片纯度判定规则收敛为对 `[Delivery Creation](../../guru-create-delivery/references/contract.md)` 的简洁引用。
  - 仅保留 `guru-author-task-plan` 自身职责边界：same-slice scope rework 时触发切片纯度复核；若职责混杂需重订范围，沿既有 `clarify_scope` 退回原 Clarify，不新增 profile、exit、schema 或台账。
  - 保持 `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` 作为切片纯度准绳的唯一 SSOT（不修改或削弱其内容）。
- **REQ-06（P3-2 补齐 `#778` / `#975` 持久规则的 RDT Current Unit 承接，Owner：`guru-maintain-requirements-design-test-ssot`）**：
  - 通过原 owner `guru-maintain-requirements-design-test-ssot` 新建第 1 代隔离贡献目录 `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/`（包含 `requirements.md`、`design.md`、`test.md`、`traceability.md`），保持全部历史贡献与 `docs/architecture/` 不可变。
  - 在 `final_integration` 阶段将 `#778` / `#975` 确立的持久需求、设计与验证规则（新增责任归属边界与不设默认、带旧缺口切片上的独立交付建议与既有缺口处置、切片纯度单 SSOT、独立 QA Delivery 边界与 Clarify / Delivery Creation / Authoring 分工）整合至 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 并完整回读，严格保留 `#976` 第 1 代刚合入的 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新及全部既有章节。
- **REQ-07（受管 dogfood 与四平台投影同步，Owner：`guru-upgrade-tools`）**：
  - canonical 改动完成后，通过 `guru-upgrade-tools`（使用基于锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 的隔离构建 `local_candidate`）同步 `.trellis/guru-team/`、`.agents/`、`.claude/`、`.cursor/` 与 `.trellis/guru-team/extension.json`，确保零无关 Hook 漂移、零 `.new`/`.bak` sidecar、`.codex/skills/` 不含已退役 `guru-*` 投影。
  - 保持严格非防御性设计，不新增 profile/exit/schema/台账/锁/预算/兜底；Issue `#975` 保持 `CLOSED / COMPLETED` 不重开；PR 正文仅使用 `Refs #975`。

### 第 1 代可观察验收与验证方式

| AC ID | 对应要求 | 验证入口与输入 | 预期可观察结果 | 适用证据边界 |
| --- | --- | --- | --- | --- |
| AC-03 | REQ-05、REQ-06 | 审阅 `authoring.md` diff、`guru-create-delivery/references/contract.md` 未改状态、`docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/` 及 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 整合后内容，经原 RDT `task_impact_sync`/`promotion` 与独立 Branch Review 核验 | `authoring.md` 消除 3 条重复切片纯度陈述并保留简洁引用与 `clarify_scope` 边界；`guru-create-delivery/references/contract.md` 保持唯一 SSOT；`R975`/`D975`/`T975` 完整整合至三份 Current 单元且保留 `#976` 第 1 代更新，`docs/architecture/` 与公共 API/schema/runtime 零变更 | 静态合同与 RDT 整合审核证明文档与追踪闭环，不替代真实多轮在线 Agent 实验 |
| AC-04 | REQ-07 | 使用基于 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 的隔离构建执行 `guru-upgrade-tools`（`local_candidate`），随后运行受影响三包单元测试（`guru-create-delivery`、`guru-author-task-plan`、`guru-clarify-requirements`）、`check-skill-packages.sh --mode source/installed`、`check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、5 处逐字节 `cmp` 与 0-sidecar 扫描，并核验 `git diff` 零无关 Hook 漂移及两共享主仓干净 | `guru-upgrade-tools` 返回 `tools_upgraded` 且零无关 Hook 改动；三包测试全部通过；source/installed/drift/ownership 全过；`authoring.md` 5 处路径逐字节一致；`.codex/skills/` 洁净；0 个 `.new`/`.bak`；主仓 `guru-trellis` 与 `Trellis` 保持干净 | `local_candidate` 明确保留 `unverified=[formal_fork_source_lock]`；完整多平台 throwaway 升级/Release 矩阵按 `AGENTS.md` §6 属专门矩阵 Issue 范围 |
