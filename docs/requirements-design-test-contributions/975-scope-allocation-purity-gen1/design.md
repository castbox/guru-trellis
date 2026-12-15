# Issue #975（第 1 代续作）设计增量

承接同目录 `requirements.md`（`R975-01..R975-03`），适用起点 `origin/main@f8f5a415fe53c4e73208bebe6b35902ce6addbe9`。

## 拟整合至 `docs/design/current/task-delivery-lifecycle.md` 的持久设计职责

- **D975-01 / CON975-CLARIFY-ALLOCATION**：`trellis/skills/guru-team/packages/guru-clarify-requirements/references/contract.md#delivery-scope-revision` 单写新增责任归属判据（原合同基准、禁止凭可观察变化误判或改写旧锚点规避、本 Task 新增责任无默认二选、笼统免问与具体委托边界）、带旧缺口/`checking`/`blocked` 切片上的独立交付建议（不静默扩大为修旧缺口）以及既有缺口处置规则（先说明影响/投入/阻断性后交三选，阻断必需验收不得延期放行）。结果沿既有 `source_selection`、`revision_refs`、`scope_action` 与 `scope_ref` 流转，不新增分配字段或台账。
- **D975-02 / CON975-CREATION-PURITY-SSOT**：`trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` 作为切片职责纯粹性准绳的唯一 SSOT，单写 3 条判定规则（按独立用户旅程/依赖/兼容性/验收边界评估并给出含职责/顺序/理由的拆分建议或强耦合保留理由；独立参数扫描矩阵/专项 QA 巡检归独立 QA Delivery 且功能必需验收留在功能片；职责混杂复用既有 `scope_revision_required` 返回原 Clarify），不新增公开出口、schema、前缀硬拦截或固定数量上限。
- **D975-03 / CON975-AUTHOR-REWORK-BOUNDARY**：`trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` 在 Delivery Policy 与实施返工段落按引用承接 Clarify `#delivery-scope-revision`（独立交付建议与既有缺口处置边界）与 `[Delivery Creation](../../guru-create-delivery/references/contract.md)`（切片纯度准绳），不复制 3 条纯度判定正文，仅保留 Author 自身边界：same-slice scope rework 触发复核，以及职责混杂需重订范围时沿既有 `clarify_scope` 返回原 Clarify，不新增 profile、exit、schema 或台账。

## 架构与分发边界

- 独立 Architecture 评估（第 0 代及第 1 代 `candidate_assessment`、`final_plan`）均判定 `no_architecture_impact`（`no_change`），不改动 `docs/architecture/` 或根/current 共享索引。
- 受管 dogfood 副本、4 个默认平台（`antigravity`、`claude`、`codex`、`cursor`）对应的 3 个去重公共 `skill_root`（`.agents/skills/`、`.claude/skills/`、`.cursor/skills/`）及 `.trellis/guru-team/extension.json` 唯一通过 `guru-upgrade-tools`（`install` + `local_candidate`）同步，保持 `.codex/skills/` 仅含 `release-guru-trellis-version` 且零无关 Hook 漂移。
