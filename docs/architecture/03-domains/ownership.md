# DOMAIN Ownership

**核心职责单写与反防御归属原则（置顶不变量）**：每个领域语义判断由唯一既有 Skill owner 在其原门禁内独立承担，跨技术栈清洁设计与反防御四层边界由 canonical `clean-design-and-anti-defensive-policy.md` 单写并由需求、规划、架构评估、规划审批、Phase 2 实现与工程自检、Phase 3.5 Branch Review 和 Task-free 各原 owner 在首尾热区与阶段限定终检内直接执行（不新增机械关键词扫描器、评分器、资格台账或额外审批链）；确定性脚本与静态清单模块只承担执行、结构校验与资产列举。

| Identity | Domain | Authority |
| --- | --- | --- |
| `ARCH-DOM-001` | workflow lifecycle | global workflow + live registry active step-local Skill interfaces（当前 41 个 active packages；历史 23 包快照见 `system.md` `ARCH-CUR-001`） |
| `ARCH-DOM-002` | task/workspace/history | task scripts、workspace creator、finalizer、merge owner |
| `ARCH-DOM-003` | semantic governance | planning/check/review/publication/SSOT Skills |
| `ARCH-DOM-004` | deterministic runtime | canonical shared runtime 与 package runtime |
| `ARCH-DOM-005` | distribution | marketplace workflow、preset installer、overlay、manifest |
| `ARCH-DOM-006` | repository knowledge | RDT authority、Architecture authority、minimal spec projection |
| `ARCH-DOM-007` | compatibility harness | #260 live-derived matrix 与 A/B fixture；只证明 task-local lifecycle/provider/archive/recovery/reachability，不成为 #248 Acceptance 或 #252 cleanup public owner |
| `ARCH-DOM-008` | architecture lifecycle governance | `guru-maintain-architecture-baseline` 拥有 impact/path/check/review/promotion 语义；项目 Architecture Baseline/change contract 拥有 decision、GAP、owner、concern 与具体 check semantics；global workflow 只拥有 stage order 和唯一 router |
| `ARCH-DOM-009` | Finalizer provenance | `guru-finalize-task` 拥有 source/target binding、两棵临时 checkout 与 metadata-tail producer；installer 独占 manifest source provenance；`guru-verify-extension-installation` 独占 standalone failure evidence；不存在 shared resolver、跨 lifecycle 调用或第二 writer |
| `ARCH-DOM-010` | repository release orchestration | 仓库私有 `release-guru-trellis-version` 只拥有正式发布两阶段编排、fresh authority/candidate 分类与独立动作边界。准备 Task 的整体范围和来源→采用分配归原 Clarify/Author；D1 完整来源真实 delivered 后，原 Completion 判断剩余实施，原 Creation 建立 D2，原 tools 执行 source_locked；每个 Delivery 都经原完整质量与交付链。Completion、Closure no_mutation、Finish/归档、Cleanup 及 Stage2 的 tag/smoke/Release/本地收敛/最终 Issue closure 各归原 owner，不由一个来源提交或单 slice 合并替代 |
| `ARCH-DOM-011` | solution mechanism qualification | `guru-qualify-solution-mechanism` 独占机制资格；normal-scenario owner、caller severity/route 与 deterministic runtime 不复制该判断 |
| `ARCH-DOM-012` | archived-task recovery | Merge 独占 task-work finding 分类；`guru-restore-archived-task` 独占原身份本地恢复；Phase 2 与后续 gates fresh 重跑 |
| `ARCH-DOM-013` | public wrapper and closeout transaction | 每个 Skill 的原 command 独占 Happy/compatibility mode；Interface 独占 public wrapper path；preset/validator/matrix/eval 只消费 Interface，shared scripts 不承接 package-private facade |
| `ARCH-DOM-014` | post-review base continuity | Reconcile 独占 compatible base advance 的 semantic classification 与确认后的 local reconciliation commit；Review Branch 独占 bounded continuity judgment；Publication 独占 current reviewed-content acceptance；Finalizer 只投影 prior review identity，不复制任一 owner 的判断或写入；此为旧默认，固定内容/实际触发的当前责任以后继 ARCH-DOM-048 为准 |
| `ARCH-DOM-015` | Issue reference and closure ownership | Guru lifecycle 内，current user/live external authority 与 lifecycle owner持有 requirement/source reference；Publication 独占 Issue reference/closure intent；Finalizer 执行 reviewed payload并投影 exact body SHA-256；GitHub 执行默认分支 closing keyword；Merge mutation前验证 live body identity且只验证 live result；无 task-local classification aggregate 或第二 closure owner |
| `ARCH-DOM-016` | active-task continuation | Guru workflow独占detailed continuation；adjacent DTO的consumer、deterministic producer recovery、semantic owner fresh rerun与activation owner各保持单写；upstream独占extractor和thin entries |
| `ARCH-DOM-017` | active-task Delivery capability | Publication 独占 slice readiness、PR 载荷、精确预览、确认后的 push/PR/Draft/Ready 和同一事务恢复；Delivery Merge独占merge readiness、受控merge commit与Delivery result；Reconcile独占resolved-tree commit；#434独占production graph activation，#436独占Completion及其后续lifecycle |
| `ARCH-DOM-018` | post-delivery terminal lifecycle | Completion、Closure、Finish、Cleanup与Reactivate各自拥有独立semantic judgment、最小DTO与owner-private recovery；#434独占production graph activation，shared authority promotion仍由Architecture/RDT owners串行完成 |
| `ARCH-DOM-019` | task identity session binding | official Trellis task/session store拥有稳定task identity与底层resolver/persistence；`guru-bind-task-session`独占lifecycle-aware resume/rebind/switch/reactivate/manual-recovery判断与最小runtime write；两种独立 Planning 评估由原 Architecture 本地入口只读核验，不产生绑定或第二writer，普通执行恢复仍保本owner必要runtime写入；#438保留creation attach，#436保留terminal lifecycle receipts，#434独占production route activation |
| `ARCH-DOM-020` | platform inventory and exact selection | 固定 Fork 的 `AI_TOOLS` 拥有完整 22 平台清单和 `AITool`／`cliFlag` 映射。Trellis 拥有原生模板与模板哈希，Guru preset 拥有投影描述符和受管路径。目标仓的原生平台清单与 Guru 安装清单分别记录实际已装选择。Guru 新装默认和 dogfood 采用 Antigravity、Claude、Codex、Cursor。新装显式选择仍为准确集合，OpenCode 仅通过显式选择加入。Codex 共用 `.agents/skills`，专属包按目标准确选择安装。既有仓的补装、受管路径退出和文件冲突由原维护 owner 按 [ADR-ANTIGRAVITY-DEFAULT-PLATFORM](../adr/antigravity-default-platform.md) 和既有维护合同处理。 |
| `ARCH-DOM-021` | task lifecycle identity and stage evidence | Fork 独占 official TaskId/TaskRef/generation/session primitives；Guru shared lifecycle catalog/runtime 独占 package-neutral DTO、normalization、resolver adapter 与稳定错误；Reconcile 独占 integration commit，Task Commit 独占 exact committed candidate，Branch Review 独占 full/continuity review；本边界不替代 `ARCH-DOM-019` 的现有 deferred binding owner |
| `ARCH-DOM-022` | task checkout substrate | Guru shared lifecycle runtime 独占 call-local checkout plan/candidate/resolution/selection、common-dir live facts、adopt/provision transaction、bounded rollback 与 read-only recovery；machine path 不进入 durable task/session/branch/resource authority；`guru-ensure-task-checkout` 仅是 planned ID，E434 独占完整 package 与 activation |
| `ARCH-DOM-023` | checkout acquisition provenance | acquisition transaction独占transaction-created worktree marker写入，output-loss recovery是唯一只读consumer，direct handoff独占retirement；marker不成为task/session/branch/workspace/resource authority，replacement resource不得继承Guru ownership |
| `ARCH-DOM-024` | task branch association | C4 shared lifecycle runtime 独占 Git common-dir TaskBranchBinding、live candidate discovery、establishment/rebind transaction 与 lost-output recovery；C5 ownership owner只通过窄 port提供current/snapshot/restore/establish/rebind/unresolved-ref能力，不向C4暴露ledger representation；已恢复工作区的显式关联准入见下文“C4/C5 同身份恢复关联”；E434独占planned package activation |
| `ARCH-DOM-025` | session and resource control | Fixed Fork official schema-2 session store 独占持久化；C5 adapter 独占 path-free TaskId/generation 投影，缺 context key 不写 session。C5 resource ledger 独占 Git common-dir incarnation/ownership、active conservative recovery、remote HEAD advance、Finish seal 与 Cleanup resolution；C4 只消费 `OwnershipPort`，E434 独占 planned package/production activation |
| `ARCH-DOM-026` | task creation and activation inputs | 独立 Issue owner 仍负责 draft Issue；C6 shared composition 消费 reviewed target 与 C2-C5 primitives，建立 TaskId/generation 0、初始 binding/ledger、optional path-free session，并只读恢复 exact creation result。未来 `guru-create-task` 与 `guru-activate-task` 在 E434 package/graph activation 才获得完整 semantic gate、status mutation 与 recovery；C6 input preparation 只校验 planning/current base 连续性，不越权执行 activation |

