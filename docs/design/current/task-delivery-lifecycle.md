# Task / Delivery 生命周期设计

#929由原RDT维护owner按final_integration整合，状态为integrated_pending_review，待TaskCommit及committed independent Review。固定前驱Git `63e71ffd72300dee4f5bfdc030c2a5f342b97f32`；本轮只增加本单元929定义，原条件和历史截止保持。实际工程、tools结果及V3/V5未验证边界见[#929验证记录](../../requirements-design-test-contributions/929-review-execution/test.md)。

#850由原RDT owner整合当前职责与关系，状态为integrated_pending_review，尚待TaskCommit及独立committed Review。固定前驱Git a72981db56d2070d8140b468cab3a97ae82effd3；来源、替代范围和本轮未验证边界见[本次追踪](../../requirements-design-test-contributions/850-wording-retirement/traceability.md)。旧观察保留原截止。

导航别名：`BEH-001..006`；`R531-01..05/08`；`R636/BEH636`；`R637/BEH637`。原语义 owner：`guru-maintain-requirements-design-test-ssot`。这些检索别名继承自 Git `f75f0f5dd078a0c2c4c9a54ac861383774162806:docs/design/current/README.md` 的原 current 条目；该来源定位原晋升状态及所属完整正文，不将知识状态扩大为实现/安装通过。原定义、来源与关系保持。

本次 #679 拟整合的完整前驱：Git `e6c3b8276d62ac174ab42cba5bca4d5784be2ca3:docs/design/current/task-delivery-lifecycle.md`。来源及窄补充见 [#679 追踪](../../requirements-design-test-contributions/679-session-continuation/traceability.md)。

本次 #649 最终整合的完整前驱：Git `4fea68613de4181d7cb55532b8758515472ba31b:docs/design/current/task-delivery-lifecycle.md`。贡献、#657 继承及原来源见 [#649 追踪](../../requirements-design-test-contributions/649-stage-result-convergence/traceability.md)。

并行 #663 晋升的完整前驱：Git `e9583202b67750d7b3ec2b7eab4b037c0c52a226:docs/design/current/task-delivery-lifecycle.md`；来源及窄修改见 [#663追踪](../../requirements-design-test-contributions/663-contract-continuity/traceability.md)。

