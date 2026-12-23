# CURRENT

以下事实只绑定 current source/release evidence，不推断未来能力。

当前 authority identity 为 `guru-trellis-architecture`。完整单元沿既有稳定ID定位，精确内容由完整Git revision与locator绑定；根入口不承担每Issue业务摘要或全局递增。active inventory仍由live registry/Interfaces定义（当前 live registry 为 41 个 active Skill packages、227 个 external exits 与 122 个 commands；下方 `ARCH-CUR-*` 条目中的历史快照数字仅描述对应历史批次）。历史计数、版本和结果只描述原范围，软件Release、知识接受与实际门禁分别判断。

**跨技术栈清洁设计与注意力机制置顶不变量**：所有受管工作流规范、权威文档以及需求、规划、架构评估、规划审批、Phase 2 实现与工程自检、Phase 3.5 Branch Review 和 Task-free 的各责任方统一执行 [clean-design-and-anti-defensive-policy.md](../../../trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md) 四层边界（未经业务目标要求的 9 类防御/伪安全机制当轮剔除；用户显式确认的核心业务交付物按真实必要性设计且不泛化为技术理由豁免；真实认证、服务端权限/归属过滤、敏感信息脱敏与标准密码哈希保留；传输协议固有 `timeout/cancel` 与既有有界 LLM 调用重试按原合同保留），并采用“通用原则置顶（Primacy）、机械接口居中、按阶段/profile/出口限定的终检置尾（Recency）、历史批次说明置底或按需分文件”布局。

- `ARCH-CUR-001`（`code_recovered`）：reviewed #332 original-entry correction contribution + inherited `.44` authority 包含 23 个 active Skill packages、97 个 external exits 与 77 个 commands；精确 revision 由包含本 authority 的 Git commit/tree identity 绑定，正文不自引用可变 HEAD；registry 统一指向 interface/route/platform，22 个 integrated，`guru-verify-extension-installation` 为 `standalone_only`。
- `ARCH-CUR-002`（`code_recovered`）：global workflow 实现四 Phase，canonical package 位于 `trellis/**`，dogfood/installed 位于 `.trellis/**`，平台投影覆盖 Shared/Antigravity/Codex/Claude/Cursor（经 [ADR-ANTIGRAVITY-DEFAULT-PLATFORM](../adr/antigravity-default-platform.md) 对齐四默认平台，本条 `#994` 整合状态为 `integrated_pending_review`，待提交后独立 committed Review）。
- `ARCH-CUR-003`（`code_recovered`）：RDT、Architecture Baseline、Repository Bootstrap 三个 semantic package 已 active，分别源自 #263/#264/#265。
- `ARCH-CUR-004`（`source_confirmed` + `reviewed`）：current extension revision 为 `0.6.16-guru.41`，released repository axis 为 `v0.6.16-guru.1`；#392 对应的 release mapping 使用 Trellis CLI `0.6.16` 与 `ARCH-CUR-024` 固定来源，当前 framework source/CLI 由 `ARCH-CUR-026` 后继。各 identity 轴保持独立，release history 不覆盖 current framework authority。
- `ARCH-CUR-005`（`source_confirmed`）：正式 predecessor 为 annotated tag / GitHub Release `v0.6.15-guru.6`；它是 immutable released history，不等于 current target，也不由本 knowledge promotion 重写。tag object、peeled commit 与 latest-stable live 属性仍由后续 exact-candidate release owner fresh 回读。
- `ARCH-CUR-006`（`code_recovered`）：preset/overlay 管理 `.trellis/guru-team/`、Guru Skills、平台 skills 与 finish-work entries；unknown local changes 使用 `.new/.bak` 保护语义。
- `ARCH-CUR-007`（`code_recovered`）：Finalizer terminal projection 以精确 retired locator、committed archive/finish-summary 与 current local/remote/Ready PR facts 共同构成 authority；archive 的 durable 文件集合由 canonical Finalizer 合同定义，不替代 live provider，任何真实 drift fail closed。
- `ARCH-CUR-008`（`source_confirmed` + `reviewed`）：#392 `.48` release-facing projection 的 Trellis target/project version 为 `0.6.16`，canonical extension revision 为 `0.6.16-guru.41`，framework source 固定为 `castbox/Trellis@ad332e3fe5a19d7274cb03e7c2f3e2128f8de291`。该历史 authority 只承接其 reviewed preparation bytes，不把定向检查或历史矩阵晋升为 exact-candidate Release Gate 通过，也不声明 `.49` 的 current framework source。
- `ARCH-CUR-009`（`verified`）：compatibility verifier 以 HEAD + tracked/untracked candidate
  bytes/modes + candidate tree 绑定 source state；capability-loss gate 只比较 `workflow`、
  `task_data`、`docs_authority`。live registry/interface/manifest/ownership 派生的 active ids、
  interfaces、schemas、exits、commands、consumers、routes、Skill package/ordinary managed
  asset/overlay executable modes、template hashes、sidecars 与 extension identity/version binding
  由独立 consistency/installation gate 验证，任一漂移仍阻塞，但其变化本身不构成
  capability loss。A archive 后 history query 可发现唯一 `PR #301` finish-summary candidate。
- `ARCH-CUR-010`（`verified_external`）：经单独确认的 disposable GitHub A route 以 source head `6a7b721a…` 完成 PR #2 expected-head rebase merge与 Issue #1 closure；provider failure 在同一 Finalizer transaction 恢复，remote branch/repository cleanup 后 retained-ref reachability 仍通过。
- `ARCH-CUR-011`（`source_confirmed` + `reviewed`）：Architecture 历史公共合同切换为 2.0；current Planning 使用目的专属 3.0（见 `ARCH-CUR-058`），非 Planning 与 maintenance 仍为 2.0；每个标准 task 在 Planning、qualified implementation discovery、Phase 2、committed full-diff Branch Review、Publication 与 Acceptance/Finish 重读 current baseline、设计宪法与项目 change contract，并只通过稳定 typed route 继续。
- `ARCH-CUR-012`（`reviewed`）：#283 以 `target_native` 建立设计宪法 `guru-trellis-design-constitution-v1`、项目 change contract `guru-trellis-architecture-change-contract-v1`、project check `guru-trellis-architecture-convergence@1`、task-owned contribution、必要 ADR 与 expected-current-bound serialized promotion；shared current 单写且 promotion 后强制重新进入 Phase 2/commit/Branch Review。
- `ARCH-CUR-013`（`source_confirmed` + `reviewed`）：`guru-sync-base` 的实际同步 operation=sync 先按 explicit、config scalar、ordered exact refs、remote default 选择 base，再绑定同一 common-dir 中 exact、clean、branch/HEAD/ref 一致的 authority checkout；detached session 仅承载调用，fetch、`merge --ff-only`、三向 equality 与 public repository locator 均由 authority checkout 独占，下游按 source 和完整 candidates exact revalidate。独立 Git 对象只读来源及其 consumer 由 [ARCH-RUNTIME-LOCATION](./runtime-location.md) 承接，不继承此同步前置。
- `ARCH-CUR-014`（`source_confirmed` + `reviewed`）：Finalizer provenance producer 使用独立
  `target_reviewed_checkout` 与 `extension_source_checkout`，closed `self_hosted|installed` mode
  分别绑定 reviewed target 或 manifest immutable extension identity；apply bytes 只来自 extension
  source，metadata tail、direct-parent lineage 与 publication head 只归 target。首次无 PR/remote/tail 的
  `prepared` state 在远端副作用前进入 provenance reprepare。
