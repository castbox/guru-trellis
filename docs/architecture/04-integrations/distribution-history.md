# INTEGRATION 历史与替代范围

[返回现行定义](./distribution.md) · [原文与行号](https://github.com/castbox/guru-trellis/blob/89ab2408a253d0e5ffbb7ae8380748ccbca08c16/docs/architecture/04-integrations/distribution.md)（`89ab2408a253d0e5ffbb7ae8380748ccbca08c16`）。以下记录仅解释原观察、旧安装及被替代的部分。原文中的“当前”“本次”、验证结果和缺口均截至各自标注的对象与阶段。旧 Task 仅在原阶段适用范围内读取固定版本，至 Finish、合法 Reactivate 重选或真实依赖变化为止。

## Closeout

以下旧交接由 ARCH-INT-020、051、063 及当前 [领域分工](../03-domains/ownership.md) 接续。固定旧版本的原始观测保留。

- `ARCH-INT-008`：installed manifest 的 immutable `repo/ref/commit` 只定位 extension source；canonical
  apply 以 `--repo target_reviewed_checkout` 写 target，postimage 分别验证 target lineage 与 extension
  provenance。不得解析 mutable main、PATH/global package、hidden checkout 或 legacy fallback，也不
  引入 verifier lifecycle edge。

- `ARCH-INT-011`：Merge 的 `phase2_reentry_required` 只投影最小 PR/task/archive/finding identity 到
  `guru-restore-archived-task`；恢复 owner 不创建替代对象，不复用旧 check/review/publication/finalization
  authority，并只把 `restored_to_phase2` 交给 Phase 2 consumer。

ARCH-INT-012 原先用 `restore-archived-task.sh` 说明公共 wrapper 不依赖 `invoke.sh` 名称。

- `ARCH-INT-013`：Finalizer `base_reconciliation_required` output 通过声明的 consumer seed/projection 把
  prior `branch_review_commit` 与 exact task/base identity 投影到 Reconcile；确认后的 package-private executor
  只创建 expected-head local reconciliation commit。Review Branch bounded continuity 分离验证 prior/current
  anchors、base ancestry、candidate tree 与 affected paths，再把 current HEAD 投影给未放宽的 Publication
  reviewed-content gate；task content、scope 或 authority 变化仍回到 Phase 2 与完整 Branch Review。

- `ARCH-INT-015`　私有发布编排由 #808 采用 #794 后接续。依据为 ARCH-DOM-053、ARCH-GOV-008/009、
  change-contract 与 MIGRATION-794。#392 的 pre/post 两轮和 expected `.47` 是其历史完整 provider 的流程，
  不再作为当前唯一顺序；旧合法在途操作仍按 MIGRATION-794 的完整 matching provider 恢复，不转换旧 pass。
  ADR-POSTCOMMIT-INDEPENDENT-REVIEW 已收敛为 accepted/current；本条与该决定、R900/D900 和 #900
  共同承接当前 readiness/execute 关系，同时保留 #794 的原始归属和历史观察。

- `ARCH-INT-016`：framework generation owner 为 canonical source record 指定的 fixed Fork official CLI；Guru canonical
  owner 直接迁移 workflow/Skill/runtime/installer/spec/platform consumers，并经 preset 投影到 dogfood 与
  installed copies。task resolution 只消费 task metadata、Git common-dir/branch/worktree、ignored mappings
  与 explicit caller authority；creator/assignee 只来自 explicit metadata 或 repository-access-preflight 后的
  authenticated GitHub caller。legacy identity/workspace 数据只由 preservation validator 读取 bytes/mode
  snapshot，不进入 owner、selection、recovery 或 migration authority。

  #408 的正常 authoring 使用完整 installed package 中的现有入口；public input、recorded owner
  result 与 recorder response metadata 不混用。source facts 来自实际读取，owner-local 派生值归原
  recorder，opaque 上游 token 原样承接；任务创建仍由原 executor 写双端 mapping，不增加补写路径。

- `ARCH-INT-017`：Issue-backed task 的 closure authority不通过task-local aggregate交换。
  Publication 基于 current requirement authority、reviewed diff、target/default branch 与 live Git/GitHub facts
  形成唯一 reviewed reference/closure intent；Finalizer 只绑定该 payload并投影 exact body SHA-256。默认
  分支 closing keyword由 GitHub执行，Merge mutation前验证 live body identity，再读取 live PR/Issue facts
  验证结果；non-default-base 当前只引用并由后续进入默认分支的
  Publication fresh判断。no-Issue不制造 Issue identity，remain-open 必须绑定具体 current-authority原因。

- `ARCH-INT-018`：#418 的 `review_refresh_required -> archived_review_passed -> archived_ready`
  经各原 owner 的 Interface projection 连接只读复审，最终由 Finalizer 返回原 `ready_for_merge`。
  原 H 只由 Finalizer 从 committed summary 推导；当前 A、复审 B 与 title/body 快照各服务其直接
  consumer，快照不等于 Publication 批准。三个 consumer 前分别 fresh 调用 Architecture 的
  `branch_review`、`publication`、`acceptance_finish` stage；缺 authority 或需写入时只读链停止。
  普通 profiles、gate 和 Merge expected-head 操作保持原合同；接口正文归 canonical packages，
  决策与证明边界见 `ADR-010` / `EVD-028`。成功退休的 checkpoint 不构成额外复审前置条件。

- `ARCH-INT-019`：#419 continuation通过唯一workflow block连接existing Interface consumers与producer-owned
  recovery。SessionStart、UserPromptSubmit、显式start/continue和自然语言续接加载同一block；upstream
  candidate提供extractor和thin entry，Guru只提供workflow内容与Guru-owned package projection。#410在#419
  merge后的fresh main独立执行install/update/switch/reapply Release Gate，不消费#419定向证据。

- `ARCH-INT-020`：#900 当前将 Review 后的 Publication readiness/result 交给 `guru-publish-task-delivery`，
  再将 exact reviewed head、PR identity 与 publication state 投影给 Delivery Merge；#435 原 Delivery Review
  edge 仅保留历史/deferred 身份。Merge通过受控two-parent merge commit trailers记录stable
  task identity、schema version与reviewed head，并从target-base first-parent history结合GitHub PR/merge identity、
  repository/base和parents重建Delivery fact。三个packages已进入canonical、installed与平台投影，但workflow edge
  保持deferred；#434 activation前不得把package存在解释为production route可达，#436也不由该投影实现。#900 当前边由独立 Review 和适用 Architecture 资格直接进入 Publication。Publication 单写 readiness 和准确预览，确认后执行远端动作。只有合并资格实质成立才进入正常 Merge。旧操作及同 PR 的恢复见 MIGRATION-900。

- `ARCH-INT-021`：#436 将 Completion -> Closure -> Finish -> Cleanup/Reactivate 组织为五个独立
  package-level projections；各边只传递 task/receipt/route 所需的最小字段，owner-private recovery 不跨包读取。
  五个 packages 进入 canonical、installed 与 Shared/Codex/Cursor/Claude projections，但 workflow edges 保持
  deferred，#434 activation 前不得把 package 存在解释为 production route 可达。

- `ARCH-INT-022`：#443 将五个profile/route discriminator投影为`session_resumed`、`session_rebound`、
  `task_switched`、`reactivate_rebound`、`session_manually_recovered`与`binding_blocked`六个exit-specific
  contracts。canonical、installed、Shared/Codex/Cursor/Claude以及当前candidate声明的OpenCode projection
  使用同一package bytes；workflow integration保持deferred，#434 activation前不得把任何binding route解释为
  production可达。#443历史证据只绑定其当时声明的平台，OpenCode由当前#452 combined diff独立验证。

## Activation

下列记录限 #452 与 #454 未激活阶段、#434 切换时的投影与验证。当前集合由 ARCH-INT-006/023 确定，固定内容由 ARCH-INT-051 接续，五字段绑定见 ARCH-INT-033。

`ARCH-INT-023`　#452 建立了两层分发。其当时新装和 dogfood 默认采用 Claude、Codex、Cursor，OpenCode 保持
  显式选择。本次默认集合与已有仓补装顺序见
  [ADR-ANTIGRAVITY-DEFAULT-PLATFORM](../adr/antigravity-default-platform.md)。

- `ARCH-INT-024`：#454 shared lifecycle DTO catalog 与 runtime 作为 canonical/installed contract assets
  分发，不新增 Skill、exit 或 production edge。D0 pre-review reconcile 从 fresh selected base 与唯一 merge-base
  派生 pair，compatible route 创建 parents 为 `[prior_task_head, new_base_head]` 的 expected-head-bound local
  merge commit；`post_check` / `post_commit` 必须回 fresh Phase 2。首次/full Branch Review 要求 selected base
  是 review HEAD 祖先；bounded continuity 只允许 post-Branch-Review/Publication/Finalizer caller，并绑定 prior
  full-review commit、new-base ancestry 与 candidate tree identity。

- `ARCH-INT-025`：#454 C3 把四个 checkout DTO 与 live checkout runtime 只加入 canonical shared substrate；
  planned registry row 与 canonical `planned_skill_ids` 预留 `guru-ensure-task-checkout`，但 active selector、
  `active_skill_ids`、active graph、workflow、installed copy 与平台 projection 都保持原字节。raw preset apply
  因该刻意不同步而报告 conflict，是 E434 activation 前的明确未通过边界，不是兼容层或 production route。

- `ARCH-INT-027`：C4 将 six-field TaskBranchBinding 与 C5 current ownership 通过 epoch/revision/branch 窄投影
  对齐。Discovery 只消费 registered worktree 与 local `refs/heads/*` live facts并排除 retained
  `refs/heads/guru-task-lifecycle/*` control refs；same-checkout rebind只创建一个 absent ref并保持HEAD/index/worktree
  bytes，existing-target rebind只接受clean exact artifact与ancestor-compatible target。两个planned Skill IDs与
  `guru-ensure-task-checkout` 一样不创建package/interface/active graph/installed/platform projection，E434前
  canonical与installed差异仍是显式未激活边界。

- `ARCH-INT-028`：C5 将 session adapter、resource ledger、Finish seal input 与 Cleanup resolution 仅加入
  canonical shared substrate；官方 schema-2 session store 保持单写，C4 通过 `OwnershipPort` 消费 ledger。
  current binding/ownership/incarnation 只校验已建立的 branch、epoch、revision 与 resource identity；
  自动选择唯一合法 candidate，零/多个由用户选择，显式未发现 target 仍经相同 live validator。
  对 remote delivery 只按当前 incarnation 和 Git 祖先关系推进 HEAD，不引入 ledger-wide transaction token。
  planned registry ID 不创建 package 或 active graph edge；installed/platform projection 和完整 Release matrix
  仍由 E434 或专门 owner 验证，不因 Architecture promotion 宣称已完成。

- `ARCH-INT-029`：C6 只在 canonical shared runtime/schema 与 planned registry/manifest 增加 creation 和
  activation 的组合输入。`new_branch | existing_branch | existing_checkout` 分别投影实际新建或复用的 branch/
  worktree ownership，adopt route 不携带 provision disposition；context key 缺失仍完成 task lifecycle。
  六个 planned IDs 无 package/interface/route/I/O 字段，不进入 active selector、mandatory workflow edge、
  installed/platform projection。C7 证明新增 Phase C 代码不读写旧 mapping/path；E434 独占 predecessor 退休
  与一次性生产切图，#410 独占完整 Release matrix。

`ARCH-INT-031`（#454 D436）：五个 canonical package 的 schema、interface、consumer、runtime 与
source tests 按 current lifecycle DTO/ledger 闭合。Closure Result/Transaction refs 投影到 Finish，
Finish ResourceSealRefDTO 投影到 Cleanup；manual 与 machine-handoff 各有单独入口及目标 consumer。
这不是 active selector、graph/manifest 或 installed/platform projection；E434/#434 必须原子安装，
#410 独占完整升级/发布矩阵。

`ARCH-INT-030`（#454 D443）：canonical Bind major 以五个保留成功 router 加一个
`explicit_task_mode` 提供 TaskLifecycleDTO 最小 handoff，blocked 投影 ReasonDTO；TaskRef 由直接
consumer fresh 派生。active selector、manifest、managed installed/platform bytes 及 workflow routers
在 E434 前维持旧 production 合同，不用 D443 source tests 冒充平台分发或升级证明。

`ARCH-INT-032`（#434 current）：七个 E434 packages、active registry/Interface selector、
workflow graph、extension manifest、managed installed distribution 与声明的 Shared/Codex/Claude/Cursor
入口以同一候选投影。Completion 选择 Interface 1.7 的两个 evidence-refresh authoring variants；
旧 schema 1.4-1.6 保持历史字节身份。source/installed 的完整旧图、新图和混图负例、reapply/
drift/零 sidecar 与代表性本地 clean install 均为 targeted gate；退休 managed script 仅在
known bytes/manifest hash 匹配时删除，本地未知编辑保留 conflict。远端 marketplace 安装
不是 #434 实际路径，完整多平台 Release matrix 仍由独立 owner 承担。此前 D443/D436
非激活及 planned rows 的叙述仅是 `.65/.66` predecessor 状态。

ARCH-INT-033 的 `.67` 旧 Fork pin、Git-ref-safe TaskId 和六字段 reader 已被替代，跨环境准入也不再要求本机清理结果。

## Versions

各固定来源、命令数、平台与验证结论止于原候选。后继选择见 [框架来源](./distribution.md#capability-与-installation-consistency-边界) 和 ARCH-INT-060。

`ARCH-INT-034`（#467 current）：canonical extension `0.6.17-guru.43` 投影到
installed manifest，Shared/Codex/Claude/Cursor source 保持同一合同。
从 `v0.6.17-guru.1` 既有安装升级时，installer 按前版本 managed hash 删除
新版本已退役且未被本地修改的 Skill、命令、package 文件和平台投影；本地修改保留并
报 conflict/sidecar。实际退役清理以 exact candidate 的 predecessor existing-install
cell 证明；focused clean cell 与静态投影不能代替该证据。

`ARCH-INT-035`（#481 current）：canonical extension `0.7.0-guru.1`、dogfood Guru
投影、声明的 Shared/Codex/Claude/Cursor 入口及代表性 Codex 新装使用同一无人员
接口合同，Fork source lock 固定 PR #24 的 `64fe9a15a68df1add3a2a7fd182f3d84e6eba4ac`。
旧 `.69` pin 只保留 predecessor provenance。新装、两次 reapply、同候选 update、
模板 hash、session binding 与 drift 已定向验证；`0.6.17` dogfood 的官方
Trellis update 明确拒绝 `0.7.0-castbox.1`，不能据此宣称前驱升级通过。
远端 marketplace、生产安装和完整 Release matrix 均未验证。

`ARCH-INT-036`（#490 current）：canonical source lock、dogfood official template/hash 与 Guru installed/Claude/Codex/Cursor projection 同步采用 `9c36002a324c16a09a85b6aa5a380b74aabf801f`；upstream 所有权不转移给 Guru。183 official files 和声明平台投影通过；代表性 Codex clean/current-update/reapply 使用 local workflow sample，native load 为 projection parity。remote/native-host/full matrix、前驱拒绝无写证明和 release 流程仍由 #489 独立验证。

`ARCH-INT-037`（#495 reviewed exact-source acceptance）：正式 Fork PR28 merge `cc5f9a30652be29cffee9acc7e14d5dc5daaf04c` / main CI `37647767799`，CLI/core `0.7.0-castbox.3`；Guru `0.7.0-guru.3` 未发布候选。official assets 由 Fork 拥有，marketplace/preset 仍是扩展入口。已验证本地来源分组 actual upgrade/recovery/rollback 与 installed/drift；精确远端 Guru `ecd152add05dbeb6df1873f0917ca3a62914ca7a` 的 public/source_locked/provider/deferred 与默认AGENTS三格保护通过（EVD-051），软件 Release、真实业务安装、完整累计矩阵未执行。历史 `6a563f5f` / Fork PR27 固定来源结果仅见 EVD-049，不重标为新 source。

### #503 身份职责后继（.76）

`ARCH-INT-037` 的 #503 successor：正式 Fork PR30 merge `5c760463680ffc10a3f26957b330c57a4b0c3ff8`，parents `cc5f9a30652be29cffee9acc7e14d5dc5daaf04c` / `a776a97cd5699f6324582ae57245542f80576a6c`，tree `9f044e4233edc90fd2b3169442ea13e5d1951780`，main CI `37735554354` 成功。official 四脚本及183文件投影、source-lock/build/installed validators、drift/reapply 支撑 EVD-052；CLI/core `.3` 与 Guru `.3` 轴不变，不冒充软件发布。

`ARCH-INT-038`（#382 reviewed candidate）：root package/caller/schema/workflow/spec 经 canonical marketplace/preset 和 installed/shared/Claude/Codex/Cursor 同步；候选 registry36/163/109，声明业务 workflow34/157。一个 Fork 0.7.0-castbox.3 clean published-base marketplace init + 显式本地 candidate projection/preset/update/reapply 已执行；不冒充未发布候选的远端安装。官方扩展面与软件四轴未改变；业务原生接续和完整多平台矩阵未验证。

`ARCH-INT-039`（#383 reviewed）：新增共同 spec 通过原 MANAGED_SPEC_PATHS 进入官方 marketplace/preset 管理；canonical/shared/dogfood/Claude/Codex/Cursor 合同和受管 bytes/modes 同步。一个 owner fixture 上 22 declared platforms 实际 apply/reapply 与 original native wrappers 已定向验证，具体结果见唯一 Test；fixture 缺官方版本标记，不冒充实际完整 init/update。registry36/163/109、business34/157 和软件四轴不变，candidate 远端安装、业务生产效果及完整 Release matrix 未验证。

`ARCH-INT-040`（#468 reviewed）：canonical workflow、activation 2.0 schema/interface/runtime 与原 Check/continuation consumer 经 marketplace/preset、shared/dogfood/Claude/Codex/Cursor 同步；registry36/164/109、business34/158。一个 clean 本地 preset fixture 的实际 Planning→activate→revised Planning→resume→identity-only recover 与 reapply/drift/bytes/modes 已定向验证；具体层次见[唯一 Test](../../requirements-design-test-contributions/468-direct-source-replanning-compatibility/test.md)。不冒充官方远端 init/update、native cognition、Backend 效果或完整 Release matrix，软件版本轴不变。

`ARCH-INT-041`（#453 reviewed）：current runtime、两个 shared schema、36 packages/109 commands 及受控 callers 经原完整 preset 与 shared/dogfood/Claude/Codex/Cursor 同步；public I/O/exit inventory 不变。一个 Codex clean 和完整 predecessor a080da3 的 apply/reapply migration、两套实际 Wording positive/blocked wrapper、当前 projection/drift 已执行；[唯一 Test](../../requirements-design-test-contributions/453-formal-skill-exit-boundary/test.md)拥有结果与边界。其它版本/native hosts、完整官方 init/update、Release matrix 与生产升级未验证。

`ARCH-INT-042`（#250 reviewed）：current Intake schemas、Interface 1.8、registry/manifest、canonical workflow/spec 与 shared/dogfood/Claude/Codex/Cursor 经原 marketplace/preset 同步；registry36/164/109、business34/158 不变。一个代表性临时项目的 clean 与 existing update/reapply、正式 profile/qualifier/relay wrappers、原生来源到当前 Planning、实际 compact 和 no-change resume 已定向验证，首次失败保留于[唯一 Test](../../requirements-design-test-contributions/250-phase0-intake-owner/test.md)。Guru 不 patch/delete upstream brainstorm 或入口，旧 current input 按显式迁移 fresh re-entry，无 dual reader。其它 hosts、真实 external GitHub mutation、候选远端安装、业务安装/部署与完整 Upgrade/Release matrix 未验证；软件四轴不变。

`ARCH-INT-043`（#521 reviewed）：canonical workflow、selector/execution/create 合同、C6 最小 primary 前置及原 Review mode schema 经现有 marketplace/preset 与 shared/dogfood/Claude/Codex/Cursor 投影同步。registry36/164/109、business34/158 与软件四轴不变。一个 Codex local-candidate clean/current-update/reapply、current drift 和真实 persistent native caller已定向验证；旧 current-checkout task-free 在 current contracts 直接退出，没有双模式 fallback。Guru 未修改 upstream start/continue/extractor/hooks；实际 upstream bytes 与模型接续分别证明。实际结果、首次失败和层次由[唯一 Test](../../requirements-design-test-contributions/521-checkout-isolation/test.md)拥有；不推定远端 immutable 发布、业务 #120 采用、完整矩阵或旧 primary Task 逐例迁移完成。

## Adoption

以下保留原安装验证、限定来源和对应 Test。后继由 [原受管包与平台](./distribution.md#分发入口与白名单) 承接。

ARCH-INT-044　[#292 Test](../../requirements-design-test-contributions/292-unique-planning-author/test.md)保留原结果，#657当时actual source/installed/Agent及未验证层只见[#657 Test](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/test.md)。知识晋升和源码一致不证明旧业务安装、远端发布或完整Upgrade/Release矩阵。#850 共享整合只达 `integrated_pending_review`，其生产 wrapper、真实 Agent、受管更新/退役与未验证层由该次配对 Test 记录。

`ARCH-INT-045`（#530）：additive committed_reentry profile、runtime/schema/commands/eval/直接 consumer 合同经 canonical marketplace/preset 同步到 shared/dogfood/Claude/Codex/Cursor；原 dirty 与 compatibility invocation 保持，三个参数 shape 互斥。旧安装采用完整匹配 preset 后才调用新 profile，无 dual reader 或 upstream patch。定向 source/实际 installed 公开链、一个 clean preset/reapply、mode/parity/drift/sidecar 的实际层次由[唯一Test](../../requirements-design-test-contributions/530-clean-committed-reentry/test.md)持有；官方 init/update/upgrade、backend #444、远端 marketplace 和完整 Release matrix 未验证，软件四轴不变。

ARCH-INT-046　#531 当时的 matching mixed 候选已通过代表 clean 安装、受控 dogfood、installed owner 公开链、native context/continuation、reapply/drift 及旧形态副本接续，首次失败与结果见[原唯一 Test](../../requirements-design-test-contributions/531-task-delivery-lifecycle/test.md)。该历史观察中的主 148 注册根保留完整 legacy 安装、业务原树及旧样本只读，未执行正式 source-lock/release、远端 immutable marketplace、原业务恢复或完整 Release 矩阵。

`ARCH-INT-055`（#589 D7）：source lock、current manifest/ownership、安装能力诊断与原完整安装/升级目标断言成套采用 Fork `.4` 公开 `GitCandidateContent`；稳定 `.3` 发布及其历史来源不变，不保留摘要双路 fallback。canonical source 与代表 candidate 安装仅证明本 slice 准备；本 Task 和代表 installed 的正式完整采用、native/live 受影响链及最终盘点仍由原后继负责。实际来源、定向验证与 Release/业务边界由[唯一 Test](../../requirements-design-test-contributions/589-git-object-performance/test.md)拥有，不由知识晋升推定已升级。

ARCH-INT-060　`7f050fa11ddd8569e5db4f728ea1b745b7500a98` 是#630当时采用的CLI/Core `.5`配对并替代ARCH-INT-055固定`.4`选择的历史来源，原`.4`结果保留。

`ARCH-INT-058`（#154）：四类正文资产与嵌套过程示例沿既有 recursive preset 分发到 installed Author package 和声明平台；入口引用同一正文，不复制语言规范或模板规则。已有安装通过匹配 workflow/preset 采用并处理正常冲突；上游 seed/generator/hook/official agents 不变。代表性实际 Codex 写作、平台投影、reapply/drift、用户内容及安装边界分别由 [唯一 Test](../../requirements-design-test-contributions/154-planning-body-contract/test.md) 记录；不推定其他平台实际行为、软件发布或完整矩阵通过。

`ARCH-INT-059`　#153 当时的入口含旧 Wording，独立 Wording 后由 [#850 决定](../adr/850-default-wording-retirement.md)退役。当前入口与示例见 [ARCH-INT-059](./distribution.md#工作流和公开入口)。#153 的共同正文、三个过程示例及四个既有入口沿原 recursive package/preset 分发至完整 installed 和声明平台投影。跨 package 引用指向同一 Clarify 正文及原 Author 来源规则，不复制内容或语言 authority，不改变 public I/O、scanner、mutation executor、freshness 或恢复协议。现有项目完整采用 matching preset/packages 后沿原 reapply、用户内容与 sidecar 机制验证；源码变化不证明旧安装采用。代表 Codex 实际写作/创建/修订及定向分发、目标安装分别由 [唯一 Test](../../requirements-design-test-contributions/153-issue-content-ssot/test.md) 记录；不推定其他平台实际行为、正式 source-lock、软件发布或完整矩阵通过。

本节（含第 1 代 Delivery D2 后继保义收敛）由原 Architecture owner 在 #986 `final_integration` 整合并读回（状态 `integrated_pending_review`，隔离贡献见 [986-design-iron-laws.md](../contributions/986-design-iron-laws.md) 与 [986-design-iron-laws-gen1.md](../contributions/986-design-iron-laws-gen1.md)）。#986 当时主文件行数 `2,777 <= 3,000`。其中 `test_review_sufficiency_distribution.py` 覆盖 `claude`/`codex`/`cursor` 三平台投影加项目共享 `.trellis/spec/workflow/` 受管规范哈希/reapply/`.new` 保护，`test_issue_content_distribution.py` 与 `test_planning_body_distribution.py` 覆盖 22 个声明平台真实 writer/reapply，本工作树 `guru-upgrade-tools`（`local_candidate`）同步 4 默认平台（`antigravity`/`claude`/`codex`/`cursor`）；实际观察与未验证边界唯一见 [#986 Test（第 0 代）](../../requirements-design-test-contributions/986-design-iron-laws/test.md) 与 [#986 Test（第 1 代）](../../requirements-design-test-contributions/986-design-iron-laws-gen1/test.md)。

## Review

以下为旧版 #638、#636、#710 的阶段关系与观察。审核时机由 [ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md) 替代。旧事务恢复和已回退结果仍见[现行合同](./distribution.md#phase-2-recorder-输入退出的匹配分发)。

`ARCH-INT-056`：Architecture非Planning5.0/Delivery3.0、RDT impact/promotion2.0、Check private6.0及直接consumer随matching workflow/preset成套切换。Planning3.0/Delivery1.0与bootstrap/repair保持。candidate_ready和candidate_checked有独立最小DTO及唯一router；实际final_integration后由implementation重建candidate/begin_check，最终门禁只消费真实after。旧runtime入口退出，历史schema/Git保留原义，无长期双parser或第二current。canonical/声明平台/dogfood沿原安装与sidecar机制；旧完整安装固定或原owner成套维护，同key三类恢复与partial/output-loss见[MIGRATION-638](../../../trellis/presets/guru-team/MIGRATION-638.md)。实际source/installed/Agent/remote与未验证边界仅由[#638 Test](../../requirements-design-test-contributions/638-shared-current-promotion/test.md)拥有，不证明Release或业务采用。

`ARCH-INT-061`（#636）：TaskCommit早期输入/输出与局部candidate/receipt、Publication Draft/Ready事务、BranchReview早期分析profile及workflow唯一consumer按 [MIGRATION-636](../../../trellis/presets/guru-team/MIGRATION-636.md)成套直接演进。旧完整安装固定；原owners一次性恢复/迁移同key/PR、实际已执行动作和真实gate义务，不从旧意图制造pass，不保留runtime双读。canonical workflow、完整preset/packages/runtime/schema、声明平台和dogfood同步；workflow与preset分别按各自正式支持面应用并保留用户修改/sidecar语义。local matching、真实远端反馈、业务采用与Release矩阵分层报告，实际结果只见 [#636 Test](../../requirements-design-test-contributions/636-early-draft-pr/test.md)。

原 Check package 的 Recorder Authoring、最小语义示例、完整结果用途、原命令和受控调用按 [MIGRATION-710](../../../trellis/presets/guru-team/MIGRATION-710.md)成套采用。新安装只使用既有语义 authoring 作为正常 record 输入，保留完整 6.0 输出、checker/public invocation 合法消费与原 stale 恢复；旧完整安装未成套采用前保持原合同，不单 patch recorder，不重算旧结果制造新审查。

#710 的原 native 适配器沿同一 fixture 消费实际前序公开输出，原 mandatory 语义 owner 亲自完成前置；候选与最终 Check 各保留首次输入、实际命令和结果承接。预期出口只在模型输入外比较，装配失败与修订后新案例分开，不以静态投影或消费者单测代替首次行为。实际结果唯一见 [#710 Test](../../requirements-design-test-contributions/710-phase2-recorder-authoring/test.md)；#713仍亲自执行其完整链中的当前 Check，不消费本项旧出口作为新候选门禁。

Check AI区分范围内规划修复与真实scope变化，保留完整6.0结果中的真实scope_decisions。`planning_stale` 的 `planning_route=reapprove_plan` 分支携带具体 `revision_actions`，proposal_refs为空；current_scope记录本身不产生新需求选择。原workflow只薄投影task_ref、DeliveryKey及actions到原Author的 `delivery_approval_revision`。真实scope变化保留对应proposal_refs并交原Clarify，不能为了进入Author而删除真实变化或制造动作。原Check在rework/record_gate前验证完整输出，普通装配错误不先改变阶段。

首次planning_stale由原recorder从明确的原公共Check输入及当时的Delivery/Planning事实，派生原key、scope_ref、plan_ref、Planning result id、candidate及三份规划evidence的最小rollback_binding。该字段只保存在既有Check私有6.0结果，直接consumer只有同owner已回退恢复profile；不进入后继handoff。正常11字段语义authoring及其他结果用途保持，普通通过结果不增加恢复绑定。binding随原结果的正常后继record替换或原owner退休，不产生第二checkpoint、跨阶段账本、授权记录或全链digest。