更早晋升的完整前驱：Git `319202beab79c7666ecdb855291bf117e43d407e:docs/design/current/task-delivery-lifecycle.md`。贡献与窄替代边界见 [#657 追踪](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/traceability.md)。
知识单元：`RDT-DES-LIFECYCLE`。状态：`current`。authority identity：`guru-trellis-rdt`；精确内容由完整Git revision与locator定位；较早历史完整定义为 immutable Git `39169628f5f79cb48673eae96a36670e73f4dbbb:docs/design/current/task-delivery-lifecycle.md`（RDT `.113`），更早迁移来源和稳定身份保留。需求：[RDT-REQ-LIFECYCLE](../../requirements/current/task-delivery-lifecycle.md)；测试：[RDT-TST-LIFECYCLE](../../test/current/task-delivery-lifecycle.md)。本单元定义能力职责与协作，不定义第二套公共 state/schema。

## 稳定设计身份

`DES-001/002/003` 继续拥有canonical/orchestration/AI-runtime分工；`DES-004/005` 继续拥有生命周期与tracked history/短期runtime边界；`CON-001/002` 保留公共兼容和semantic判断责任。下文按这些identity和D531后继展开，旧Task开发phase/Finalizer执行位置不再是当前入口。

## Authority、调用与数据责任

`D531-01/08`：上游 public Task schema 2.0、Delivery API 拥有身份、阶段、公共 Planning/Check/Review/Delivery/Completion facts。Guru `runtime/delivery_projection` 只封装明确公共操作与最小事实投影，不根据本地 phase 或 artifact 推导 semantic pass。TaskId 与 generation 标识整个 Task；DeliveryKey 在 Task/generation 内选定切片，planning_root 由公共 create 返回，不能由目录 inventory 或 caller 自造。

Global workflow 独占 mandatory Skill 调用、顺序、每个 typed exit 的唯一 consumer 和 fail-closed stop；每个 package Interface 独占公共输入/独立出口 schema。平台 prompt/launcher/hook 只加载和路由，不复制 step-local 行为。AI 审查 scope、source、风险、充分性、finding 与 route，runtime 只 executor/validator/最小 recorder。公共 output 是直接 consumer 的最小 DTO，不传 aggregate、完整证据、私有 digest、恢复 intent 或授权；相邻转换为薄、确定性 projection。

Source 关系与 Closure 意图分离：issue exact_source/reference_only/follow_up/parent 或 no_issue 由原 identity/Clarify owner 管理；切片 Publication 不修改来源资格。非 exact link 不创造 close authority。

## Creation 与 Author/Activation

`D531-02` 承接 `D292` 的唯一 writer 分工。Creation 从 Task 整体 accepted scope、历史切片与未分配范围判断本 slice，执行明确 create/select，仅分配稳定 Delivery 身份和 public planning_root。create/select 输出丢失由同 owner 以相同 operation/UUID 恢复；新的空切片不能掩盖旧身份。无 context 只在原明确 key 的合法公共校验条件下使用调用期关系，有 context 则必须符合实际 current，不用 fallback 隐藏 stale/冲突。

唯一 Author 写四种实际正文（Task PRD、Delivery PRD/design/implement）及本切片 manifests。`D154-01/02 / CON154-01/02` 拥有 source-sufficiency 调查、内容深度和来源承诺处置；详规由 [planning-body](../../../trellis/skills/guru-team/packages/guru-author-task-plan/references/planning-body.md) 及该 package templates 单写。RDT 当前正文不复制模板。每个承诺的 retain/refine/replace/defer/reject 处置在 design 唯一位置明确，技术展开不改变 source 目标。Policy/Docs Plan 同样只在 implement 唯一位置拥有。

Architecture 候选评估先于 Author 实质 solution；Author完成当前方案后，原Architecture final_plan紧邻Approval。Author负责正文和自检；Architecture/Approval亲自判断、不代写文档，也不索取Wording-current事实。Activation 独占公共 planning role，消费真实 approved DTO 的局部 freshness，调用公共 record_gate 产生新的 planning-accepted result。该 receipt 交 implementation及合并Review的check predecessor；Approval freshness 不成为公共 Gate result identity 或跨阶段 authority。

`D657-01/02 / CON657-ADMISSION/SELECTION`：初始 Task Creation checked created 只服务原创建区间；既有续接通过原身份/绑定/checkout owner 后，实际阶段 owner 承担写入资格。Delivery created wire 不变，原 workflow consumer 读取公共 current phase 和实际未完成义务后按唯一 continuation 进入原 owner；Planning 只有初始需求义务才进入 initial Author，已有工作恢复适用 Author/Architecture/Approval，当前 approved 进入 Activation。query 只提供客观可用性，scope/gate 充分性仍由原语义 owner判断；不新增 phase cache、router Skill、DTO 或状态 authority。初始创建精确 validator 不放宽。

## Scope、内容边界与恢复

`D531-03 / D657-03 / CON657-SCOPE`：Clarify pre-Author scope_ready2.0 先交 scope-only Author 根 PRD，Clarify acceptance 单写 accept_scope，再由 post-Author 含 task_key 结果交实际当前 stage owner 使用公共 rework/stop。两种 closed shapes 不互换，不使用旧 clear、private4/public1 或旧 Author profile；no_change 保留适用结果，无 Delivery 按真实义务显式 Creation/Completion。原 stage owner 保留 DeliveryKey/candidate/commit/PR/history 并交同 Author。planning/checking/reviewing/publishing 的回程使用实际受影响 owner；reviewing/publishing 不能只按 phase 猜 interrupted step。实施阶段由原 coordinator 通过公共 scope revision 接口承接，不加新 Skill/state owner。全部撤回 stop/release 后进入 whole Completion，绝不投影 delivered。原 provider 只负责自己的缺口；独立 consumer 工作继续。

固定内容由原 Author/implementation owner从真实 Delivery facts 构造 B，candidate 为完整 B..实际 H 加 dirty 内容。D2 从真实前序 delivery_result 取后继起点；同 Delivery 恢复保持 B。PR target 是集成目标，不代替 B。正式 [fixed development source](../../requirements-design-test-contributions/567-fixed-development-baseline/requirements.md) 与 ADR-028 窄替代旧默认追赶/祖先资格：普通各阶段零 Reconcile；真实触发进入原 owner 固定一次 target，保留其 ordinary/resolved/committed/continuity/同操作恢复。

每写批次由 read-only checkout boundary 核对 public identity、binding、Git 注册 worktree/cwd/branch。所有 editor 使用该 root 内明确路径；不 stage/覆盖无关 dirty，工作区位置不成为 Task identity。

## 本地待审提交与旧 Draft 恢复职责

`D636-01`：原 TaskCommit current pre-review profiles 拥有精确内容、中文消息、敏感检查、真实hook/隔离事务和同提交恢复。它们以批准Planning、真实工程和知识整合完成事实决定是否形成待审本地H，不要求先验Check、不声称独立通过；clean reentry不stage或重复commit。正式output只交implementation固定完整candidate/begin_check，不交Publication。旧early profiles的直接发布边由MIGRATION-794显式退出。

`D636-02`：当前原Publication在独立完整Review和适用的Architecture资格之后自行判断readiness，再按确认预览执行新push/PR/Ready。既有Draft已执行的PR、HEAD、metadata和状态由固定原provider恢复同操作真实结果，零重复mutation；pending远端动作先回当前审查与Publication preparation再按同PR/原事务接续。历史Ready/Draft不生成当前资格，原same repo/base/head、lineage、exact payload和readback保留。旧private可用走原事务，缺失但共享事实充分走原明确恢复入口，不建第二ledger或当前双reader。

`D636-03`：固定分支H与目标T/组合M仍是不同验证对象，风险匹配命令与内容读取按当前适用性采用。冲突/无merge ref/CI未触发保留HEAD入口和具体组合缺口。旧早期分析只供事实和修复，不自动生成当前full_review；新的独立Review在固定候选完成全部实际判断。

`D636-04/05`：workflow只编排显式stable owners和唯一typedconsumer。Publication preparation保真实载荷与readiness，并执行后续发布事务；Merge核当前精确候选与live资格。Refs-only、Closure、整体Completion/Finish保持。matching公共I/O和实际平台成套切换，旧操作准确恢复而不转换pass。

## 提交前整合、精确 Commit 与合并 Review

`D531-04`、`D600-01..03 / CON600-01..03` 与 `D638-01..05`：implementation完成批准范围、完整隔离targets与真实工程结果，原Architecture/RDT owners在提交前final_integration固定target、读完整单元/关系、保所有有效条件并真实写入/readback及核postwrite applicability；无独立candidate Check/提交前独立implementation Architecture前置。Architecture非Planning6.0/Delivery4.0返回integrated_pending_review，RDT impact/promotion3.0输出只反映proposal或实际整合。Planning3.0/Delivery1.0和bootstrap/repair保持。

原TaskCommit semantic Gate核形成精确待审本地候选的充分性，复用exact executor/hook、dirty paths和clean reentry，不消费知识private或独立Check。全部实际after进入同一实现提交；implementation用原constructor固定B/H/完整paths，再begin_check（implementing→checking）。公开Candidate不手填，before_authority由原router给同次Review保持比较来源。no_change无空贡献/ADR/commit。

原guru-review-branch同时拥有check/full_review。首次新独立reviewer未参与实现，冻结B/H，先固定before constitution/baseline/changecontract，后完整after/diff/consumers，形成Architecture判断后才核Task解释。在同次覆盖九维、完整区间/兼容/减法/维护/验证与全部BranchReview。它自己分别说明真实Check充分性和full_review覆盖；通过后原runtime先record check（Planning predecessor，checking→reviewing），再record full_review（该check predecessor）。两个投影都完成才passed，不生成重复Checkcheckpoint或空白pass。

实际integration完成和该committed before/after独立判断都成功才reviewed_promoted；publication/acceptance_finish原eligibility只收no_change/reviewed_promoted，不重做同实施评估。缺陷退原writer后继提交；Planning/source问题走最早受影响原owner。Reconcile判断真实Task/base归属、冲突和集成影响，B不缩。合规同reviewer接续并补差额/影响；无法界定或原覆盖丢失补足完整审核。工程事实按原定义/输入/依赖/环境等采用，不因阶段/HEAD无因重跑全部。

同key/B/H/完整候选的record中断或stdout丢失，由原Review核实际public结果与仍可用语义，只补缺步或恢复同一结果；必要语义覆盖丢失时实际补审。旧结果不得换owner/version变新pass。MIGRATION-794持有public版本、原provider和各在途处置，原single-writer/expected-current/readback/partial recovery及终态保持；无新Taskphase、第二quality状态或账本。

## D1004-02 / CON1004-REVIEW

[正式审核合同](../../../trellis/skills/guru-team/packages/guru-review-branch/references/contract.md#two-waves-and-three-perspectives) 在固定 B..H 上执行 [R1004-02](../../requirements/current/task-delivery-lifecycle.md)。主审亲自执行 Architecture 的 `branch_review`。R929 禁止转派同一职责，第二波仅分派不同的证据收集职责。工作者按 [D1004-01](behavior-validation-method.md) 审核各自范围，计划外观察只交回原合同的候选信息。两种审核共用方法，入口各自独立，不互相调用。

主审补审文档、部署运维、代码与文档减法以及发布影响。只有主审执行 AI Review Gate、`review-branch`、`check-review-gate` 与 `invoke`。保留 D794 两槽及其前驱、D637 覆盖复用与 `fresh_final_review` 语义。业务或测试视角发现的问题由相应独立工作者参与修复复核。验证见 [T1004-02](../../test/current/task-delivery-lifecycle.md)。

## 候选适用性职责与正式结果

`D637-01..04 / CON637-01..04`：唯一共享规则位于 canonical workflow-contract 的 Candidate Applicability And Coverage。Architecture、TaskCommit、合并完整 Branch Review、Publication、Merge 在原 step-local 职责中读取并执行；workflow/continuation/平台入口只路由，不复制判断。公共 Skill/profile/exit、GateResult、Task schema 和确定性 runtime 保持，不增加覆盖 DTO、reviewer 状态、第二 reader 或长期 cache。

原完整覆盖与 Hr..Hi 全部差额、真实冲突双方/组合语义及受影响未改 consumers 组成当前完整覆盖。当前 owner 自己建立范围、风险和检查集合，分别判断工程事实、当前语义和 Git/PR 事实。合法公开结果/原调用对象、Git/正文定位范围；原始命令结果另核定义/版本、输入/依赖、环境/工具链/参数/期望，不能以计划 ref 推断执行。证据不足补审或补跑命中项；组合影响不明完整审。同次实际审查的 check/full_review 仍绑定真实当前 candidate 和 predecessor，不将旧输出换标签。

独立性是未参与当前实现的实际职责；首次完整独立及原 Architecture first-read order 保留，合规 reviewer 后继可接续并依次承担 Architecture 和 Branch Review。finding 闭合与当前最终覆盖是两个实际判断，可以由同合规 reviewer 完成；保留 introduced_head/fix_head/closure_head 及原验证，matching 的 fresh_final_review 不再强制换人和相同全量重做。缺原通过覆盖或已消费私有状态时不补造 pass；实际公开来源不足则补真实工作。

原阶段用原 summary/evidence 或必要 owner-private 短期 checkpoint 承接结论；不跨读、不重建退休数据。Publication/Merge 核自身 payload/Issue/candidate/live 资格并消费适用内容结论。真实 authority/scope/依赖改变回最早 owner；普通 HEAD/阶段/身份或无关 target 前进只触发适用性判断。MIGRATION-637 成套切换 matching workflow/preset/packages/consumers，先由原 producer 恢复已经发生的事务，再同 key 原阶段重判当前结果，零重复 mutation 或空提交。source/dogfood 编辑不代表活动 Task 已采用。

ADR-034 明确替代 ADR-019/029 及现行 finding 流程中无条件 fresh reviewer/相同完整重审片段；ADR-028 固定候选、原single-writer/readback、Draft非最终结果及真实双槽predecessor保留；ADR-030/033命中时机按ADR-POSTCOMMIT-INDEPENDENT-REVIEW窄替代。实际#636/#637/#638 matching组合与其未验证边界分别报告，原 RDT/Architecture single-writer 不变。

## Publication 与 Merge

`D531-05`：Publication 单写 readiness，审核范围、验证、安全、部署和 Refs-only 的中文 PR 载荷，然后按准确预览执行或恢复同事务 push/PR，expected-head Merge 仅合精确当前候选和真实 required checks。公共 projection记录实际远端事实，不把其 phase 当门禁。

原事务在远端已成功但输出/投影丢失时，先确认实际 identity与成功结果，复用同事务完成 projection，零重复 mutation。历史 published/merged结果保留，即使当前 gate stale；该事实不代替新的 Review。已正式关联的人工双亲 merge 由原 Merge recovery读真实 actual head、Publication relation、CI/delta后记录；不再 merge。Completion 再审actual-vs-published与whole scope；独立未完成CI不被合并事实变为pass。

### 缺少 Publication 的显式接收（#896）

`D896-01` 由原 Merge 的 `delivery_adopt_merged_pr` 拥有。独立输入定位原 Task/Delivery 与 repo/PR。Merge 复用同仓双父终态校验。Git 中的 Task 记录和接受范围在 PR head 与合并树中均须匹配，所选 Delivery 还须有超出共同基点继承状态的 PR 归属证据。

`D896-02` 通过既有 `record_delivery(historical_success=true)` 保存唯一交付事实，用 PR head 固定 Candidate，使用 `merge_commit` 和核实的第一父定位实际合入差异。原 Completion 审阅两段内容、实际 head CI 和当前整体接受范围。Closure 与 Finish 消费原公开结果。重入读取相同事实，既有 Publication profile 继续使用原来源关系。

## 跨环境 source 与既有 PR 恢复

`D635-03/04/05 / CON635-PUBLICATION/ENVIRONMENT/DISTRIBUTION` 保留原 public Task/Delivery/session 模型和 step-local owners。Identity 从已选 repository、明确 source ref/commit 与公共 key 验证活动记录和必要代码；Establish/Ensure/Bind 只建立当前 common-dir 的合法 branch/worktree/session 关系。共享记录不携带原机路径或资源资格。原语义 owner 重判当前适用性，可核验工程命令按已有候选合同采用，不复制 gate pass 或要求无变化全链重跑。

Publish 的 `delivery_remote_draft_recovery` 与 `delivery_remote_ready_recovery` 各自使用闭合输入，显式选择已有 `pr_ref` 与承载 Task/Delivery/必要代码的 `source_commit`。source 未入 main 仍可合法；它与 candidate head 不同时，核完整历史关系和内容差额。PR 的 remote head ref 与本地 binding 分开，不用 B 的 branch 查找或新建第二 PR，不改 B 的 binding。

旧 Draft recovery 按MIGRATION-794读取精确repository/base/head/key和真实已执行事实。已完成部分只读回；尚未执行的push/PR/metadata动作先当前独立Review与Publication preparation/readiness，再由原事务核资格补剩余。Ready recovery 核当前公共 candidate/readiness、reviewed head、payload 和实际 PR 状态；当前资格缺失返回原合并 Review 或 Publication preparation，不能从历史 Ready/phase 恢复 pass。确有剩余 Ready/metadata 动作时仍用原 writer。两个入口均不创建 PR，remote 更新仍受精确 full ref/expected-head 与当前动作边界约束。

MERGED 保留原 `delivery_merged_recovery`：公共 Publication 与真实 PR 双亲、actual head、target 历史相互关联后只补 Delivery fact，不再次 merge。Completion 独立判断 actual 差额、CI 和整体范围。Closure 的最小共享输入及正式 Finish 历史由终态单元定义；它们不成为 Publication 的第二状态模型。

local branch/worktree/runtime 责任限对应 common-dir；remote ref 是共享资源。Cleanup 继续核 generation、ownership、full ref/expected head，未知或推进后资源保留。旧 pending 不成为另一 Task 或不同合法新资源的准入条件；同资源未完责任不放松。matching source/native/Guru 完整迁移归原工具/安装 owner，public profiles 和直接 consumers 成套演进，不手写 dogfood 或 `.version` 绕过旧数据前置。

`D657-04 / CON657-DISTRIBUTION`：原 Discovery/Review/verifier 的当前可读前置与实际模型一致；身份/阶段严格性保留，退役字段/status/Finalizer 不成为准入。完整 matching consumer 修订由 MIGRATION-657 定位，历史固定旧资产不自动转换为当前结果。

## 完整规格与未迁移边界

精确公共 I/O、阶段 profile、typed exit/consumer、hash/HEAD关系、private恢复输入由 [canonical packages](../../../trellis/skills/guru-team/packages) 与 [workflow](../../../trellis/workflows/guru-team/workflow.md) 单写。本迁移不展开 Git对象摘要算法、provider实现、完整升级迁移矩阵/软件 Release 等专属能力，也不以历史test结果证明当前candidate。它们仍由 [legacy inventory](README.md) 指向原authority。

## D649：原规划、实施与检查职责

**D649-01 / CON649-LIMIT** 承接 R649-01。原 Author 的 planning-body、authoring、Delivery implement 模板及既有示例拥有五项阶段限制写作方法。Policy 定义本批及后继责任，Docs Plan 定位当前规范、指南及派生说明；global workflow 和平台入口不复制方法。

**D649-02 / CON649-CONVERGE** 承接 R649-02/03。实施 owner 修复行为及断言；原 RDT／Architecture owners 在各自知识边界准备完整 proposed 定义。原提交后独立完整 Review 读取有效预期、实现、当前说明和真实 consumer，判断过期限制及错误断言；绿色命令不替代判断。Publication preparation 的阶段成果方法归其当前 contract，整体维度和缺口路由归 [终态设计](completion-closure.md#d649阶段成果与原终态边界)。公共 API、profile、DTO、state、exit 和 recorder 不改变。

## 流程合同连续性职责

**D663-01 / CON663-REPAIR** 承接 R663-01：Bootstrap Interface 声明出口字段 rename 与 caller 自有上下文 authoring，repair schema/runtime核同 owner profile/continuation；workflow仅按既有回程调用。wire output不承载原 caller 已有的完整输入，不形成持久化 handoff。

**D663-02 / CON663-ARCHIVE** 承接 R663-02：Branch Review 正式 archived example 与其 closed schema 一致，原 recorder/checker/invoke 消费真实归档身份。archive/Completion/Closure/planning/range/PR snapshot和只读职责继续由原 owner核验，成功出口仍停止于原 disposition。

**D663-03 / CON663-BEFORE** 承接 R663-03：原 Architecture validator 在精确 before Git revision核既有三个 locator的存在或显式缺失，原 current/result消费者按 matching schema承接。完整固定B..H及当前新增文件仍由独立Architecture/Review判断，不用缺失事实推导当前文档充分性。具体字段与API以 Architecture canonical package及ADR-CONTRACT-CONTINUITY单写。

**D663-04 / CON663-MAINTENANCE** 承接 R663-04：final integration router仅将维护输入投影为原Bootstrap/repair可消费的phase2，原promotion上下文留在调用期；维护后重读真实authority/targets/candidate，回同一原promotion。维护出口不直接进入final Check，不新增业务状态、route record或第二writer。

**D663-05 / CON663-DISTRIBUTION** 承接 R663-05：canonical package是精确公共合同来源；测试执行public example/schema/projection/consumer组合，AI另核动态职责与正常路径。MIGRATION-663定位直接成套演进；source修改和投影一致不代表旧安装或业务已采用。

## D679：接收者前置事实与原 owner 接续

**D679-01 / CON679-RECEIVE** 承接 R679-01。普通执行的原 workflow created consumers、唯一 continuation 与 Planning 编排显式调用原 Identity/Ensure，然后按接收者自身事实进入原 Bind 和 Selection。当前各 Planning Skills 在自己的 entry 中核相同前置；Architecture 在原 baseline-first 之后按 purpose 核接收事实；两种 Planning 评估按 D694-01 只读核对象，其他阶段保留原恢复。workflow 只拥有跨 Skill 顺序，step-local Skills 仍拥有内部判断和写入。adapter.current 的有 context / 无 context 边界不变，不新增绑定 writer、wrapper、状态或全局映射。

**D679-02 / CON679-DIAGNOSTIC** 承接 R679-02。Author/Architecture 原 planning guard 按公共 kind、selected key、generation、phase、scope 顺序检查；更早的 resolve/API 首失败保原具体条件。外层 stale_identity/出口不变，session.task、session.delivery、delivery.phase、current.error/current.kind/current.key、delivery_key.lifecycle_generation 和 delivery.scope_ref.authority 定位实际条件。runtime 只报客观事实，不 bind/select 或决定语义 route。Approval/Activation 保原 guard，由明确 caller 接续承担补缺与错误分流。

**D679-03 / CON679-PROJECTION** 承接 R679-03。当前Readiness recipe从真实Clarify transition投影locator/mode/continuation及源内容身份，standalone请求身份与source对齐，caller locator保自己的合法值。前驱Wording recipe保持固定旧provider的历史含义，不作当前fallback。normalization 保持；原 recorder 派生、checker receipt 和正式 invoke 唯一出口承接。原 native runner 从实际 public profile 选择提示，不替 Agent 构造身份、判断通过或修复 consumer。

**D679-04 / CON679-PRESENTATION** 承接 R679-04。Human artifacts 调用方提供真实 TaskRef/key；原 Approval package-owned resolver 继续解析精确切片。Task-only 直接检查精确根 PRD；archive 使用实际归档 ref/key。原命中测试执行文档 argv 并观察实际路径/缺文件/不创建与不选择，而非仅断言字符串。

原#679当次不改公共schema/typed exits/phase/helper参数，不新增兼容双读或Architecture authority；当次workflow、五Planning packages、Readiness与直接consumers成套采用，历史诊断迁移见MIGRATION-679。#850当前后继与退役包退出改由MIGRATION-850及原packages定义，不保留五包作为当前安装前置。历史归档不为工具安装转换；含旧数据的 checkout 沿原 tools-only owner维护工具，普通preset检查继续严格。RDT完整拟写先原final_integration/readback及TaskCommit，再完整committed candidate和一次独立质量链；source/package、installed、Agent 及外部采用分别证明。

## D694：Architecture 本地只读对象入口

**D694-01 / CON694-OBJECT** 承接 R694-01。原 Architecture package invoke 的 Planning 本地 helper 为两个用途读取实际 current，再复用原显式 Task/C4/checkout、public relationship/profile 校验。no_current_task、匹配 Task 的 no_current_delivery 及匹配 current 可核对象；不同 key、terminal、error 保原处理。继续校验非终态 planning、范围、目录和 owner result。候选按事实与约束引用摘要或 design_locator 文件字节核验，最终方案核验实际设计。共享 DeliveryProjection.current(key) 和 official session/selection writers 不变，不新增持久状态、wrapper、public field/profile 或全局 fallback。

**D694-02 / CON694-ROUTE** 承接 R694-02。workflow 将两种独立 Planning 评估路由到原 Architecture Skill，Skill 独占 authority-first、对象校验、独立判断和无写入边界。其实际 output 沿 Interface 当前 aggregate、Delivery planning branch、direct current projection 到 current router，再按 purpose 分别交 Author 的 delivery_solution_planning 或相邻 Approval。执行入口各自校验选择。其他出口回原 consumer，普通恢复仍由原 Identity/Ensure/Bind/Selection 写必要 runtime。matching workflow/package/preset 成套采用，无数据迁移；理由及取舍由 [ADR-EXPLICIT-REVIEW-OBJECT](../../architecture/adr/explicit-review-object.md) 拥有。

本差额窄修订 D679-01，保留其他原职责和错误合同。候选完整拟写由原owner final_integration/readback后TaskCommit；完整committed candidate的一次独立Review覆盖实际内容。


## D713：原owner公开执行承接

**D713-01 / CON713-CONTRACT** 承接R713-01：每个原Skill拥有适用profile的执行正文；Interface、commands/help、schema和正常示例指向同一输入域和authoring/结果边界。creation复用shared task-creation source/target定义，保留原执行器和public局部约束。命令dispatcher仅展示声明合同与载体，不按语义猜profile；当前入口不能误选历史示例。

**D713-02 / CON713-CANDIDATE** 承接R713-02：原delivery_projection只读CLI经安装的construct-delivery-candidate.sh返回既有完整Git Candidate。输入来自真实Task/Delivery与AI选择的B/HEAD/paths，复用原content_base/candidate；同Delivery candidate的B优先，再用实际前序delivered或显式development baseline/唯一merge-base。新桥接仅Git checkout/C4/当前pull_request，原上游git_free入口保持原consumer边界。原Delivery begin-check/rework继续消费完整operation，保持owner/phase/freshness；构造器不写阶段或作语义判断。

**D713-03 / CON713-DIAGNOSTIC** 承接R713-03：原schema/error owner输出具体字段与合同，不回显敏感原值；普通修正或stale指原profile/producer，内部故障保持非零和已确认范围。调用者完整捕获原exit及双输出后才解析中间result、真实artifact/checker receipt和正式typed exit，不能使用外层成功或截断显示构造缺失字段。原恢复或re-entry保留身份/B与适用结果，不创建第二consumer/状态。

原 C4 discovery 公开 Closure 必需的真实 binding 引用，resolver 保持唯一事实 authority。当前合并 Review 按 AI 已作出的路线判断交接：reapprove_plan 的范围内规划修复向既有 Author 传递具体 revision_actions，包含已记录 current_scope 的情形；真实范围变化以 proposal_refs 交原 Clarify。原 scope_decisions 保留，不将其非空与否作为新需求选择或省略动作的依据。Review 在执行其阶段 operation 前验证完整公开输出，普通装配错误不先改变阶段。legacy finalize 在重执行命令前校验其既有 REVIEW 必需字段，保留原观察比较和额外 caller 字段。精确字段、载体、Planning freshness 配方和 profile 仍由各原 package 单写；匹配采用及原结果恢复见 [MIGRATION-713](../../../trellis/presets/guru-team/MIGRATION-713.md)。

对于固定旧provider，首次 planning_stale 的原 recorder 在既有私有 6.0 结果中派生最小 rollback_binding，保存回退后不可重新推导且同 owner 恢复必需的原 key、scope/plan、Planning result、候选及三份规划 evidence。原正常语义 authoring 保持 11 字段。原 Check 的声明恢复 profile 使用独立的已回退前置，核原绑定与当前同对象、内容、scope/plan及规划 evidence，不能走依赖已清 Planning 的普通入口或 checker。恢复及合法纠正只返回原规划交接，不再 rework、record_gate 或覆盖 candidate；原结果字节保留。

旧无绑定结果由同 owner 从实际保留的原 public query，或精确原 Git Task 对象经原公共 parser，取得原 Planning、candidate、scope/plan 及 evidence；不得从当前状态补成旧绑定。缺原因果来源明确阻塞，并给原 Planning/Clarify 重新判断入口。matching package、workflow/router 与受控 consumer 直接成套演进，退出旧非空 refs→Author 路径；不增加历史 parser、第二 checkpoint 或长期双写。精确字段和操作由原 Check 合同及 [MIGRATION-775](../../../trellis/presets/guru-team/MIGRATION-775.md) 单写。

旧现场采用先从目标checkout之外的完整matching provider，通过其公开Check wrapper的既有--root参数对未变目标恢复。provider提供当前执行合同和runtime，目标已安装且兼容的Task2/Delivery API1提供唯一身份和状态authority；缺API或身份/选择前置时按原诊断停止，不调用provider私有Task实现替代。原consumer承接公开输出后，在不再复用旧结果时由原tools owner合法采用新工具，后续绑定真实after候选。先升级tracked目标工具导致原内容变化的现场回原owner，不能豁免旧token。

**D713-04 / CON713-EVAL** 承接 R713-04/05：测试辅助与生产能力逐职责对照。当前 profile 导航归原生产合同，完整 Candidate 归原公开构造，私有 recorder 身份不由 eval 补给模型。既有 isolated owner tests 保留合法历史 fixture/透明运输及其证明边界；它们不证明 N1 首次正确或完整模型生命周期。当前 owner 核对已有 source、组件、原命令、consumer、安装、synthetic 与局部 native 结果的实际适用性；缺失或变化只补命中检查。真实 Agent 的当前语义前提仍由实际原 owner 完成，host 仅承担合法环境、provider/transport 与观测。取消 #713 追加 N1/N3 原生链、非等价 native 代表、旧 fixture 接续及 R5 模型方法补证；保留首次失败、部分成功、污染、未知退出码和方法证据不足，不将取消项改记为 passed。

**D713-05 / CON713-ADOPTION** 承接 R713-05：原 tools owner 维护已有 Task/session 的本仓 dogfood，原 installer 维护 matching 安装、reapply、冲突与 mode。固定 B 的 43/127/180 声明清单、当前候选差额和 F1–F13 证据对应留在原规划/验证位置，不生成公共 DTO 或独立长期 manifest。采用完整且仍匹配的既有安装/投影、reapply/drift/sidecar/mode 实绩，仅刷新实际变更依赖；不为取消项再次安装、恢复损坏 clean 或准备环境。旧成功 consumer 保留既有合同；成功语义变化先显式迁移，无 consumer 的 deprecated 资产经原 owner 核实后退出。RDT/Architecture完整隔离拟写经各原owner final_integration/readback后TaskCommit；完整actual committed after绑定后执行一次独立Review、Publication preparation/readiness/preview/execute、Merge及Completion/Closure/Finish。合并前保留 fresh merge gate；本项取消验收不新增必需后续切片或 native 支线。

这些职责沿既有D531/ADR-028及#710 recorder决定，不修改官方Trellis、全局包或node_modules实现。精确argv/profile/schema仍由canonical原package/step单写；此单元不复制私有算法或测试expected输出。


## D779：原 Phase 2 协作职责

**D779-01 / CON779-DELEGATION** 承接 R779-01。现有 workflow coordinator 与受委托执行者按 [canonical Phase 2 合同](../../../trellis/presets/guru-team/spec/workflow/workflow-contract.md#phase-2--implementation-and-check) 执行委托后方法；全局 workflow 只加载该方法，平台入口沿同一 workflow/spec 路径消费。执行者拥有工作包内等待、常规诊断、断言、产物和终态，coordinator 拥有基于本次运行/缺口的介入、结果适用性与工作包完成判断。冲突写入交接仅约束实际冲突目标，无冲突工作继续；原 discovery、Check 和独立 Review 仍由原 owner 负责。

命令/进程/日志/产物/句柄只提供执行事实，不担任业务或门禁 authority。最小结果留在当前对话，不产生新 DTO、state、台账或持久 handoff。原安装 owner 同步实际受影响的 canonical、dogfood 和声明平台投影；既有 Task/session checkout 使用原 tools-only 维护路径，保留历史及 peer，不手工覆盖受管文件。原RDT owner先准备完整隔离拟写，提交前final_integration写入/readback，TaskCommit后完整committed after进入一次独立Review。

本选择直接修改原方法，避免新增运行状态、调度器或逐轮审批的维护与等待成本。初始派工已完整仍出现委托后重复跟踪，因此本项承接后续执行事实和干预边界；它不取消必要查询/证据读取或 adb，也不把未知终态变为成功。若新的真实范围/机制/风险超出委托，回原 discovery；实际方法效果与成本需要各自证据，本次源码和同步验证不证明该效果。历史与窄增加边界见 [#779 追踪](../../requirements-design-test-contributions/779-delegation-results-intervention/traceability.md)。


## D792：单一路由引用与原查询投影

**D792-01 / CON792-GRAPH** 承接R792-01/02。canonical workflow显式声明唯一extension-relative routing reference；reference拥有完整原graph与router/stop正文，Interface保持各Skill出口/consumer及公共I/O。原runtime shared reader统一解析reference，workflow_facts核图与当前Interfaces。正常source/installed和查询reference-only，缺失或混装停止，无inline fallback。verifier仅在显式before-snapshot保留原inline只读观察，匹配candidate preview使用明确source资产根；verifier owner在受支持before样本退出inline后删除该观察分支/用例。

**D792-02 / CON792-QUERY** 承接R792-02/05。原discover-skill-contract新增单值exit参数；无exit继续原Skill合同发现。exit查询核完整matching图/active Interface，只投影当前出口consumer、原output/input/projection与Skill入口前置/调用合同，或workflow/stop原正文及定位。JSON schema consumer另提供repository-relative的consumer_schema_locator，沿原package优先、shared其次的规则定位，AI无需猜测根目录；原consumer合同保持。instruction-only按原Markdown形状，不制造dispatcher或不存在的consumer schema。脚本不解释profile和条件，AI显式加载实际consumer；portable错误回原输入或matching维护owner。

**D792-03 / CON792-LOAD** 承接R792-03/04。通过重排Markdown让Phase Index只含全局约束和当前入口，唯一continuation位于原index提取区间外并定位真实phase/原producer恢复；详细矩阵按需读原章节。legacy全局独有说明移到受管引用，其余原维护references保持。upstream get_context/extractor/hook/trellis-*不改，mandatory原Skill明确调用不变。

**D792-04 / CON792-DISTRIBUTION** 承接R792-05。原preset管理routing/legacy引用，现有checkout由guru-upgrade-tools整体更新workflow/runtime/packages/受影响投影，保留Task/session及peer。MIGRATION-792拥有matching采用和普通错误恢复；单独源码更新不证明安装或AI已采用，无Task数据迁移。原RDT/Architecture先准备完整proposed，提交前final_integration写入/readback，经TaskCommit绑定完整committed after并进入一次独立Review，不以本设计声称当前通过。

采用现有reader/query/native/preset降低额外维护责任；不采用第二JSON路由表、语义脚本router、wrapper、缓存或upstream patch。总成本是一次matching分发、真实reader适配与定向回归；未来真实路由变更只维护原单一authority。条件或consumer责任变化时由原owner重评。测试关系T792，实际观察由[#792 Test](../../requirements-design-test-contributions/792-step-context/test.md)维护。

## D794：原 owner 的单次提交后审核

- **D794-01 / CON794-ORDER** 承接R794-01/02：原maintenance提交前整合，TaskCommit形成精确待审H，implementation公开构造完整固定Candidate，原Review按authority-first读序在同次完成Architecture/九维/fullrange。
- **D794-02 / CON794-RESULTS** 承接R794-03：原Review一个真实判断经两次公开record_gate顺序记录check/full_review，缺步按同对象恢复，不复制旧pass。Publication 单写 readiness，并使用同一已审核载荷预览本次发布。
- **D794-03 / CON794-COVERAGE** 承接R794-04：原Reconcile/Review各判实际归属与覆盖，保固定B和完整冲突/组合/未改consumer；有效工程结果与独立覆盖采用，失效/缺口补足。
- **D794-04 / CON794-MIGRATION** 承接R794-05/06：matching版本与原provider逐状态边界直接迁移当前consumers，退出earlyDraft新发布；已执行结果准确恢复，pending动作先当前审核/readiness，无runtime fallback或第二状态。
- **D794-05 / CON794-ADOPTION** 承接R794-07：原tools/installer成套采用source/workflow/packages/spec/受影响平台，保Task/session/定制/sidecar；源码、组件、真实Agent、安装及外部层次分开。

实际接口和内部步骤由原canonical owners单写，Architecture必要ADR由其原owner晋升；本设计不产生正式pass、安装或业务采用。


## D815：原 owner 内的 manifest 接续

- **D815-01 / CON815-PREIMAGE** 承接 R815-01：原 Reconcile 冲突步骤拥有固定 H/blob 的适用性、原字节和 mode 的工作文件恢复及停止条件；原 tools inventory 继续读旧前像。该前像不成为 canonical 或最终 stage-0，merge/index 与无关内容保持。
- **D815-02 / CON815-INSTALLATION** 承接 R815-02/05：原 tools owner 从完整组合 canonical 使用原 preview/一次 prepare/invoke，AI 作逐路径判断；原 installer 生成最终 manifest/投影，目标自身 resolver、installed/native/drift 和 sidecar/mode 证明实际安装。原失败/源锁/受管 provenance 前置保持，不增加 parser、schema、公共 profile 或 owner。
- **D815-03 / CON815-CONTINUITY** 承接 R815-03：原 resolved executor 核完整最终 tree、正确父序、零 unmerged，并保同 key/PR 和原当前 Task dirty metadata 例外；原工具事务保 Task/session/peer 和固定恢复身份。开发结果不改标正式 source_locked，clean H 后由原工具 owner 新操作采用。
- **D815-04 / CON815-RETIREMENT** 承接 R815-04：原 Publication 后继 action 使用已有 `retire_completed`，核真实 terminal/PR/HEAD/payload 后只退役私有事务和其 gate；公共 PublicationFact 保留。未知或未完成动作仍由原 recovery 承接，无手工清理入口。

原 [Reconcile 合同](../../../trellis/skills/guru-team/packages/guru-reconcile-task-base/references/contract.md#managed-manifest-conflict-continuation)、[tools 合同](../../../trellis/skills/guru-team/packages/guru-upgrade-tools/references/contract.md#managed-manifest-preimage)、[Publication 合同](../../../trellis/skills/guru-team/packages/guru-publish-task-delivery/references/contract.md#completed-transaction-before-a-successor-action) 独占执行细节，README 只定位它们。直接补原合同的成本是 matching 分发及真实组合验证；避免第二恢复路径、长期状态与 hash 拼接维护。入口或必要 owner/API 发生真实变化时返回原规划/Architecture 重新判断。来源、前驱及关系见 [#815 追踪](../../requirements-design-test-contributions/815-manifest-conflict-recovery/traceability.md)，验证由 T815 承接。

## D850-03 / CON850-PLANNING：原 writer 与直接 consumer

Author requirements_ready经candidate assessment回solution_planning，plan_ready直接交Architecture final_plan，其实际结果紧邻Approval；默认链无Wording/receipt。Approval修订薄投影真实revision_actions到Author，由原owner按实际修订出口刷新依赖，不由脚本选择等义或实质route。delivery_content_revision承接原wording reentry的内容修订，保同Delivery/change_refs，不恢复退役字段/reader。原Activation、TaskCommit、committed Candidate及一次独立Check/fullReview顺序保持；token不作跨阶段批准或授权。精确版本由packages/MIGRATION-850单写。对应R850-03/T850-03。

## D856：原 Publish 异常的单点接续

- **D856-01 / CON856-CLASSIFIED** 承接 R856-01/02：原 Publish package 在 WorkflowError 定义处兼容接共享 CommandError，保原构造、code、内部 payload 和 except WorkflowError 消费。静态映射提供有依据的字段、安全提示和退出码；不从 message/payload/stderr 或任意异常属性生成公开数据。原抛错点明确 readiness_result_id 与 pr_body；缺乏具体字段依据时定位原步骤。catalog/commands 仅补真实 owner code 和实际 consumer。
- **D856-02 / CON856-BOUNDARY** 承接 R856-02/03：package 私有单一命令边界由 invoke、check、record、execute、recover 五个实际 entry 复用；CommandError 原样传播，未分类 Exception 转安全 internal_error／runtime／70。原内部恢复在边界之前消费，不截断合法 typed route；不吞 SystemExit/KeyboardInterrupt。migration 传播安全原异常字段及正确退出码，移除原 str(exc) 和固定 exit 3。shared command/io 及其他 package 不变。
- **D856-03 / CON856-CONTINUITY** 承接 R856-02/04：保持原事务、digest、公共 DTO、成功域、生命周期与恢复资格。已完成动作回读、未知外部结果先核同事务，不新建恢复协议。原 tools owner 采用完整 matching source 同步受管投影；local_candidate 明确正式 source-lock 未验证边界。实现、安装与真实外部效果分别判断。

采用原异常定义和一个 package 私有 unknown 边界，成本为静态映射、五个真实 consumer 及定向回归的维护。它不增加共享 catalog 读取、package 特判、状态或额外 I/O。实际需求若涉及跨 package 协议、owner、共享行为或新状态，返回原 Planning/Architecture 判断。来源为 #856；固定前驱及 R/D/T 关系见 [#856 追踪](../../requirements-design-test-contributions/856-publication-error-boundary/traceability.md)。

## D900：发布准备与同一事务执行

- **D900-01 / CON900-PREPARE**。Branch Review 结果和适用的 Architecture 资格进入 Publication。AI 完成 readiness 与 PR 载荷审核。确定性运行时校验前置并使用既有 readiness 槽记录结果。槽写入后，Delivery 由 reviewing 进入 publishing。
- **D900-02 / CON900-ACTIONS**。预览绑定确切候选、目标、载荷与待执行的远端动作。当前执行检查实际变化，复用原事务读回。变化实质影响待执行动作或载荷时重新准备和确认。
- **D900-03 / CON900-RECOVER**。已写 readiness 但无可恢复预览或事务时，适用 full_review 允许 Publication 回 reviewing 再生成当前预览。未完成的事务保留原引用、PR 归属和完成事实，只重新准备待执行部分。已合并按是否有正式 PublicationFact 交原 Merge 对应入口。
- **D900-04 / CON900-ADOPT**。当前 canonical Interface 明确选择新的准备与执行输入。转换原调用方，旧正常入口退出，完整前驱负责匹配版本的已执行操作恢复。分发与在途接续见 MIGRATION-900。

验证见 T900。历史版本及原结果保留各自的观察边界。

## D899 一次解析与精确后续读取

承接 [R899](../../requirements/current/task-delivery-lifecycle.md#r899-标准续接上下文)。同一公开命令组合现有 Task、session、C4/C5、登记 checkout 和 Delivery 读取。前次事实由当次依赖逐项核对，依赖失配后重建相应定位。显式只读结果不改变会话选择。结果中的错误指向既有读取或恢复负责人。

标准 Workflow 运行一次上下文解析。后续使用已定位对象读取精确官方 Delivery 和门禁适用性。存在 Publication PR 时通过原 repo-bound GitHub 读取核对状态。真实已合并先进入原恢复，实际 delivered 才能进入 Completion。可执行示例见 [Guru workflow 公开说明](../../../trellis/workflows/guru-team/README.md#读取当前续接对象)。

## D912 接收会话前置

Workflow 的 Explicit receiving-session continuation 统一协调初次派发、替换和接回。派发交接执行角色、原入口、确切对象、适用的候选和预期结果类型，并允许原会话 owner 执行必要的状态写入。接收者先读本会话实际状态，再按显式对象比对。只在原入口需要绑定且确实缺少 Task 时进入 Bind，只在原入口需要选择且同一 Task 未选择时进入 Delivery Selection。Branch Review 在独立 Architecture、资格判定及自身 recorder/invoke 首次依赖状态前校验。各原阶段合同保留其自身的权限及读序。实际调用者更换时重新应用适用前置。

## D929：独立审查执行事实与原writer

承接R929-01..06，保留D679/D694/D794原owner。执行前最小事实检查移到长authority前，独立语义读取顺序不变。原Review package的inspect-review-execution只查询固定对象/关系及职责所需目录操作；临时probe不改正式记录，只输出当次事实，不判质量或route，不落能力ledger。

按实际purpose区分职责：两种 Planning 评估均读取已有选择并拒绝冲突，即使指定 --probe-writes 也不探测写权限。candidate_assessment 只检查 prd.md 可读，允许尚无设计和实施文档。final_plan 检查 design.md。branch_review 核原完整写集。Bind/Selection使用common-dir/trellis/sessions，Review使用本Task task.json及同目录temp、原checkout/Delivery checkpoint；必要call-local carrier用后清理。launcher只补必要真实范围，候选与其他Task/refs不写。实际正式journey验证完整性，probe不承诺后续成功。

原session adapter分开projection读取、旧record读取、write_record、postwrite读取边界。Bind runtime通过stderr给操作/匿名位置/异常类别/可得errno，stdout/code保原语义；原bool已丢值不编造、不重probe猜原因。无原异常消息、payload/context key或机器身份。

原Architecture/Review合同明确合法design_facts在authority后读取，其他Task历史不当当前pass/污染；generic直接执行，caller基于本次handle/events诊断无反馈，同candidate按原checkpoint/public results只补缺步。保持一次判断两结果槽及前驱关系，不新增writer、调度服务或恢复状态。

本选择修正实际启动范围遗漏；额外writer拆分对本次结果不是必要条件，保原边界避免新交接成本。能力探测有一次临时I/O成本，换取提前定位；只探测实际职责，不扩展全.git写范围。平台注入实现和内部无响应底因未定位，不能宣称已修复。新owner/写集/持久状态需求回原Author/Architecture重评。

原tools owner成套采用matching canonical/installed/平台并保Task/session/peer，版本/恢复见[MIGRATION-929](../../../trellis/presets/guru-team/MIGRATION-929.md)。知识复用现current-knowledge，不改业务仓私有正文、不登记共享索引。测试T929区分真实行为、组件、安装；source存在不证明效果。

## D942：沿既有关系解析原 PR

本项由原 RDT owner 在 final_integration 整合并读回，状态为 `integrated_pending_review`。前驱为 Git `400d3d00fe147195aa8b83a798046000d66bf07e` 的本单元；来源、窄增加范围及关系见 [#942 追踪](../../requirements-design-test-contributions/942-pr-rework-identity/traceability.md)。

承接 [R942](../../requirements/current/task-delivery-lifecycle.md#r942同一明确-pr-返工与再发布)。原 `guru-publish-task-delivery` 仍独占远端事务及当前 readiness，公共 Task/Delivery store 仍拥有发布事实；C4 只拥有当前本地绑定。

- **D942-01 / CON942-RELATION**：返工与普通发布准备共用原 Publication 内的既有 PR 关系解析。来源为同一 Delivery 的公共 PublicationFact 或原合法事务，明确关系并存时须一致。按 repo/PR 读取 live PR，保 same repository、base、owner、head/lineage 与候选核对，再取实际远端 head branch。无已成立关系才进入原同分支发现。只有共享 PR/source 时复用 D635 的显式恢复，不向 return-to-Draft 增加另一种公开输入。
- **D942-02 / CON942-TRANSACTION**：原 Draft writer 绑定被返工候选的发布 head。仅工作流 metadata 的本地后继仍须原 reviewed-content 比较一致；实现内容变化回当前候选 owner。Draft 成功后公共 rework 清受影响 gates，Planning/身份/历史保持。same-plan resume 接受原 preimage 或已完成 postimage，读回同一 PR，补尚缺投影，不重做已成动作。原 `retire_completed` 核验前一操作完成后退役其私有事务，公共发布事实保留。
- **D942-03 / CON942-SUCCESSOR**：新候选经当前独立质量判断和 Publication readiness 后，后继准备仍使用同一 PR 与实际远端 ref。原远端/PR head 一致性、可支持的 fast-forward 关系、精确载荷、预览与确认保持。历史关系不能满足新 gate。真实候选、目标或关系变化保原 stale/identity 诊断及唯一 owner。

选择复用公共发布事实、原事务和 Shared Open PR recovery，是因为这些来源已拥有所需归属；额外 branch mapping 会复制责任并增加同步成本。维护成本限定于两个生产消费者、共享解析、公开说明及定向回归。若所需归属无法由现有公共事实表达，或需要改变 public I/O、持久化和 owner，返回原 Author/Architecture 重新判断，不扩展映射平台。

精确合同由 [Publication package](../../../trellis/skills/guru-team/packages/guru-publish-task-delivery/references/contract.md) 单写。原 tools owner 成套同步 matching canonical/受管投影，沿原路径保 Task/session；无 Task/schema 迁移。对应 T942。Planning 已有 no_architecture_impact 判断；本节不产生独立质量通过或实际 GitHub 效果。

## D960-01 / CON960-PLANNING：在原规划入口完成三次判断

[R960-01](../../requirements/current/task-delivery-lifecycle.md#r960-01--beh960-planning在决定前核实关键前提) 的三个决定点由现有入口分别承担：

- [Architecture 的 Adopted-mechanism review](../../../trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md#adopted-mechanism-review) 供作者与独立评审核对选型前提。优先使用适用证据，关键缺口才需要查源码或做当前阶段允许的小型验证。
- [Author 的候选与修订入口](../../../trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md#requirements-and-candidate-before-substantive-solution-writing) 负责一并修订受影响的读写、直接调用和恢复路径，撤掉只为旧选择服务的补偿，同时保留全部必要结果与既有调用方兼容性。机制改变时回到候选评估。
- [workflow §1.1](../../../trellis/workflows/guru-team/workflow.md#11-unique-author-and-global-sequence) 由主控在再次派工前纠偏。主控不代写规划，也不替代原独立评审。

把调查放在选择之前，可避免围绕错误前提逐项增加协调和维护成本。既有理由与修订出口已能承接这些判断，无须增加轮数状态或审批。实际调用或生命周期约束改变时，重评受影响的选择。原独立评审覆盖见 [D717](review-sufficiency.md)，验证见 [T960-01](../../test/current/task-delivery-lifecycle.md#t960-01--sc960-planning区分规划行为与方法效果)。

## D944：调用方收敛至 `#899` 只读入口与单向阅读职责

承接 [R944](../../requirements/current/task-delivery-lifecycle.md#r944标准续跑调用方收敛与同会话共享合同复用)，由原 RDT owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`，待提交后独立 `guru-review-branch` 复核）。

- **D944-01 / CON944-WORKFLOW-BREADCRUMB**：`trellis/workflows/guru-team/workflow.md` 独占 9 个活动态 `[workflow-state:*]` 简短提醒、`Phase Index`/`[trellis-continuation]`/`Caller entry details` 的共享合同复用提示与 `Explicit receiving-session continuation` 跨步骤顺序。保持 `companion-scripts.md#reading-required-contracts-in-full` 导航位于 `clear-technical-writing.md` 之前，保留 `Load the sole continuation` 句首表述，不修改上游 `inject-workflow-state.py` 或向 41 个 `SKILL.md` 批量复制读取规则。
- **D944-02 / CON944-CALLER-SINGLE-READ**：`guru-bind-task-session/SKILL.md` 与 `guru-establish-task-branch-binding/references/task-carrier-recovery.md` §6 统一改为 `bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .`（按需 `--delivery-record -`）与缺正文时按需执行 `python3 .trellis/scripts/get_context.py --mode continuation`；`guru-publish-task-delivery` 的冲突恢复读回保持原边界。
- **D944-03 / CON944-RECEIVING-CONTINUITY**：派发方在 `task_ref` 已知时一并传递给接收调用方。接收方先执行 `read-continuation-context.sh --root .`：`current` 匹配直接复用；同 Task/代际 `no_current_delivery` 以已校验 `task.task_ref` 与 `--root <task.checkout_path>` 直进 `guru-create-delivery:delivery_selection`；`no_current_task` 且缺失 `task_ref` 先调用仅需 `task_id`/`lifecycle_generation` 的 `guru-ensure-task-checkout` 取得 `task_ref` 与 `checkout_path` 后再发 `continue_session` 强制三元组查询（不含 `delivery_id`）；`binding_required` 因 `continuation.py` 在 checkout/Identity 校验前提前返回，按是否已执行 Ensure 补齐 Ensure（C4/载体缺失则走 `task-carrier-recovery`）+ Identity（`--root <checkout_path>`）后再进 Bind；`mode=explicit` 需显式 DeliveryKey 时同步通过 `--delivery-record -` 或 `inspect_task`（含 `delivery_id`）核验记录/profile/阶段；独立 Architecture 的两种 Planning 评估只读例外及冲突/终态/错误原 owner 停点保持不变。

选择直接复用现有 `#899` 只读入口与共享阅读规范，避免引入已读台账、缓存、锁、预算守卫或新脚本参数，零新增运行时复杂度。受管 dogfood、4 平台投影与 `.trellis/guru-team/extension.json` 唯一通过 `guru-upgrade-tools`（`install` + `local_candidate`）同步；本项经独立 Architecture 评估为 `no_architecture_impact`，不改 Architecture Baseline。验证见 [T944](../../test/current/task-delivery-lifecycle.md#t944续跑调用方收敛与定向验证)。

## D964：薄路由客观分流与精确 stale_identity 字段诊断

承接 [R964](../../requirements/current/task-delivery-lifecycle.md#r964规划局部修订定向路由与精确-stale_identity-诊断)，由原 RDT owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`，待提交后独立 `guru-review-branch` 复核）。

- **D964-01 / CON964-THIN-ROUTER**：`trellis/workflows/guru-team/references/routing.md#guru-task-plan-ready-router` 独占四项客观前置条件（来源为三种修订 profile 之一、当前调用上下文持有匹配 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出、`freshness_identity` 等于当前 `design.md` 原文字节 SHA-256、且 `impact_kind=architecture_impact` 时 `contribution_locator`/`contribution_identity` 仍匹配当前常规文件字节），全部满足才直接投影至 `guru-approve-task-plan:delivery_revision_reentry`，否则 fail closed 回到 Architecture `final_plan`。`workflow.md`、`workflow-contract.md`、`guru-author-task-plan` 与 `guru-approve-task-plan` 同步对齐，不修改 `plan_ready` public schema，不复制 step-local 审查者延续细则。
- **D964-02 / CON964-STALE-DIAGNOSTIC**：`guru-approve-task-plan/runtime/check.py` 按固定顺序独立校验 `task_ref` → `delivery_key` → `planning_paths` → `reviewed_content_sha256`（并保留 `typed_exit`）；`runtime/invoke.py` 拆分 `planning_paths` 与 `reviewed_content_sha256`（并保留 `owner_result` 与 `architecture_assessment`）。均沿用既有 `CommandError("stale_identity", <精确字段名>, <修复提示>, 3)` 与 `errors/catalog.json`，不新增持久化状态、账本或缓存。

本项经独立 Architecture 评估为 `architecture_impact` / `target_native` / `adr.required=false`，隔离贡献位于 [964-plan-revision-stale-identity.md](../../architecture/contributions/964-plan-revision-stale-identity.md)，并同步由原 Architecture owner 窄更新 `ARCH-CUR-058` 与 `change-contract.md`。受管 dogfood 与四平台投影由 `guru-upgrade-tools` 同步。验证见 [T964](../../test/current/task-delivery-lifecycle.md#t964修订重入与精确失配字段验证)。

## D976-02 / CON976-EVIDENCE-SUBAGENT：运行态证据与子代理协作落点

承接 [R976](../../requirements/current/task-delivery-lifecycle.md#r976运行态原始证据分离与单一职责子代理协作)（第 0 代起点 `origin/main@cec9945db1194a4453a6c8d672c972aced066658`，第 1 代续作起点 `origin/main@b87c24257461109d611225a2159049a0890bf759`），由原 RDT owner 完成 `final_integration` 并回读（状态 `integrated_pending_review`，待提交后独立 `guru-review-branch` 审核）。

- `trellis/presets/guru-team/spec/workflow/workflow-contract.md#phase-2--implementation-and-check` 单写两项完整细则：运行态原始证据统一落盘 gitignored 的 `.trellis/.runtime/guru-team/evidence/<task-id>/`（单一安全 `<task-id>` 路径段，在路径结构上隔离于顶层 runtime 控制子目录，并已由 `.gitignore`、`reviewed_content.py` 与 preset 事务忽略列表排除）并与规划正文分离；以及跨平台单一职责、显式独立上下文派工、顺序独占写/资源与事件驱动协作规则，与同节 D779 冲突写入暂停/恢复交接平滑衔接，保留独立审核首读隔离。同步将直接修改文件中残留的旧三平台 dogfood 表述更新为当前四默认平台（`Antigravity, Claude, Codex, and Cursor` / `four-platform dogfood`）。
- `trellis/workflows/guru-team/workflow.md#21-implementation` 仅作简洁入口声明与引用（同步指向 `.trellis/.runtime/guru-team/evidence/<task-id>/`），不复制长文，不增删 Skill、public DTO、schema、runtime 或 workflow marker。
- 受管 dogfood、4 默认平台（`antigravity`/`claude`/`codex`/`cursor`）投影与 `.trellis/guru-team/extension.json` 经 `guru-upgrade-tools`（`install` + `local_candidate`）同步；独立 Architecture `candidate_assessment` 与 `final_plan` 均判定 `no_architecture_impact`，不改 Architecture Baseline。验证见 [T976](../../test/current/task-delivery-lifecycle.md#t976运行态证据分离与子代理协作定向验证)、[#976 关系（第 0 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent/traceability.md) 与 [#976 关系（第 1 代）](../../requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/traceability.md)。

## D975：新增责任归属与切片纯粹性三方分工及单 SSOT

承接 [R975](../../requirements/current/task-delivery-lifecycle.md#r975新增责任归属边界独立交付建议与切片职责纯粹性)（第 0 代交付 PR `#979`，第 1 代续作起点 `origin/main@f8f5a415fe53c4e73208bebe6b35902ce6addbe9`），由原 RDT owner 完成 `final_integration` 并回读（状态 `integrated_pending_review`，待提交后全新独立子 Agent `guru-review-branch` 审核）。

- **D975-01 / CON975-CLARIFY-ALLOCATION**：`trellis/skills/guru-team/packages/guru-clarify-requirements/references/contract.md#delivery-scope-revision` 单写新增责任归属判据（以当前已接受合同为基准、禁止仅因可观察变化误判或改写旧锚点规避、本 Task 新增责任无默认二选、笼统免问与具体委托沿 `workflow-contract.md#interaction-budget` 区分）、带旧缺口/`checking`/`blocked` 切片上的独立交付建议与既有缺口处置三选（阻断必需验收不可延期放行）；结果沿既有 `source_selection`、`revision_refs`、`scope_action` 与 `scope_ref` 流转，不新增分配字段或台账。
- **D975-02 / CON975-CREATION-PURITY-SSOT**：`trellis/skills/guru-team/packages/guru-create-delivery/references/contract.md` 独占切片职责纯粹性 3 条准绳（独立用户旅程/依赖/兼容性/验收边界与拆分建议/强耦合保留理由、独立参数扫描矩阵或专项 QA 巡检归独立 QA Delivery 且功能必需验收留在功能片、职责混杂复用既有 `scope_revision_required` 返回原 Clarify），不新增公开出口、schema、前缀硬拦截或固定数量上限。
- **D975-03 / CON975-AUTHOR-REWORK-BOUNDARY**：`trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` 按引用承接 Clarify `#delivery-scope-revision` 与 `[Delivery Creation](../../guru-create-delivery/references/contract.md)`，不重复复述 3 条切片纯度规则，仅保留 Author 自身边界（same-slice scope rework 触发复核，职责混杂需重订范围时沿既有 `clarify_scope` 返回原 Clarify，不新增 profile、exit、schema 或台账）。
- 受管 dogfood、4 默认平台（`antigravity`/`claude`/`codex`/`cursor`）对应的 3 个去重公共 `skill_root` 及 `.trellis/guru-team/extension.json` 经 `guru-upgrade-tools`（`install` + `local_candidate`）同步；独立 Architecture `candidate_assessment` 与 `final_plan` 均判定 `no_architecture_impact`（`no_change`），不改 `docs/architecture/` 或根/current 共享索引。验证见 [T975](../../test/current/task-delivery-lifecycle.md#t975范围归属单-ssot-与受管投影定向验证) 与 [#975 关系（第 1 代）](../../requirements-design-test-contributions/975-scope-allocation-purity-gen1/traceability.md)。

## D1053-01 提交前的路径判断

对 R1053-01，guru-create-task-commit 结合 check-task-checkout-boundary.sh、分支和全部脏路径分类决定是否直接 prepare 和 invoke。仅 task-reviewed 进入隔离索引，unrelated-preserved 保持原状。两类阻断路径和不满足隔离条件的提交均不能自动执行。保留原 hook 和固定候选交接。验证见 T1053-01。