- `ARCH-CUR-015`（`source_confirmed` + `reviewed`）：standalone verifier 在 temporary cleanup 前保留
  bounded structured failure stage/cell/command/exit/safe-tail 与 postcheck classification；该 evidence
  保持 verifier-private，Finalizer 零消费。
- `ARCH-CUR-016`（`source_confirmed` + `reviewed`）：#267 reviewed contribution 通过 expected `.41`
  serialized promotion 建立唯一 active `.42` RDT/Architecture knowledge authority；该 delta 只更新
  `.3/.39/CLI 0.6.15` current facts、navigation、traceability、evidence 与 predecessor/successor
  binding，不改变 runtime、public API、Architecture decision、owner、GAP、compatibility exit 或 ADR。
- `ARCH-CUR-017`（`code_recovered`）：仓库私有 `release-guru-trellis-version` Skill 只服务
  `castbox/guru-trellis` 正式版本发布，组合 standard intake、Phase 2、Task Commit、Branch Review、
  Publication、Finalizer 与 Merge owners，并在 preparation merge 后重新冻结 exact candidate。它不进入
  Guru Team public registry、marketplace、preset、overlay 或业务仓库安装投影，也不创建公共 I/O、
  typed exit、runtime state machine 或 task-local release body authority。
- `ARCH-CUR-018`（`source_confirmed` + `reviewed`）：#332 contribution 绑定 expected `.43`，Architecture
  与 RDT serialized owners 建立唯一 active `.44` current authority；该 authority 对齐
  `.5/.40/CLI 0.6.15` current release facts、`.4/.39` latest-stable evidence，并消费 #240/#348
  已合入且已独立审查的 authority contributions。promotion-created combined diff 必须重新进入
  Phase 2、task commit 与 Branch Review。
- `ARCH-CUR-019`（`source_confirmed` + `reviewed`）：#240 / PR #346 建立独立
  `guru-qualify-solution-mechanism` semantic owner；它与 normal-scenario qualification 分离，禁止
  OS/kernel/process/descriptor primitive 承接业务 authority，普通文件/目录仅作为 state/artifact。
  该 owner 与 accepted `ADR-008` 已 promotion 到 `.44`。
- `ARCH-CUR-020`（`source_confirmed` + `reviewed`）：#348 / PR #351 为 Merge 增加
  `phase2_reentry_required`，并由唯一 `guru-restore-archived-task` owner 在 fresh identity 校验后恢复
  原 task/branch/worktree/PR 到 Phase 2、清理 stale downstream authority；外部 blocker 继续 terminal。
- `ARCH-CUR-021`（`code_recovered` + `reviewed`）：Commit、Publication、Finalizer 与 Merge 的原
  `scripts/invoke.sh`/稳定 command 是唯一 public entry；PR #341 transaction/recovery 能力由原 command
  直接消费，compatibility 只由旧参数触发，四个 facade command/wrapper 已从 current distribution 删除。
- `ARCH-CUR-022`（`source_confirmed` + `reviewed`）：#332 original-entry RDT/Architecture contributions
  已由 serialized owners 绑定 expected `.44` promotion 为唯一 active `.45`；该 promotion 使旧 Phase 2、
  Branch Review 与 exact candidate evidence stale，后续必须从相应 owner fresh 重跑。
- `ARCH-CUR-023`（`source_confirmed` + `reviewed`）：#376 在既有 Reconcile semantic owner 内增加
  expected-head、local-only、package-private reconciliation executor，并由 Review Branch bounded continuity
  分离绑定 prior full-review commit 与 current reconciled HEAD；Finalizer 的声明 output/seed/projection 把
  `branch_review_commit` 传给 Reconcile required input，Publication 继续严格消费 current reviewed-content
  identity。public graph 为 23 Skills / 97 exits / 78 commands，未增加 public Skill/exit、remote mutation、
  dual-read、第二 writer、GAP 或 ADR。

- `ARCH-CUR-024`（`source_confirmed` + `reviewed`）：#378 建立单一 canonical source lock；其历史值
  `castbox/Trellis@ad332e3fe5a19d7274cb03e7c2f3e2128f8de291` 不再是 current pin，当前值见 `ARCH-CUR-028`。正常 install/build 后直接运行
  Fork Node CLI；成功构建 HEAD 标记只由来源校验器检测 stale dist，不承担批准语义。
  主 session/普通 CLI 不猜唯一 session，child 仅显式选择 fallback；非所属 session 保持不变。
  verifier fixture 自己组合 installed owner 入口；full/focused 由同一 Python matrix 分别承接，
  不可达 shell 和原 npm 获取路径退出。#388/#389 前置修复保持，三平台 preset 投影不回退。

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

`ARCH-CUR-035`（`source_confirmed` + `reviewed`）：#452 以 `target_native` 在 `.57` current 上建立两层平台 authority：pinned upstream `AI_TOOLS` 的完整 22-platform inventory 与目标仓库 manifest/provenance 的 exact `selected_platforms`。重复 `--platform` 选择任意合法 subset；无参数新安装与 guru-trellis dogfood 固定为 Claude/Codex/Cursor；OpenCode 是可显式选择的普通 upstream member，不进入 dogfood；公开 `--all-platforms` 及中间 Guru-supported/deferred inventory 已删除。canonical/installed/platform/ownership、升级保真、reapply/drift、package-private `tests/` 排除与代表性 OpenCode actual-load 由 `EVD-033` 支撑；#434 production graph 仍未激活，22/98 production boundary 不变。（历史后继注记：上述三平台默认与 dogfood 为 `#452` 原观察事实，现已由 [ADR-ANTIGRAVITY-DEFAULT-PLATFORM](../adr/antigravity-default-platform.md) 演进为 Antigravity/Claude/Codex/Cursor 四默认平台，两层平台 authority 与 22 平台 inventory 保持不变；本注记随 `#994` 隔离贡献 [994-historical-drift-review-execution-primacy.md](../contributions/994-historical-drift-review-execution-primacy.md) 整合，状态 `integrated_pending_review`，待提交后独立 committed Review。）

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

