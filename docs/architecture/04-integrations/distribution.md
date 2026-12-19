# INTEGRATION

**受管投影与跨包有界读取置顶原则**：canonical `trellis/**` 规范与 Skill 包（含按需参考短文件）是唯一分发源，经声明式清单 `preset_managed_inventory.py` 与预设安装器投影至目标仓 `.trellis/**` 及所选平台发现根，保持字节、mode、相对链接锚点与受管哈希一致并保护用户本地编辑；跨包引用 `quality-guidelines.md#test-and-validation-value` 一律在 `## Validation Scope Ownership` 前停止，避免把本仓内部矩阵/包校验规则泄漏至普通业务仓加载窗口。

- `ARCH-INT-001`：canonical registry/interface/schema/runtime 经 preset inventory 投影到 dogfood 与平台 Skills；version/mode/bytes 必须一致。
- `ARCH-INT-002`：Trellis marketplace 通过 `trellis/index.json` 与 workflow id `guru-team` 暴露；preset 在 workflow 安装后补齐 runtime/platform assets。
- `ARCH-INT-003`：Git/GitHub 是 base、Issue、PR、merge、release live facts provider；Task archive 仅保留 closeout history，不替代 live provider。
- `ARCH-INT-004`：RDT 只消费 Architecture public locator/version/status；Bootstrap 只消费两个 child owner 的 minimal schema-validated result。
- `ARCH-INT-005`：`get_context.py` 从 `.trellis/spec/**/index.md` 提供 Agent 读取入口，但 projection 不复制 authority 正文。
- `ARCH-INT-006`：公共 Skill 按 exact target platform selection 安装到 shared `.agents/skills` 及所选平台的 current root；Codex current root 同为 `.agents/skills`，去重后只有一份公共投影。平台发现根仅按单一权威显式白名单（`trellis/skills/guru-team/runtime/installed.py` 定义并由 `skill_file_projection.py` 与 `validate.py` 单向复用）投影 `SKILL.md`、`references/**`、`templates/**`、`agents/**` 与 `interface.json` 声明的公共 `scripts/<wrapper>`；`schemas/`、`examples/`、`evals/`、`consumers/`、`interface.json`、`commands.json`、`runtime/`、`tests/` 与 `errors/` 均不进入平台发现根，运行时 DTO 校验继续读取 `.trellis/guru-team/skills/packages/<id>/`。Codex 专属包和 `agents/openai.yaml` 仅在选择包含 `codex` 时进入共享根，保留原平台适用性与原生能力前置。旧 `.codex/skills/guru-*`、遗留 `.agent/skills/` 及退出白名单的旧平台文件与离线评测资产沿既有 `previous_manifest` 差集与 `LEGACY_MANAGED_ASSET_HASHES` 冲突保护机制清理，用户修改/未知内容保留并沿原冲突重试。完整采用决策见 [ADR-CODEX-SHARED-SKILLS](../adr/codex-shared-skills.md) 与 [ADR-SKILL-PROJECTION-WHITELIST](../adr/skill-projection-whitelist.md)。
- `ARCH-INT-007`：项目 Architecture check 通过 current descriptor/result identity、applicability、rule/decision/GAP refs、before/after、evidence/unavailable reason 与 freshness 接入 semantic owner；公共 runtime 只校验一一绑定和 route consistency，不执行或解释项目语义。
- `ARCH-INT-008`：installed manifest 的 immutable `repo/ref/commit` 只定位 extension source；canonical
  apply 以 `--repo target_reviewed_checkout` 写 target，postimage 分别验证 target lineage 与 extension
  provenance。不得解析 mutable main、PATH/global package、hidden checkout 或 legacy fallback，也不
  引入 verifier lifecycle edge。
- `ARCH-INT-009`：仓库私有正式发布入口通过既有 owner 的 declared typed result 串行连接 preparation
  与 post-merge exact candidate；PR/Release payload 从 live Issue、exact diff、当前验证与 candidate
  identity 即时生成。owner-private lifecycle metadata、授权和阶段状态不进入 tracked handoff，任何
  delivery、durable docs、配置、schema、script 或 test 变化仍使对应 owner evidence stale。
- `ARCH-INT-010`：normal-scenario 与 solution-mechanism qualification 在同一 caller candidate boundary
  分别执行；机制 owner 的 `mechanism_revision_required` 只返回原 owner remove/replace，不能变成 scope
  confirmation。canonical/installed/platform projections 保持同一 package identity。
- `ARCH-INT-011`：Merge 的 `phase2_reentry_required` 只投影最小 PR/task/archive/finding identity 到
  `guru-restore-archived-task`；恢复 owner 不创建替代对象，不复用旧 check/review/publication/finalization
  authority，并只把 `restored_to_phase2` 交给 Phase 2 consumer。
- `ARCH-INT-012`：installer、source/installed validator、compatibility matrix、throwaway、runtime 与
  platform projection 从每个 package Interface 读取唯一 public wrapper path，验证 exact bytes/mode/launcher
  与 private-script leak；`restore-archived-task.sh` 证明该合同不依赖 `invoke.sh` 文件名。离线评测资产
  （`packages/*/evals/`、`adapters/eval/**`、17 个 `skill-eval*.schema.json`、`runtime/eval_runner.py`、
  `discover-skill-evals.sh`、`run-skill-evals.sh`）均为 `source-only`，仅在 `guru-trellis` 源码仓通过
  `--mode source` 执行，不再向目标业务仓分发；业务仓安装校验禁止残留离线评测资产，installed smoke 经
  `discover-skill-contract.sh` 与 `run-skill-command.sh` 直接验证运行时链路。详见
  [ADR-SKILL-PROJECTION-WHITELIST](../adr/skill-projection-whitelist.md)。
- `ARCH-INT-013`：Finalizer `base_reconciliation_required` output 通过声明的 consumer seed/projection 把
  prior `branch_review_commit` 与 exact task/base identity 投影到 Reconcile；确认后的 package-private executor
  只创建 expected-head local reconciliation commit。Review Branch bounded continuity 分离验证 prior/current
  anchors、base ancestry、candidate tree 与 affected paths，再把 current HEAD 投影给未放宽的 Publication
  reviewed-content gate；task content、scope 或 authority 变化仍回到 Phase 2 与完整 Branch Review。

## Capability 与 installation consistency 边界

