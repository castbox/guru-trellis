# 补齐新增责任归属边界、独立交付建议与切片职责纯粹性（D1）需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-14-975-scope-allocation-purity/prd.md`（`sha256:394b081d63ed7f0c818e68e2b2cafd3f67fd953f59377784b9ded9eaae65889c`）
- **当前 DeliveryKey**：`{"task_id": "975-scope-allocation-purity", "lifecycle_generation": 0, "delivery_id": "25024d80-194f-4963-8a34-f261ac8d9f5e"}`
- **当前 `planning_root`**：`deliveries/25024d80-194f-4963-8a34-f261ac8d9f5e`
- **选中 `scope_ref.anchors`**：`REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`、`AC-01`、`AC-02`

| 标识 | 可解析 locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| SRC-01 | `https://github.com/castbox/guru-trellis/issues/975` | 行为要求、目标与范围、验收与验证 | 要求 | 定义本批需补齐的三组 step-local 语义判据与投影验收边界 |
| SRC-02 | `https://github.com/castbox/guru-trellis/issues/975#issuecomment-7700732355` | 复审确认评论 | 要求 | 确认不新增 `scope_too_large`、`QA-` 前缀硬拦截或固定阈值 |
| SRC-03 | `.trellis/spec/workflow/workflow-contract.md` | `#interaction-budget` | 约定设计（design_constraint） | 界定真实选择询问与明确既有委托承接 |
| SRC-04 | `.trellis/tasks/12-14-975-scope-allocation-purity/prd.md` | §1–§8 | 整体需求 | 本批全量承接的整体 `accepted_scope` 定义 |

术语（Task、Delivery、既有缺口、专项 QA Delivery）沿用整体 Task PRD §1 与 `.trellis/spec/workflow/clear-technical-writing.md`。

## 2. 整体与本批目标、非目标

- **整体目标**：在 `#778` 已落地 Clarify/Author 新增范围归属的基础上，补齐 Clarify、Author、Creation 三份 step-local 合同中剩余的三处语义判断边界，并同步受影响 canonical、dogfood 与 4 个默认平台投影。
- **本批（D1）独立交付目标**：一次性完整覆盖整体 Task 全部要求（`REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`）与验收标准（`AC-01`、`AC-02`），使三个 Skill package 的 step-local 合同、dogfood 安装副本、4 个默认平台投影（`antigravity`、`claude`、`codex`、`cursor`）及包级回归测试达到一致可交付状态。
- **本批排除项（保留整体非目标）**：
  - 不新增 `guru-create-delivery` 公开出口（如 `scope_too_large`）、不新增 `QA-` 前缀硬拦截或固定数量硬上限。
  - 不重复 `#778` 已定义的后继片 Policy/phase 流转细节；不新增切片生命周期、分配台账、`qa_matrix` profile、DTO 字段或授权记录。
  - 不承担验收执行、子代理协作规范或上游 `castbox/Trellis` 改动；不覆盖独立的完整多平台 throwaway 升级/Release 矩阵。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：尚无前序 Delivery（本批为 D1 首次切片）。
- **起点基线**：固定开发基线 `origin/main`（`cec9945db1194a4453a6c8d672c972aced066658`）；`3111b6d74..cec9945db` 区间内三份目标合同与 `workflow-contract.md` 无改动。
- **输入与依赖**：依赖当前工作树内 canonical 源 `trellis/skills/guru-team/packages/{guru-clarify-requirements,guru-author-task-plan,guru-create-delivery}` 及工具同步入口；无上游 `castbox/Trellis` 或外部 Issue 依赖。
- **剩余责任与整体 Completion 关系**：本批采用 `full` Delivery Policy，覆盖全部 `REQ-01..REQ-04` 与 `AC-01..AC-02`，无计划延后到后继切片的业务范围。本批交付合并后仍须经独立 `guru-review-task-completion` 审核全部交付事实与证据后才成立整体 Task Completion；Delivery 合并不等于 Task Completion。

## 4. 本批调用方、场景与流程

本批完整承接整体 Task PRD §4 的五个场景：

- **SC-01（Clarify 新增责任归属判断）**：活跃 Task 实施期间收到新输入 → Clarify 以当前已接受需求/行为/验收合同为基准区分同片缺陷修复/等义措辞修正与超出原合同的新能力（禁止仅凭可观察行为变化归类，禁止改写旧锚点规避归属判断）→ 确认为本 Task 新增责任时交需求方在“当前 Delivery / 后继 Delivery”间明确选择且不设默认，区分笼统免问与具体委托 → 沿 `#778` 既有路径流转。
- **SC-02（带旧缺口切片上的独立交付建议）**：当前片处于 `checking`、`blocked` 或带有已知缺口，出现不依赖旧缺口修复且具备独立验收的新改动 → Clarify / Author 主动向需求方提出单独交付建议 → 确认后沿 `#778` 既有 Clarify/Author/Creation 路径处理，不静默扩大为旧缺口修复。
- **SC-03（既有缺口处置）**：实施中发现既有缺口 → Clarify / Author 先向需求方说明影响、投入与是否阻断本次交付 → 交需求方选择“现在处理 / 后继片 / 后续 Issue”；若阻断必需验收，禁止用延期措辞放行。
- **SC-04（切片职责纯粹性与拆分/QA 建议）**：进入 Creation 或 Author 同片范围返工 → 原 owner 按独立用户旅程、依赖关系、兼容性与验收边界判断切片纯粹性 → 多旅程或明显过宽时先给拆分建议（列明每片职责、顺序与理由）再询问需求方，强耦合时说明保留理由；独立参数扫描矩阵/专项 QA 巡检归为独立 QA Delivery，同时功能必需验收留在功能片 → 需重订范围时 Creation 经 `scope_revision_required`、Author 经 `clarify_scope` 返回原 Clarify。
- **SC-05（同步与验证）**：canonical 合同更新完成 → 通过原 tools/apply 路径同步 dogfood 与 `antigravity`、`claude`、`codex`、`cursor` 4 个默认平台投影 → 执行受影响 package/runtime 测试与 drift/reapply/sidecar 检查。