`ARCH-CUR-038`（`source_confirmed` + `reviewed`）：#454 C3 provenance delta 在 `.60` current 上为
transaction-created linked worktree 增加 closed owner-private Git-admin marker。Output-loss recovery同时验证
fresh live facts与exact marker，same-path/same-branch/same-HEAD及different-path replacement均fail closed，
caller-created resource不会继承Guru cleanup ownership。Direct handoff在consumer invocation前retire marker；
existing-checkout reuse不写marker，recovery保持只读。该marker不成为task/session/branch/workspace/resource
authority，active registry与production graph计数不变。

`ARCH-CUR-039`（`source_confirmed` + `reviewed`）：#454 C4 以 `target_native` 在 `.61` current 上增加
repository-local TaskBranchBinding、branch establishment 与两条 closed rebind route。Durable binding 只保存
TaskId、lifecycle generation、opaque binding epoch、epoch-local revision 与 bare branch name；machine path、HEAD、
session 与 ownership payload 保持 call-local。Establishment 在 binding/ownership 四象限中保留 surviving side，
仅两侧全部丢失时创建 new epoch/revision 0；rebind 保持 epoch 并严格递增 revision，使用 reviewed expected HEAD
阻止 candidate-label freshness 替代。`guru-ensure-task-checkout`、`guru-establish-task-branch-binding` 与
`guru-rebind-task-branch` 仅为 planned IDs；active registry 保持 32 Skills / 142 package exits / 102 commands，
production workflow 保持 22 mandatory invokes / 98 exits。C5-C7、D443、D436、E434 与 production activation
未进入 CURRENT。

`ARCH-CUR-040`（`source_confirmed` + `reviewed`）：#454 C5 以 `target_native` 在 `.62` current 上增加
path-free official session adapter 与 Git common-dir resource ownership ledger。Fixed Fork schema-2 session store
仍为唯一 session writer；Guru adapter 只投影 TaskId/generation，缺 context key 返回 `explicit_task_mode`，
session 写失败不回滚已建立的 lifecycle mutation。Ledger 以 TaskId/generation 保存 portable resource
incarnations 与 branch/epoch/revision，C4 只经既有 `OwnershipPort` 消费。唯一合法 candidate 自动选择，
零/多个候选由用户选择，用户也可指定未发现 target；所有选择走同一 live validator。有效 current
binding/ownership/incarnation 必须一致，但不把该检查升格为 strict selector。Active control loss
保守恢复 caller-owned；terminal loss 进入人工 Cleanup selection；Finish seal 与普通 Cleanup 只处理
其拥有的待清理资源。同一 remote incarnation 可随正常 Publication HEAD 单调推进，equal-HEAD retry
只读，rebind seal 最新可验证 HEAD。active registry 保持 32/142/102，production graph 不变；C6-C7、
D443、D436、E434 与 #434 activation 未进入 CURRENT。

`ARCH-CUR-041`（`source_confirmed` + `reviewed`）：#454 C6/C7 在 `.63` 上加入非激活的 task creation
composition、闭合 creation/activation input schema、两种 acquisition 的五类 ownership 投影、初始 C4 binding
与 C5 ledger/session 组合及同 owner 只读 creation-result recovery。Activation input 绑定 planning status、
TaskId/generation、当前 branch/ledger、selected base ref、reviewed base HEAD 和 task HEAD ancestry；它不执行
`planning -> in_progress`。六个 owner ID 仍仅 planned；C7 新代码对 legacy mapping/path 零读写，现有生产
predecessor 待 E434 同图替换。`ARCH-GAP-011` 仍 partial/open；D443/D436/E434、#434 activation 未进入 CURRENT。

当前 Architecture knowledge identity 为 `.66`，extension revision 为 `0.6.17-guru.42`，Fork CLI/core 为
`0.6.17`，framework source/CI 由 canonical source record 与 `EVD-034` 绑定，package manager 为
`pnpm@10.32.1`。`.65` 是 immutable superseded predecessor；历史 release 不包含本次知识提升。promotion-created diff
必须重新通过 Phase 2、task commit 和独立完整 Branch Review；knowledge promotion 不证明 Publication、
push、PR、merge、tag、Release 或 Issue closure。

- `ARCH-CUR-029`（`source_confirmed` + `reviewed`）：#410 将 current release-facing mapping 提升为 `v0.6.17-guru.1` / extension `0.6.17-guru.42` / CLI-core `0.6.17` / fixed Fork source；Architecture/RDT successor 为 `current-main-0.6.17-guru.52`，前序 `.51` 与 released `v0.6.16-guru.1` 保持 immutable。该知识 promotion 不声明 preparation PR merge、tag、GitHub Release、业务 smoke 或 Issue closure 已完成。

- `ARCH-CUR-030`（`source_confirmed` + `reviewed`）：#418 以 `target_native` 在原 Merge、Branch Review、Publication、Finalizer 内增加四个只读 profiles 和三个 success exits，当前图为 23 Skills / 100 exits / 78 commands，business workflow 为 22 invokes / 98 exits。Finalizer 原 executor 独占同一 task 双端映射的归档 locator 收敛；已知 Merge 错误从发生点保留脱敏诊断，正常 checkpoint 退休不强制复审。只读链区分原 H、当前 A、复审 base B 与 PR payload snapshot；Publication 重新判断现有 bytes，Finalizer 验证历史连续性后返回原 Merge handoff，不重复归档或发布。普通 aggregate 4.0/gate 7.0 合同保留，aggregate 5.0 加入的 archived review 使用独立 `archived-1.0` gate。`ADR-010` 与 `ARCH-INT-018` 定义边界，`EVD-028` 只提供提升前证据；本条不证明 post-promotion gate、native 归档语义链、原业务实例或 Release 完成。

- `ARCH-CUR-031`（`source_confirmed` + `reviewed`）：#419 以 `target_native` 在 Guru canonical workflow 建立唯一 active-task continuation authority。Adjacent public DTO 直接进入唯一 consumer；deterministic output loss 回原 producer正式恢复，semantic output loss fresh重跑原owner。Phase 1 activation使用exact-pair-first `initial|recovery`；Phase 2、Task Commit、Branch Review、Publication继续复用既有public contracts。upstream merge candidate `43fffc170927c85d9f7fc106cc5a059e80d4530b` / CI `35190729418` 是 #419 reviewed parent，独占 extractor与thin entries；Guru不patch upstream-owned paths。current graph为23 Skills / 100 exits / 79 commands。`ADR-011`、`ARCH-DOM-016`、`ARCH-INT-019`和`EVD-029`定义边界；#410独占Release Gate matrix。