- `ARCH-INT-014`：框架与扩展来源分离：`trellis/presets/guru-team/source/trellis-source.json`
  是唯一框架来源记录，preset 仅投影到 `.trellis/guru-team/trellis-source.json`。
  README 准备链与 verifier 使用显式 checkout、固定 SHA 和 Fork 自身构建/Node bin；
  失败不回退到原 npm 包或全局 CLI，不复制 dist、不新增 launcher 或打包分发系统。
  current source record 同时绑定精确 commit 与成功的上游 CI run；CI 证据不替代本地 build marker
  和实际模板/CLI 校验。full 历史验证需独立 predecessor checkout/SHA；focused 只证明当前 candidate 场景。

- `ARCH-INT-015`：repository-private release orchestration 的每个实际准备 Delivery 采用当前原链：
  stable Planning/Activation -> 实现与工程自检 -> 必要 Architecture/RDT 完整整合及 readback -> 原 TaskCommit
  -> 原 constructor/begin_check 固定完整 B..H -> 同次新独立 Review 的 Architecture、九维及完整范围判断
  -> 真实 check/full_review 两槽 -> publication Architecture eligibility
  -> guru-publish-task-delivery readiness -> Publication preview/confirmation/execute
  -> expected-head Merge -> Completion。知识整合仅 integrated_pending_review；实际提交后
  独立 before/after 通过才是 reviewed_promoted。真实后继内容仍须提交并补足受影响独立覆盖。
  不建立独立 candidate/final Check、固定晋升前后第二轮或 early Draft/source-only TaskCommit 路线。

  若正式 source_locked 实际采用需要先有完整干净来源，由原 Clarify/Author 在同 Task 分配顺序切片。
  D1 完整交付来源、自身安装/消费者/分发验证及必要知识；真实 delivered 后，Completion 对未实施采用
  返回 additional_delivery_required，原 Creation 才建 D2 并进入独立 Planning/Activation。原 tools 从真实
  delivered 的完整干净匹配来源更新实际目标，D2 将全部安装 after 和必要文档纳入自己的完整质量交付链。
  D1 自身缺陷或必需验证失败不能留给 D2；未交付提交、dirty 来源或临时安装不代替正式采用。
  原 source lock、CLI/Core 配对、preservation、managed bytes/mode、native、sidecar 与 drift 责任保持。

  全部准备业务满足后才由原 Completion、reference-only Closure no_mutation、Finish 终态归档及
  bookkeeping、精确 Cleanup 收口。Stage 2 在准备交付和终态归档合入后，重新读取 main 的真实 lineage，
  冻结唯一 exact commit/tree；此前准备候选和 gates 不作发布 pass。完整前驱 diff、定向安装/前驱升级、
  actual dogfood、scanner、独立候选判断及 annotated tag、tag-pinned smoke、正式 Release、选定本地收敛、
  最终 Issue close 仍由原发布合同和 live Issue 的精确边界承担，不能因分切片而减少。

  本条现行关系由 #808 私有消费者采用 #794 后承接；有效依据为当前 ARCH-DOM-053、ARCH-GOV-008/009、
  change-contract 与 MIGRATION-794。#392 的 pre/post 两轮和 expected `.47` 是其历史完整 provider 的流程，
  不再作为当前唯一顺序；旧合法在途操作仍按 MIGRATION-794 的完整 matching provider 恢复，不转换旧 pass。
  ADR-POSTCOMMIT-INDEPENDENT-REVIEW 已收敛为 accepted/current；本条与该决定、R900/D900 和 #900
  共同承接当前 readiness/execute 关系，同时保留 #794 的原始归属和历史观察。
  取舍是复用原 owner、公共阶段和 staged Delivery 以去除来源/采用循环；代价为每个真实切片完整验证和审查。
  上游改变来源锁定、Delivery 完成定义或 TaskCommit consumer 时，由原范围/Architecture owner 重评。
  具体入口及恢复只由私有 release 合同与各原公共 Skill 单写，本单元不复制 schema、增加公共协议或发布账本。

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

- `ARCH-INT-023`：Trellis 维护完整平台清单和原生模板。Guru preset 维护投影描述符和 Guru
  受管文件。新仓使用 Guru 默认安装说明时，Trellis init 和无平台参数的 preset 安装均选择
  Antigravity、Claude、Codex、Cursor。guru-trellis dogfood 使用同一集合。新装显式传入可重复的
  `--platform` 参数时，preset 按指定集合安装。OpenCode 仅通过显式选择安装，其 `.opencode`
  原生投影由代表性实际加载验证。平台描述符数量与实际安装的平台数量分别核对。
  各平台公共投影继续排除 package-private `tests/`。

  已有仓的原维护 owner 保留 Trellis 原生清单与 Guru 受管清单的现有选择。当前升级未明确排除
  Antigravity 时，维护 owner 将其加入目标选择。目标尚未纳管该平台时，先确认实际已装版本和
  匹配 Fork 的 `init --add-platforms` 能力。若需要升级才能取得该能力，先按原维护入口完成
  版本或 schema 收敛。使用匹配的 CLI 独立补装并读回原生平台与模板，随后根据当前安装重新
  预览 Guru 维护计划。已纳管的平台沿现有升级入口刷新。原 owner 先完成或恢复尚未结束的维护事务，
  再执行补装。每次操作按其执行前的真实安装状态准备，沿原合同处理用户文件、Task、session、
  受管冲突和恢复。只有核对两层实际投影后，才能报告补装完成。

  #452 建立了两层分发。其当时新装和 dogfood 默认采用 Claude、Codex、Cursor，OpenCode 保持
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

- `ARCH-INT-026`：C3 provenance marker只在transaction-created linked worktree的Git administrative
  directory与同一acquisition owner之间流转；public DTO、task/session binding、resource ledger、installed/platform
  projection均不携带marker。Recovery以fresh live facts + exact marker闭合，direct handoff retirement结束恢复窗口。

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

- Capability-loss gate 只比较 `workflow`、`task_data`、`docs_authority`，用于判断升级前后
  用户可观察 workflow capability 是否丢失。
- `skill_api` 与 interface/schema/command projection、distribution、managed/installed file
  inventory、mode、template hash、sidecar、声明平台 parity 及 extension identity/version
  binding 属于独立 consistency/installation gate。任一不一致仍 fail closed 并阻塞 release，
  但其变化本身不构成 capability loss。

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

