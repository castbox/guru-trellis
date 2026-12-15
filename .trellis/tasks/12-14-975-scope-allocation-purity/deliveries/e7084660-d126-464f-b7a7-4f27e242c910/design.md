# 补齐新增责任归属边界、独立交付建议与切片职责纯粹性（第 1 代 D2）设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本设计完整承接第 1 代 D2 `prd.md` 的 `REQ-05`、`REQ-06`、`REQ-07`、`SC-06..SC-08` 与 `AC-03..AC-04`，覆盖整体 `accepted_scope`（`.trellis/tasks/12-14-975-scope-allocation-purity/prd.md`，`sha256:20fa32bc1ff050060111e7cc7303bac3fe4ff4784053574c450a3ced15e3e833`）第 1 代全部需求。
- **开发基线与范围分离**：
  - 固定开发基线 `B`：`f8f5a415fe53c4e73208bebe6b35902ce6addbe9`（来源：`guru-sync-base` `operation=sync` 将干净主仓本地 `main` 同步至最新 `origin/main`，已含 `#976` 第 1 代合入）。
  - Planning 观察头 `H0`：`f8f5a415fe53c4e73208bebe6b35902ce6addbe9`。
  - 内容范围：`trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`、第 1 代 RDT 隔离贡献目录 `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/`、经 `final_integration` 整合的 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md`、经 `guru-upgrade-tools` 同步的受管副本与 3 个去重公共 `skill_root` 及 `.trellis/guru-team/extension.json`。
  - PR 目标：`castbox/guru-trellis` 的 `main` 分支（仅引用 `Refs #975`，Issue `#975` 保持 `CLOSED / COMPLETED` 不重开）。
- **阶段适用 Architecture 结论**：独立 `candidate_assessment` 返回 `baseline_current`（`impact_kind=no_architecture_impact`，基线 `guru-trellis-architecture`，设计宪法 `guru-trellis-design-constitution-v1` `current`，变更合同 `guru-trellis-architecture-change-contract-v1`，关注点集 `guru-trellis-architecture-change-concerns-v1`，`freshness_identity=sha256:82d5cd194e735de92ef1c823469841a01474d291e1bd219f8e3a53a93162320c`）。无 Architecture contribution 或 ADR 需求。

## 2. 当前系统、边界与目标差额

- **前序交付**：第 0 代 D1（`25024d80-194f-4963-8a34-f261ac8d9f5e`，PR `#979` merge commit `620b5b0b7b0bc8375ded7412788013474950d919`，归档 PR `#981` `bced9d227e95b1615415430b278617f3a36a0e08`）已交付三份 step-local 合同与四平台投影。
- **本轮差额（两项 P3 收敛 + 受管同步）**：
  1. **[P3-1] `authoring.md` 重复切片纯度规则去重**：当前 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`（L219–230）重复复述了 `trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md`（L9–13）的 3 条切片纯度判定规则（独立用户旅程/依赖/兼容性/验收边界、多旅程/过宽拆分建议或强耦合保留理由、独立 QA Delivery 与功能必需验收边界）。本轮将 L219–230 收敛为对 `[Delivery Creation](../../guru-create-delivery/references/contract.md)` 的简洁引用，仅保留 Author 侧触发边界（same-slice scope rework 触发复核）与退回边界（职责混杂需重订范围时沿既有 `clarify_scope` 返回原 Clarify，不新增 profile、exit、schema 或台账）。`guru-create-delivery/references/contract.md` 保持只读唯一 SSOT。
  2. **[P3-2] `#778` / `#975` 持久规则的 RDT Current Unit 承接**：当前 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 尚未收录 `#778` / `#975` 确立的持久需求、设计分工与测试策略。本轮严格经原 owner `guru-maintain-requirements-design-test-ssot`：
     - 先在 `phase2`（`task_impact_sync` 3.0）新建第 1 代隔离贡献目录 `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/`（包含 `requirements.md`、`design.md`、`test.md`、`traceability.md`），返回 `candidate_ready`；
     - 在工程验证完成后、本地 `TaskCommit` 前经 `promotion` 3.0（`stage=final_integration`）整合 `R975`、`D975`、`T975` 至 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 并完整回读（状态 `integrated_pending_review`，待提交后独立 `guru-review-branch` 审核）。整合仅在文件末尾追加本项章节，完整保留 `#976` 第 1 代刚合入的 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新及全部既有章节与历史贡献。
  3. **受管 dogfood 与四平台投影同步**：经 `guru-upgrade-tools`（`install` + `local_candidate`，复用基于锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` / tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984` 的只读隔离构建）同步 `.trellis/guru-team/skills/packages/guru-author-task-plan/references/authoring.md`、4 个默认平台对应的 3 个去重公共 `skill_root`（`.agents/skills/`、`.claude/skills/`、`.cursor/skills/`）及 `.trellis/guru-team/extension.json`，保持零无关 Hook 漂移与 `.codex/skills/` 不含已退役 `guru-*` 投影（符合 `ADR-CODEX-SHARED-SKILLS` / `ARCH-DOM-020`）。