- `ARCH-CUR-032`（`source_confirmed` + `reviewed`）：#435 以 `target_native` 增加 `guru-review-task-delivery`、`guru-publish-task-delivery` 与 `guru-merge-task-delivery` 三个 active/deferred semantic packages，并窄化演进 Planning/Check/Task Commit/Branch Review/Reconcile 合同。每次 Delivery 以受控 merge-commit trailer、GitHub PR/merge identity、repository/base 与 parents 重建跨分支事实，merge 后 task 仍 active；#405 equal-head recovery 归 Publish owner，#407 resolved-tree commit 归 Reconcile owner。active registry 为 26 Skills / 114 package exits / 96 commands，production workflow 保持 22 mandatory invokes / 98 exits。`ADR-012`、`ARCH-DOM-017`、`ARCH-INT-020`、`ARCH-GAP-009`、`ARCH-GOV-011` 与 `EVD-030` 定义边界；#434 独占 production graph 激活，#436 独占 Completion/Closure/Finish/Cleanup/Reactivate，Release matrix 未验证。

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
TaskId 完整接受 `[A-Za-z0-9][A-Za-z0-9._-]*`；Git-ref-invalid 的合法 TaskId 只由
私有确定性 handoff ref 投影处理，不收窄身份域。official create/rename/archive 保持
immutable TaskId 与结构化 source，不再写入或消费退休的 task branch metadata。
Guru dogfood writer 与五字段 session reader 同固定 Fork；已安装 Guru Team 缺失
TaskBranchBinding 时，official continuation reader 返回 `binding_required`，不回退到旧 checkout。
TaskBranchBinding 只有
schema version、TaskId、generation、revision、branch name。terminal ledger 丢失时，
Cleanup 以 exact Finish result 和 fresh Git facts 给出 call-local 显式选择；确认空选择
仅在 Finish branch 已不存在时封口，Reactivate 消费匹配本代 Finish 的 cleaned receipt。
这些只修复既有 owner，不增加 session 多绑定历史、第二 locator 或 resource ownership 推断。
当前 registry/production 计数保持 `.67` 的 34/155/104 与 33/153；完整 Release matrix
和业务仓生产验证仍由专门 gate 承担。前文与此冲突的 Fork pin、六字段 binding 和
Git-ref-safe TaskId 叙述仅是历史 predecessor 事实。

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

## #503 身份职责后继（.76）

`ARCH-CUR-049` 的 #503 successor：创建前 reservation 只消费合法 id/ref 与冲突事实，selected 唯一定位后严格校验完整 current schema/source/generation；新建目标 gen0/planning/source/base 严格不变。inventory/migration 保留完整分类，不把 reservation 当生命周期 authority。无 consumer bool wrapper 已删除，create 同 stop 只增加最小 diagnostic。

## ARCH-CUR-050：最小必要复杂度反投机消费

`ARCH-CUR-050`（reviewed #466 contribution；promotion 后 fresh gates pending）：唯一 [design constitution](../00-foundation/design-constitution.md) 承接 `minimum-necessary-complexity` 的当前必要性解释和 C466-01..06；[change contract](../06-governance/change-contract.md) 与原 Architecture/Check/Branch Review owners 消费适用结论及既有修订回程。五原则、公共 I/O/schema/runtime/exit 不变，无新 ADR/GAP/owner/compatibility layer。继承 `.76` / ARCH-CUR-049 其余事实与原验证对象，EVD-053 仅定位已审查贡献和实际 Test；不代表软件发布。

## ARCH-CUR-051：独立评估执行与下游 eligibility

Architecture 保留 Planning candidate_assessment/final_plan 和实质边界扩张后的 implementation discovery。实现后独立判断在提交后的同一次完整 Review 完成，不再执行普通独立 Phase2 assessment。新的 reviewer 未参与当前实现，先读固定 B 的 constitution/baseline/change contract，再读完整 committed before/after、实际 decisions/consumers及必要约束，形成判断后才核Task解释。其后在同次承担九维和 full Branch Review，不用实现者自批或Planning结果代替。

合规 reviewer 仍独立时可接续后继，读可核验覆盖、完整差额和受影响依赖；影响不明或覆盖丢失时补足完整判断。工程命令事实按真实定义/输入/环境等采用，当前 project checks仍亲自判断。publication/acceptance_finish 原 owner核实际 authority/candidate/review/integration状态，只消费 no_change 或 reviewed_promoted；caller或阶段变化不重做同实施评估。

职责与代价见 [ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md)；ADR-028/034 的固定范围和覆盖采用保留。Planning、原维护单写、Publication readiness/execute 和终态不变，无 reviewer ledger、授权存储或第二质量状态机。

## #382 根因候选资格增量（.79）

`ARCH-CUR-052`（reviewed #382 contribution；promotion 后 fresh gates pending）：canonical `guru-qualify-root-cause` 独占目标感知因果候选准入，十类 lifecycle 及已有 Author profile、七 classifications 与四 exits 按各原 owner 的短适用条件加载/调用并返回原 owner。root 承接 caller 当前场景/authority-placement 判断与真正触发的上游结果，未触发不造结果；条件调用决定见 [ADR-CONDITIONAL-QUALIFICATION](../adr/conditional-qualification.md)。诊断与合格缓解诚实保留未知根因；实质机制变化重审，caller/stage 变化不重复同资格且不替代当前阶段判断。共同完成语义仍归 #383，未在本任务实现。共享 `qualification_facts.py` 只提取确定性 Git/planning/path 事实，既有两 qualification API 保持；installer kernel inventory 机械拆分。原 #382 的结果和观察截止由其[唯一 Test](../../requirements-design-test-contributions/382-root-cause-qualification/test.md)拥有；条件调用的本轮观察见 [#793 Test](../../requirements-design-test-contributions/793-conditional-qualifiers/test.md)。CURRENT 不复制认知正文。

## #383 因果完成语义增量（.80）

`ARCH-CUR-053`（reviewed #383 contribution；promotion 后 fresh gates pending）：单一 canonical causal-completion-semantics.md 拥有共用 evidence/disposition 语义，七个现有 qualification/Planning/Check/Branch/Delivery/Completion/Reconcile owner 读取 installed projection，各自保留本阶段判断。诊断、缓解、修复按 accepted goal 承接；Delivery merge 不推出 whole-task Completion。Check 对已由 AI 选择的 same-scope reapprove_plan 作确定性 projection 修订，公开 I/O/schema/exit 和全局图保持；无规则引擎或长期 causal store。正文仅由 spec 拥有，实际证据仅由[唯一 Test](../../requirements-design-test-contributions/383-causal-completion-semantics/test.md)承接。

## ARCH-CUR-054：Direct Source 与活动重规划执行承接（.81）