`ARCH-INT-033`（#454 generation 7 current）：固定 official Fork、canonical Guru package、
dogfood task/session 脚本、installed 和声明平台入口消费同一 TaskId/source 与
五字段 binding 合同。Cleanup 的显式选择只投影 call-local candidate ID，
不创建 mapping、resource ownership 或 session 历史；Reactivate 读取本代准确共享 Finish 历史；
terminal cleaned receipt 仅供对应本机资源 consumer，不作为跨环境准入。`.67` 的旧 Fork pin、Git-ref-safe TaskId 和
六字段 reader 是 superseded 历史，不是 installed current。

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

## #503 身份职责后继（.76）

`ARCH-INT-037` 的 #503 successor：正式 Fork PR30 merge `5c760463680ffc10a3f26957b330c57a4b0c3ff8`，parents `cc5f9a30652be29cffee9acc7e14d5dc5daaf04c` / `a776a97cd5699f6324582ae57245542f80576a6c`，tree `9f044e4233edc90fd2b3169442ea13e5d1951780`，main CI `37735554354` 成功。official 四脚本及183文件投影、source-lock/build/installed validators、drift/reapply 支撑 EVD-052；CLI/core `.3` 与 Guru `.3` 轴不变，不冒充软件发布。

`ARCH-INT-038`（#382 reviewed candidate）：root package/caller/schema/workflow/spec 经 canonical marketplace/preset 和 installed/shared/Claude/Codex/Cursor 同步；候选 registry36/163/109，声明业务 workflow34/157。一个 Fork 0.7.0-castbox.3 clean published-base marketplace init + 显式本地 candidate projection/preset/update/reapply 已执行；不冒充未发布候选的远端安装。官方扩展面与软件四轴未改变；业务原生接续和完整多平台矩阵未验证。

`ARCH-INT-039`（#383 reviewed）：新增共同 spec 通过原 MANAGED_SPEC_PATHS 进入官方 marketplace/preset 管理；canonical/shared/dogfood/Claude/Codex/Cursor 合同和受管 bytes/modes 同步。一个 owner fixture 上 22 declared platforms 实际 apply/reapply 与 original native wrappers 已定向验证，具体结果见唯一 Test；fixture 缺官方版本标记，不冒充实际完整 init/update。registry36/163/109、business34/157 和软件四轴不变，candidate 远端安装、业务生产效果及完整 Release matrix 未验证。

`ARCH-INT-040`（#468 reviewed）：canonical workflow、activation 2.0 schema/interface/runtime 与原 Check/continuation consumer 经 marketplace/preset、shared/dogfood/Claude/Codex/Cursor 同步；registry36/164/109、business34/158。一个 clean 本地 preset fixture 的实际 Planning→activate→revised Planning→resume→identity-only recover 与 reapply/drift/bytes/modes 已定向验证；具体层次见[唯一 Test](../../requirements-design-test-contributions/468-direct-source-replanning-compatibility/test.md)。不冒充官方远端 init/update、native cognition、Backend 效果或完整 Release matrix，软件版本轴不变。

`ARCH-INT-041`（#453 reviewed）：current runtime、两个 shared schema、36 packages/109 commands 及受控 callers 经原完整 preset 与 shared/dogfood/Claude/Codex/Cursor 同步；public I/O/exit inventory 不变。一个 Codex clean 和完整 predecessor a080da3 的 apply/reapply migration、两套实际 Wording positive/blocked wrapper、当前 projection/drift 已执行；[唯一 Test](../../requirements-design-test-contributions/453-formal-skill-exit-boundary/test.md)拥有结果与边界。其它版本/native hosts、完整官方 init/update、Release matrix 与生产升级未验证。

`ARCH-INT-042`（#250 reviewed）：current Intake schemas、Interface 1.8、registry/manifest、canonical workflow/spec 与 shared/dogfood/Claude/Codex/Cursor 经原 marketplace/preset 同步；registry36/164/109、business34/158 不变。一个代表性临时项目的 clean 与 existing update/reapply、正式 profile/qualifier/relay wrappers、原生来源到当前 Planning、实际 compact 和 no-change resume 已定向验证，首次失败保留于[唯一 Test](../../requirements-design-test-contributions/250-phase0-intake-owner/test.md)。Guru 不 patch/delete upstream brainstorm 或入口，旧 current input 按显式迁移 fresh re-entry，无 dual reader。其它 hosts、真实 external GitHub mutation、候选远端安装、业务安装/部署与完整 Upgrade/Release matrix 未验证；软件四轴不变。

`ARCH-INT-043`（#521 reviewed）：canonical workflow、selector/execution/create 合同、C6 最小 primary 前置及原 Review mode schema 经现有 marketplace/preset 与 shared/dogfood/Claude/Codex/Cursor 投影同步。registry36/164/109、business34/158 与软件四轴不变。一个 Codex local-candidate clean/current-update/reapply、current drift 和真实 persistent native caller已定向验证；旧 current-checkout task-free 在 current contracts 直接退出，没有双模式 fallback。Guru 未修改 upstream start/continue/extractor/hooks；实际 upstream bytes 与模型接续分别证明。实际结果、首次失败和层次由[唯一 Test](../../requirements-design-test-contributions/521-checkout-isolation/test.md)拥有；不推定远端 immutable 发布、业务 #120 采用、完整矩阵或旧 primary Task 逐例迁移完成。

`ARCH-INT-044`：Author package、目的专属Architecture planning3.0、原Clarify内容职责、Approval及Discovery合同由canonical marketplace/preset投影至shared/dogfood/声明平台。当前Task/Delivery scope采用scope_ready2.0两次承接，Task根PRD只由scope-only Author写，accept_scope只由原Clarify acceptance执行；旧#292 private4/scope_ready1、旧profile和status consumer不作为current fallback。原两目的评估、qualifier Author input、最小projection和各owner保持；旧planning2.0无purpose入口退出，中断调用fresh原owner重入，非Planning采用当前6.0/Delivery4.0，pinned历史validation assets保留。完整matching切换和在途恢复见[MIGRATION-657](../../../trellis/presets/guru-team/MIGRATION-657.md)。live registry/Interface定义inventory；[#292 Test](../../requirements-design-test-contributions/292-unique-planning-author/test.md)保留原结果，#657当时actual source/installed/Agent及未验证层只见[#657 Test](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/test.md)。知识晋升和源码一致不证明旧业务安装、远端发布或完整Upgrade/Release矩阵。 #850直接退出独立Wording及专属scanner/receipt，当前后继版本与受控consumer按MIGRATION-850成套切换，不覆盖已发布schema path/id。显式Issue/draft及Markdown全文各由原Clarify/review-change有界只读承接；旧固定provider已开始操作先原对象恢复再匹配更新。原#292/#657 Test只保各自历史观察；本批生产wrapper、真实Agent、managed更新/退役和未验证层由本Task配对Test记录，不从源码或历史结果推定安装采用或Release。 本次整合状态为 `integrated_pending_review`；窄替代决定见 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)。