- **明确不改边界**：
  - 不修改 `guru-create-delivery/references/contract.md`、`guru-clarify-requirements/references/contract.md`；
  - 不修改 `interface.json`、`commands.json`、`schemas/*`、`runtime/*`、`scripts/*`、`.trellis/workflow.md`、`trellis/workflows/*`；
  - 不修改 `docs/architecture/`、根/current `README.md` 索引、或任何历史贡献目录。

## 3. 来源设计处置（唯一）

| 来源 locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `SRC-06`：`trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md#正向行为与判断` | 切片纯度 3 条判定准绳由 Delivery Creation 单写 | `retain` | `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`（L219–225 收敛为简洁引用）与 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md`（`R975`/`D975`/`T975`） | 消除 Author 侧正文重复，强化单 SSOT、内聚与可维护性 | 零语义丢失，零公开 API 变化 | 无需上游修订 |
| `SRC-08`：`docs/{requirements,design,test}/current/task-delivery-lifecycle.md`（含 `R976`/`D976-02`/`T976`） | 现行 Current 单元承载 Task/Delivery 生命周期持久规则，且须保留 `#976` 第 1 代 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新 | `retain` | `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/` 与三份 `task-delivery-lifecycle.md` 末尾新增 `R975`/`D975`/`T975` | 遵循 `ADR-KNOWLEDGE-NAVIGATION-ISOLATION` 与 `current-knowledge.md`，不改动共享根索引、不覆盖既有更新 | 完整保留 `#976` 第 1 代与全部历史条目 | 无需上游修订 |

## 4. 模块、职责与设计取舍

| 模块 / Owner | 输入 | 变更后行为 | 输出与边界 | 改动文件 |
| --- | --- | --- | --- | --- |
| `guru-author-task-plan` | 同片范围返工请求 | 简洁引用 `[Delivery Creation](../../guru-create-delivery/references/contract.md)` 执行切片纯度复核，职责混杂需重订范围时沿既有 `clarify_scope` 返回原 Clarify | 不复制 3 条判定规则，不新增 profile/exit/schema/台账 | `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` |
| `guru-maintain-requirements-design-test-ssot` | 第 0/1 代交付合同与工程证据 | `phase2`（`task_impact_sync` 3.0）写第 1 代隔离贡献返回 `candidate_ready`；`final_integration`（`promotion` 3.0）整合 `R975`/`D975`/`T975` 至三份 `task-delivery-lifecycle.md` 并完整回读返回 `ssot_current` | 保持历史贡献、`docs/architecture/` 与共享根索引不可变；完整保留 `#976` 第 1 代更新 | `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/{requirements,design,test,traceability}.md`、`docs/{requirements,design,test}/current/task-delivery-lifecycle.md` |
| `guru-upgrade-tools`（执行同步） | 改动后 canonical 源与锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 隔离构建 | 按 `install` + `local_candidate` 同步受管 dogfood 与 4 个默认平台对应的 3 个去重公共 `skill_root` 及 `extension.json` | 零无关 Hook 漂移、零 `.new`/`.bak`、`.codex/skills/` 洁净；明确保留 `unverified=[formal_fork_source_lock]` | `.trellis/guru-team/skills/packages/guru-author-task-plan/references/authoring.md`、`.{agents,claude,cursor}/skills/guru-author-task-plan/references/authoring.md`、`.trellis/guru-team/extension.json` |

**设计取舍**：
- 相对链接保持 `[Delivery Creation](../../guru-create-delivery/references/contract.md)`（经独立 `candidate_assessment` 核实，在 canonical、installed 与 3 个去重公共 `skill_root` 下同深度均有效，且避免中文标题锚点在不同 Markdown 解析器下的 URL 编码差异）。
- 仅在 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 末尾新增 `R975`/`D975`/`T975` 章节，不建新的 Issue 专属 Current 文件、不修改根/current `README.md`，遵循 `current-knowledge.md` 与 `ADR-KNOWLEDGE-NAVIGATION-ISOLATION`。

## 5. 接口与数据

- **无新增或修改公共接口、Schema、DTO 字段、typed exit、runtime 或持久化数据**。
- `guru-author-task-plan` 继续通过既有 `clarify_scope` 退回原 Clarify；`guru-create-delivery` 继续保持既有 4 个公开出口；`guru-maintain-requirements-design-test-ssot` 使用既有 `task_impact_sync` 3.0 与 `promotion` 3.0 公共接口。

## 6. 状态、顺序、正常与失败流程