`ARCH-CUR-054`（reviewed #468 contribution；promotion 后 fresh gates pending）：原 Planning approved 唯一 consumer 按 live lifecycle 承接首次 activate 或活动 resume_execution。原 guru-activate-task 独占 execution-result 与 identity-only recover_execution；TaskId/generation/branch/checkout/in_progress 不变，原 Check 在正式 current passed 后调用原 owner retirement。Direct Source/必要用途/重开语义归原 stage owners；无第二 source、authority、writer 或长期结果 store。正文由 canonical owners 拥有，证据仅由[唯一 Test](../../requirements-design-test-contributions/468-direct-source-replanning-compatibility/test.md)承接。

## ARCH-CUR-055：中间 receipt 与正式 Skill exit（.82）

`ARCH-CUR-055`（reviewed #453 contribution；promotion 新 diff gates pending）：commands 1.1 显式声明 intermediate_receipt/single_typed_exit；dispatcher 仅包装中间成功 CLI stdout，固定 projection 服务真实当前 callers。正式 wrapper、public DTO、semantic/deterministic owner、内部 checkpoint/digest 与 atomic/recovery 保持。共享 [companion spec](../../../trellis/presets/guru-team/spec/workflow/companion-scripts.md#intermediate-command-stdout-10) 单写 transport 规则；[唯一 Test](../../requirements-design-test-contributions/453-formal-skill-exit-boundary/test.md) 分开承接 schema/consumer 与真实 native 声明/动作。无新 ADR/GAP/长期双读。

## ARCH-CUR-056：唯一 Phase 0 Intake 与来源回程（.83）

`ARCH-CUR-056`（reviewed #250 contribution；promotion 新 diff gates pending）：Clarify 以六个独立 profiles 拥有 Intake 语义；standard/reviewed 保留 Sync→Discovery→Clarify 顺序，四类 context request 精确保留原 profile/target/continuation 与必要 caller identity。两 qualifier confirmation 各回原 owner。Clarify 只产出最小 selected locator/section/role，经当前Readiness 交给 Planning fresh reread；最终设计处置仍只在 design.md。Interface 1.8 的具名 profile selector 是薄 schema projection，不新增语义 router、表达式引擎、来源缓存或未来 Author 前置。current-only successor/migration 显式退役旧固定回程；实际证据和恢复边界只由[唯一 Test](../../requirements-design-test-contributions/250-phase0-intake-owner/test.md)拥有。原 task/source/Closure/恢复 owners、软件轴与 GAP lifecycle 保持。

本单元的 #850 窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)；本次整合待独立 committed Review，原来源及历史观察截止保持。

## ARCH-CUR-057：隔离修改与无 Task caller continuation（.84）

`ARCH-CUR-057`（reviewed #521 contribution；promotion 新 diff gates pending）：task-free 的原 execution owner 在首次写入和续接前读取 live topology、branch/HEAD、完整 dirty 差额与当前 binding，在 linked/non-base 位置执行；位置需要不升级 mode 或创建 Task。Guru 单一 workflow caller 消费实际 upstream `no_current_task`，fresh 核对范围/位置/绑定后回原 selector/execution owner。C6 creation preparation 拒绝 primary adoption，共享 acquisition/resolver 与旧 primary created-result recovery 不扩大禁令。无 Issue Review 的来源 profile 和 mode 独立，真实 workflow transition 被接受并保留三方 equality。

实际原生 caller/partial expansion、runtime 和一个代表性安装的不同证据层由[唯一 Test](../../requirements-design-test-contributions/521-checkout-isolation/test.md)拥有；standard 接管到独立创建/承接边界，不认领未执行 Task/binding/carryover。原 owners、公共 exits、软件轴和 GAP lifecycle 保持，无 Task-free store、mapping 或授权状态。

## ARCH-CUR-058：唯一 Planning writer 与当前 scope／continuation

原Author独占Task整体scope-only PRD，以及当前声明的delivery_ profiles的选定Delivery三正文和context。workflow显式调用原owner；upstream brainstorm只提供讨论方法，不成为第二writer。整体范围先经Clarify source/scope判断，再由task_scope_requirements写根PRD；只有原Clarify task_scope_requirements_acceptance审查实际AuthorityRef并accept_scope。pre-Author scope_ready2.0无task_key，post-acceptance结果含实际task_key；后者才按当前义务进入原stage rework/withdrawal、显式Creation或Completion。无current Delivery不造空切片；两次结果不能互换。

同一Architecture owner的planning3.0 candidate_assessment消费真实候选并回Author solution_planning；final_plan消费实际当前方案及真实贡献/必要ADR，只回相邻Approval。两种独立 Planning 评估的完整显式对象经原 Architecture 本地入口只读校验，无绑定或同 Task/generation 无选择时不先写 session；匹配选择复用，其他选择、terminal、error 和真实失配回原 owner。TaskId/generation、C4/唯一checkout、公开关系/profile、planning/scope/root 及候选或设计内容的新鲜度 都保持。该对象不授予执行选择，Author 和 Approval 仍各自核对合法选择；其他目的和 stage 保原恢复。决定见 ADR-EXPLICIT-REVIEW-OBJECT。原内容/Approval及Delivery修订经薄projection回唯一Author，实际批准仍交原Delivery Activation记录公共Planning。TaskId/generation、公共模型和各原writer保持。Author按当前source/candidate前置写作，Approval保留planning_scenario_set；bound planning Discovery recovery仍归原context owner，sync purpose只在当前调用承接。无第二Architecture/Approval writer、旧planning dual reader、长期规划cache或授权存储。旧#292 Task-root profiles、private4/scope_ready1、Task development-status activation/resume属于固定旧完整安装，不作为当前入口；精确历史见该单元Git前驱和[原贡献](../contributions/292-unique-planning-author.md)。

初始Task Creation及其原操作恢复保留精确created准入。既有活动Task通过当前TaskId/generation、合法common-dir binding、唯一checkout和实际阶段owner继续写入，不要求原机created/runtime，不放宽初始恢复validator。Delivery Creation/Selection的created wire保持；其唯一consumer重读同key的current selection/phase和root，planning中真实尚需初始requirements且符合Author前置才进initial Author；其余均走唯一continuation的实际未完成义务，包括已有planning的适用Author/Architecture/Approval或当前approved到Activation。缺失/过期输出回原producer，phase不重启初始Author。选择和恢复保留key、phase、规划和适用结果，phase不产生gate pass。

本条与[ADR-035](../adr/035-current-continuation-scope-routing.md)窄替代ADR-011/023/024命中的旧恢复和scope路由，保留原producer恢复、唯一continuation、官方API、独立语义门禁和终态责任。current执行细节由canonical workflow/packages单写，matching切换见[MIGRATION-657](../../../trellis/presets/guru-team/MIGRATION-657.md)。[本批Test](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/test.md)分别拥有source、installed/native、Agent及未验证结果；知识接受不证明业务采用、Task完成或Release。

本单元的 #850 窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)；本次整合待独立 committed Review，原来源及历史观察截止保持。

