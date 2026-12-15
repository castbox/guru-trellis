# 补齐新增责任归属边界、独立交付建议与切片职责纯粹性（第 1 代 D2）需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-14-975-scope-allocation-purity/prd.md`（`sha256:20fa32bc1ff050060111e7cc7303bac3fe4ff4784053574c450a3ced15e3e833`）
- **当前 DeliveryKey**：`{"task_id": "975-scope-allocation-purity", "lifecycle_generation": 1, "delivery_id": "e7084660-d126-464f-b7a7-4f27e242c910"}`
- **当前 `planning_root`**：`deliveries/e7084660-d126-464f-b7a7-4f27e242c910`
- **选中 `scope_ref.anchors`**：`REQ-05`、`REQ-06`、`REQ-07`、`AC-03`、`AC-04`

| 标识 | 可解析 locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| SRC-07 | `https://github.com/castbox/guru-trellis/issues/975`（及 `#734` 验收复审第 1 代续作指令） | 第 1 代续作 P3-1 / P3-2 | 要求 | 定义本批两项 P3 收敛需求与受管同步验证边界 |
| SRC-08 | `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` | 现行 Current 单元（含 `#976` 第 1 代更新） | 约定设计 / 现状基准 | P3-2 RDT Current Unit 整合目标，须完整保留 `#976` 第 1 代 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新 |
| SRC-06 | `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` | `## 正向行为与判断` | 约定设计（单 SSOT） | 切片纯度准绳唯一 SSOT，供 `authoring.md` 简洁引用而不重复复述 |
| SRC-04 | `.trellis/tasks/12-14-975-scope-allocation-purity/prd.md` | §9 第 1 代续作范围 | 整体需求 | 本批全量承接第 1 代 `REQ-05..REQ-07` 与 `AC-03..AC-04` |

核心术语沿用整体 Task PRD §1 与 `.trellis/spec/workflow/clear-technical-writing.md`。

## 2. 整体与本批目标、非目标

- **整体与本批（D2）目标**：在 `#975` 第 0 代交付（PR `#979` merge commit `620b5b0b7b0bc8375ded7412788013474950d919`）基础上，完成 `#734` 验收复审两项 P3 收敛：
  1. 消除 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` 中对 `guru-create-delivery/references/contract.md` 3 条切片纯度规则的重复复述，保留单 SSOT 引用与 Author 自身边界；
  2. 通过原 owner `guru-maintain-requirements-design-test-ssot` 新建第 1 代隔离贡献目录并整合至 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md`，补齐 `#778` / `#975` 持久规则的 RDT Current Unit 承接；
  3. 使用基于锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 的隔离构建通过 `guru-upgrade-tools`（`local_candidate`）同步受管 dogfood 与 4 个默认平台投影，确保零无关 Hook 漂移与全量定向检查通过。
- **本批非目标（排除项）**：
  - 不修改 `guru-create-delivery/references/contract.md` 或 `guru-clarify-requirements/references/contract.md`；
  - 不修改 `docs/architecture/`、历史贡献目录、公共 API/profile/exit/schema/runtime/台账/锁/预算/兜底；
  - 不重开已以 `CLOSED / COMPLETED` 关闭的 Issue `#975`；PR 正文仅用 `Refs #975`；
  - 不覆盖完整多平台 Throwaway installer / 升级 / Release 矩阵。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：第 0 代 D1（`25024d80-194f-4963-8a34-f261ac8d9f5e`，PR `#979`，merge commit `620b5b0b7b0bc8375ded7412788013474950d919`，簿记归档 PR `#981` `bced9d227e95b1615415430b278617f3a36a0e08`）已交付 `REQ-01..REQ-04` 与 `AC-01..AC-02`。
- **起点基线**：固定开发基线 `origin/main@f8f5a415fe53c4e73208bebe6b35902ce6addbe9`（已含 `#976` 第 1 代合入）；全新隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/975-scope-allocation-purity-gen1`，分支 `feat/975-scope-allocation-purity-gen1`。
- **输入与依赖**：复用基于锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 的只读隔离构建（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`）运行 `guru-upgrade-tools`；不修改 `/Users/wumengye/Documents/GoProjects/guru-trellis` 或 `/Users/wumengye/Documents/GoProjects/Trellis`。
- **剩余责任与整体 Completion 关系**：本批覆盖第 1 代全部 `REQ-05..REQ-07` 与 `AC-03..AC-04`，无计划延后业务项；合并后仍须由独立 `guru-review-task-completion` 与后续 Closeout 完成第 1 代收尾。

## 4. 本批调用方、场景与流程

