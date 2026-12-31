# CURRENT 历史与替代范围

[返回现行定义](./system.md) · [原文与行号](https://github.com/castbox/guru-trellis/blob/89ab2408a253d0e5ffbb7ae8380748ccbca08c16/docs/architecture/01-current/system.md)（`89ab2408a253d0e5ffbb7ae8380748ccbca08c16`）。以下记录仅解释原观察、旧安装及被替代的部分。原文中的“当前”“本次”、验证结果和缺口均截至各自标注的对象与阶段。旧 Task 仅在原阶段适用范围内读取固定版本，至 Finish、合法 Reactivate 重选或真实依赖变化为止。

## Inventory

当前 authority identity 为 `guru-trellis-architecture`。完整单元沿既有稳定ID定位，精确内容由完整Git revision与locator绑定；根入口不承担每Issue业务摘要或全局递增。active inventory仍由live registry/Interfaces定义（当前 live registry 为 41 个 active Skill packages、227 个 external exits 与 122 个 commands；下方 `ARCH-CUR-*` 条目中的历史快照数字仅描述对应历史批次）。历史计数、版本和结果只描述原范围，软件Release、知识接受与实际门禁分别判断。

- `ARCH-CUR-001`（`code_recovered`）：reviewed #332 original-entry correction contribution + inherited `.44` authority 包含 23 个 active Skill packages、97 个 external exits 与 77 个 commands；精确 revision 由包含本 authority 的 Git commit/tree identity 绑定，正文不自引用可变 HEAD；registry 统一指向 interface/route/platform，22 个 integrated，`guru-verify-extension-installation` 为 `standalone_only`。

- `ARCH-CUR-002`（`code_recovered`）：global workflow 实现四 Phase，canonical package 位于 `trellis/**`，dogfood/installed 位于 `.trellis/**`，平台投影覆盖 Shared/Antigravity/Codex/Claude/Cursor（经 [ADR-ANTIGRAVITY-DEFAULT-PLATFORM](../adr/antigravity-default-platform.md) 对齐四默认平台，本条 `#994` 整合状态为 `integrated_pending_review`，待提交后独立 committed Review）。

`ARCH-CUR-035`（`source_confirmed` + `reviewed`）：#452 以 `target_native` 在 `.57` current 上建立两层平台 authority：pinned upstream `AI_TOOLS` 的完整 22-platform inventory 与目标仓库 manifest/provenance 的 exact `selected_platforms`。重复 `--platform` 选择任意合法 subset；无参数新安装与 guru-trellis dogfood 固定为 Claude/Codex/Cursor；OpenCode 是可显式选择的普通 upstream member，不进入 dogfood；公开 `--all-platforms` 及中间 Guru-supported/deferred inventory 已删除。canonical/installed/platform/ownership、升级保真、reapply/drift、package-private `tests/` 排除与代表性 OpenCode actual-load 由 `EVD-033` 支撑；#434 production graph 仍未激活，22/98 production boundary 不变。（历史后继注记：上述三平台默认与 dogfood 为 `#452` 原观察事实，现已由 [ADR-ANTIGRAVITY-DEFAULT-PLATFORM](../adr/antigravity-default-platform.md) 演进为 Antigravity/Claude/Codex/Cursor 四默认平台，两层平台 authority 与 22 平台 inventory 保持不变；本注记随 `#994` 隔离贡献 [994-historical-drift-review-execution-primacy.md](../contributions/994-historical-drift-review-execution-primacy.md) 整合，状态 `integrated_pending_review`，待提交后独立 committed Review。）

## Release

- `ARCH-CUR-004`（`source_confirmed` + `reviewed`）：current extension revision 为 `0.6.16-guru.41`，released repository axis 为 `v0.6.16-guru.1`；#392 对应的 release mapping 使用 Trellis CLI `0.6.16` 与 `ARCH-CUR-024` 固定来源，当前 framework source/CLI 由 `ARCH-CUR-026` 后继。各 identity 轴保持独立，release history 不覆盖 current framework authority。
- `ARCH-CUR-005`（`source_confirmed`）：正式 predecessor 为 annotated tag / GitHub Release `v0.6.15-guru.6`；它是 immutable released history，不等于 current target，也不由本 knowledge promotion 重写。tag object、peeled commit 与 latest-stable live 属性仍由后续 exact-candidate release owner fresh 回读。

- `ARCH-CUR-008`（`source_confirmed` + `reviewed`）：#392 `.48` release-facing projection 的 Trellis target/project version 为 `0.6.16`，canonical extension revision 为 `0.6.16-guru.41`，framework source 固定为 `castbox/Trellis@ad332e3fe5a19d7274cb03e7c2f3e2128f8de291`。该历史 authority 只承接其 reviewed preparation bytes，不把定向检查或历史矩阵晋升为 exact-candidate Release Gate 通过，也不声明 `.49` 的 current framework source。

- `ARCH-CUR-016`（`source_confirmed` + `reviewed`）：#267 reviewed contribution 通过 expected `.41`
  serialized promotion 建立唯一 active `.42` RDT/Architecture knowledge authority；该 delta 只更新
  `.3/.39/CLI 0.6.15` current facts、navigation、traceability、evidence 与 predecessor/successor
  binding，不改变 runtime、public API、Architecture decision、owner、GAP、compatibility exit 或 ADR。

- `ARCH-CUR-018`（`source_confirmed` + `reviewed`）：#332 contribution 绑定 expected `.43`，Architecture
  与 RDT serialized owners 建立唯一 active `.44` current authority；该 authority 对齐
  `.5/.40/CLI 0.6.15` current release facts、`.4/.39` latest-stable evidence，并消费 #240/#348
  已合入且已独立审查的 authority contributions。promotion-created combined diff 必须重新进入
  Phase 2、task commit 与 Branch Review。

- `ARCH-CUR-022`（`source_confirmed` + `reviewed`）：#332 original-entry RDT/Architecture contributions
  已由 serialized owners 绑定 expected `.44` promotion 为唯一 active `.45`；该 promotion 使旧 Phase 2、
  Branch Review 与 exact candidate evidence stale，后续必须从相应 owner fresh 重跑。

- `ARCH-CUR-024`（`source_confirmed` + `reviewed`）：#378 建立单一 canonical source lock；其历史值
  `castbox/Trellis@ad332e3fe5a19d7274cb03e7c2f3e2128f8de291` 不再是 current pin，当前值见 `ARCH-CUR-028`。

- `ARCH-CUR-025`（`source_confirmed` + `reviewed`）：#392 在 `.48` 的历史 release-facing
  mapping 为 `v0.6.16-guru.1` / extension `0.6.16-guru.41` / CLI `0.6.16` / fixed Fork full SHA，
  public graph 保持 23 Skills / 97 exits / 78 commands。Stage 1 必须先完成 pre-promotion Phase 2、task
  commit 与独立 full-branch review，再由 Architecture/RDT owner 绑定 expected `.47` serialized promotion
  `.48`；promotion-created diff 随后重新进入 fresh Phase 2、task commit 与完整 Branch Review。第二次 review
  通过前 Publication 不可达；本 current fact 不声明 merge、tag、Release、完整 throwaway matrix、业务 smoke
  或 Issue closure 已完成。

- `ARCH-CUR-026`（`source_confirmed` + `reviewed`）：#329 的历史 framework source 为
  `castbox/Trellis@a2003296b4c4ce46c50d72ead3b2ec9c317f69fc`；pin 已由 `ARCH-CUR-028` 承接，CLI/core 仍为 `0.6.17`、
  package manager `pnpm@10.32.1`。official generated runtime 与 Guru controlled consumers 使用 task
  metadata、Git/worktree facts、ignored runtime mappings 与 explicit caller authority；developer identity、
  legacy workspace journal/index、agent trace、session recording 与 `--mine` 已退出 current consumer graph。
  legacy 数据原 path/mode/bytes 保留。public graph、extension `0.6.16-guru.41` 与 released
  `v0.6.16-guru.1` 不变，后者不包含本 candidate。

- `ARCH-CUR-028`（`source_confirmed` + `reviewed`）：#408 直接采用固定 Nightly
  `castbox/Trellis@db4ca1dfbb5abaf9be62b2a01b70dda3f80df0f0` / CI `34838784963`，不依赖 `0.6.18`。
  正常 Guru authoring 通过原 recorder/checker 和 workspace executor 建立双端 mapping，受控激活后
  同一 session 在 primary/linked checkout 解析同一 task。私有派生字段由原 recorder 计算，不依赖
  eval/private input builder 或手工补 mapping。自动异常停止与独立 Git/GitHub 请求的唯一合同见
  [canonical workflow](../../../trellis/workflows/guru-team/workflow.md#manual-gitgithub-operations)；
  手动结果不取得 Guru lifecycle 完成状态。此能力不新增 Skill、exit、owner 或恢复状态。
  需求/设计/测试承接为 `R408-01..08 -> D408-01..05 -> T408-01..08`，证据边界见 `EVD-027`。

当时 Architecture knowledge identity 为 `.66`，extension revision 为 `0.6.17-guru.42`，Fork CLI/core 为
`0.6.17`，framework source/CI 由 canonical source record 与 `EVD-034` 绑定，package manager 为
`pnpm@10.32.1`。`.65` 是 immutable superseded predecessor；历史 release 不包含本次知识提升。promotion-created diff
必须重新通过 Phase 2、task commit 和独立完整 Branch Review；knowledge promotion 不证明 Publication、
push、PR、merge、tag、Release 或 Issue closure。

- `ARCH-CUR-029`（`source_confirmed` + `reviewed`）：#410 将 current release-facing mapping 提升为 `v0.6.17-guru.1` / extension `0.6.17-guru.42` / CLI-core `0.6.17` / fixed Fork source；Architecture/RDT successor 为 `current-main-0.6.17-guru.52`，前序 `.51` 与 released `v0.6.16-guru.1` 保持 immutable。该知识 promotion 不声明 preparation PR merge、tag、GitHub Release、业务 smoke 或 Issue closure 已完成。

`ARCH-CUR-046`（`source_confirmed` + `reviewed`）：#467 将新 TaskId 创建预检收敛到
提议身份。注册 checkout 中无关旧 active/archive 重复、历史分支的无关坏 JSON、其它
TaskId 的旧 ledger 不再阻断新任务；提议 TaskId/TaskRef 和目标 ledger 冲突仍阻断。
版本目标为 repository `v0.6.17-guru.2`、extension `0.6.17-guru.43`、CLI/core
`0.6.17`、固定 Fork `8336e78b8fafe2a4bc4ea3d01815a61cf4f08983`。
该目标仍待 post-Finish exact-candidate gate、annotated tag 与 GitHub Release，
不因 `.69` current promotion 变成已发布事实；registry/production 计数保持
34/155/104 与 33/153。

`ARCH-CUR-047`（`source_confirmed` + `reviewed`）：#481 以固定 Fork PR #24 提交
`64fe9a15a68df1add3a2a7fd182f3d84e6eba4ac`（CLI/core `0.7.0-castbox.1`）
和 extension `0.7.0-guru.1` 退役任务 creator/assignee/user/developer 身份及
create-task 人员接口。Guru 不在严格官方 task.json 中写额外 delivery target；
reviewed target 只在调用局部使用。当前 schema 的任务与归档保留 #454 的
TaskId/generation、session/branch binding 和资源归属；旧格式归档只保留
TaskId 防复用及严格限定的只读 unsupported-legacy 诊断，不再成为 lifecycle 候选。
#292 Phase 1 author 边界未变。registry/production 数量保持 34/155/104 和
33/153；代表性新装已验证，旧版本升级及完整 Release matrix 未验证。

`ARCH-CUR-048`（`source_confirmed` + `reviewed`）：#490 在既有 C6 正式创建合同中接受 exact_source/reference_only，source 原值通过 official writer、恢复和 identity reader 保留；no_issue/exact_source、TaskId/generation/session/branch/resource/Closure 不变。current Fork 为 `9c36002a324c16a09a85b6aa5a380b74aabf801f` / main CI `37179218822`，CLI/core `0.7.0-castbox.1`，extension `0.7.0-guru.1`。旧 ARCH-CUR-047 pin 属 predecessor；人员身份退役等有效合同继续继承，registry/production 计数不变。EVD-047 的 scoped 证据不表示 release matrix、remote/native-host 或软件发布。

`ARCH-CUR-049`（reviewed migration and exact-source acceptance）：standalone `guru-upgrade-installation` 覆盖全部 `v0.6.x-guru.*` 与 `v0.7.0-guru.*` 正常安装；G1..G8 是实际合同代表，非来源白名单。Fork `.3` 单写 core/task，Guru `.3` 单写受管资产并复用 current owners；合法 current task/control/session 保留原 bytes/modes，known legacy/deferred 不成为 current gate，正常 runtime current-only。19 tag 归组与代表 actual upgrade/source-specific rollback、暂停新工作保护见 EVD-050本地历史及EVD-051精确ecd远端验收。EVD-049 保留 `.73` 固定来源历史，不代替EVD-051本轮remote source。registry35/159/106，business33/153 不变。

## Finalizer

以下旧交易及独立观测适用于原固定版本。当前 Delivery 的发布与合并、整体 Completion、Closure 与 Finish 见 [ARCH-CUR-044](./system.md#交付与终态)。

- `ARCH-CUR-007`（`code_recovered`）：Finalizer terminal projection 以精确 retired locator、committed archive/finish-summary 与 current local/remote/Ready PR facts 共同构成 authority；archive 的 durable 文件集合由 canonical Finalizer 合同定义，不替代 live provider，任何真实 drift fail closed。

ARCH-CUR-009 的原观察包括 A archive 后 history query 可发现唯一 `PR #301` finish-summary candidate。

- `ARCH-CUR-010`（`verified_external`）：经单独确认的 disposable GitHub A route 以 source head `6a7b721a…` 完成 PR #2 expected-head rebase merge与 Issue #1 closure；provider failure 在同一 Finalizer transaction 恢复，remote branch/repository cleanup 后 retained-ref reachability 仍通过。
- `ARCH-CUR-011`（`source_confirmed` + `reviewed`）：Architecture 历史公共合同切换为 2.0；current Planning 使用目的专属 3.0（见 `ARCH-CUR-058`），非 Planning 与 maintenance 仍为 2.0；每个标准 task 在 Planning、qualified implementation discovery、Phase 2、committed full-diff Branch Review、Publication 与 Acceptance/Finish 重读 current baseline、设计宪法与项目 change contract，并只通过稳定 typed route 继续。
- `ARCH-CUR-012`（`reviewed`）：#283 以 `target_native` 建立设计宪法 `guru-trellis-design-constitution-v1`、项目 change contract `guru-trellis-architecture-change-contract-v1`、project check `guru-trellis-architecture-convergence@1`、task-owned contribution、必要 ADR 与 expected-current-bound serialized promotion；shared current 单写且 promotion 后强制重新进入 Phase 2/commit/Branch Review。

- `ARCH-CUR-014`（`source_confirmed` + `reviewed`）：Finalizer provenance producer 使用独立
  `target_reviewed_checkout` 与 `extension_source_checkout`，closed `self_hosted|installed` mode
  分别绑定 reviewed target 或 manifest immutable extension identity；apply bytes 只来自 extension
  source，metadata tail、direct-parent lineage 与 publication head 只归 target。首次无 PR/remote/tail 的
  `prepared` state 在远端副作用前进入 provenance reprepare。

- `ARCH-CUR-017`（`code_recovered`）：仓库私有 `release-guru-trellis-version` Skill 只服务
  `castbox/guru-trellis` 正式版本发布，组合 standard intake、Phase 2、Task Commit、Branch Review、
  Publication、Finalizer 与 Merge owners，并在 preparation merge 后重新冻结 exact candidate。它不进入
  Guru Team public registry、marketplace、preset、overlay 或业务仓库安装投影，也不创建公共 I/O、
  typed exit、runtime state machine 或 task-local release body authority。

- `ARCH-CUR-020`（`source_confirmed` + `reviewed`）：#348 / PR #351 为 Merge 增加
  `phase2_reentry_required`，并由唯一 `guru-restore-archived-task` owner 在 fresh identity 校验后恢复
  原 task/branch/worktree/PR 到 Phase 2、清理 stale downstream authority；外部 blocker 继续 terminal。
- `ARCH-CUR-021`（`code_recovered` + `reviewed`）：Commit、Publication、Finalizer 与 Merge 的原
  `scripts/invoke.sh`/稳定 command 是唯一 public entry；PR #341 transaction/recovery 能力由原 command
  直接消费，compatibility 只由旧参数触发，四个 facade command/wrapper 已从 current distribution 删除。

- `ARCH-CUR-023`（`source_confirmed` + `reviewed`）：#376 在既有 Reconcile semantic owner 内增加
  expected-head、local-only、package-private reconciliation executor，并由 Review Branch bounded continuity
  分离绑定 prior full-review commit 与 current reconciled HEAD；Finalizer 的声明 output/seed/projection 把
  `branch_review_commit` 传给 Reconcile required input，Publication 继续严格消费 current reviewed-content
  identity。public graph 为 23 Skills / 97 exits / 78 commands，未增加 public Skill/exit、remote mutation、
  dual-read、第二 writer、GAP 或 ADR。

- `ARCH-CUR-030`（`source_confirmed` + `reviewed`）：#418 以 `target_native` 在原 Merge、Branch Review、Publication、Finalizer 内增加四个只读 profiles 和三个 success exits，当前图为 23 Skills / 100 exits / 78 commands，business workflow 为 22 invokes / 98 exits。Finalizer 原 executor 独占同一 task 双端映射的归档 locator 收敛；已知 Merge 错误从发生点保留脱敏诊断，正常 checkpoint 退休不强制复审。只读链区分原 H、当前 A、复审 base B 与 PR payload snapshot；Publication 重新判断现有 bytes，Finalizer 验证历史连续性后返回原 Merge handoff，不重复归档或发布。普通 aggregate 4.0/gate 7.0 合同保留，aggregate 5.0 加入的 archived review 使用独立 `archived-1.0` gate。`ADR-010` 与 `ARCH-INT-018` 定义边界，`EVD-028` 只提供提升前证据；本条不证明 post-promotion gate、native 归档语义链、原业务实例或 Release 完成。

- `ARCH-CUR-031`（`source_confirmed` + `reviewed`）：#419 以 `target_native` 在 Guru canonical workflow 建立唯一 active-task continuation authority。Adjacent public DTO 直接进入唯一 consumer；deterministic output loss 回原 producer正式恢复，semantic output loss fresh重跑原owner。Phase 1 activation使用exact-pair-first `initial|recovery`；Phase 2、Task Commit、Branch Review、Publication继续复用既有public contracts。upstream merge candidate `43fffc170927c85d9f7fc106cc5a059e80d4530b` / CI `35190729418` 是 #419 reviewed parent，独占 extractor与thin entries；Guru不patch upstream-owned paths。current graph为23 Skills / 100 exits / 79 commands。`ADR-011`、`ARCH-DOM-016`、`ARCH-INT-019`和`EVD-029`定义边界；#410独占Release Gate matrix。

- `ARCH-CUR-032`（`source_confirmed` + `reviewed`）：#435 以 `target_native` 增加 `guru-review-task-delivery`、`guru-publish-task-delivery` 与 `guru-merge-task-delivery` 三个 active/deferred semantic packages，并窄化演进 Planning/Check/Task Commit/Branch Review/Reconcile 合同。每次 Delivery 以受控 merge-commit trailer、GitHub PR/merge identity、repository/base 与 parents 重建跨分支事实，merge 后 task 仍 active；#405 equal-head recovery 归 Publish owner，#407 resolved-tree commit 归 Reconcile owner。active registry 为 26 Skills / 114 package exits / 96 commands，production workflow 保持 22 mandatory invokes / 98 exits。`ADR-012`、`ARCH-DOM-017`、`ARCH-INT-020`、`ARCH-GAP-009`、`ARCH-GOV-011` 与 `EVD-030` 定义边界；#434 独占 production graph 激活，#436 独占 Completion/Closure/Finish/Cleanup/Reactivate，Release matrix 未验证。

## Lifecycle

下列记录保留开发切片中未激活的范围、各阶段来源、验收界限和旧控制语义。生产切换由 ARCH-CUR-044 承接。现行绑定与会话见[身份与资源](./system.md#身份与资源)。

`ARCH-CUR-033`（`source_confirmed` + `reviewed`）：#436 以 `target_native` 在 `.55` current 上增加
Completion、Closure、Finish、Cleanup 与 Reactivate 五个 additive/deferred semantic packages。
Completion 只决定 accepted scope 是否完成；Closure 只拥有 exact Issue disposition；Finish 只拥有
terminal archive/bookkeeping/expected-head merge；Cleanup 只消费当前 Finish receipt；Reactivate 保留
stable task/Issue identity 并使旧 Finish receipt 失效。canonical registry 为 31 packages / 136 exits /
101 commands，production workflow 仍为 22 mandatory invokes / 98 exits；#434 仍独占 production graph
activation 与旧 edge retirement。`ADR-013`、`EVD-031` 与 #436 contribution 定义边界；完整 Release
matrix 仍 `unverified`。

`ARCH-CUR-034`（`source_confirmed` + `reviewed`）：#443 以 `target_native` 在 `.56` current 上增加
`guru-bind-task-session` additive/deferred semantic package。task identity保持唯一长期主身份，official Trellis
`active_task` / `session_storage`保持resolver/store authority；新package独占lifecycle-aware resume、rebind、
switch、reactivate rebind与manual recovery的semantic judgment和boundary write。五个success exits与一个blocked
exit进入closed package contract；canonical registry为32 packages / 142 exits / 102 commands，production workflow
仍为22 mandatory invokes / 98 exits。#434独占global route activation与旧edge retirement；`ADR-014`、
`EVD-032`与#443 contribution定义边界，完整Release matrix仍`unverified`。

`ARCH-CUR-036`（`source_confirmed` + `reviewed`）：#454 以 `target_native` 在 `.58` current 上建立
package-neutral lifecycle contract/runtime，并修正 pre-review reconciliation 与 full Branch Review 的
stage-evidence lineage。C2 提供 35 个 named DTO、immutable TaskId / mutable TaskRef / lifecycle generation、
closed source union、portable Delivery target、local-only schema loader 与 minimal result constructors；Fork
source 固定为 `castbox/Trellis@eb370008c7689d4e272ae626bd002190ecbb3296`、tree
`bd1f133cc55d0562ad9ec5f426bca70d1584194b`、CI `35621578090`。D0 使 pre-review compatible
reconcile 形成 expected-head-bound two-parent committed HEAD，`post_check` / `post_commit` 回 fresh Phase 2；
首次/full Branch Review 要求 selected base 是 review HEAD 祖先，bounded continuity 只承接已有 prior full
review。active registry 保持 32 Skills / 142 package exits / 102 commands，production workflow 保持 22
mandatory invokes / 98 exits；C3-C7、D443、D436、E434 与 production activation 未进入 CURRENT。

`ARCH-CUR-037`（`source_confirmed` + `reviewed`）：#454 C3 以 `target_native` 在 `.59` current 上增加
四个 call-local checkout DTO，使 catalog 从 35 扩展为 39 个 named DTO；live Git common-dir/worktree facts、
closed candidate/resolution/selection、adopt/provision transaction、bounded rollback 与 read-only recovery 进入
shared lifecycle substrate。`guru-ensure-task-checkout` 仅以 `state=planned` registry row 与 canonical
`planned_skill_ids` 预留，canonical package、active selectors、workflow、active graph、installed/platform
projection 均未创建或修改。active registry 仍为 32 Skills / 142 package exits / 102 commands，另有一个
planned ID；production workflow 保持 22 mandatory invokes / 98 exits。C4-C7、D443、D436、E434 与 production
activation 未进入 CURRENT。

`ARCH-CUR-038` 的 C3 标记增量始于 `.60`，未改变当时的注册表和生产图。

`ARCH-CUR-039`（`source_confirmed` + `reviewed`）：#454 C4 以 `target_native` 在 `.61` current 上增加
repository-local TaskBranchBinding、branch establishment 与两条 closed rebind route。Durable binding 只保存
TaskId、lifecycle generation、opaque binding epoch、epoch-local revision 与 bare branch name；machine path、HEAD、
session 与 ownership payload 保持 call-local。Establishment 在 binding/ownership 四象限中保留 surviving side，
仅两侧全部丢失时创建 new epoch/revision 0；rebind 保持 epoch 并严格递增 revision，使用 reviewed expected HEAD
阻止 candidate-label freshness 替代。`guru-ensure-task-checkout`、`guru-establish-task-branch-binding` 与
`guru-rebind-task-branch` 仅为 planned IDs；active registry 保持 32 Skills / 142 package exits / 102 commands，
production workflow 保持 22 mandatory invokes / 98 exits。C5-C7、D443、D436、E434 与 production activation
未进入 CURRENT。

`ARCH-CUR-040`（`source_confirmed` + `reviewed`）　#454 C5 在 `.62` 加入无路径 session adapter 和 common-dir 资源账本。当时绑定含 epoch，远端 incarnation 已可按 Publication HEAD 单调推进。active registry 为 32/142/102，生产图不变。C6-C7、D443、D436、E434 与 #434 激活尚未进入当时的 CURRENT。

`ARCH-CUR-041`（`source_confirmed` + `reviewed`）：#454 C6/C7 在 `.63` 上加入非激活的 task creation
composition、闭合 creation/activation input schema、两种 acquisition 的五类 ownership 投影、初始 C4 binding
与 C5 ledger/session 组合及同 owner 只读 creation-result recovery。Activation input 绑定 planning status、
TaskId/generation、当前 branch/ledger、selected base ref、reviewed base HEAD 和 task HEAD ancestry；它不执行
`planning -> in_progress`。六个 owner ID 仍仅 planned；C7 新代码对 legacy mapping/path 零读写，现有生产
predecessor 待 E434 同图替换。`ARCH-GAP-011` 仍 partial/open；D443/D436/E434、#434 activation 未进入 CURRENT。

`ARCH-CUR-043`（`source_confirmed` + `reviewed`）：#454 D436 以 `target_native` 迁移五个
terminal lifecycle canonical packages。Completion 用当前 scope/merged Delivery/evidence 判定，Closure
冻结 action set 并以同一 transaction 恢复；Finish 验证 required-closed Issue、bookkeeping merge 和 archive
post-state 后封存当前 generation 的 resource ledger，随后退役 TaskBranchBinding。真实非快进 merge 下
resource cleanup head 是 PR head，目标 merge SHA 只验证 archive。Cleanup normal/manual/machine-handoff
按 ledger 或显式选择重验，不从历史 mapping/receipt 推断 ownership。Reactivate 创建同 TaskId 的新
generation 与独立控制态。active registry 32/142/102、production 22/98、installed/platform 均不改变；
`ARCH-GAP-011` 仍 partial/open，E434/#434 activation 和 Release matrix 未验证。

`ARCH-CUR-042`（`source_confirmed` + `reviewed`）：#454 D443 以 `target_native` 将 canonical
`guru-bind-task-session` 从 path/mapping 语义迁移至 TaskId/generation、Phase C live binding/checkout、
Fixed Fork schema-2 session adapter。五个成功 exit ID 保留，增加 `explicit_task_mode`，blocked 使用
ReasonDTO。该 source package 不改变 active registry 32/142/102、六个 planned IDs、production 22/98
及 installed/platform 投影；旧生产 predecessor 直到 E434 同图切换时才退休。`ARCH-GAP-011`
仍 partial/open，D436/E434、#434 activation 和 Release matrix 未验证。

`ARCH-CUR-044`（`source_confirmed` + `reviewed`）：#434 将七个 E434 package 与 #435/#436/#443
和 #454 D443/D436 current interfaces 经组合 package-ready gate 后一并接入 production。registry
为 34 active / 155 exits / 104 commands、零 planned，workflow 为 33 mandatory invokes / 153
production exits；旧 Workspace/Publication/Finalizer/Merge/Restore selector 与混合边不再是 current。
同一 active TaskId 可以顺序交付多次；Merge 只交付 nested Delivery result，Completion fresh 判断
remaining scope；completed 后 Closure、Finish、Cleanup 依次处理。Finish 的 bookkeeping PR 不作为
业务 Delivery，Cleanup 从保留 checkout 执行；Reactivate 新 generation 与历史 receipts 隔离，
旧归档按来源 Issue 唯一验证。旧在途任务仅走 pinned-old 或逐项人工处置，不投影旧 DTO。
`ADR-016`、`ARCH-DOM-029`、`ARCH-INT-032` 与 `EVD-042` 是当前配套 authority；前文
`.66` 非激活计数及“待 #434 切图”段落只描述 predecessor。完整 Release matrix 与业务仓生产
验证不属于此 current 实现证据。

`ARCH-CUR-045`（`source_confirmed` + `reviewed`）：#454 generation 7 在 `.67` current 上将
official Fork 固定至 `castbox/Trellis@8336e78b8fafe2a4bc4ea3d01815a61cf4f08983`，
tree `31a83927ed215fb23c04f357e259b45a39c13b7b`，成功 main CI `36519692082`。
当时 TaskId 扩展到合法非 Git ref 字符，五字段绑定取代六字段。原 Reactivate 要求匹配本代 Finish 的 cleaned receipt，该跨环境前置已由共享终态替代。没有新增多绑定历史、第二 locator 或资源归属推断。registry/production 保持 `.67` 的 34/155/104 与 33/153。完整 Release matrix 和业务仓生产验证归专门门禁。

## Planning

### ARCH-CUR-054：Direct Source 与活动重规划执行承接（.81）

`ARCH-CUR-054`（reviewed #468 contribution；promotion 后 fresh gates pending）：原 Planning approved 唯一 consumer 按 live lifecycle 承接首次 activate 或活动 resume_execution。原 guru-activate-task 独占 execution-result 与 identity-only recover_execution；TaskId/generation/branch/checkout/in_progress 不变，原 Check 在正式 current passed 后调用原 owner retirement。Direct Source/必要用途/重开语义归原 stage owners；无第二 source、authority、writer 或长期结果 store。正文由 canonical owners 拥有，证据仅由[唯一 Test](../../requirements-design-test-contributions/468-direct-source-replanning-compatibility/test.md)承接。

`ARCH-CUR-058`　旧 #292 Task-root profiles、private4/scope_ready1、Task development-status activation/resume属于固定旧完整安装，不作为当前入口；精确历史见该单元Git前驱和[原贡献](../contributions/292-unique-planning-author.md)。

`ARCH-CUR-060`（#531 reviewed candidate promotion）：Task 保留身份、来源、整体 accepted scope 与 Completion；公共上游 Task2/Delivery API1/Plan2 唯一拥有执行模型和转换。全部 Delivery（含D1）在首次 Planning 前取得公共identity，原Guru语义owners通过薄projection记录自身阶段，旧Task status/首次激活/后续resume分叉退出新schema2流程。当前registry38 packages/187 exits/114 commands，workflow36 invokes/180 exits；live registry/interface才是inventory authority。matching本地mixed CLI5aeeb81c/Core45bb受控installed、旧断点与正常恢复由[唯一Test](../../requirements-design-test-contributions/531-task-delivery-lifecycle/test.md)分层记录；不称正式source-lock、Release、业务安装或原会话已恢复。现有软件四轴、constitution和GAP状态保持。

## Observations

以下为原单元观察截止，后来的知识整合不补证当时未执行的门禁。

`ARCH-CUR-050`（reviewed #466 contribution；promotion 后 fresh gates pending）：唯一 [design constitution](../00-foundation/design-constitution.md) 承接 `minimum-necessary-complexity` 的当前必要性解释和 C466-01..06；[change contract](../06-governance/change-contract.md) 与原 Architecture/Check/Branch Review owners 消费适用结论及既有修订回程。五原则、公共 I/O/schema/runtime/exit 不变，无新 ADR/GAP/owner/compatibility layer。继承 `.76` / ARCH-CUR-049 其余事实与原验证对象，EVD-053 仅定位已审查贡献和实际 Test；不代表软件发布。

`ARCH-CUR-052`（reviewed #382 contribution；promotion 后 fresh gates pending）。当时安装器拆分了 kernel inventory。共同完成语义未在 #382 实现，后继为 [ARCH-CUR-053](./system.md#383-因果完成语义增量80)。

`ARCH-CUR-053`（reviewed #383 contribution；promotion 后 fresh gates pending）：单一 canonical causal-completion-semantics.md 拥有共用 evidence/disposition 语义，七个现有 qualification/Planning/Check/Branch/Delivery/Completion/Reconcile owner 读取 installed projection，各自保留本阶段判断。诊断、缓解、修复按 accepted goal 承接；Delivery merge 不推出 whole-task Completion。Check 对已由 AI 选择的 same-scope reapprove_plan 作确定性 projection 修订，公开 I/O/schema/exit 和全局图保持；无规则引擎或长期 causal store。正文仅由 spec 拥有，实际证据仅由[唯一 Test](../../requirements-design-test-contributions/383-causal-completion-semantics/test.md)承接。

`ARCH-CUR-055`（reviewed #453 contribution；promotion 新 diff gates pending）。

`ARCH-CUR-056`（reviewed #250 contribution；promotion 新 diff gates pending）：Clarify 以六个独立 profiles 拥有 Intake 语义；standard/reviewed 保留 Sync→Discovery→Clarify 顺序，四类 context request 精确保留原 profile/target/continuation 与必要 caller identity。两 qualifier confirmation 各回原 owner。Clarify 只产出最小 selected locator/section/role，经当前Readiness 交给 Planning fresh reread；最终设计处置仍只在 design.md。Interface 1.8 的具名 profile selector 是薄 schema projection，不新增语义 router、表达式引擎、来源缓存或未来 Author 前置。current-only successor/migration 显式退役旧固定回程；实际证据和恢复边界只由[唯一 Test](../../requirements-design-test-contributions/250-phase0-intake-owner/test.md)拥有。原 task/source/Closure/恢复 owners、软件轴与 GAP lifecycle 保持。

本单元的 #850 窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)；本次整合待独立 committed Review，原来源及历史观察截止保持。

`ARCH-CUR-057`（reviewed #521 contribution；promotion 新 diff gates pending）。

ARCH-CUR-058 的 #850 截止同上。本单元的 #964 窄更新由原 Architecture owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`，待提交后独立 committed Review 判定 `reviewed_promoted`；隔离贡献见 [964-plan-revision-stale-identity.md](../contributions/964-plan-revision-stale-identity.md)，`adr.required=false`）。

ARCH-CUR-061 的 #547 观察仍为晋升新 diff gates pending，软件四轴与 GAP 状态不变。ARCH-CUR-073 在 #850 共享整合时仅为 `integrated_pending_review`。

本单元的 #986 窄更新（含第 1 代 Delivery D2 后继保义收敛）由原 Architecture owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`，待 `TaskCommit` 与独立 committed Review 判定 `reviewed_promoted`；隔离贡献见 [986-design-iron-laws.md](../contributions/986-design-iron-laws.md) 与 [986-design-iron-laws-gen1.md](../contributions/986-design-iron-laws-gen1.md)，`adr.required=false`）。