本单元的 #964 窄更新由原 Architecture owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`，待提交后独立 committed Review 判定 `reviewed_promoted`；隔离贡献见 [964-plan-revision-stale-identity.md](../contributions/964-plan-revision-stale-identity.md)，`adr.required=false`）：在 `guru-task-plan-ready-router` 薄路由中，仅当 Author `plan_ready` 来自三种修订 profile（`delivery_approval_revision`、`delivery_content_revision`、`delivery_delivery_plan_revision`），且当前调用上下文真实持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出（`source_profile=delivery_task_impact_sync`、`stage=planning`、`planning_purpose=final_plan`、`constitution_status=current`、`planning_root` 匹配、`promotion_state` 与 `impact_kind` 一致），且 `freshness_identity`（以及 `impact_kind=architecture_impact` 时的 `contribution_locator`/`contribution_identity`）仍与当前文件字节一致时，直接将该既有输出投影至 `guru-approve-task-plan:delivery_revision_reentry`；初次 `delivery_solution_planning`、`design.md` 或适用 contribution 任何字节变化、或缺少匹配合法 `final_plan` 输出时，仍 fail closed 进入原 Architecture `final_plan`。Author 独占修订语义分流、Approval 重读三份规划与架构基线/宪法/变更合同、不改 `plan_ready` public schema 且不引入逐文件 hash 持久化/缓存/账本的边界均保持。

## ARCH-CUR-059：已提交候选的正式接续

TaskCommit 保留精确 dirty提交、真实hook、clean同提交重入和原输出恢复。当前 pre-review profiles 不要求先验 Check，通过当前 Planning、真实工程/必要知识整合及精确内容的 semantic gate 后形成待审 H。clean reentry 不stage或重复commit；结果只交implementation固定完整 B/H Candidate/begin_check，再由新独立 Review。提交事实不产生质量 pass。

Reconcile 仍判断实际 base归属、冲突和组合影响，caller不缩 B..H；正常后继和同提交恢复保原对象。新remote动作只在独立完整Review及原readiness通过后发生。旧#530/#636 profiles不静默改义，准确迁移、已执行事实恢复与pending处置见 MIGRATION-794；原历史来源和结果保留。

`ARCH-CUR-060`（#531 reviewed candidate promotion）：Task 保留身份、来源、整体 accepted scope 与 Completion；公共上游 Task2/Delivery API1/Plan2 唯一拥有执行模型和转换。全部 Delivery（含D1）在首次 Planning 前取得公共identity，原Guru语义owners通过薄projection记录自身阶段，旧Task status/首次激活/后续resume分叉退出新schema2流程。当前registry38 packages/187 exits/114 commands，workflow36 invokes/180 exits；live registry/interface才是inventory authority。matching本地mixed CLI5aeeb81c/Core45bb受控installed、旧断点与正常恢复由[唯一Test](../../requirements-design-test-contributions/531-task-delivery-lifecycle/test.md)分层记录；不称正式source-lock、Release、业务安装或原会话已恢复。现有软件四轴、constitution和GAP状态保持。

`ARCH-CUR-061`（#547）：Closure 在原 action set 增补 retain_open，保留 exact_source 身份与当前 scope，观察 OPEN 而不 close；Finish 消费原 snapshot 校验每个动作的 OPEN/CLOSED。aggregate terminal 与公共 exact source fact 分开，原 refs/exits、恢复及 Completion/Cleanup gates 不变。[贡献](../contributions/547-retain-source-open.md)与 ADR-025 承接决定，[唯一 Test](../../requirements-design-test-contributions/547-retain-source-open/test.md)拥有受控匹配安装/调用链证据及真实外部未验证边界。晋升新 diff gates pending，软件四轴和 GAP 状态不变。

`ARCH-CUR-062`（#548）：原 DeliveryProjection 承接无 context 的明确 DeliveryKey，只用原 C4 与官方公共事实；有 context 保持官方 current/select。原 Creation 保留恢复输入至匹配 Author 消费后由 producer 退休，原 UUID/Task/gen/Planning 保留；详细行为与唯一证据见[已晋升贡献](../contributions/548-creation-recovery.md)。

`ARCH-CUR-063`（#557 reviewed source）：已发布正式 Delivery 的普通手动合入事实由原 Merge 承接，actual candidate 与旧 gate/Publication 分离，整体 scope 与证据仍归原 Completion；[已晋升贡献](../contributions/557-manual-merged-delivery-recovery.md)与 ADR-026 拥有责任决定，[唯一 Test](../../requirements-design-test-contributions/557-manual-merged-delivery-recovery/test.md)拥有实际观察及边界。

`ARCH-CUR-064`（#566 reviewed source）：单 checkout tools 与所选 legacy Task 维护独立，旧完整 Plan2 与普通 current-only 保持；目标 native/下一实际 owner 与业务完成分离。 责任见[贡献](../contributions/566-single-checkout-upgrade.md)与 ADR-027，实际结果和边界见[唯一 Test](../../requirements-design-test-contributions/566-single-checkout-upgrade/test.md)。不表示正式依赖/业务采用、软件发布或 Task Closure。

## ARCH-CUR-065：固定内容对象与实际阻塞整合（.92）

#567 沿原 Task/Delivery 和阶段 owners 分离开发基线、固定完整内容候选与 PR target。实际实现 HEAD 可以演进；每次 Check/full_review 仍绑定本人真实审查的当前候选。后续 Delivery 从真实已交付事实确定范围，保留完整差额而不重复前序交付。默认 mandatory pair guard、无消费者同步状态及 latest-target 祖先资格退出；仅 behind、共享 ref 或无关整体 CURRENT 前进不构成重做门禁的理由。

实际冲突、具体集成失败、原 Merge 已确认的既有服务端更新要求、明确依赖/需求或主动同步仍由原 Reconcile/阶段 owner 处理。整合操作固定目标，普通/resolved/committed/continuity/同操作恢复保持；必要差额及依赖由原 Check/full_review owner 实际判断并记录新结果，不用旧 pass 换标签。Merge 继续验证实际资格、expected task HEAD、真实 merge identity/parents/reachability；Completion 核验全部 scope 与真实 Delivery，Finish 保留精确 bookkeeping 事务与终态恢复。

阶段适用 authority 由原语义 owner 选择；shared-current promotion 自身保持写前 expected-current。责任与窄 supersession 由[贡献](../contributions/567-fixed-development-baseline.md)和 [ADR-028](../adr/028-fixed-content-baseline.md)定义，机制由[唯一 Design](../../requirements-design-test-contributions/567-fixed-development-baseline/design.md)单写。实际验证与未覆盖边界仅由[唯一 Test](../../requirements-design-test-contributions/567-fixed-development-baseline/test.md)拥有。本文不证明 author checkout 已迁移、真实 GitHub 策略效果、业务采用或软件发布。

