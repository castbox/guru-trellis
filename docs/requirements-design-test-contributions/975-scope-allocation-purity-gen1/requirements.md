# Issue #975（第 1 代续作）需求增量

适用起点：`origin/main@f8f5a415fe53c4e73208bebe6b35902ce6addbe9`（已含 `#975` 第 0 代 PR `#979` merge commit `620b5b0b7b0bc8375ded7412788013474950d919` 与 `#976` 第 1 代合入）。
来源：[Issue #975](https://github.com/castbox/guru-trellis/issues/975)、[复审评论](https://github.com/castbox/guru-trellis/issues/975#issuecomment-7700732355)（承接 `#734` 并在 `#778` 基础上补齐）及 `#734` 验收复审第 1 代续作要求（P3-1、P3-2）。

## 拟整合至 `docs/requirements/current/task-delivery-lifecycle.md` 的持久需求

- **R975-01 / BEH975-ALLOCATION-BOUNDARY（新增责任归属边界与不设默认）**：实施期间收到新输入时，Clarify 以当前已接受的需求、行为与验收合同为基准，区分“恢复原合同的缺陷修复或等义措辞修正（沿原同片返工）”与“超出原合同的新能力（走新增责任归属）”及替换旧行为的要求；不得仅因修复后可观察行为变化就判为新增需求，也不得把新能力改写进旧锚点来绕过归属判断。确认为本 Task 新增责任时，交由需求方明确选择归属“当前 Delivery”或“后继 Delivery”，不设默认；此前笼统的“不要问我 / 按首选方案”不覆盖真实新需求歧义与范围归属选择，明确具体的既有委托仍按 `.trellis/spec/workflow/workflow-contract.md#interaction-budget` 在有效范围内承接。
- **R975-02 / BEH975-GAP-AND-SEPARATE-SLICE（带旧缺口切片的独立交付建议与既有缺口处置）**：当前 Delivery 处于 `checking`、`blocked` 或带有已知缺口，且新改动不依赖旧缺口修复并具备独立验收条件时，原 owner 主动提出单独交付建议；经需求方确认后沿 `#778` 既有 Clarify / Author / Creation 路径处理，不得静默扩大为修复旧缺口。实施中发现既有缺口时，先向需求方说明影响、预估投入和是否阻断本次交付，再交需求方在“现在处理 / 后继片 / 后续 Issue”中选择；真正阻断当前切片必需验收的缺口，不得以延期措辞放行。
- **R975-03 / BEH975-SLICE-PURITY-SSOT（切片职责纯粹性、独立 QA 切片与单 SSOT 收敛）**：在 Delivery Creation 与 Author 同片范围返工时，按独立用户旅程、依赖关系、兼容性与验收边界判断切片纯粹性。同一切片包含多个可独立验收交付的业务旅程或预计范围明显过宽时，先给出列明每片职责、顺序与理由的拆分建议再询问需求方；确因强耦合无法独立交付时说明保留理由。独立的参数扫描矩阵或专项 QA 巡检归为独立 QA Delivery，不与功能交付混在同一切片；功能自身必需验收仍留在功能片，不得用切 QA 片规避功能完成条件。切片职责混杂需重订范围时，Creation 复用既有 `scope_revision_required`、Author 复用既有 `clarify_scope` 返回原 Clarify；不新增公开出口（如 `scope_too_large`）、schema、DTO 字段、台账、`QA-` 前缀硬拦截或固定数量硬上限。切片纯度准绳由 `guru-create-delivery/references/contract.md` 唯一单写，`guru-author-task-plan/references/authoring.md` 仅作简洁引用并保留自身返工与退回边界。