跨 domain 只使用 interface/schema/typed projection；不得读取对方 private checkpoint 作为 public contract。

## C4/C5 同身份恢复关联

原 `guru-establish-task-branch-binding` 拥有同身份工作区恢复的关联判断和最小确定性动作。AI 先核固定 Git 载体中的唯一 schema2 TaskId/generation、source/scope、Delivery、完整规划及真实历史缺口，并沿原交互边界选定目标基线和精确写集。原 Git 恢复文件，原 task.py 写选定基线，Identity 核工作区原身份；这些动作不产生新的 Task、Delivery 或阶段结果。

普通未绑定候选仍用 HEAD Git 树核 Task，枚举和排序不变。显式 `delivery_restored_checkout` 仅承接已恢复工作区的首次或补缺 C4/C5 关联：原 Branch 验证 active schema2 身份、当前注册 checkout 的 branch/HEAD，以及同 key/branch/revision 控制和资源冲突。匹配项复用，缺失项经原 C4/C5 事务、窄 OwnershipPort 与回读建立，不覆盖不匹配关联或既有权属。新缺失 branch 权属为 caller_owned；primary worktree 为 not_applicable，linked 为 caller_owned。该既有 Task 恢复不继承 Creation 的非 primary/non-base 限制。

成功仅交原 Ensure 解析唯一 checkout，再由接收聊天自身 Bind 并读 current/continuation。输出丢失使用原 discovery 和 exact read-only recovery；缺历史 Publication/Delivery/full_review/readiness 保持缺失，关联和 session 成功不构成交付或整体完成。没有新 owner、store、恢复账本、授权字段或隐含 commit。原共享/本机职责、冲突与 Cleanup 权限边界保持；取舍及重评条件见 [ADR-TASK-RECOVERY-ASSOCIATION](../adr/task-recovery-association.md)，行为/验证关系见 [同身份载体恢复设计](../../design/current/task-carrier-recovery.md)。

## #418 只读复审归属

`ARCH-DOM-002/003/008/013/015` 的 owner 不变；[ADR-010](../adr/010-archived-review-authority.md)
在这些既有边界内划分以下责任，不新增 domain writer：

- Finalizer 原 executor 负责双端归档映射收敛；只读 reader 只验证，不修复映射。
- Merge 只判断当前是否需要归档复审并捕获 PR 快照，不提前批准 merge。
- Branch Review 独占当前完整范围 `B...A` 的独立复审；Publication 独占现有 PR payload 的新语义判断。
- Finalizer 独占原 H 的归档连续性校验和原 `ready_for_merge` handoff；Merge 仍独占最终操作及结果验证。
- Architecture 在三个原阶段分别独立判断 current/blocked；只读来源不进入 promotion/repair 写入。