`ARCH-INT-045`（#530）：additive committed_reentry profile、runtime/schema/commands/eval/直接 consumer 合同经 canonical marketplace/preset 同步到 shared/dogfood/Claude/Codex/Cursor；原 dirty 与 compatibility invocation 保持，三个参数 shape 互斥。旧安装采用完整匹配 preset 后才调用新 profile，无 dual reader 或 upstream patch。定向 source/实际 installed 公开链、一个 clean preset/reapply、mode/parity/drift/sidecar 的实际层次由[唯一Test](../../requirements-design-test-contributions/530-clean-committed-reentry/test.md)持有；官方 init/update/upgrade、backend #444、远端 marketplace 和完整 Release matrix 未验证，软件四轴不变。

`ARCH-INT-046`（#531、#752）：canonical workflow/Skill/registry、independent Delivery I/O/projection、installer managed spec 和 shared/Claude/Codex/Cursor 入口成套演进；22 平台声明由原 descriptor 管理，不覆盖 provider bundled 参考。matching Plan2 对同一 common-dir 的全部 eligible registered workspaces 保持完整 inventory，按原 binding 和 live checkout 选择唯一 authority；current-schema defer peer 经公共 V2 parser 与 authority 完整 parsed record 等价校验，保留原 bytes/modes 和业务元数据，不进入额外 lifecycle、session selection、Delivery 或 Guru private-owner conversion。source candidate、实际 installed 采用、同冻结计划 resume 和 rollback 分别提供证据；源码/CI 或同版本号不代替完整匹配 CLI/Core build 与目标 own installed runtime。旧冻结计划和 checkpoint 使用原 package pair 与原 anchors，不换包续跑。#531 当时的 matching mixed 候选已通过代表 clean 安装、受控 dogfood、installed owner 公开链、native context/continuation、reapply/drift 及旧形态副本接续，首次失败与结果见[原唯一 Test](../../requirements-design-test-contributions/531-task-delivery-lifecycle/test.md)。该历史观察中的主 148 注册根保留完整 legacy 安装、业务原树及旧样本只读，未执行正式 source-lock/release、远端 immutable marketplace、原业务恢复或完整 Release 矩阵。本轮 current-schema peer 的匹配 source、代表性多 workspace installed、恢复/回滚和未验证范围由[#752 唯一 Test](../../requirements-design-test-contributions/752-current-task-worktree-copies/test.md)拥有；新观察不改写 #531 截止点。旧 active/archived 公共数据仍归上游 Plan2，私有发布/收尾事实仍归原 Guru owner。

`ARCH-INT-047`（#547）：retain_open 由 matching Closure/Finish、输入/snapshot schema 及原 marketplace/preset 声明平台投影成套采用，不能把新 action 交给旧 consumer。受控新候选的 installed public chain、reapply/drift/sidecar 结果仅由[唯一 Test](../../requirements-design-test-contributions/547-retain-source-open/test.md)拥有；当前 app 完整旧安装与原 CMS 采用/恢复保持未验证，官方远端 init、真实 upgrade 与完整 Release matrix 分列边界。无新 fallback、安装 writer 或软件轴变化。

`ARCH-INT-048`（#548，#657 current承接）：created生产者/consumer、Discovery/Review/verifier和scope managed spec经完整matching workflow/preset/packages成套采用；公共created wire和初始Creation validator保持，consumer按真实public phase进入原continuation而非无条件初始Author。旧完整安装沿原tools/upgrade owner切换，已发生副作用由原producer恢复，不复制原机private runtime，不补造current pass。plain apply遇旧数据preflight如实报告拒绝，tools-only投影与代表clean安装证据分开，不能批量迁移无关archive或手写.version绕过。managed hashes、用户内容、mode和sidecar按原机制处理。[#548 Test](../../requirements-design-test-contributions/548-creation-recovery/test.md)保留其历史对象，当前实际结果仅由[#657 Test](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/test.md)记录；原业务、全平台Agent、Release仍独立。

`ARCH-INT-049`（#557）：manual recovery profile、显式 query2、原 Completion 合同与 workflow/preset/声明平台成套采用，最低组合与 query1 消费者退出见[贡献](../contributions/557-manual-merged-delivery-recovery.md)及 canonical MIGRATION-557；[唯一 Test](../../requirements-design-test-contributions/557-manual-merged-delivery-recovery/test.md)区分 matching installed 与旧完整 source carrier。没有软件轴或旧业务安装切换。

`ARCH-INT-050`（#566）：完整 source-loaded maintenance 与 matching CLI/Core 配对；checkout-local pointer 隔离 primary/linked，声明平台与受控 dogfood 成套验证。正式 source lock 保持，旧运行图采用独立。 责任见[贡献](../contributions/566-single-checkout-upgrade.md)与 ADR-027，实际结果和边界见[唯一 Test](../../requirements-design-test-contributions/566-single-checkout-upgrade/test.md)。不表示正式依赖/业务采用、软件发布或 Task Closure。

`ARCH-INT-051`（#567）：canonical workflow/Skills/runtime/schema/eval/preset 的固定候选与阶段适用性同步演进，正常在途采用按 [MIGRATION-567](../../../trellis/presets/guru-team/MIGRATION-567.md)成套切换。ARCH-INT-013/045 的旧默认 base-advance/祖先与全链重跑片段由本条和 ADR-028 替代；原 ordinary/resolved/committed/continuity 与同操作恢复仍由原 owner 承担。旧 Merge gate 和 Finish transaction 只在各自 bounded recovery 中先验证旧格式，再由原 owner 转为当前私有请求；不保留默认 guard 或通用 dual reader。完整 source+matching installed、shared/Claude/Codex/Cursor 与自身 reapply/drift 的实际层次由[唯一 Test](../../requirements-design-test-contributions/567-fixed-development-baseline/test.md)单写。作者 checkout 的完整旧 graph 保留，工具/旧数据采用归 #566；不由受控样本推断真实业务安装、远端 marketplace、live GitHub 策略或完整 Release 矩阵通过。

