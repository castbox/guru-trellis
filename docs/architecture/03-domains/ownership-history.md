# DOMAIN 历史与替代范围

[返回现行定义](./ownership.md) · [原文与行号](https://github.com/castbox/guru-trellis/blob/89ab2408a253d0e5ffbb7ae8380748ccbca08c16/docs/architecture/03-domains/ownership.md)（`89ab2408a253d0e5ffbb7ae8380748ccbca08c16`）。以下记录仅解释原观察、旧安装及被替代的部分。原文中的“当前”“本次”、验证结果和缺口均截至各自标注的对象与阶段。旧 Task 仅在原阶段适用范围内读取固定版本，至 Finish、合法 Reactivate 重选或真实依赖变化为止。

## Finalizer

旧归档和发布链由 [ADR-016](../adr/016-task-delivery-lifecycle.md)、[ADR-024](../adr/024-task-delivery-public-authority.md) 的 Delivery 与终态职责接续。现行分工见 [ARCH-DOM-029](./ownership.md#交付与终态)。

| Identity | Domain | Authority |
| --- | --- | --- |
| `ARCH-DOM-002` | task/workspace/history | task scripts、workspace creator、finalizer、merge owner |
| `ARCH-DOM-009` | Finalizer provenance | `guru-finalize-task` 拥有 source/target binding、两棵临时 checkout 与 metadata-tail producer；installer 独占 manifest source provenance；`guru-verify-extension-installation` 独占 standalone failure evidence；不存在 shared resolver、跨 lifecycle 调用或第二 writer |
| `ARCH-DOM-012` | archived-task recovery | Merge 独占 task-work finding 分类；`guru-restore-archived-task` 独占原身份本地恢复；Phase 2 与后续 gates fresh 重跑 |
| `ARCH-DOM-014` | post-review base continuity | Reconcile 独占 compatible base advance 的 semantic classification 与确认后的 local reconciliation commit；Review Branch 独占 bounded continuity judgment；Publication 独占 current reviewed-content acceptance；Finalizer 只投影 prior review identity，不复制任一 owner 的判断或写入；此为旧默认，固定内容/实际触发的当前责任以后继 ARCH-DOM-048 为准 |
| `ARCH-DOM-015` | Issue reference and closure ownership | Guru lifecycle 内，current user/live external authority 与 lifecycle owner持有 requirement/source reference；Publication 独占 Issue reference/closure intent；Finalizer 执行 reviewed payload并投影 exact body SHA-256；GitHub 执行默认分支 closing keyword；Merge mutation前验证 live body identity且只验证 live result；无 task-local classification aggregate 或第二 closure owner |

## #418 只读复审归属

`ARCH-DOM-002/003/008/013/015` 的 owner 不变；[ADR-010](../adr/010-archived-review-authority.md)
在这些既有边界内划分以下责任，不新增 domain writer：

- Finalizer 原 executor 负责双端归档映射收敛；只读 reader 只验证，不修复映射。
- Merge 只判断当前是否需要归档复审并捕获 PR 快照，不提前批准 merge。
- Branch Review 独占当前完整范围 `B...A` 的独立复审；Publication 独占现有 PR payload 的新语义判断。
- Finalizer 独占原 H 的归档连续性校验和原 `ready_for_merge` handoff；Merge 仍独占最终操作及结果验证。
- Architecture 在三个原阶段分别独立判断 current/blocked；只读来源不进入 promotion/repair 写入。

该链不替代 `ARCH-DOM-012` 的真实 task-work finding 恢复，也不增加 Issue closure owner。

## Activation

以下是生产切换前的职责限定与当时计数。当前注册表及各包的工作流资格见 [运行拓扑](../01-current/system.md#运行拓扑)。

#434 统一激活 ARCH-DOM-017、ARCH-DOM-018、ARCH-DOM-019 三组能力，#438 保留创建时的会话关联。ARCH-DOM-021 在此前只提供共享底层能力。ARCH-DOM-022 的 `guru-ensure-task-checkout` 当时只保留 planned ID，ARCH-DOM-024、ARCH-DOM-025 同样等待 E434 才能上线。各原 owner 的有效生产职责见[单写职责](./ownership.md#单写职责)。

### #419 Active-task continuation 归属

`ARCH-DOM-016`　[ADR-011](../adr/011-active-task-continuation-authority.md) 已采纳 #419 的接续职责。以下为当时的恢复边界。

- workflow只分类并调用原owner，不生成semantic pass或mutation success。
- workspace created-result、activation、Phase 2与Task Commit的恢复分别留在原producer。
- Branch Review与Publication成功checkpoint退休后，跨会话只允许fresh semantic review。
- upstream start/continue/hooks/platform/meta不进入Guru preset或managed inventory。

### #435 Active-task Delivery 归属

- 三个Delivery packages只提供additive capability；当前production workflow仍使用原22 invokes / 98 exits图。
- #434在#435与#436 capability均ready后原子激活新图并退休旧edges；#436单独拥有Completion、Closure、Finish、Cleanup与Reactivate。

### #443 Task identity session binding 归属

- task.json、artifact locator、repository common dir、live Git/worktree与official runtime mappings共同提供identity facts；新package不复制task/session store。
- binding/rebind/switch/resume/manual recovery只由`guru-bind-task-session`判断并执行；public DTO不携带runtime binding identity或private snapshot。
- #438 creation attach、#436 Reactivate/Finish/Cleanup generation/receipt、#434 global route cutover保持各自单写；package存在不表示production route可达。

ARCH-DOM-027 由 E434 接入生产图。

[ADR-016 第 7 项](../adr/016-task-delivery-lifecycle.md#decision) 将 #435/#436/#443 的 deferred 状态限定在 #434 激活前。原 `.55/.57` 观察只适用于对应前驱，`.67` 已切换。

## Planning

`ARCH-DOM-037`（#468 reviewed）：Planning 审规划，workflow 展示/对话承接和全局 route，原 execution owner 审/执行 resume、单写 completed result 并拥有 recovery/retirement；Check 只消费正式 current producer 并调用原 owner retirement。Clarification/Delivery/Completion/Closure/Finish/Reactivate 原职责和 #464 dependency-scoped invalidation 保持。Architecture/RDT 各自原 owner 串行 expected `.80→.81` promotion；不增加授权存储或审批链。

ARCH-DOM-039 在 #250 仍引用 #468 execution recovery，ARCH-DOM-041 的 ADR-023 旧 DTO/profile/status 只适用于固定旧完整安装。当前 [ADR-035](../adr/035-current-continuation-scope-routing.md) 保留先判断后写作与唯一 writer。旧执行状态和恢复边由 [ADR-024](../adr/024-task-delivery-public-authority.md) 的公共转换接续。

## Promotion

以下仅限当时的 Architecture/RDT expected-current 投影，原维护方各自单写。ARCH-DOM-033 对应 #490 `.70 → .71`，ARCH-DOM-034 的 #495 对应 `.74→.75`，#503 对应 `.75→.76`。ARCH-DOM-036 录 `.79→.80`，ARCH-DOM-037 录 `.80→.81`，ARCH-DOM-038 录 `.81→.82`。原门禁不能转换为当前候选结论。

本节（含第 1 代 Delivery D2 后继保义收敛）由原 Architecture owner 在 #986 `final_integration` 整合并读回（状态 `integrated_pending_review`，隔离贡献见 [986-design-iron-laws.md](../contributions/986-design-iron-laws.md) 与 [986-design-iron-laws-gen1.md](../contributions/986-design-iron-laws-gen1.md)）。