- **SC-06（Author 同片范围返工单 SSOT 复核）**：Author 在 same-slice scope rework 触发切片纯度复核时，按 `authoring.md` 简洁引用查阅 `guru-create-delivery/references/contract.md` 的唯一切片纯度准绳；职责混杂需重订范围时沿既有 `clarify_scope` 返回原 Clarify，零重复正文。
- **SC-07（RDT Current Unit 检索与整合）**：后续读者或审核者检索 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 时，可直接查到 `#778` / `#975` 的持久需求、设计职责与验证策略（`R975` / `D975` / `T975`）及指向 `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/` 的追溯链接，且 `#976` 第 1 代 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新保持完整未回退。
- **SC-08（受管投影与零漂移同步）**：通过 `guru-upgrade-tools`（基于 `d58304c6` 隔离构建）同步 `authoring.md` 到 `.trellis/guru-team/skills/packages`、`.agents/skills`、`.claude/skills`、`.cursor/skills` 及 `.trellis/guru-team/extension.json`，零无关 Hook 漂移、零 `.new`/`.bak`、`.codex/skills/` 洁净。

## 5. 完整行为、条件与约束

1. **P3-1（`REQ-05`）**：修改 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`（约 L219–230），删除重复陈述的 3 条切片纯度判定规则，收敛为对 `[Delivery Creation](../../guru-create-delivery/references/contract.md)` 的简洁引用，仅保留 Author 侧触发边界（same-slice scope rework 触发复核）与退回边界（职责混杂需重订范围时通过既有 `clarify_scope` 返回原 Clarify，不新增 profile、exit、schema 或台账）。`trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` 保持只读唯一 SSOT。
2. **P3-2（`REQ-06`）**：通过原 owner `guru-maintain-requirements-design-test-ssot`：
   - 在 `phase2`（`task_impact_sync` 3.0）先建立第 1 代隔离贡献目录 `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/{requirements.md,design.md,test.md,traceability.md}`，返回 `candidate_ready`；
   - 在提交前 `final_integration`（`promotion` 3.0）将 `R975`、`D975`、`T975` 完整整合至 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 并回读，返回 `ssot_current`（状态 `integrated_pending_review`，待提交后独立 `guru-review-branch` 审核），完整保留 `#976` 第 1 代及全部历史条目，不修改 `docs/architecture/` 或根/current README 索引。
3. **投影同步与边界（`REQ-07`）**：经 `guru-upgrade-tools`（`install` + `local_candidate`，使用 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 隔离构建）同步受管副本与 4 个默认平台对应的 3 个去重公共 `skill_root`，确保零无关 Hook 漂移与全量检查通过；严守非防御性设计、Issue `#975` 保持关闭、`Refs #975` 边界。

## 6. 本批验收、验证方式与未决项

- **AC-03**：`authoring.md` 精确去重且保留单 SSOT 引用与 `clarify_scope` 边界；`guru-create-delivery/references/contract.md` 未改；`975-scope-allocation-purity-gen1/` 4 份隔离贡献文件与 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 中的 `R975`/`D975`/`T975` 完整一致且完整保留 `#976` 第 1 代更新；`docs/architecture/` 与公共 API/schema/runtime 零变更。
- **AC-04**：`guru-upgrade-tools`（基于 `d58304c6`）返回 `tools_upgraded` 且零无关 Hook 漂移；受影响三包单元测试、`check-skill-packages.sh --mode source/installed`、`check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、`authoring.md` 5 处逐字节 `cmp`、`.codex/skills/` 与 0-sidecar 检查全部通过；共享主仓 `guru-trellis` 与 `Trellis` 保持洁净。
- **实际未决项**：无。

## 7. Canonical 引用与本轮差额

| 权威域 | 命中引用与章节 | 本轮实际差额 / 影响 |
| --- | --- | --- |
| Requirements SSOT | `docs/requirements/current/task-delivery-lifecycle.md` | **有增量（`delta_first`）**：通过 `guru-maintain-requirements-design-test-ssot` 整合 `R975`（承接 `#778`/`#975` 责任归属、独立交付建议、既有缺口处置、切片纯度单 SSOT 与独立 QA 切片），保留全部既有含 `#976` 第 1 代条目。 |
| Design SSOT | `docs/design/current/task-delivery-lifecycle.md` | **有增量（`delta_first`）**：整合 `D975`（Clarify / Delivery Creation / Authoring 三方分工与单 SSOT 引用落点），保留全部既有含 `#976` 第 1 代条目。 |
| Test SSOT | `docs/test/current/task-delivery-lifecycle.md` | **有增量（`delta_first`）**：整合 `T975`（合同单 SSOT、RDT 承接、三包回归与四平台投影验证策略及边界），保留全部既有含 `#976` 第 1 代条目。 |
| Architecture Baseline | `docs/architecture/README.md`、`00-foundation/design-constitution.md`、`06-governance/change-contract.md` | **无架构影响（`no_architecture_impact`）**：仅做 step-local Markdown 去重与 RDT 文档整合，不改变架构边界、owner 关系、公共 API/schema 或 runtime；`docs/architecture/` 保持不可变。 |