`ARCH-INT-052`（#569）：原query1/2输入保持，current result3.0与受控consumer按[MIGRATION-569](../../../trellis/presets/guru-team/MIGRATION-569.md)成套演进，旧result1/2仅历史validation assets，无runtime fallback。canonical/shared/声明平台经完整matching preset采用；作者完整旧carrier保留。代表性官方clean init、installed公开链及reapply/drift结果与外部/业务/Release边界只由[唯一Test](../../requirements-design-test-contributions/569-fixed-cutoff-history-query/test.md)承接。

`ARCH-INT-053`（#578）：三 canonical owner contracts、直接冲突派发文案与现有 quality-guidelines 共同按 [MIGRATION-578](../../../trellis/presets/guru-team/MIGRATION-578.md)完整 matching preset 采用；活跃旧 Task 保留原完整安装。当前合法 Delivery installed wrapper 仅证明本地公开绑定，Release/Upgrade矩阵、source-lock精确安装、remote marketplace和业务采用仍以[唯一 Test](../../requirements-design-test-contributions/578-cross-owner-validation-facts/test.md)边界为准。

`ARCH-INT-054`（#599）：现有 managed-spec 映射将唯一清晰写作正文安装到 `.trellis/spec/workflow/clear-technical-writing.md`。有界 AGENTS、canonical workflow 的 Phase Index/continuation、公共 Guru Skills 及 22 个声明平台的 Guru finish 入口引用该正文；不修改官方 `trellis-*` 资产。已有安装通过匹配 workflow 更新和完整 preset reapply 采用，原用户区块与 `.new`/`.bak` 冲突机制保持。实际 Codex 加载、恢复、独立 child 及缺失后恢复与安装投影分别由[唯一 Test](../../requirements-design-test-contributions/599-clear-technical-writing/test.md)记录；不推定其他平台行为、业务安装或完整 Upgrade/Release 矩阵通过。

`ARCH-INT-055`（#589 D7）：source lock、current manifest/ownership、安装能力诊断与原完整安装/升级目标断言成套采用 Fork `.4` 公开 `GitCandidateContent`；稳定 `.3` 发布及其历史来源不变，不保留摘要双路 fallback。canonical source 与代表 candidate 安装仅证明本 slice 准备；本 Task 和代表 installed 的正式完整采用、native/live 受影响链及最终盘点仍由原后继负责。实际来源、定向验证与 Release/业务边界由[唯一 Test](../../requirements-design-test-contributions/589-git-object-performance/test.md)拥有，不由知识晋升推定已升级。

