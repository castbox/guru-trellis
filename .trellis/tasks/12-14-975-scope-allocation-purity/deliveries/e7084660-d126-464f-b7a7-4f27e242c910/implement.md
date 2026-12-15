# 补齐新增责任归属边界、独立交付建议与切片职责纯粹性（第 1 代 D2）实施与验证计划

## 1. 输入与引用

| 引用 | 章节 / 位置 | 用途 |
| --- | --- | --- |
| 整体 `accepted_scope` | `.trellis/tasks/12-14-975-scope-allocation-purity/prd.md`（`sha256:20fa32bc1ff050060111e7cc7303bac3fe4ff4784053574c450a3ced15e3e833`） | 第 1 代范围（`REQ-05..REQ-07`、`AC-03..AC-04`）基准 |
| D2 需求与设计 | `deliveries/e7084660-d126-464f-b7a7-4f27e242c910/{prd.md,design.md}` | 本批差额、单 SSOT 落点、唯一来源设计处置与验证设计 |
| 独立候选架构评审 | `candidate_assessment`（`freshness_identity=sha256:82d5cd194e735de92ef1c823469841a01474d291e1bd219f8e3a53a93162320c`） | 确认 `no_architecture_impact`、`required_concern_set_identity=guru-trellis-architecture-change-concerns-v1` 与四平台去重投影约束 |
| 清晰写作与验证规范 | `.trellis/spec/workflow/{clear-technical-writing.md,quality-guidelines.md#test-and-validation-value,review-sufficiency.md}` | 写作清晰度与最小可靠验证边界 |
| RDT 维护合同 | `trellis/skills/guru-team/packages/guru-maintain-requirements-design-test-ssot/{SKILL.md,references/current-knowledge.md}` | `task_impact_sync` 3.0 与 `promotion` 3.0 整合规范 |

- **起点与前序**：起点为隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/975-scope-allocation-purity-gen1`（分支 `feat/975-scope-allocation-purity-gen1`，基线 `origin/main@f8f5a415fe53c4e73208bebe6b35902ce6addbe9`）；前序第 0 代 D1（PR `#979` merge commit `620b5b0b7b0bc8375ded7412788013474950d919`）已合入并归档。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任 Owner | 目标文件 | 改动行为 | 可审核产物与完成观察 |
| --- | --- | --- | --- | --- | --- |
| STEP-01 | D2 激活（`delivery_started`） | `guru-author-task-plan` 合同维护 | `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` | 将 L219–230 重复陈述的 3 条切片纯度判定规则收敛为对 `[Delivery Creation](../../guru-create-delivery/references/contract.md)` 的简洁引用，仅保留 same-slice scope rework 触发复核与既有 `clarify_scope` 退回边界；保持 `guru-create-delivery/references/contract.md` 未改 | diff 精准仅收窄 L219–230，无语义丢失或接口变更 |
| STEP-02 | STEP-01 | `guru-upgrade-tools`（本 worktree 同步） | `.trellis/guru-team/skills/packages/guru-author-task-plan/references/authoring.md`、`.{agents,claude,cursor}/skills/guru-author-task-plan/references/authoring.md`、`.trellis/guru-team/extension.json` | 复用基于锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 的隔离构建执行 `guru-upgrade-tools`（`install` + `local_candidate`），同步 4 默认平台对应的 3 个去重公共 `skill_root` 与受管副本 | 返回 `tools_upgraded`；`git status --short` 确认零无关 Hook 漂移、`.codex/skills/` 洁净、0 个 `.new`/`.bak` |
| STEP-03 | STEP-02 | 工程自检（`VAL-04`、`VAL-06`） | 见 §3 | 执行三包单元测试、`check-skill-packages.sh --mode source/installed`、`check-dogfood-overlay-drift.sh`、`check-upstream-ownership.sh`、5 处逐字节 `cmp`、0-sidecar 与 `git diff --check` | 全部定向验证通过，记录真实工程结果供 RDT `test.md` 引用 |
| STEP-04 | STEP-03 | `guru-maintain-requirements-design-test-ssot`（`task_impact_sync` 3.0 `stage=phase2`） | `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/{requirements.md,design.md,test.md,traceability.md}` | 新建第 1 代隔离贡献目录，完整编写 `#778`/`#975` 的 `R975`、`D975`、`T975` 拟写内容、真实工程观察记录与跨层追溯关系，保持历史贡献与 `docs/architecture/` 不可变 | `guru-maintain-requirements-design-test-ssot` 返回 `candidate_ready` |
| STEP-05 | STEP-04 | `guru-maintain-requirements-design-test-ssot`（`promotion` 3.0 `stage=final_integration`） | `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` | 将 `R975`、`D975`、`T975` 整合至三份 Current 单元末尾并完整回读，核验 `#976` 第 1 代 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新与全部历史条目未被回退；再次执行 `git diff --check` 与主仓洁净检查 | 返回 `ssot_current`（`integrated_pending_review`），准备进入 `guru-create-task-commit`、固定 Candidate `begin_check`、全新独立子 Agent 完整 `guru-review-branch` 与 Ready PR 发布（停在 Merge 前） |