该链不替代 `ARCH-DOM-012` 的真实 task-work finding 恢复，也不增加 Issue closure owner。

## #419 Active-task continuation 归属

- workflow只分类并调用原owner，不生成semantic pass或mutation success。
- workspace created-result、activation、Phase 2与Task Commit的恢复分别留在原producer。
- Branch Review与Publication成功checkpoint退休后，跨会话只允许fresh semantic review。
- upstream start/continue/hooks/platform/meta不进入Guru preset或managed inventory。

## #435 Active-task Delivery 归属

- 三个Delivery packages只提供additive capability；当前production workflow仍使用原22 invokes / 98 exits图。
- `delivered`只表达一个业务Delivery完成并保持task active；它不是task completion、Issue closure、archive、Finish或Cleanup。
- Merge owner写受控merge commit trailer；历史发现只读GitHub/Git immutable facts，不读取PR body、当前branch存活或task-local ledger作为identity authority。
- #434在#435与#436 capability均ready后原子激活新图并退休旧edges；#436单独拥有Completion、Closure、Finish、Cleanup与Reactivate。

## #443 Task identity session binding 归属

- task.json、artifact locator、repository common dir、live Git/worktree与official runtime mappings共同提供identity facts；新package不复制task/session store。
- binding/rebind/switch/resume/manual recovery只由`guru-bind-task-session`判断并执行；public DTO不携带runtime binding identity或private snapshot。
- #438 creation attach、#436 Reactivate/Finish/Cleanup generation/receipt、#434 global route cutover保持各自单写；package存在不表示production route可达。