`ARCH-CUR-066`（#569 reviewed source）：原history owner自动准备一次B1所需完整历史；result3.0显式cutoff，原AI consumer独占适用性及有界补证。责任、迁移和边界由[已晋升贡献](../contributions/569-fixed-cutoff-history-query.md)、唯一Design/Test承接；无新owner、store或ADR，知识晋升不表示软件发布。

`ARCH-CUR-067`（#578 reviewed source）：原 Architecture/Check/BranchReview 保持当前完整独立判断，按真实依赖适用性采用合法可核查工程事实；当前 project-check/freshness 仍新绑定，变化/未知/缺失只补受影响检查。ADR-029、[已晋升贡献](../contributions/578-cross-owner-validation-facts.md)与唯一 Design/Test 承接机制与边界；不新增 owner、public DTO、store 或脚本语义分类。

`ARCH-CUR-068`（#599 reviewed source）：清晰写作规范由 canonical preset 的单一 managed-spec 正文维护，现有 workflow、Guru Skill 和平台入口引用安装正文。Agent 的完整读取与输出前自检归其原职责；既有审核 owner 只审原范围，脚本只验证分发与机械事实。具体规则和加载合同由[唯一正文](../../../trellis/presets/guru-team/spec/workflow/clear-technical-writing.md)单写；[已晋升贡献](../contributions/599-clear-technical-writing.md)承接责任，[唯一 Test](../../requirements-design-test-contributions/599-clear-technical-writing/test.md)区分源码、投影、实际行为及未验证边界。无新语言审核阶段、公共 I/O、runtime state 或 hook。

`ARCH-CUR-069`（#589 D7 reviewed source）：manual recovery/history query2 直接消费固定 Fork 的公开 `GitCandidateContent`，上游 `delivery_store` 保留摘要算法与序列化。Guru `CandidateObjects` 及临时 snapshot 生产路径退出；原 caller 保留对象准备、Task/Delivery/PR/ancestor/expected/cutoff 与恢复校验。操作内 context 在 actual-root 变化前关闭重建，退出释放；不新增持久缓存或公共 DTO。责任与晋升范围见[已晋升贡献](../contributions/589-git-object-performance.md)，实际结果和未验证边界由[唯一 Test](../../requirements-design-test-contributions/589-git-object-performance/test.md)拥有。

`ARCH-CUR-070`：原 Architecture/RDT owners 在提交前 final_integration 读取完整 proposed、实际 target和必要关系，保有效条件，写入/readback并核实际适用性；前置是批准 Planning、完整实施和真实工程结果，无独立 candidate Check/implementation Architecture pass。Architecture 只记录 integrated_pending_review。TaskCommit 纳入所有after，implementation 用固定B/H构造完整committed candidate。新独立 reviewer 在同次完整Review先作Architecture before/after，再九维/full-diff，真实通过才顺序写check/full_review；实际整合且该独立判断通过才 reviewed_promoted。Ready/Finish不接受pending，no_change无空贡献/ADR/commit。原single-writer、expected-current、before authority与partial/output-loss同intent恢复保持；当前时机由 [ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md)窄替代，原#638结果仍保历史意义。

`ARCH-CUR-071`（#577）：原 source-loaded `guru-maintain-legacy-task` 在独立 `archive_resume` profile 内承接人工旧归档，普通 current lifecycle 不增加旧格式 reader。公共 Trellis 独占数据投影、archive/active 关系、generation、session/binding 与 operation 恢复；Guru 消费真实 `resumed_task`，原私有 owners 核验历史、读取归档来源并处置自己精确 controls。当前 Identity/Bind 复用目标 installed active resolver；初始 C4 前沿公共 parser 和 active 占用检查进入原 binding owner，创建/历史 reservation 继续保留。未完成 Closure/Finish/Finalizer 回原事务，正式 Finish 及合法人工 Cleanup 回 Reactivate；恢复不制造新 Task、空 Delivery、门禁或业务完成。原 upgrade owner 仅对 receipt 明确记录 dirty 的真实 provenance commit 保留逐路径历史候选资格，原路径 bytes 检查与未知 preimage 显式处置不变。职责及退出读 [贡献](../contributions/577-manual-archive-resume.md)、ADR-024/027；实际结果与未验证边界由 [唯一 Test](../../requirements-design-test-contributions/577-manual-archive-resume/test.md) 拥有。

`ARCH-CUR-072`（#154）：原 Author package 单写共享规划正文合同、Task PRD 与 Delivery PRD/design/implement 四类薄模板及完整去敏过程示例。scope-only、本批 requirements 与 solution 接受边界分别检查当前必要正文；原 consumers 在各自职责实际读取同源合同、正文与必要关联条件。内容充分性由 AI 判断，seed、目录、标题与分发检查不能替代。详细规则由 [canonical Author](../../../trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md) 单写，责任由 [贡献](../contributions/154-planning-body-contract.md) 承接，实际 Agent、确定性与安装结果由 [唯一 Test](../../requirements-design-test-contributions/154-planning-body-contract/test.md) 分列。

`ARCH-CUR-073`（#153，#850 窄替代）：原 Clarify package 单写共同 Issue 内容规范及去敏过程示例。当前内容写作与审核仍由 Clarify、Readiness、Create Issue 三个内容 owner 在各自原职责内承担；共同正文、清晰写作规范与必要来源的读取义务保持原边界。创建及完善形成最终完整正文，修订分别保持完整内容审核和本轮语言范围。独立 Wording 及其专属证明依赖、固定 title/body scan 不再作为默认当前门禁。原 Author 来源规则、Readiness 十维判断、创建及正文修改回读，以及未被 #850 明确替代的原 typed exits 保持；当前 API 变化和局部返回按 [MIGRATION-850](../../../trellis/presets/guru-team/MIGRATION-850.md) 成套承接。内容充分性归 AI，分发检查不替代行为证据。[#153 贡献](../contributions/153-issue-content-ssot.md) 及其 [唯一 Test](../../requirements-design-test-contributions/153-issue-content-ssot/test.md) 保留原观察截止，不改写为 #850 证据。#850 的替代决定与实际观察分别见 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md) 和 [#850 Test](../../requirements-design-test-contributions/850-wording-retirement/test.md)。本次共享整合状态仅为 `integrated_pending_review`。