本批无临时限制，无需解除条件步骤。

## 3. 验证入口、输入与预期观察

| 验证 ID | 实际命令 / 入口 | 环境与输入 | 预期结果 | 对应设计与 AC | 未验证边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-04 | `git diff` 逐行核对 `authoring.md`、确认 `guru-create-delivery/references/contract.md`、`interface.json`/`schemas/`/`runtime/`、`docs/architecture/` 零改动 | 本隔离 worktree | 仅收敛 `authoring.md` L219–230 重复切片纯度规则，保留单 SSOT 引用与 `clarify_scope` 边界 | design §2–§4 / AC-03 | 静态合同审阅，不替代多轮在线 Agent 实验 |
| VAL-05 | `guru-maintain-requirements-design-test-ssot` `task_impact_sync` 3.0 → `promotion` 3.0 + 回读三份 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 与 `git diff` | 本隔离 worktree | `975-scope-allocation-purity-gen1/` 4 文件完整，三份 Current 单元整合 `R975`/`D975`/`T975` 且完整保留 `#976` 第 1 代更新 | design §2、§4 / AC-03 | 整合为 `integrated_pending_review`，待提交后独立 `guru-review-branch` 复核 |
| VAL-06 | 受管 Python（`PYTHONPATH=$PWD/trellis/skills/guru-team`，`GURU_UPSTREAM_DELIVERY_SCRIPTS=<trellis-d58304c6>/packages/cli/dist/templates/trellis/scripts`，`env -u ANTIGRAVITY_*`）运行 `guru-create-delivery`/`guru-author-task-plan`/`guru-clarify-requirements` 单元测试 + `check-skill-packages.sh --mode source/installed` + `check-dogfood-overlay-drift.sh --repo .` + `check-upstream-ownership.sh --repo . --json` + 5 处 `cmp` + `.codex/skills/` 与 0-sidecar 扫描 + 两主仓 `git status --short` | 本隔离 worktree（STEP-02 完成后） | 三包 68/68 通过；source/installed/drift/ownership 全过；`authoring.md` 5 处逐字节一致；零无关 Hook 漂移；0 sidecar；两共享主仓洁净 | design §7–§8 / AC-04 | `local_candidate` 保留 `unverified=[formal_fork_source_lock]`；完整多平台 throwaway 矩阵属专门矩阵 Issue |

## 4. 停止条件与适用回退点

- 若 `guru-upgrade-tools` 产生无关 Hook 修改、非预期冲突或 `.new`/`.bak` sidecar，立即停止并核查 `upstream_source` 与 preimage 决策，不得手工静默覆盖。
- 若 RDT 整合意外影响 `#976` 第 1 代或既有章节，立即在提交前修正并重新回读。
- VAL-04..VAL-06 全部通过且 RDT `final_integration` 返回 `ssot_current` 后，进入 `guru-create-task-commit`、固定 Candidate `begin_check`、全新独立子 Agent 完整 `guru-review-branch` + Architecture `branch_review`/`publication`、`guru-publish-task-delivery` 发布 Ready PR 指向 `main`，有界监听 3 项 `Targeted native CI` 完成后**严格停在 PR Merge 之前**向协调者回报。
- 本批无数据迁移或远端破坏性副作用；本地异常可在当前隔离 worktree 内回退，不影响两共享主仓。

## 5. Delivery Policy（唯一）

- **Policy 类型**：`full`（第 1 代全量切片 D2）
- **本批整体覆盖**：完整覆盖第 1 代全部要求（`REQ-05`、`REQ-06`、`REQ-07`）与验收标准（`AC-03`、`AC-04`），无计划延后到第 1 代后继切片的业务工作。
- **本批完成条件**：STEP-01..STEP-05 与 VAL-04..VAL-06 全部通过，本地提交后通过全新独立子 Agent 完整 `guru-review-branch`（含 committed Architecture `branch_review`）与 Publication 校验并发布 Ready PR（3 项 `Targeted native CI` 完成后停在 Merge 前）。
- **与整体 Task Completion 关系**：Delivery 合并不等于第 1 代 Task Completion；PR 合并后仍须由 `guru-review-task-completion`、`guru-complete-task-closure`（`already_closed_at_review`，保持 Issue `#975` `CLOSED / COMPLETED`）与 `guru-finish-task` 独立完成收尾。

## 6. Docs SSOT Plan（唯一）

- **策略**：`delta_first`
- **原 RDT writer 与直接 consumer**：由 `guru-maintain-requirements-design-test-ssot` 在 `phase2`（`task_impact_sync` 3.0）写入第 1 代隔离贡献目录 `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/` 返回 `candidate_ready`，于工程验证完成后、本地 `TaskCommit` 前经同 owner `promotion` 3.0（`stage=final_integration`）整合至 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 并回读（状态 `integrated_pending_review`），随后随 `TaskCommit` 进入全新独立子 Agent 完整 `guru-review-branch` 审核。
- **Architecture 基线**：`no_architecture_impact`（`no_change`），不改动 `docs/architecture/` 或根/current 共享索引。
