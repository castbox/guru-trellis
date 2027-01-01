# 编排职责、证据和恢复

RDT-DES-ISSUE-ORCHESTRATION · D731、DAG/Sequence协调闭环 · issue-orchestration-1081 · current

原维护者 guru-maintain-requirements-design-test-ssot。关系为 RDT-REQ-ISSUE-ORCHESTRATION → RDT-DES-ISSUE-ORCHESTRATION → RDT-TST-ISSUE-ORCHESTRATION。运行条件见 [共享编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)，职责见 [ARCH-DOM-DAG-LOCAL-DISPOSITIONS](../../architecture/03-domains/dag-local-dispositions.md)。

## D731-01 / CON731-OWNER：单一执行定义

按 ARCH-DOM-DAG-LOCAL-DISPOSITIONS 与 ADR-DAG-LOCAL-DISPOSITIONS，入口给出执行顺序与检查清单，图和链合同各自定义调度与七个出口。[共享方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md) 定义本轮处理意图、两段派发和核证规则。目标仓 [Interaction Budget](../../../trellis/presets/guru-team/spec/workflow/workflow-contract.md#interaction-budget) 统一规定各原步骤如何比对显式段指令和实时预览。先在 Conditional Reference Appendix 和包级 Conditional DAG Capabilities 或 Conditional Chain Rules 停读，追加当前 Host Adapter。按实际条件补读环境、恢复、迁移、接口、联调、动议或早停段。正文完整且适用时复用。

协调者判断范围、调度和证据，工具执行精确操作。原生观察沿用同一合同，不另设后台调度、授权记录和进度存储。新增成本限于入口维护、独立审核与事实读取。接口、执行者或宿主能力变化时复评。

## D761-01 / CON761-NORMALIZE：唯一规范图

原 DAG package 的 SKILL/interface/dag-contract 定义 repositories 会话映射，key 为 canonical owner/repo，value 可给 project_path/base_branch。节点提供 repository、issue、depends_on；图内键和资源/完成引用归一为 owner/repo#N。仓库缺项读实际项目和 remote；多仓裸整数只有唯一上下文可确定时才解释。歧义和矛盾先解决受影响选择，再判断重复、自边、外部前驱与 cycle。原单仓输入展开为同一规范图，不引入第二 parser、scheduler、公共 schema 或持久协调状态。

原 DAG owner 从动议正式绑定解析成员及职责。初始需求就绪作为事实前置，最终总控依赖实际工程完成，避免把工程引用产品需求误作最终验收依赖。共享方法不拥有成员或图调度，Sequence 不扩大为跨仓。

## D761-02 / CON761-PER-REPO：绑定贯穿始终

按 owner/repo#N 传递本仓项目、remote、selected_base 和独立写入位置。全局预留槽位后才创建，结果未明保留占用。恢复按会话、原指令及仓库事实核对，不重建子会话。DAG 原合同核算等待者与解阻槽位，正常入口 Mock 仅替换网络响应，真实联调要求目标业务调用成功。部署或健康探针不足以建立该事实。

## D761-03 / CON761-PROVISION：环境是 admission 前置

只读 preflight 先发现缺口。live/auto 经原语义与动作边界，依据本轮实际工具 schema/支持 UI 选择 clone/登记或具体用户步骤；不虚构项目登记或信任 API。建立后回读 saved project 和 Git 事实。创建、用户信任和 setup 需求分别核验；只有真实运行依赖才配置 setup。私有状态编辑与代点信任不属于实现路径。

环境阻塞在原会话维护，不制造图错误或永久全图停止。原 failure policy 决定独立节点 admission，受影响节点和后继等待具体条件。补齐后刷新受影响事实并续原 run/child，初始 clean/base 检查不得误用于已运行的 dirty worktree。

## D965-01 / CON965-DUAL-HOST：宿主与观察

对应 R965-01。Codex 传 target.type=project、projectId、environment.type=worktree、起点及 child_model/child_thinking，正式绑定后立即零超时快照，保留 host、游标，以 wait_threads 每轮最多等待 60 秒。Antigravity 通过 ConversationService/CreateConversation 指定项目、环境、标签、模型与四段提示。用 ListConversations、GetConversation 及 transcript.jsonl 或 transcript_full.jsonl 核状态，schedule 和 manage_task 仅维护有界单次唤醒。沙箱拦截 localhost HTTP 时只将该调用移出沙箱重试。跨顶层消息不可用时给出 `[<title>](conversation://<conversationId>)` 与精确指令，不探测未公开接口或重复创建。

auto_started 交付正式或待决绑定与即时观察条件。Sequence 每次事件或超时均完整核对，DAG 批量覆盖未完成节点，增量读取变化和到期事实。恢复补查空窗，不重启旧 automation。结束前取消残留唤醒，保留会话。

## D932-01 / CON932-TASK-CREATION：单节点段内执行

对应 R932-01。四段提示给出本单目标、执行段、约束和停机信号。原步骤核对仓、Issue、基线、实际隔离工作树及分支。通过语义门禁和写前校验后，以普通文本展示精确动作。匹配当前段时，原 Create Task 负责人预检、创建或恢复同一结果，再接续规划激活、实施、提交和审核。协调者核对实际绑定。子提示要求顶层会话先核附带阻碍的调用方和范围，在本单简化派生方案或携证报告承诺冲突。真实整合按 D917-01 触发。由 guru-reconcile-task-base 按当前阶段的公开 profile 验证候选、整合提交并衔接受影响门禁复验。每次确认仅覆盖展示的调用，执行器只接收既有参数并校验适用的前像或预期 head。越界或例外只暂停受影响动作。

发布负责人独占分支推送与 Ready PR 创建或更新。准备后将 preview_identity 传给执行入口的 --confirmed-preview-sha256，保持 remote_head 前像。盲审返工先以退稿预览的 confirmation_identity 传同名参数，在原 PR 恢复 implementing 后修复、提交、复审和重新发布。节点用普通文本报告阶段、PR、head、检查与 CI、待处理事项。

## D1057-01 / CON1057-REVIEW：固定范围的交叉盲审

协调者在目标仓求 selected_base 与 headRefOid 的 merge-base。在同一提供方用 guru-review-change 的 standalone / committed_range 指定目标绝对路径、分叉点和该 head。capture.sh 捕获后派发三个独立空历史只读代理，先按目标架构权威审变更与适用跨栈规范的全部约束（见 [D1077](behavior-validation-method.md)），再独立核需求分支、测试真实入口及跨层证据。协调者整合后由 invoke.sh 验证连续性。若盲审发现无消费者机制或跨单耦合，协调者先按 D731-02 核查必要性，再将可执行发现一次性交回原会话。退出码 0 且 reviewed 证明完成审核，放行另需充分覆盖、零待处理问题、当前 PR 身份、合并资格及整组 statusCheckRollup 按 Merge 规则通过。原节点修复后复核变化，避免相同 head 无依据重审。

## D917-01 / CON917-MERGE-NOTICE：派发与原阶段判断

R917-01 由 [共享编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md#fresh-merge-gate-and-integration)和 [Guru workflow](../../../trellis/workflows/guru-team/workflow.md#fixed-content-and-actual-integration)承接。共享方法负责核对合并事实并在原派发中传递用户的原条件。执行会话以原阶段入口核对其当前适用的事实。通知和目标推进不自动改变阶段。确认存在实际触发条件时，原阶段负责人把精确目标交给原 Reconcile。

两处直接调整分别覆盖协调派发与直接通知。复用 [ADR-028](../../architecture/adr/028-fixed-content-baseline.md) 的固定候选与现有整合职责，继续以原合并资格、任务边界和证据适用性处理实际推进。T917-01 至 T917-03 按临时仓库的真实 Git 事实及实际 Agent 动作验证。

## D761-04 / CON761-INTEGRATION：各仓原事务责任

同仓仅一 integration owner，直到该仓原 merge 结果和紧邻必要 shared-base closeout 有已知 disposition；原 expected-head、gate 与未知操作恢复不变。无跨仓硬依赖或资源组时，各仓原 child/事务可分别推进，协调者继续观察全部 admitted 工作。原单仓流程只有一个此 owner；不新增共享锁、队列、持久owner表或语义owner。按仓责任已可完整覆盖独立Git/GitHub目标，故不再把原单仓等待扩为全局等待。真实共享资源仍按原排它条件处理。

## D1057-02 / CON1057-CLOSE：原事务与独立回读

第二段绑定 PR 和已审 head。原节点按 expected-head 执行 Merge。若 Completion 返回 additional_delivery_required，按原任务范围创建下一 Delivery。同一节点、selected_base 与专属工作树和分支上重新按第一段匹配预览，完成规划、激活和新 Ready PR 发布。新 PR 在合并前停下，另经盲审和 Fresh Merge Gate，第二段重新绑定 PR 与 head。整体完成才由 Closure 关闭 exact_source 或按已审决定保留。通过 acceptance_finish 后，Finish 归档、提交并推送记账 PR，核对预期 head 后合并并封存资源。清理从同一 common-dir 外部保留工作区执行，normal 只处理封存的 Guru 资源。caller_owned 另需明确选中、委托覆盖、专属干净且无占用。保留脏、共享和兄弟资源。协调者从 Git、GitHub、原门禁和宿主核查 R1057-02，Squash/Rebase 关联实际落地提交，Release 追加标签、发布和资产证据，合法保留须有具体依据。

## D731-02 / CON731-LOOP：目标与结果闭环

按当前终点核对剩余义务。顺利时轻量观察。有缺口时按需调查、商讨、协调资源、要求原负责人修正或组织独立审核。缺少建议时主动查能力、入口、前置和独立工作。发出指令后再核结果。

命中 R731-02 时，协调者以仓库绑定的 gh 对照目标、现行 Issue 与修订，用 git 和 rg 追踪真实调用、注册和装配，核对失败结果与适用范围。明确省去步骤的影响，区分已接受硬前置、工作输入、派生耦合和失效引用。孤立的路径交集或空检索都不足以定性。

在既有约束内将证据和可执行动作交回同一会话。范围与约束不变时，可简化仅由 advisory 或实现引出的无消费者机制，有调用的承诺保留测试并修根因。既有配置或限定 ADR 能解决时自主推进。常规报错、刷新及短时限流走原轻量路径。对无消费者但属明文验收或 design_constraint 的附带项，提出一次保留或退役请求。真实产品或硬约束冲突、硬前置取舍也只就未决事项提问。协调者通过原生有界等待核实原门禁结果和退出码。代码、阶段命令与正式结论均由目标仓原负责人处理。

## D731-03 / CON731-RECOVER：已知失败与不确定操作

结果未知的发送/创建/merge先核原操作和真实记录，不能盲目重复。原事务已知终止且不可恢复时，保留首次失败和同一 Issue、Task、Delivery。原负责人核实修正输入、路径或前置后可用的公开入口。保留停止条件与必要 producer，不代修框架或替代门禁。

协调者在[共享主干](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md#overall-responsibility-and-active-unblocking)判断去向。触发返工或范围刷新时，按需读取[恢复小节](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md#supported-workflow-recovery-and-interruption-resume)，同一子会话按实际阶段执行。

|发布状态与缺口|原负责人动作与下一步|
|---|---|
|要改已发布候选，原开放 PR 为 Ready 或 Draft，远端头与当前候选相同|Publication 调 `delivery_return_to_draft`，核实同一 PR 为 Draft 且阶段回到 `implementing`，再改候选或返规划。|
|`publishing` 已有 `publication_prepared`，无开放 PR 或原 Draft 仍在后继候选的前驱提交，须改实现或做与 `delivery_policy_gap` 无关的规划减法|Publication 重入 `delivery_prepare_publication`，经 `implementation_required` 回到 `implementing`。若需改规划，实施负责人用 `delivery.py rework --input` 指定 `"target_role": "planning"`，交 Author `delivery_content_revision`。|
|发布准备发现 `delivery_policy_gap`|由同一准备入口经 `planning_revision_required` 交 Author `delivery_delivery_plan_revision`。|

后继候选 H2 尚未推送时，核实同一 Draft 和远端仍为 H1、H1 是 H2 祖先且预览属于 H2。保持 H1 不变，不重复退稿。若需刷新范围，直接进入下述流程，由实际中断的发布负责人接续。

1. 规划有效则修复实现并复验。实质机制改变时，原阶段返规划，依次走候选架构评估、方案、最终架构评估、审批和激活。仅改变架构约束时走原 ADR 与规划。工程自检和知识整合后提交，绑定候选再由独立 Branch Review 产生 Check 和完整审核结果。
2. 若裁决要求修改 Direct Source，子会话的 Clarify 经 `issue_body_edit` 核实实时原文、在指定仓执行 `gh issue edit` 并回读。其 `refresh_context` 交原 Sync Base 只读刷新，沿 Discovery 返回原调用方。若有效修订已生效，跳过提问和写回，直接核对本地范围。
3. 范围滞后时，Clarify 对受影响的当前切片用原 DeliveryKey 调 `delivery_active_task_scope_change`。无需当前切片时才用 TaskKey 调 `delivery_task_scope_revision`。Author 更新根 PRD，Clarify 审核并执行 `accept_scope`。原阶段负责人消费带 `task_key` 的后置 `scope_ready`，对保留切片重绑 `scope_ref` 并重规。
4. 整片撤回时，`implementing` 的实施负责人执行 `delivery.py stop`，核实停止后将原 `task_ref` 和从返回身份投影的 `task_key` 交 `guru-review-task-completion:delivery_completion`。其他阶段由原负责人走 `delivery_scope_withdrawal`，将 `delivery_stopped` 交同一入口。保留历史结果，整片停止不代表整体完成。
5. 复入时仅重核受影响结论和未决操作。两包均按 D883-01 同步已收敛的正文和最小审核评论，仅失效注册清理限于 DAG。

## D731-04 / CON731-WAIT：等待和终局

确认真实硬前置后，按决定有界等待、调整已获准的图或安全收口。当前会话记录等待条件、责任方及复查时点。实际外部条件和等待有效性优先于子会话文字是否变化；结束/超时/责任方退出/复查失效使旧等待不再足够，重新进入目标与缺口判断。通知去重不抑制事实复查。

真无路径时只暂停实际受影响工作。DAG 按 failure_policy 处理独立工作，合同输入只限制消费步骤。Sequence 保留当前位置。完成解阻判断，确认无可推进工作且无有效等待后，按 Settlement And Resume 核证全部已准入会话安全 IDLE 和操作结清；旧计时器由原负责人停止并回读。条件补齐后恢复同次运行。保留当前用户停止条件和所有原权限边界。

## D883-01 / CON883-LOCAL-DISPOSITION：处置与观察的责任交接

R883-01 由 [共享编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md) 定义运行条件和顺序。两个入口按条件加载恢复附录，由协调者判断并复用原生消息、观察和回读。消息需要确认且独立工作尚未收妥时，协调者使用宿主已有的非终结消息，然后回到同一轮观察。DAG 的依赖、槽位和失败传播仍由本地合同拥有，Sequence 保持串行。

仅 DAG 的原节点执行者预览并清理失效 Git 注册。两包的 Clarify 均核对原单实时前像和已审载荷，通过指定仓 gh 执行 issue_body_edit 及最小评论同步。逐项核对回读字节，按实际 profile 消费公开出口。issue_readiness_supplement 将 supplemented 交回 Readiness 的 issue_review_return。全链 Intake 按 refresh_context 刷新。建 Task 后沿当前任务范围续接，仅刷新受影响结论。外部变化写前停报并重新核对。工具提供事实或执行，不赋予业务权限。保留既有目标仓规则；新增边界不引入公共字段、持久授权或调度器。关联架构：ARCH-DOM-DAG-LOCAL-DISPOSITIONS、ADR-DAG-LOCAL-DISPOSITIONS。实际验收由 T883-01..04 承担。

## D731-05 / CON731-VERIFY：事实工具与行为验证

真实协调Agent从显式公开Skill入口读取合成目标/事实/边界。隔离provider只读取事实、传递实际选择的操作并返回结果；需要理解自然语言的子会话处置由真实Agent承担，禁止用keyword/oracle或机械状态推进代替。host-only预期不进Agent上下文。fixture仅证明隔离协调行为，不证明真实app或生产业务。

测试私有源沿既有package tests边界，原安装owner维护共享spec和公共包投影；不修改public I/O。candidate、installed、行为和外部效果各用自己的证据，普通变更不继承完整发布矩阵。


## 来源与适用边界

[#1081](https://github.com/castbox/guru-trellis/issues/1081) 细化受阻判断、原负责人处置和复验。[#1079](https://github.com/castbox/guru-trellis/issues/1079) 统一处理请求与段内确认，扩展 #883 的正文处置至双包和最小评论，失效注册仍限 DAG。保留 [#1057](https://github.com/castbox/guru-trellis/issues/1057) 对 #932 逐步派发的替换、#965 双宿主、[#917 同步条件](https://github.com/castbox/guru-trellis/issues/917#issuecomment-7100737709)、#731 整体责任与 #761 跨仓语义。同仓编号均指 castbox/guru-trellis。前驱见同路径 Git 59148972329ad1cb6016cc3ac91dba0dcca9284e。原 f52e54e75f1e20b60f1b83ef8832f69b4ed112d3 中的 2026-11-15 监督修订不证明 #847/#848 交付。本文由 1081-orchestration-unblocking 隔离贡献经 final_integration 整合，提交后独立审查及实际运行结果另核。