`ARCH-CUR-074`（#630 reviewed source）：shared runtime采用本机Path与标准file URI转换，bootstrap fixture通过验证后的原生Bash/POSIX路径/UTF8 stdin进入原公开wrapper；TaskCommit按UTF8候选bytes写入、读回及最终commit验证，原真实hook/index保持。installer按[ADR-032](../adr/032-managed-text-lf.md)维护限定LF和精确恢复，raw校验及用户编辑保护保持。固定Fork来源选择及精确CLI/Core配对由canonical source lock单写；源码实现和本地工程验证不证明最终native candidate、Windows实际Agent或正式发布。职责与采用边界见ARCH-DOM-057/ARCH-INT-060，#630的`.5`实际观察由[#630唯一Test](../../requirements-design-test-contributions/630-native-compatibility/test.md)保留；#687固定来源采用与installed停止回归的当前观察由[#687 Test](../../requirements-design-test-contributions/687-adopt-castbox6/test.md)拥有。

## ARCH-CUR-075：审核前远端 Draft 路径退出

当前链在提交后一次独立完整 Review、适用的发布 Architecture 资格与 Publication readiness 通过后展示准确预览。确认后由 Publication 执行对应远端动作。原 TaskCommit 仅产生待审本地提交，保留精确路径、敏感检查、实际 hook 和同提交恢复。Publication 负责同一 PR 的载荷、Ready 与事务恢复。

旧#636 Draft已有push/PR/绑定/metadata事实保留，由固定完整provider准确恢复，不重复副作用、不变成最终通过；尚未执行的远端动作先回当前独立Review/readiness再按同PR原事务接续。MIGRATION-794定义逐状态边界，窄替代ADR-033审核前远端资格。原#636来源、结果和未知范围保留历史，不制造current fallback或新审核pass。

## ARCH-CUR-076：当前候选适用性与完整覆盖

#637 在唯一 workflow-contract 小节统一工程执行事实、当前语义判断和 Git/PR 事实。七个原阶段 owner 消费可核验原覆盖、全部实际差额、冲突双方/组合语义与受影响未改 consumers，形成精确当前完整结果。首次完整独立审核保留；finding 闭合与最终覆盖可由同合规 reviewer 完成，但两个判断及原正式绑定都必须真实发生。

原 passed full_review 可定位范围/plan/outcome；初次 implementation_required 没有 passed 覆盖，finding refs 和已建立的理解不补造权威。合法公开结果/调用对象、Git/当前正文与原始命令结果不足时补真实工作；不跨读私有状态、不重建退休 checkpoint、不增公共覆盖字段或账本。Publication/Merge 核自身 payload、Issue、候选及 live 事实；真实 authority/scope/依赖变化回最早 owner。

ADR-034 与 [MIGRATION-637](../../../trellis/presets/guru-team/MIGRATION-637.md)拥有精确替代及完整 matching 在途切换；fresh_final_review wire 保留但不再强制换人。ADR-028 固定 B、ADR-034 覆盖适用性及真实两槽 predecessor 保留；ADR-030/033 的命中时机由 ADR-POSTCOMMIT-INDEPENDENT-REVIEW 窄替代。这里承接已审目标与源码职责；安装、实际 Agent、分阶段耗时、GitHub 和未验证边界只由 [#637 Test](../../requirements-design-test-contributions/637-candidate-review-reuse/test.md)记录，不以本文或知识晋升证明全部已采用、Task 完成或 Release。

## ARCH-CUR-077：Discovery authoring 结构诊断与恢复边界

`ARCH-CUR-077`（reviewed #795 source）：Git-object `guru-discover-change-context` 的公开 record 路径先校验 AI-authored owner-result 4.0 结构，再读取 reviewed Git evidence、生成 canonical query/history preview/result identity。结构失败使用现有 `schema_mismatch`、`field_path` 和 `remediation`；不新增 `source_kind` 别名、默认值、错误框架或成功门禁。合法输入继续执行既有 evidence、candidate、freshness 和 identity 校验，共享 dispatcher 的 `internal_error/runtime` 只为真实未知异常保留。

当前 Git-object authoring 组合为 pre_task 4.0、context_request 2.0、owner-result 4.0 和 context_ready 5.0；同步来源 owner-result 3.0 保留为明确兼容资产。普通同范围 authoring 错误保留首次失败，原 owner 重读同一来源、上游 public output 和仍适用的语义审查后，可用完整正确输入重跑原 record/check/invoke；该普通纠正不要求重复无副作用确认。真实内部故障仍交包维护 owner。

本条不增加 public DTO、wrapper、缓存、授权状态或第二 owner。实际 source/installed/Agent 结果由本 Task 的 Check 与完整 Review 分别判断，不由本文或知识晋升推定。

## #986 跨技术栈正负向工程规范与注意力收敛（关联 `ARCH-CUR-068` / `ARCH-CUR-072` / `ARCH-CUR-073`）

本单元的 #986 窄更新（含第 1 代 Delivery D2 后继保义收敛）由原 Architecture owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`，待 `TaskCommit` 与独立 committed Review 判定 `reviewed_promoted`；隔离贡献见 [986-design-iron-laws.md](../contributions/986-design-iron-laws.md) 与 [986-design-iron-laws-gen1.md](../contributions/986-design-iron-laws-gen1.md)，`adr.required=false`）：

- 新增跨技术栈工程设计与反防御受管工作流规范 [clean-design-and-anti-defensive-policy.md](../../../trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md) 与历史验证参考 [quality-guidelines-historical.md](../../../trellis/presets/guru-team/spec/workflow/quality-guidelines-historical.md)，在声明式清单模块 `preset_managed_inventory.py` 的 `MANAGED_SPEC_PATHS` 中注册并经安装器分发至目标仓库 `.trellis/spec/workflow/`，在不复制本仓 `design-constitution.md` 五原则正文的前提下为目标仓库单写 6 项正向设计要求、9 类负向信号与四层适用边界。
- `clear-technical-writing.md` 收敛为中文主正文加必要的已核对 ASD-STE100 Issue 9 英文专有来源术语与采用边界（100% 保留 `GTW-001`–`GTW-012` 语义、开放式脱敏占位示例及副作用/权限原 owner 边界）；`Adopted-mechanism review` 提取为独立短参考 `guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`；`quality-guidelines.md#test-and-validation-value` 统一跨包有界读取至 `## Validation Scope Ownership` 前停止并保留 `#250`/`#577`/`#636 & #794` 现行验证规则；7 个需求/规划/架构/Task-free Skill 按“核心语义置顶、机械接口居中、按阶段/profile/出口限定的 `Pre-Invoke Semantic Self-Check` 置尾”收敛，合并三段重复 `Qualification Applicability` 为单段（严格保留各 caller 原 profile 与直接 prelude 检查边界）并将历史 `MIGRATION / Retired / pinned-old` 说明移入按需 `references/historical-migrations.md`。全部公共 Skill API、封闭 JSON Schema、typed exits 与路由图保持不变；实际验证与未验证边界由 [#986 Test（第 0 代）](../../requirements-design-test-contributions/986-design-iron-laws/test.md) 与 [#986 Test（第 1 代）](../../requirements-design-test-contributions/986-design-iron-laws-gen1/test.md) 拥有。