`ARCH-INT-056`：Architecture非Planning5.0/Delivery3.0、RDT impact/promotion2.0、Check private6.0及直接consumer随matching workflow/preset成套切换。Planning3.0/Delivery1.0与bootstrap/repair保持。candidate_ready和candidate_checked有独立最小DTO及唯一router；实际final_integration后由implementation重建candidate/begin_check，最终门禁只消费真实after。旧runtime入口退出，历史schema/Git保留原义，无长期双parser或第二current。canonical/声明平台/dogfood沿原安装与sidecar机制；旧完整安装固定或原owner成套维护，同key三类恢复与partial/output-loss见[MIGRATION-638](../../../trellis/presets/guru-team/MIGRATION-638.md)。实际source/installed/Agent/remote与未验证边界仅由[#638 Test](../../requirements-design-test-contributions/638-shared-current-promotion/test.md)拥有，不证明Release或业务采用。

`ARCH-INT-057`（#577）：maintenance transport 在原 API1.0 基础能力之上接受 additive `task_resume` 并转发公开 `prepareArchivedTaskResume`，归档 profile 写前核实实际能力。actual pair digest、source_locked 的正式 lock/build/mode 与完整匹配 source 保持；本增量不 repin。Identity/Bind 复用目标 installed 公共模块，canonical Skill/runtime/workflow/spec 经原 preset 成套投影。原 upgrade owner 对 receipt 明确记录 dirty 的真实 source commit 只保留逐路径候选资格；clean metadata mismatch、缺对象、未知 preimage 和原 bytes 检查均不放宽。受控 `local_candidate`、正式依赖采用、业务安装和 Release 矩阵分别报告；实际 reapply/drift/sidecar、代表性旧安装和未验证边界由 [唯一 Test](../../requirements-design-test-contributions/577-manual-archive-resume/test.md) 单写，不以知识晋升补齐。责任与迁移读 [贡献](../contributions/577-manual-archive-resume.md)、ADR-027 和 [MIGRATION-577](../../../trellis/presets/guru-team/MIGRATION-577.md)。

`ARCH-INT-058`（#154）：四类正文资产与嵌套过程示例沿既有 recursive preset 分发到 installed Author package 和声明平台；入口引用同一正文，不复制语言规范或模板规则。已有安装通过匹配 workflow/preset 采用并处理正常冲突；上游 seed/generator/hook/official agents 不变。代表性实际 Codex 写作、平台投影、reapply/drift、用户内容及安装边界分别由 [唯一 Test](../../requirements-design-test-contributions/154-planning-body-contract/test.md) 记录；不推定其他平台实际行为、软件发布或完整矩阵通过。

`ARCH-INT-059`（#153）：共同正文、三个过程示例及四个既有入口沿原 recursive package/preset 分发至完整 installed 和声明平台投影。跨 package 引用指向同一 Clarify 正文及原 Author 来源规则，不复制内容或语言 authority，不改变 public I/O、scanner、mutation executor、freshness 或恢复协议。现有项目完整采用 matching preset/packages 后沿原 reapply、用户内容与 sidecar 机制验证；源码变化不证明旧安装采用。代表 Codex 实际写作/创建/修订及定向分发、目标安装分别由 [唯一 Test](../../requirements-design-test-contributions/153-issue-content-ssot/test.md) 记录；不推定其他平台实际行为、正式 source-lock、软件发布或完整矩阵通过。

`ARCH-INT-060`（#630）：canonical runtime、installer、原source lock与声明平台经完整matching preset分发；本项目具体Fork来源及精确CLI/Core配对由canonical source lock单写，实际build与目标采用分别验证；`7f050fa11ddd8569e5db4f728ea1b745b7500a98` 是#630当时采用的CLI/Core `.5`配对并替代ARCH-INT-055固定`.4`选择的历史来源，原`.4`结果保留。Guru文本属性从实际inventory派生，精确EOL恢复后仍原raw validation；unknown编辑和sidecars按原合同处理，不覆盖上游`trellis-*`。新进程update/maintain、同provider preview/force、同recovery_ref recover/resume后再Guru reapply及真实入口是集成验收。三系统脚本/安装、Windows实际Codex、source/dogfood/projection、软件Release分层记录，不互相替代；#630当时的实际结果唯一见[#630 Test](../../requirements-design-test-contributions/630-native-compatibility/test.md)；#687当前固定来源采用与installed停止回归结果唯一见[#687 Test](../../requirements-design-test-contributions/687-adopt-castbox6/test.md)。

`ARCH-INT-061`（#636）：TaskCommit早期输入/输出与局部candidate/receipt、Publication Draft/Ready事务、BranchReview早期分析profile及workflow唯一consumer按 [MIGRATION-636](../../../trellis/presets/guru-team/MIGRATION-636.md)成套直接演进。旧完整安装固定；原owners一次性恢复/迁移同key/PR、实际已执行动作和真实gate义务，不从旧意图制造pass，不保留runtime双读。canonical workflow、完整preset/packages/runtime/schema、声明平台和dogfood同步；workflow与preset分别按各自正式支持面应用并保留用户修改/sidecar语义。local matching、真实远端反馈、业务采用与Release矩阵分层报告，实际结果只见 [#636 Test](../../requirements-design-test-contributions/636-early-draft-pr/test.md)。

`ARCH-INT-062`（#637）：唯一共享候选合同、七原 packages、workflow/continuation、22 个受控平台入口与 managed specs 经原 marketplace/preset 成套分发。[MIGRATION-637](../../../trellis/presets/guru-team/MIGRATION-637.md)显式替代无因新 reviewer/相同完整重审，并保留 fresh_final_review wire 的当前最终覆盖含义。旧完整安装固定，或原维护 owner 先恢复实际未完事务，再 matching 切换、同 key 由原阶段判断；source 编辑或验证位置安装不热迁移开发 Task，不读取或重建其它 owner 私有状态。原用户内容/sidecar、mode、reapply/drift 和正式结果绑定保持。#637 的实际 installed/Agent/GitHub/#636 组合及未验证边界唯一见 [#637 Test](../../requirements-design-test-contributions/637-candidate-review-reuse/test.md)；#638 当前组合结果与边界见 [#638 Test](../../requirements-design-test-contributions/638-shared-current-promotion/test.md)。这些结果不推定业务采用、生产、全平台 Agent 或完整 Release 矩阵通过。


## 跨环境恢复的匹配分发

`ARCH-INT-063`：正式 schema1 archive reactivation 通过已选完整 Fork 的公开 `inspectFormalArchiveReactivation`、`prepareFormalArchiveReactivation` 及同一维护 executor 消费；Guru transport 只做方法/capability 核验和薄适配。`maintenance_api:1.0` 及普通 conversion、manual resume 保代合同不改义；写前核实际 formal capability，不因相同 CLI/Core 版本推定支持。公共数据/native reader 由 Trellis 官方工具 owner 更新，Guru preset 不补丁接管官方脚本。

唯一框架来源继续是 canonical `trellis-source.json`，installed source 文件只是其投影；历史规划的精确来源不被后续修复 commit 重写。来源采用核准确 merge/parents/tree、成功 main CI、同源 Core→CLI build、build-origin 与实际 capability。它不证明目标已安装或 Guru native 消费成功。正式依赖采用、local matching candidate、目标安装和软件 Release 分层报告。

Reactivate 新 shared-archive aggregate/schema、Publish 两个 remote recovery profiles、Closure 共享结果 profile、独立 payload schema、commands/interfaces/typed consumers、workflow 与声明平台必须成套切换，迁移合同为 [MIGRATION-635](../../../trellis/presets/guru-team/MIGRATION-635.md)。新输入保持闭合；旧 bare-key/seal Reactivate 路径不静默改义。普通 local Publish/Closure 与原 manual archive_resume 保留自身合同，旧完整安装可固定原 source，或由原维护 owner完成 matching 切换。同 key 恢复不从 private 状态补造 gate、Delivery 或授权。

source/dogfood 原 tools-only owner 在保留全部 Task/session 下投影工具；按 AGENTS 实际调用 plain apply 并如实报告旧数据 preflight 拒绝，不能称为 reapply 成功。完整 preset/apply/reapply 在唯一受支持代表安装 profile 证明，不迁移无关旧 archive、绕过 preflight 或强写 `.version`。用户内容、官方 hashes、mode、`.new`/`.bak` 仍按原安装合同处理；同一 candidate 的 Guru 与 Trellis 投影分别检查。原 Task 有后续合法工作时，回退不能覆盖它。

实际 source/package、installed/native、Agent、受控 provider、真实 GitHub、资源隔离及未验证边界仅由 [#635 Test](../../requirements-design-test-contributions/635-portable-lifecycle/test.md)记录。独立 common-dir 原生两条再次 Finish、活动 ref、Open Draft/Ready、MERGED、Closure、资源/双 Task 和旧样本是本 Task 的行为范围；不从 unit、SDK inspect、代码投影或知识晋升推定其通过。普通安装最多一个代表 profile，完整 Upgrade/Release 多平台矩阵仍归专门 owner。

`ARCH-INT-064`（#795 reviewed source）：Discovery current profile/schema/example、owner-result 结构诊断顺序与恢复说明沿 canonical `trellis/skills/guru-team/packages/guru-discover-change-context/`、`trellis/presets/guru-team/spec/workflow/` 和原 preset 投影到 shared/dogfood/声明平台。pre_task 4.0、context_request 2.0、Git-object owner-result 4.0 与 context_ready 5.0 作为当前组合；同步来源 owner-result 3.0 保留原合法资产和 consumer。旧示例不删除，但当前 Interface 的 example/schema/id 必须指向相互匹配的版本。

安装 owner 同步受影响的 `.trellis/guru-team/**`、Agent 平台副本和 managed spec；不手改受管副本，不覆盖用户修改或悬空 sidecar。定向 package、distribution、dogfood drift 与 sidecar 结果分别判断；本单元不证明完整多平台 Throwaway、Upgrade/Release 或业务采用。


## Phase 2 recorder 输入退出的匹配分发

原 Check package 的 Recorder Authoring、最小语义示例、完整结果用途、原命令和受控调用按 [MIGRATION-710](../../../trellis/presets/guru-team/MIGRATION-710.md)成套采用。新安装只使用既有语义 authoring 作为正常 record 输入，保留完整 6.0 输出、checker/public invocation 合法消费与原 stale 恢复；旧完整安装未成套采用前保持原合同，不单 patch recorder，不重算旧结果制造新审查。

canonical 仍经原 preset/工具 owner 投影 dogfood、installed 和声明平台；当前 Task/session、用户定制、mode、hash 与 sidecar 由原机制保护。不因普通 apply 的历史数据前置而迁移无关 Task。目标实际采用、定向 reapply/drift 与一个必要代表 clean 安装分别验证，不扩完整 Upgrade/Release 矩阵。local_candidate 的正式 source-lock 未验证必须在原结果保留，不能从版本相同推定通过。

#710 的原 native 适配器沿同一 fixture 消费实际前序公开输出，原 mandatory 语义 owner 亲自完成前置；候选与最终 Check 各保留首次输入、实际命令和结果承接。预期出口只在模型输入外比较，装配失败与修订后新案例分开，不以静态投影或消费者单测代替首次行为。实际结果唯一见 [#710 Test](../../requirements-design-test-contributions/710-phase2-recorder-authoring/test.md)；#713仍亲自执行其完整链中的当前 Check，不消费本项旧出口作为新候选门禁。


## 公开执行资料与原生产能力

Guru业务Agent通过正式安装的workflow、Skill及其引用正文、Interface、命令help、profile schema/authoring示例和实际命令结果执行。Skill独占step-local调用合同，workflow只拥有全局顺序、mandatory invocation和typed exit consumer。当前profile、历史支持入口和实际输入载体必须明确，完整结果不能冒充正常authoring输入。

原implementation owner选择内容范围、固定development baseline和paths。原delivery_projection执行器在Git checkout、C4与当前pull_request Delivery前置下，公开构造既有Git Candidate所需的确定性事实，复用同Delivery固定B优先、实际前序交付与既有内容算法；原Delivery operation继续执行begin-check/rework。公开构造不新增scope/pass/route判断、持久状态或第二算法，不要求业务Agent导入Guru私有实现。上游既有git_free Candidate内容引用入口与其consumer保持原边界，不因桥接增加无Git Delivery支持。

AI作者语义内容；原producer的公共身份原样承接；recorder计算其私有字段。Phase2语义authoring、完整6.0结果consumer与两类内容token按MIGRATION-710保持边界。完整exit/stdout/stderr先捕获，再按原合同消费receipt.result、checker receipt和唯一typed exit；运输或checker成功不能替代正式阶段结果。普通输入/stale回具体原合同与恢复入口，内部故障保留已确认范围交原维护owner。

eval只在其声明边界建立合法历史前提或隔离环境、外部替身、路径映射、运输和观测。当前native语义前提由Agent实际产生；正常必需导航和事实能力来自生产owner，不能由adapter补充隐藏调用知识或私有身份。native验证范围由当前accepted scope规定；实际执行的案例在模型外比较预期出口，取消项不产生通过结论。源码诊断和修订后新run不改写原失败。

canonical package/runtime/workflow/preset和声明平台沿完整matching安装与原tools owner成套采用。用户内容、Task/session、sidecar、mode、reapply和drift保持原合同；源修改不证明目标已采用。旧完整安装保持原合同或由原owner成套切换，不新增长期双parser。实际安装、Agent行为、受控外部provider、真实发布/部署及Release矩阵分别报告，不互相推定。

C4 的原 discovery 在 `already_established` 时，将原 resolver 的 TaskId、generation、binding_revision 作为最小 `result.binding_ref` 交给 Closure；未建立时不提供引用。typed `binding_established`、建立/ownership/recovery与原存储保持。该读投影不形成第二 binding authority。

Check AI区分范围内规划修复与真实scope变化，保留完整6.0结果中的真实scope_decisions。`planning_stale` 的 `planning_route=reapprove_plan` 分支携带具体 `revision_actions`，proposal_refs为空；current_scope记录本身不产生新需求选择。原workflow只薄投影task_ref、DeliveryKey及actions到原Author的 `delivery_approval_revision`。真实scope变化保留对应proposal_refs并交原Clarify，不能为了进入Author而删除真实变化或制造动作。原Check在rework/record_gate前验证完整输出，普通装配错误不先改变阶段。

首次planning_stale由原recorder从明确的原公共Check输入及当时的Delivery/Planning事实，派生原key、scope_ref、plan_ref、Planning result id、candidate及三份规划evidence的最小rollback_binding。该字段只保存在既有Check私有6.0结果，直接consumer只有同owner已回退恢复profile；不进入后继handoff。正常11字段语义authoring及其他结果用途保持，普通通过结果不增加恢复绑定。binding随原结果的正常后继record替换或原owner退休，不产生第二checkpoint、跨阶段账本、授权记录或全链digest。

原Check的已回退恢复在当前AI判断之后，核对原input/result、原绑定及当前同Task/generation/Delivery与C4。它核scope_ref/accepted_scope、plan_ref、三规划字节、candidate的固定B/HEAD/内容/paths，并要求当前仍在planning且Planning、Check、full_review、readiness结果已清。恢复不经过要求当前Planning pass的普通Check前置，只验证并投影原交接，不再次rework、写pass或覆盖candidate与业务改动。需纠正交接时，原Check保留旧6.0字节并重新判断分类、动作及路线；新结果仍受同次绑定约束。普通recorder的dry-run只生成新结果，不覆盖原结果；它不能以已清Planning的普通校验代替恢复校验。身份、范围、计划或内容真实变化时返回受影响原owner，不将任意planning对象视为原次回退。

旧无rollback_binding的6.0结果只在原Check声明的恢复输入中转换。原owner从实际仍持有的原公共query，或由原公共parser读取精确Git Task对象取得同key的原Planning/candidate事实，核原Planning result id后提取原绑定。不能用当前scope/plan补造原事实，也不读取旧Activation私有checkpoint。来源不足时保留具体blocked和原Planning/Clarify重新判断路线；历史Planning只作原事实，不要求当前已清结果槽恢复pass。旧非空refs交给Author的不可执行路径退出，旧结果不直接交新consumer。职责、取舍、代价及重审条件见 [ADR-CHECK-PLANNING-RECOVERY](../adr/check-planning-recovery.md)。

修复前现场使用目标checkout之外的完整matching Guru provider，保留目标原HEAD、candidate、规划、tracked工具及业务字节。provider提供完整workflow/router、Check package、consumer合同和managed runtime；原owner从其公开Check wrapper使用既有 `--root <目标checkout>` 调用恢复。launcher在provider根选择runtime，Check的root明确目标；公开命令元数据和help声明该参数及目标兼容前置。目标自己的Task schema2、Delivery API1.0、C4和真实选择继续拥有身份与状态。目标缺兼容公共API、身份/选择不符或原来源缺失时保留原诊断停止，不加载provider私有Task实现作fallback。

先由原Check恢复未变目标，再由完整provider所提供的原Author/Clarify consumer承接实际输出并进入当前重规划。确定不再复用旧结果后，才由原tools owner按另行审查的写集成套采用目标工具；恢复本身不安装或更新目标。先原地更新tracked工具会改变旧结果覆盖的内容和candidate，此时由受影响原owner判断真实变化，不能补旧token、忽略工具差额或放宽内容校验继续旧恢复。后续implementation从真实after构造新candidate并重新Check。该顺序只复用既有wrapper/root与目标公共API，不新增身份环境覆盖、备用runtime、远程执行服务、恢复状态或账本。

legacy finalize 的精确 REVIEW envelope由原 package公开；原 observe receipt 的 `result.result` 供 observations。原 owner在任何 target-native/next-owner重执行前诊断缺必需字段，保留既有profile区别、成功额外字段、两层receipt和原观察/route/identity比较。Planning freshness与qualification file-set token的公开配方分别说明各自原算法，不提供当前语义答案或互换身份。

上述公开能力仍按 [MIGRATION-713](../../../trellis/presets/guru-team/MIGRATION-713.md)与完整匹配安装采用。Check规划交接与已回退恢复的差额按 [MIGRATION-775](../../../trellis/presets/guru-team/MIGRATION-775.md)成套切换Check package、workflow/router、consumer schema和Author来源说明；旧完整安装保持原合同或由原owner切换。原recovery identity与已完成transition保留，不单更新producer后交旧consumer，不保留长期历史parser或第二执行链。原#710/#713观察和其他独立能力的迁移含义不改写。当前Task的实际source、installed、consumer、恢复行为及未验证边界由原测试与正式结果记录；本单元不推定其通过。

公共 JSON 参数在原 public entry 边界解析，已解析对象薄传原 schema、plan 和执行流程。Publication 不复用私有 Task/transaction 文件读取来解释 CLI JSON，也不为选择 profile 重复消费 stdin。原 private file reader、语义 Gate、确认边界、事务、输出及恢复保持。六个 legacy intermediate 的声明载体由既有公共 reader 承接；Publish/Merge/Finish 恢复固定 B 的 inline/file/stdin 承诺，Approval/Check/Branch Review 明确本次 additive 表示收敛，保留原文件优先、相对路径、symlink 文件和 stdin 成功域。其它 owner-private plan/recovery 读取不随之扩大。

Discovery 执行 AI 先核 Sync transition 与公开 Git 事实，原 record/check observer 随后重读并派生其私有观察，不增加独立 observer API。无 Issue 的本地文本 draft 可以按公开正向例自行捕获来源；其它合法 capture 与实际 producer identity 保持，不建立唯一新摘要算法。这些当前说明和载体适配沿 MIGRATION-713 成套采用，不把模型额外提示、临时文件或测试专属答案变成生产入口。

## #986 受管正负向规范与按需短参考分发一致性（关联 `ARCH-INT-039` / `ARCH-INT-054` / `ARCH-INT-058` / `ARCH-INT-059`）

本节（含第 1 代 Delivery D2 后继保义收敛）由原 Architecture owner 在 #986 `final_integration` 整合并读回（状态 `integrated_pending_review`，隔离贡献见 [986-design-iron-laws.md](../contributions/986-design-iron-laws.md) 与 [986-design-iron-laws-gen1.md](../contributions/986-design-iron-laws-gen1.md)）：

- `clean-design-and-anti-defensive-policy.md` 与 `quality-guidelines-historical.md` 在 `preset_managed_inventory.py`（由 `apply_guru_team_trellis_preset.py` 加载并原名导出，主文件行数收敛至 `2,777 <= 3,000`）的 `MANAGED_SPEC_PATHS` 中追加于 `[0]`（`clear-technical-writing.md`）之后，纳入受管资产哈希、reapply、`.new` 用户本地修改保护与漂移校验。
- Skill 包内新增的独立短参考 `guru-maintain-architecture-baseline/references/adopted-mechanism-review.md` 及各包按需历史参考 `references/historical-migrations.md` 经 `skill_file_projection.py` 递归分发至 `.trellis/guru-team/skills/packages/` 与所选平台发现根，跨包相对链接与稳定锚点（`#qualification-applicability`、`#adopted-mechanism-review`、`#test-and-validation-value`）在 canonical、dogfood 与声明平台投影中一致可达；其中 `test_review_sufficiency_distribution.py` 覆盖 `claude`/`codex`/`cursor` 三平台投影加项目共享 `.trellis/spec/workflow/` 受管规范哈希/reapply/`.new` 保护，`test_issue_content_distribution.py` 与 `test_planning_body_distribution.py` 覆盖 22 个声明平台真实 writer/reapply，本工作树 `guru-upgrade-tools`（`local_candidate`）同步 4 默认平台（`antigravity`/`claude`/`codex`/`cursor`）；实际观察与未验证边界唯一见 [#986 Test（第 0 代）](../../requirements-design-test-contributions/986-design-iron-laws/test.md) 与 [#986 Test（第 1 代）](../../requirements-design-test-contributions/986-design-iron-laws-gen1/test.md)。