#408 的独立手动请求不进入上述 Guru lifecycle domain，由当前会话 AI 依
[全局操作边界](../../../trellis/workflows/guru-team/workflow.md#manual-gitgithub-operations)
执行已明确的 Git/GitHub 操作。它不新增 lifecycle owner，也不改写 task、Finalizer 或 archive 的完成状态。

`ARCH-DOM-028`（#454 D436）：Completion 独占 scope 完成判断；Closure 独占 source Issue disposition
及冻结 action set；Finish 独占 archive/bookkeeping 与 terminal resource seal，不删除资源；Cleanup
独占 Guru-owned 删除结果，保留 caller-owned；Reactivate 独占 archived TaskId 的下一 generation。
C3/C4/C5 与 Fixed Fork 分别持有 checkout、binding、ledger 和 task/session persistence；五个 package
只消费这些单写事实。共享 Finish 的 archive/bookkeeping 结果与本机 seal、binding 退役分别核验；本机未完责任不撤销已成立的共享结果。旧代资源结果只归原 common-dir/generation，Reactivate 核准确共享历史并优先复用实际后继，Cleanup 继续核当前资源责任。

`ARCH-DOM-027`（#454 D443）：Bind 独占当前 session route 判断与官方 pointer 写入/校验。
C2-C4 拥有 TaskId、live checkout、branch binding，C5 ledger 与 Fixed Fork adapter 分别拥有 resource
ownership 和 schema-2 persistence。Bind 不从 TaskRef、路径、branch/HEAD 或旧 mapping 派生新 authority；
manual recovery 只补官方 pointer。E434 才将新 owner 接入 production graph。

`ARCH-DOM-029`（#434、#900 current）：Publication 与 Merge 分别单写发布和合并，Completion
单写 whole-task 判定；Closure 单写 Issue action set，Finish 单写 bookkeeping/archive/seal，Cleanup
单写同代 Guru-owned 资源移除，Reactivate 单写新代控制态。#434 只拥有全局边、精确 consumer
投影与旧边退休，不复制 #435/#436/#443 或 D443/D436 的 step-local semantics。
当前 Create/Commit/Change Context/Delivery/Publish/Merge/Reconcile 使用 TaskId/generation、
common-dir branch binding 与 registered checkout，不从退休的 task metadata/path 构造身份。
旧归档 source Issue 搜索先验证唯一 terminal TaskId；在途旧链不进入本图。
前述 #435/#443 deferred 表述保留为 `.55/.57` predecessor history，不是 `.67` current。

`ARCH-DOM-030`（#454 generation 7 current）：official Fork task writer 独占
TaskId/source/create/rename/archive；Guru lifecycle 只验证同一身份域并生成私有
handoff ref。session 仍只有一个当前焦点指针，可按 TaskId 切换或重绑；不保存
多绑定历史。Cleanup 在 terminal ledger 丢失时只执行显式确认的当前候选删除，
或在 Finish branch 消失后记录零删除结果；Reactivate 从同 TaskId、同代的
准确共享 Finish 历史判定资格，不以 cleaned receipt 为跨环境前置。任何 Git HEAD、Issue、checkout、developer 或 assignee
均不构成 task identity 或 session binding authority。

`ARCH-DOM-031`（#467 current）：official Fork 仍是任务写入者；Guru 的既有
`prepare_creation_inputs` 只检验提议 TaskId/TaskRef 与目标 resource ledger。
Architecture 与 RDT 各自串行晋升 shared current，release 编排只消费其结果，
不新增 task writer、版本状态 writer 或安装资产 owner。

`ARCH-DOM-032`（#481 current）：official Fork 单写人员字段已删除的 task.json；
Guru create-task 单写 reviewed 调用输入和既有 TaskId/generation 控制态，不再投影
人员身份。旧归档由 inventory owner 提取实际 TaskId 防复用。明确支持的正式 schema1
归档由原 Reactivate 核准确历史、来源和终态，再调用 Trellis 正式公共操作一次增代；
其余旧格式保留只读诊断或原独立维护路线，不进入普通 current 执行。session adapter、TaskBranchBinding、common-dir resource ledger 与 checkout
继续各自单写，caller/guru 归属不从旧归档推断。#292 独占 Phase 1 author。

`ARCH-DOM-033`（#490 current）：Guru creator 仍拥有 C6 正式输入/恢复，official task.py 仍单写 task.json；reference_only 是现有 source disposition，无新 writer/owner/public Skill，不能授予 Issue closure。Closure/session/branch/checkout/resource 的原 ownership 保留；follow_up/parent 不是新任务创建能力。Architecture/RDT 各自仅通过 expected-current `.70 -> .71` promotion 更新 shared authority。

`ARCH-DOM-034`（#495 reviewed）：AI migration owner 判断真实来源、定制/interface 协调与 task/delivery/recovery 处置；Fork 单写 core/task，Guru/preset 单写安装，current lifecycle owners 单写当前控制面。备份锚点不因 resume 吸收新工作；required Skill/overlay projection 与原 preimages 允许 canonical-only 回退，暂停新增工作阻塞覆盖。共享 RDT/Architecture 由 expected-current `.74→.75` 串行晋升；ADR-018 扩展来源，保留 ADR-017 owners/current-only/删除出口。

AGENTS core/preset精确projection由正式Fork collector/installer拥有；migration复用原preimages保护所有默认或preserve安装的暂停新工作，完整bytes/mode回退资格不新增writer/state。

## #503 身份职责后继（.76）

`ARCH-DOM-034` 的 #503 successor：Guru substrate reader 拥有身份占用/selected 严格读取，Fork 官方 task writer 已由独立 #29 交付。migration owner 与单写边界不变；无第二索引/store/writer。task contribution 与 expected-current `.75→.76` RDT/Architecture 晋升分别由对应 owner 串行执行。

`ARCH-DOM-035`（#382 reviewed）：normal-scenario、solution-mechanism、root-cause 分别拥有场景、authority 承载与因果候选准入。原 stage owner 继续拥有其实现/证据/完成判断；#383 拥有共同完成语义，root qualification 不创建第二 SSOT。各原包短 reference 独占加载前适用条件，caller 只判断是否触发并采用或刷新结论，正式资格仍归各原 owner；完整职责见 [ARCH-DOM-QUALIFIER-APPLICABILITY](./qualifier-applicability.md)。runtime 只校结构与事实，不判断根因或适用性。RDT/Architecture promotion 保持既有 expected-current 单写 owners；无资格缓存、数据库或审批链。

`ARCH-DOM-036`（#383 reviewed）：共同 spec 单写共用语义；root 只判候选准入，各 stage owner 单写本阶段 evidence sufficiency/route，Publication readiness 审 payload、剩余责任和真实证据，Publish 执行，Completion 独占 whole-task 完成判断，Closure 拥有 source Issue action-set，Finish 承接 terminal bookkeeping。Delivery/Reactivate 的原 evidence slots 与 current anchor 保持；unknown production effect 由同 task pending/refresh 承接。Architecture/RDT 原 owner 串行 expected `.79→.80` promotion，没有新 writer、审批链或公共 causal DTO。

`ARCH-DOM-037`（#468 reviewed）：Planning 审规划，workflow 展示/对话承接和全局 route，原 execution owner 审/执行 resume、单写 completed result 并拥有 recovery/retirement；Check 只消费正式 current producer 并调用原 owner retirement。Clarification/Delivery/Completion/Closure/Finish/Reactivate 原职责和 #464 dependency-scoped invalidation 保持。Architecture/RDT 各自原 owner 串行 expected `.80→.81` promotion；不增加授权存储或审批链。

`ARCH-DOM-038`（#453 reviewed）：原 Skill 单写 semantic 判断、内部 owner/checkpoint 与 public exit，共享 dispatcher 单写声明驱动的 CLI transport；具名 caller 校验后投影 result，workflow 只消费真实 public invoke DTO。Architecture/RDT 原 promotion owner 按 expected `.81→.82` 串行更新共享 authority；无新增授权状态、reviewer ledger 或业务 writer。

`ARCH-DOM-039`（#250 reviewed）：Clarify 唯一拥有 Intake 意图、requirement authority、selected source roles、Issue intent 与真实选择；Discovery 只拥有 context evidence/coverage，Readiness保留独立判断并薄relay；原内容owner保留完整保义和清晰度判断，Planning 单写最终设计处置。Create Issue/Create Task、scope-change、两 qualifiers、#468 execution recovery 与终态 owners 保持；Intake intent 不授予 Closure authority。Architecture/RDT 各由原 owner 串行 expected-current promotion，无第二来源模型、shared cache 或授权存储。 #850 的窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)，原历史来源及未替代条件保持。

`ARCH-DOM-040`（#521 reviewed）：selector 只判 mode；原 task-free execution owner 单写位置 suitability、有界编辑和扩张回程；Guru workflow caller 消费 upstream 无 Task 返回而不接管 upstream entries/hooks。C6 创建前置拥有 new-primary 拒绝，既有 Task recovery/branch/session/resource、base Sync 与 Cleanup 各自保留 writer。原 Change Request Review 拥有无 Issue/workflow 输入兼容，不改 producer transition 或 Task gates。Architecture/RDT 原 owner 各自 serialized promotion；无 Task-free lifecycle、第二 acquisition owner 或迁移账本。

`ARCH-DOM-041`：Author单写Task整体scope PRD及所选Delivery规划和revision；Clarify先判断来源/scope，Author根PRD后由原Clarify acceptance核AuthorityRef并accept_scope。pre-Author与post-acceptance scope_ready2.0由原clear-router分别消费；只有post结果交当前stage合法rework/stop，Clarify不取得stage writer。Discovery单写context evidence，原normal/solution/root owners分别判断候选资格；Architecture两目的独立评估与Approval保持原职责；原内容owner承担实际措辞质量，当前Planning由原Delivery Activation记录。各回程仍为显式最小projection，不解释来源或重建producer private；execution/Task writer、Delivery/Completion/Closure/Finish/Reactivate及RDT/Architecture晋升owners各自保持单写。当前取舍见ADR-022/024/035；ADR-023的旧DTO/profile/status片段只适用固定旧完整安装，原先判断后写作及唯一writer原则继续继承。无第二来源authority、store或审批链。 #850 的窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)，原历史来源及未替代条件保持。

`ARCH-DOM-042`（#530，#794 窄后继）：TaskCommit 独占 dirty exact commit、clean committed reentry、真实 hook 与同提交输出恢复；当前 pre-review profiles 以 Planning、工程和必要整合事实判断精确待审提交，不索取先验 Check pass。原 Review 独占一次提交后的 Architecture/九维/full-diff 判断及真实 check/full_review 两槽；Reconcile 单写 integration commit，implementation 单写完整 Candidate/begin_check，workflow只路由。Knowledge private 不交 TaskCommit，实际 after 进入提交；clean 状态不产生 quality pass。

`ARCH-DOM-043`（#531、#752）：上游拥有 Task/Delivery 公共模型、identity/selection/session 和确定性转换。Plan2 纳入全部 eligible registered workspaces，由 Fork 公共 parser/group/executor 校验 current-schema peer、完整 parsed Task 等价性、原 branch binding 和唯一 live authority checkout；Guru 只投影原 binding 与完整 inventory，不复制 group 算法、不新增 copy 模型或 binding writer。合法 defer peer 保留原 bytes/modes 与业务元数据，不形成额外 lifecycle、Delivery 或 session selection authority。只有 selected workspace 中 projected Task 能进入原 Guru private-owner conversion；peer 不因相同 TaskId 进入转换。原 frozen-plan、backup、resume/rollback 和旧 consumer 退出条件继续有效。Architecture 的两种 Planning 评估仅接入受限只读评审对象，不把对象写为选择，也不放宽其他 consumers。Guru 拥有整体 scope 判断、每 Delivery 唯一 Author/Architecture/Approval 及 TaskCommit/提交后合并完整 Review/readiness 语义门禁。Publish/Merge 各自核原输入和真实远端副作用后投影公共事实；私有事务可用时恢复原操作，缺失时仅从明确共享 source/PR 和当前资格恢复已发生动作，history 不产生 current gate pass。Completion/Closure/Finish/Cleanup/Reactivate 保留原职责；无 Delivery 时整体需求、证据或收尾合法，不造空 Delivery。ADR-024 明确旧 Task 开发 writer 和激活分叉退出；旧安装迁移仍须公共 Plan2 与 Guru 私有 owners 各自就绪，不产生双 authority。 #850 的窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)，原历史来源及未替代条件保持。

`ARCH-DOM-044`（#547）：Completion 审完整当前 scope，Closure 审源剩余责任并冻结完整动作集，以最小共享载体关联原公共结果；Finish 读取精确动作集并核 live 状态后归档/bookkeeping，Cleanup 独占删除；公共 Task2 仍由上游拥有。retain_open 不授予第二处置 owner，aggregate closed 不成为 exact source authority；实现落点与旧 consumer 退出见[贡献](../contributions/547-retain-source-open.md)及 ADR-025。

`ARCH-DOM-045`（#548，#657 current承接）：官方model/session/C4仍拥有公共事实，独立 `candidate_assessment` 和 `final_plan` 按原 Architecture 包只读入口核完整对象，其余执行接收保原绑定/选择恢复；Creation独占其pending生命周期，Author只调用producer retirement端口。Creation/Selection保持原created wire，原workflow consumer重读公共current key、generation/root及phase，只有planning中真实尚需初始requirements且符合Author入口才交初始Author；其余按唯一continuation的实际未完成义务交原owner，包括已有planning的适用Author/Architecture/Approval或当前approved到Activation。缺失/过期输出回原producer，保留phase、规划和适用结果。既有Task写入资格来自当前identity/binding/checkout及stage gates，不要求初始created；原初始恢复validator不变。Discovery/Review不索取退役metadata branch或Task development status，standalone verifier不指向current Finalizer。原说明与证据见[#548贡献](../contributions/548-creation-recovery.md)，当前窄决定见ADR-035；stage/public writer及Task终态owners不变。 #850 的窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)，原历史来源及未替代条件保持。

`ARCH-DOM-046`（#557）：原 Merge 独占手动终态的归属与 public record_delivery 投影；history 只读既有公共事实，原 Completion 保留 actual content/authority/CI 与整个 Task 证据判断。无新 owner、writer、importer 或 ledger，详见[贡献](../contributions/557-manual-merged-delivery-recovery.md)。

`ARCH-DOM-047`（#566）：公共模型/模板/转换/恢复仍由 Trellis 单写；Guru 两个 semantic 维护闭环、原资产/私有控制/runtime owners 分工，Reconcile 与 Completion 保留业务职责。 责任见[贡献](../contributions/566-single-checkout-upgrade.md)与 ADR-027，实际结果和边界见[唯一 Test](../../requirements-design-test-contributions/566-single-checkout-upgrade/test.md)。不表示正式依赖/业务采用、软件发布或 Task Closure。

`ARCH-DOM-048`（#567）：原 Author/implementation owner 拥有内容范围选择，shared DeliveryProjection 只投影已有公共事实；原阶段 owner 判断 authority/证据适用性，原 Review 一次实际完整审查当前候选，再分别投影真实 check/full_review。Reconcile 只拥有必要的固定目标整合与原恢复能力；Merge 判断真实合并资格并执行 expected-head 事务，Completion/Finish 各自承接整体事实和 bookkeeping。Architecture/RDT 原 promotion owners 独占 shared-current 写入，expected-current 不成为全部在途任务的开发资格。无新增 coordinator、store、writer 或审批链。详细机制与旧 consumer 退出由[贡献](../contributions/567-fixed-development-baseline.md)、ADR-028 与唯一 Design 承接。

`ARCH-DOM-049`（#569）：原Merge history拥有固定截点事实及临时Git准备，public Task parser只读，原Completion/独立/恢复AI拥有适用性、补证与后续route；原manual recovery共用候选hash、默认上下文保持。Architecture/RDT原promotion owners仍单写shared-current；无第二历史authority。详见[贡献](../contributions/569-fixed-cutoff-history-query.md)。

`ARCH-DOM-050`（#578）：原阶段 owner 独占当前完整范围、消费者、检查集合、工程事实适用性及新语义结果；原执行者只拥有原命令事实。Architecture/RDT 原 promotion owners 串行写 shared-current，原 private state consumer/retirement 不变；无跨 owner 私有状态消费或第二 ledger。

`ARCH-DOM-051`（#599）：canonical managed-spec 单写清晰写作规则；当前输出 Agent、写作 owner 和独立 child 负责完整读取及自检，既有审核 owner 在原范围内判断语义与清晰度。workflow、Skill 和平台入口只承接加载定位，preset 只拥有受管分发与用户指令保护；独立Wording及专属scanner/receipt退出，显式措辞请求由原Clarify或review-change按对象有界只读承接。Architecture/RDT 原 owners 继续分别晋升各自 shared-current，无新增语言审核 owner 或授权存储。 #850 的窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)，原历史来源及未替代条件保持。

`ARCH-DOM-052`（#589 D7）：上游公开内容 owner 独占不可变对象摘要与序列化；原 Merge manual/history owner 继续拥有历史准备、逐候选比对、事实归属与恢复。公开 context 只在同一操作/实际仓库内复用不可变计算事实，不接管业务或阶段判断。原 tools owner 负责从 clean source 正式采用及 receipt，Architecture/RDT 原 owners 分别单写 shared-current；无新 owner、ADR、GAP 或双写。

`ARCH-DOM-053`：原 Architecture owner 独占完整 targets 的 final_integration 写入、恢复与适用性；原 RDT owner 独占三层正文整合。提交前消费批准 Planning、完整实现与工程事实，不要求独立 candidate Check/implementation Architecture pass，结果只能 integrated_pending_review。TaskCommit 提交真实 after；implementation 绑定固定 B/H/完整 committed candidate。新的独立 Review owner在同次先执行 authority-first Architecture before/after，再九维/full review，通过后顺序记录真实 check/full_review，真实整合且独立通过才是 reviewed_promoted。下游 eligibility不重复实施评估、不接受 pending。原 source/expected-current/readback/single-writer/普通恢复、Planning双目的和终态职责保持。精确决定与旧路径退出见 [ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md)。

`ARCH-DOM-054`（#577）：公共 Trellis 保持 Task/Delivery/session/binding、legacy projection 与恢复回退的唯一 writer。`guru-maintain-legacy-task` 只拥有独立维护意图、精确对象与写集、同操作 Guru checkpoint、原 owner 调用和实际目标续接。原 Publish/Merge 核验历史，原 Publish/Merge/Finish 及明确选定 gate owners 分别解释和处置自己的私有 controls；`source_task_ref` 指向物理归档，`task_ref` 保留原活动控制归属。原 Identity/Bind 共用 installed public active resolution 和选定 checkout；C4 仍拥有首次 branch binding，历史 reservation 不成为第二 current authority。当前 scope、真实新 Delivery Planning、整体 Completion 和未完成 closeout 分别回原 owners；原 upgrade owner 保留历史工具来源判断。独立评估、Architecture/RDT 晋升及发布职责不转移。指定正式 schema1 由 Reactivate 经 Trellis formal operation 单次收敛，原 manual archive_resume 保代合同不改义；未完成 closeout 仍归原事务。责任及旧 consumer 退出条件读 [贡献](../contributions/577-manual-archive-resume.md)、ADR-024/027 与 [ADR-PORTABLE-SHARED-LIFECYCLE](../adr/portable-shared-lifecycle.md)。

`ARCH-DOM-055`（#154）：原 Author 独占规划正文、模板和示例；Discovery 调查事实，Clarify 判断来源和范围，Architecture 按原独立方法评估，Approval、实施、Check/Branch Review、Publication readiness/execute 与 Completion 分别承接原职责。普通遗漏回最早受影响 owner，技术细化不自动改变产品范围。模板填充只写选定 Task/Delivery 规划；RDT 与 Architecture 原 owners 单写长期贡献晋升，不建立第二方案或授权存储。详见 [贡献](../contributions/154-planning-body-contract.md) 与 ADR-022/024。 #850 的窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)，原历史来源及未替代条件保持。

`ARCH-DOM-056`（#153）：Clarify 单写 Issue 内容正文并保留来源、意图、范围及正文整理判断；Clarify承担实际表述与保义审核，Readiness和Create Issue分别保留完整性/交付单位判断及已审草稿创建/回读。Author 仍单写 Planning 来源合同，managed spec 仍单写语言规则，preset 只拥有受管分发。范围外缺口先说明实际影响，真实范围选择回原 Clarify；不增加第二 writer、内容评分器或审核阶段。Architecture/RDT 原 owners 各自单写 shared-current，具体差额见 [贡献](../contributions/153-issue-content-ssot.md)。 #850 的窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)，原历史来源及未替代条件保持。

`ARCH-DOM-057`（#630）：installer原owner独占Guru声明文本LF、root attributes有界块和精确EOL恢复；用户.gitattributes整体、块外字节与上游entry归属不转移。raw validator继续真实字节校验。base/schema/bootstrap与TaskCommit各原owner承担系统Path、file URI、原生Bash/stdin及UTF8候选协议，source owner通过canonical source lock选定的精确Fork/CLI/Core配对接入原生维护，不使用overlay patch。窄替代条件由[ADR-032](../adr/032-managed-text-lf.md)拥有；#630的`.5`实际结果及限制保留在[#630唯一Test](../../requirements-design-test-contributions/630-native-compatibility/test.md)。#687采用结果由[#687 Test](../../requirements-design-test-contributions/687-adopt-castbox6/test.md)拥有，不因更新来源转移原owner职责。

`ARCH-DOM-058`（#636，#794 窄后继）：TaskCommit 原 executor 独占精确本地提交/clean reentry；pre-review result 只交固定候选审核，不能进入早期 Publication。原 Review 独占提交后一次完整独立判断。Publication 独占通过后的 push/PR/Ready与同事务恢复；旧 early Draft 已执行事实只恢复，不产生新审核或发布资格，pending新远端动作先当前独立Review/readiness。workflow仅投影实际 exits。Completion/Closure/Finish/Cleanup、原 RDT/Architecture single-writer 不变；窄替代 ADR-033，迁移见 MIGRATION-794。

`ARCH-DOM-059`（#637）：原 Architecture/Check/TaskCommit/Branch Review/Publication readiness/Publication/Merge 各拥有本阶段范围、原覆盖适用性、实际差额和当前结论；同合规独立 reviewer 可接续并依次执行 Architecture/Branch Review，作者自检不替代。工程事实仍归实际执行者，当前采用和补跑由当前 owner 判断；public Task/Delivery 仍由官方 API 单写。workflow/continuation/平台入口只加载路由，唯一共享规则由 workflow-contract 单写。原 RDT/Architecture owners 分别独占 expected-current 晋升，private consumer/retirement、原事务和终态职责不变。精确替代见 ADR-034；不新增 owner、store、cache、公共 DTO 或审核账本。


## 跨环境共享事实与本机责任

`ARCH-DOM-060`：公共 Trellis 继续唯一拥有 Task/Delivery/session/binding、格式解析、reopen、formal archive projection 及维护恢复。Guru 原 Identity 从明确 repository/source ref/commit 与公共 key 核验可获取代码和 Task/Delivery 关系；原 Establish/Ensure/Bind 在当前环境建立合法 checkout、branch binding 与 session。共享记录不承载原机路径或资源权属，不按 branch、标题或目录猜身份。无可验证来源或关联不唯一时，只阻塞该 Task 的实际原 owner。

原 Author/Approval/Activation、Check、完整 Review、Readiness 各自判断当前资格。可核验公共结果和工程命令事实按原候选适用合同消费；缺 private checkpoint 本身不要求重开 Intake、Planning、Delivery 或无变化整链重跑。文件、phase 和历史 prose 不产生当前 pass；真实 scope、authority、依赖或候选变化回最早受影响 owner。

原 Reactivate 核准确 archive commit 中的 TaskId/generation/source/scope、该版本终态关系、summary/archive 一致性及精确 bookkeeping PR/target 历史，且归档结果移除了原 active。Task2 核真实 Completion→Closure；明确支持的正式 schema1 核固定前驱合同，不补造旧 Completion/Closure/gate。summary、completed、Issue CLOSED 或单个 MERGED PR 不能单独放行。后续 target 前进或 active 后继不否定准确历史，也不要求 merge SHA 写回自身归档或新增递归 Finish PR。

先核当前可获取的同 Task 后继；验证匹配则继续实际 generation，不重复 reopen/prepare。不承诺发现其它 clone 的未发布 incarnation。没有后继时，Task2 沿公共 reopen 与 relocation，指定 schema1 沿已核 matching capability 的 formal operation 严格增代一次。真实 applied key/ref 交原环境 owners，再由 Continuation 进入真实新 Delivery 或无空 Delivery 的 Completion validation；不继承旧 gate。人工历史归原 legacy owner，未入 target 的唯一未完 closeout 回原 Finish；无法唯一恢复时返回具体缺口。

对于已存在实现提交和原开放 Draft PR 的恢复，原 Reactivate 提供独立 existing-implementation 输入，不把旧 clean-base profile 改为通用 dirty 准入。AI 分别核准确目标 base、实际实现 HEAD、完整已审核本地内容、PR repository/base/head、前驱及资源责任；只读 observer 提供 Git/gh 事实，摘要只服务当前逻辑内容比较。C3 对准确已审 checkout 承接，public writer 仍唯一增代，C4/C5/Bind 和当前 Delivery gates 保持原职责。现有 raw-index snapshot/rebind consumers 不因本场景更改语义。

逻辑内容比较覆盖 index entries 的 path/OID/mode/stage，以及 tracked/untracked 字节、文件类型和执行位；普通 index 缓存刷新不是内容变化。原操作合法 Task 写入与已审本地差额按精确前后状态区分，不整体忽略 .trellis。当前 HEAD/branch、PR、内容或 ownership 失配时停止并保留现场；输出丢失或合法后继接续不再次增代。恢复不自动提交/推送工具升级差额、不修改原 PR、不关闭 Issue 或清理资源。历史 Completion/Closure 保持历史身份，不能转换为当前 gate。

新增闭合 profile/schema、matching 安装与旧 transaction 语义边界由 [MIGRATION-669](../../../trellis/presets/guru-team/MIGRATION-669.md) 拥有。当前取舍沿 ADR-PORTABLE-SHARED-LIFECYCLE 和 [#669 contribution](../contributions/669-existing-implementation-reactivation.md)；无新 writer、GAP、全链 digest 或授权存储。代表安装的实际 AI 原生样本可以使用真实 Git/受控 provider，只证明其实际层次，不证明真实 GitHub/backend 或生产效果。

原 Closure 独占完整 action_set 和 source disposition，单写 task-local `closeout/closure/<safe-result-id>.json`，仅保留 schema_version、ResultRef、completion_result_id、source、action_set。safe-result-id 仅为 result_id 的 UTF-8 base64url 无 padding 文件名映射。public Closure evidence 关联该 AuthorityRef；原 Closure recovery 与 Finish 是直接 consumers。公共 Completion/scope/source 关系、精确 result/key 和 live required OPEN/CLOSED 状态仍须核验；载体不授予 close 权限，也不断言 terminal。原恢复 profile 只补丢失公共投影且零 provider close，剩余真实 close 回正常 Closure 当前动作边界。Finish 使用原 snapshot 投影逐 Issue 重核，不从 aggregate closed 推导 source_closed。载体随 Task 归档及原 artifact_origin 解析，已有结果不覆盖；旧已完成 archive 不补造载体，未发布必要输入精确阻塞其真实 consumer。

原 Publish 拥有独立闭合的精确 Open PR Draft/Ready recovery profiles。明确 pr_ref 与 source_commit 绑定同 Task/Delivery、Planning、候选和 repo/base/head/owner；source 未入 main 仍可合法，与 candidate head 不同时核真实历史和完整差额。只复用同一个 Open PR并补未完成动作，绝不另建 PR；相同 head/payload 不重复 push/edit，已 Ready 不产生当前 readiness。Draft 不写最终 PublicationFact，新的未审修订仍先退 Draft。当前 Readiness 不适用回原质量 owner。MERGED 沿原 Merge 手动恢复核公共 Publication、真实双亲/actual head/target 后只补 Delivery fact，不重复 merge；Completion 仍判断 actual 差额、CI 和整个 scope。

本机 branch/worktree/ignored runtime 责任限定对应 common-dir/generation；共享 remote ref 以 repository/full ref/expected head 核验。旧 seal、binding 退出或 Cleanup pending 不撤销共享 Finish，也不阻塞另一 Task 或不同合法新资源。同一资源未完责任仍冲突；B 不取得 A 清理权。Cleanup 保留未知 ownership、新代资源及已推进 remote ref，不删除或回退新提交。原合法子 Agent 并行职责保持；不引入双主、锁、scheduler、全局恢复台账或第二 authority。

`ARCH-DOM-061`（#795 reviewed source）：Discovery 继续独占 context evidence/coverage 与 owner-result authoring 诊断。Git-object record 先校验当前 owner-result 结构，再由同一 owner 读取 fixed Git evidence 和生成派生 identity；共享 schema validator 提供字段诊断，共享 dispatcher 只保留真实未知异常的维护路由。普通同范围结构错误保留原失败，可由原 Discovery owner 用完整正确输入重跑原 record/check/invoke；Clarify、Readiness、Architecture、Check 与安装 owner 保原职责；独立Wording退出，实际表述与保义由原内容/审核owner在原范围承担。同步来源 owner-result 3.0 与当前 Git-object 4.0 各保留明确版本和 consumer，不形成第二来源模型。 #850 的窄替代依据为 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md)，原历史来源及未替代条件保持。


## 正常语义 authoring 与完整结果消费职责

原 guru-review-branch AI 拥有提交后一次完整独立 Architecture、九维、full diff、finding、工程适用性、Docs 和出口判断。原 recorder 只接收最小语义 authoring，从合法 public/live facts 派生客观身份；AI 不计算或复制私有摘要/HEAD占位。原 checker 与 invoke 消费同一实际完整结果；中间receipt只定位，不替代结果。check/full_review是同次判断的真实两槽投影，字段和 argv 由原 Review package 单写。

R710 的完整结果合法消费、freshness、业务变化拒旧及同 owner 精确恢复继续。MIGRATION-710 的 record完整输入退出保原历史，MIGRATION-794 将重复 Check profiles退出，旧受支持操作由固定完整provider准确恢复而不转换 pass。正常语义 authoring、已录完整结果消费和恢复是不同入口，不能删除消费者来避免迁移，也不新增双parser/兼容开关/第二结果store。

native只供合法事实和运输，不能代当前owner填语义、派生身份或答案；首次失败与修订分别记录。提交前整合、TaskCommit及提交后固定候选 Review 按 ARCH-DOM-053执行。原 #710专项轨迹与实际结果仍由 [#710 Test](../../requirements-design-test-contributions/710-phase2-recorder-authoring/test.md) 拥有，不成为本轮固定次数或重复阶段。

## #986 跨技术栈工程规范与四热区注意力内聚归属（关联 `ARCH-DOM-008` / `ARCH-DOM-051` / `ARCH-DOM-055` / `ARCH-DOM-056`）

本节（含第 1 代 Delivery D2 后继保义收敛）由原 Architecture owner 在 #986 `final_integration` 整合并读回（状态 `integrated_pending_review`，隔离贡献见 [986-design-iron-laws.md](../contributions/986-design-iron-laws.md) 与 [986-design-iron-laws-gen1.md](../contributions/986-design-iron-laws-gen1.md)）：

- `clean-design-and-anti-defensive-policy.md` 由 canonical preset 单写跨技术栈通用正负向工程准则与四层适用边界，与 `subtraction-first-compatibility.md`（减法兼容对话与 3000 行拆分触发）和 `quality-guidelines.md#test-and-validation-value`（跨包有界读取止于 `## Validation Scope Ownership` 前，定义测试分层、替身语义与证据去重复用）职责正交、互不复制；本仓 `design-constitution.md` 继续独占仓库架构五原则；预设安装器的纯声明式受管资产清单归 `preset_managed_inventory.py`，安装执行与事务编排归 `apply_guru_team_trellis_preset.py`。
- Issue 创建/澄清/就绪审核（`guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request` 及 `issue-content.md`）、Phase 1 规划与 `delivery-design.md` 模板（`guru-author-task-plan`）、独立架构评估与规划审批（`guru-maintain-architecture-baseline`、`guru-approve-task-plan`）以及 Task-free 执行（`guru-execute-task-free-change`）四个热区各自在原单一语义 owner 门禁与阶段/profile/出口限定终检内应用同一规范（保持各自既有封闭 Schema、Qualifier caller profile 与执行检查入口），当轮直接剔除或退回无依据防御性/伪安全机制，完整保留用户确认的核心业务交付物及必要安全/协议有界机制。