1. 修改 canonical `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`（L219–230 收敛为简洁单 SSOT 引用）。
2. 运行 `guru-upgrade-tools`（复用 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 隔离构建，`local_candidate`）同步受管副本与四平台投影，核对 `git diff` 零无关 Hook 漂移。
3. 执行定向验证（三包单元测试、`check-skill-packages.sh --mode source/installed`、`check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、5 处逐字节 `cmp`、`.codex/skills/` 与 0-sidecar 扫描）。
4. 通过 `guru-maintain-requirements-design-test-ssot`（`task_impact_sync` 3.0 `stage=phase2`）完成 `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/` 四份隔离贡献文件（含真实工程观察记录），返回 `candidate_ready`。
5. 通过 `guru-maintain-requirements-design-test-ssot`（`promotion` 3.0 `stage=final_integration`）将 `R975`/`D975`/`T975` 整合至 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 并完整回读（验证 `#976` 第 1 代内容未被回退），返回 `ssot_current`（`integrated_pending_review`）。
6. 执行 `guru-create-task-commit` 生成本地提交，绑定固定 Candidate 与 `delivery.py begin-check`，派发全新独立子 Agent 完成 `guru-review-branch` + Architecture `stage=branch_review`，随后完成 Architecture `stage=publication` 与 `guru-publish-task-delivery` 发布 Ready PR 指向 `main`，有界监听 3 项 `Targeted native CI` 完成后停在 PR Merge 之前回报协调者。

## 7. 恢复、兼容、迁移与集成

- **向后兼容**：100% 兼容所有既有调用方、脚本、测试与在途 Task。
- **零 Hook 漂移保障**：显式使用锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`）隔离构建作为 `guru-upgrade-tools` 的 `upstream_source`，并在同步后用 `git status --short` / `git diff --stat` 验证未改动任何 `.claude/hooks` / `.codex/hooks` / `.agents/hooks` 或 `.trellis/scripts`。
- **共享主仓保护**：全程仅在 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/975-scope-allocation-purity-gen1` 写入，不修改 `/Users/wumengye/Documents/GoProjects/guru-trellis` 与 `/Users/wumengye/Documents/GoProjects/Trellis`。

## 8. 验证设计

| 验证 ID | 对应要求 / AC | 测试层 | 入口与输入 | 预期观察 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-04 | REQ-05 / AC-03 | 静态合同与 diff 审阅 | 检查 `authoring.md` diff、`guru-create-delivery/references/contract.md` 未改、`interface.json`/`schemas/`/`runtime/` 零变更 | 消除 3 条重复切片纯度陈述，保留简洁单 SSOT 引用与 `clarify_scope` 边界，无新出口/schema/台账 | 静态合同证明 |
| VAL-05 | REQ-06 / AC-03 | RDT 维护与追溯校验 | `guru-maintain-requirements-design-test-ssot` `task_impact_sync` 3.0 → `promotion` 3.0，回读 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 及 `git diff` | 新增 `975-scope-allocation-purity-gen1/` 4 文件与 `R975`/`D975`/`T975` 完整整合，完整保留 `#976` 第 1 代更新，`docs/architecture/` 与共享根索引零变更 | RDT 整合回读（`integrated_pending_review`），待独立 Branch Review 确认 |
| VAL-06 | REQ-07 / AC-04 | 工具同步、包单测与漂移/投影检查 | `guru-upgrade-tools`（基于 `d58304c6` 隔离构建 `local_candidate`）+ 三包单元测试（`guru-create-delivery`/`guru-author-task-plan`/`guru-clarify-requirements`）+ `check-skill-packages.sh --mode source/installed` + `check-dogfood-overlay-drift.sh` + `check-upstream-ownership.sh` + 5 处 `cmp` + `.codex/skills/` 与 0-sidecar 扫描 + `git diff --check` | `tools_upgraded` 且零无关 Hook 漂移；三包 68/68 测试全过；source/installed/drift/ownership 全过；5 处逐字节一致；0 sidecar；两共享主仓洁净 | `local_candidate` 保留 `formal_fork_source_lock` 未验证边界；完整多平台 throwaway 矩阵属专门矩阵 Issue |

## 9. Canonical 引用、本轮差额与实际未决项

- **命中权威**：`docs/architecture/{README.md,00-foundation/design-constitution.md,06-governance/change-contract.md}`、`docs/{requirements,design,test}/current/task-delivery-lifecycle.md`。
- **本轮差额**：Architecture 为 `no_architecture_impact`（`no_change`）；RDT 为 `delta_first`（经 `guru-maintain-requirements-design-test-ssot` 准备第 1 代隔离贡献并于提交前 `final_integration` 整合至三份 `task-delivery-lifecycle.md`）。
- **实际未决项**：无。