## 5. 完整行为、条件与约束

本批完整落实整体 Task PRD §5 的 `REQ-01`、`REQ-02`、`REQ-03`、`REQ-04` 与 §6 全部约束：

1. **Clarify 合同边界（`REQ-01`、`REQ-02`）**：在 `trellis/skills/guru-team/packages/guru-clarify-requirements/references/contract.md` 的 `## Delivery scope revision` 中，与 `#778` 既有段落自然衔接，补齐：
   - 区分“恢复原合同的缺陷修复/等义措辞修正（原同片返工）”与“超出原合同的新能力（新增责任归属）”；明确不因修复后可观察行为变化就判为新增需求，也不得通过改写旧锚点来免除归属判断；
   - 确认为本 Task 新增责任时交由需求方明确选择归属“当前 Delivery”或“后继 Delivery”，不设默认；明确此前笼统的“不要问我 / 按首选方案”不覆盖真实新需求歧义与范围选择，明确具体的既有委托仍按 `workflow-contract.md#interaction-budget` 承接；
   - 当前片处于 `checking`、`blocked` 或带有已知缺口时，对不依赖旧缺口修复且可独立验收的新改动主动提出单独交付建议，确认后沿 `#778` 既有 Clarify/Author/Creation 路径处理，不静默扩大为旧缺口修复；
   - 实施中发现既有缺口时，先说明影响、投入与是否阻断本次交付，再交需求方选择“现在处理 / 后继片 / 后续 Issue”；阻断必需验收的缺口不得靠延期措辞放行。
2. **Author 合同边界（`REQ-02`、`REQ-03`）**：在 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` 中衔接 `#778` 的 Delivery Policy 与实施返工段落，补齐：
   - 在带旧缺口/`checking`/`blocked` 切片上对独立新改动承接单独交付建议与不静默扩大为旧缺口修复，以及实施中既有缺口先说明影响/投入/阻断性后交三选处置且不以延期措辞放行阻断必需验收缺口（直接引用 Clarify 合同规则而不复制整段）；
   - 同片范围返工时按独立用户旅程、依赖关系、兼容性与验收边界判断切片纯粹性，包含多旅程或明显过宽时给出拆分建议（每片职责、顺序与理由）或强耦合保留理由，独立参数扫描矩阵/专项 QA 巡检归为独立 QA Delivery 且功能必需验收留在功能片，需重订范围时通过既有 `clarify_scope` 返回原 Clarify。
3. **Creation 合同边界（`REQ-03`）**：在 `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` 的 `## 正向行为与判断` 与 `## 公共出口与唯一 consumer` 中补齐：
   - 切片创建时按独立用户旅程、依赖关系、兼容性与验收边界判断切片纯粹性；
   - 多独立交付旅程或明显过宽时先给拆分建议（每片职责、顺序与理由）再询问需求方，强耦合无法独立交付时说明保留理由；
   - 独立参数扫描矩阵或专项 QA 巡检归为独立 QA Delivery，不与功能交付混在同一切片，功能自身必需验收留在功能片，不用切 QA 片规避功能完成条件；
   - 切片职责混杂需要重订范围时复用既有 `scope_revision_required` 返回原 Clarify，不新增公开出口、schema 或台账。
4. **约定设计约束（SRC-03）**：唯一来源设计处置将在本批 `design.md` §3 给出；本批严守零公开出口/DTO/schema/生命周期改动。

## 6. 本批验收、验证方式与未决项

- **AC-01（合同覆盖与衔接）**：核对三份 canonical 合同及受影响包 `interface.json` / `schemas/` diff，验证 `REQ-01..REQ-03` 全量覆盖、与 `#778` 及 `Interaction Budget` 衔接一致、无重复规则、零公开接口与生命周期新增。
- **AC-02（分发、投影与包级回归）**：执行三包测试（`guru-clarify-requirements/tests`、`guru-author-task-plan/tests`、`guru-create-delivery/tests`）、`check-dogfood-overlay-drift.sh`、canonical 与 dogfood 及 `antigravity`/`claude`/`codex`/`cursor` 四默认平台投影逐文件校验及 sidecar 检查，全部通过。
- **实际未决项**：无。

## 7. Canonical 引用与本轮差额

| 权威域 | 命中引用与章节 | 本轮实际差额 / 影响 |
| --- | --- | --- |
| Requirements SSOT | `docs/requirements/current/task-delivery-lifecycle.md` | 无差额：该文档承载公共 Task/Delivery 生命周期与公共 API 合同；本批仅补齐三个 Skill 的 step-local 语义判据，不改变公共状态、出口或投影模型。 |
| Design SSOT | `docs/design/current/task-delivery-lifecycle.md` | 无差额：复用 `#778` 既有流转与 `scope_revision_required` / `clarify_scope`，无新公共接口、数据结构或运行组件。 |
| Test SSOT | `docs/test/current/task-delivery-lifecycle.md` | 无差额：维持既有三包测试及 dogfood/四平台投影验证入口，无新公共测试层级。 |
| Architecture Baseline | `docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md` | 无架构影响（`no_architecture_impact`）：仅在现有 step-local Markdown 合同内细化语义判断边界，未改变 owner 边界、公共 Interface、runtime、persistence 或依赖方向。 |
