# D1 主动解阻设计

## 1. 设计目标、需求承接与内容基线

本批覆盖 [PRD](prd.md) A–C 与整体 AC01、AC02、AC03。显式开发基线 B 取 main@59148972329ad1cb6016cc3ac91dba0dcca9284e，规划 H0 与 B 相同。提交后审核 B..H 完整差额，PR 目标 main 独立核实。按 docs/architecture/README.md、00-foundation/design-constitution.md 和 06-governance/change-contract.md，候选评估选 target_native，沿用 ADR-DAG-LOCAL-DISPOSITIONS。

## 2. 当前系统、边界与目标差额

首片，无前序。两包已共享失败调查、静默观察和停妥规则。仅查路径和原操作恢复入口仍可能把偶然同路径改动当成依赖。把必要性判断移到定性之前，保留内部 worker 上报边界、原仓所有写入权及真实承诺。无服务或数据改造。

## 3. 来源设计处置（唯一）

下表来源为 [#1081](https://github.com/castbox/guru-trellis/issues/1081) 实施方案及架构约束。全部沿用现行来源，不需上游变更。

|条款与承诺|处置与落点|依据与影响|
|---|---|---|
|1.1 四类触发和依赖|retain，§4 共享主干|在误扩图前查证，日常错误不增调查|
|1.2 同范围简化与修复|retain，§6 工程路径|按规划有无实质变化回到原阶段，保留测试|
|1.2 明文、硬约束或硬前置|retain，§6 裁决路径|同一请求包含影响，避免越权改范围|
|1.2 Ready 与 Schema2|retain，§5–6|先退 Draft，来源、整体、切片按序更新，避免旧结论放行|
|1.3 有界等待与安全终局|retain，§7|依实时状态推进，保留失败传播和串行位置|
|2.1 子提示、短入口和条件读取|retain，§4–5|统一依据，按标题加载，减轻重复阅读|
|2.2 架构、RDT 与受检锚点|retain，§8–9|保留现有单元、宿主、调度、盲审和终态语义|
|架构与反防御约束|retain，§4|工具仅执行与供证，无新增状态或审查者|

## 4. 模块、职责与设计取舍

trellis/presets/guru-team/spec/workflow/issue-orchestration.md 的 Minimal Child Prompt 增一句源头核查。Overall Responsibility And Active Unblocking 用动作、边界、信号组织。仅在 PRD A 所列四类触发点，用仓库绑定的 gh 读有效条款及修订，以 git、rg 跟踪入口、注册、装配和实际使用，核对原始目标与首失败。区分明确验收、design_constraint 与 advisory 或实现选择。说明省去后具体哪个承诺失败，不能凭一次空检索判退役。证据不足先定向补查。只靠子会话声明会重现误判，每轮全查则浪费常规路径开销。

两个包的 SKILL.md 只给短调用点，references 下 dag-contract.md 和 chain-contract.md 分别落实局部传播和保位。共享规则分清真实硬前置、工作级输入、自引耦合与已失效引用，禁止仅凭同路径扩图。保留配置或限定 ADR 已有解的自主决策。

## 5. 接口与数据

从两项显式 conversation 入口读同一 provider 的共享及包主干、当前宿主适配器，异常按标题补读 Supported Workflow Recovery And Interruption Resume。协调者给同一会话发送证据和具体动作，原负责人返回实际状态与测试、门禁退出码。原生工具独立观察并核实。既有七个出口和 skill-interface-1.9 不变。无新脚本、字段、审批或授权存储。

## 6. 执行顺序、正常分支与结构化错误返回

开放 Ready PR 要纳入未审改动，先由 guru-publish-task-delivery 的 delivery_return_to_draft 回 Draft 和 implementing。以下按实际阶段进入，非 Guru 仓遵从其对应门禁。

1. 工程路径。保留有消费者的承诺与测试，同单修根因。无消费者建议或方案耦合在范围内删减，已移除历史项按有效来源刷新。仅改装配且规划不变时留在 implementing，checking/reviewing 经 guru-review-branch 的 implementation_required 返回。重跑测试、提交和独立审核。
2. 实质改规划。implementing 用 delivery.py rework 的 --input 指定 target_role=planning 后进 delivery_content_revision。checking/reviewing 用 planning_stale(reapprove_plan) 进 delivery_approval_revision。未发 Ready 的发布准备策略缺口从 delivery_prepare_publication 的 planning_revision_required 进 delivery_delivery_plan_revision。planning 按缺口选内容、架构冲突或审批返工。机制变化经 Author requirements_ready、Architecture delivery_task_impact_sync（planning，candidate_assessment）、Author delivery_solution_planning 的 plan_ready、同一架构入口 final_plan、Approval、Activation 后复验。
3. 裁决路径。拟删除明文或约束、真实冲突或硬前置取舍仅一次呈现证据、首选和对范围、承诺及图的影响。保留则同单修复，仅调整架构走原 ADR 和规划，外部条件单独按决定处理。来源变化由原 Clarify 按 issue-content.md 的 issue_body_edit 核原文、gh issue edit、回读。无需写回的有效修订直接核实并承接。
4. 范围刷新。Clarify 直接调用 delivery_active_task_scope_change 或 delivery_task_scope_revision，Author task_scope_requirements 写根 PRD，Clarify task_scope_requirements_acceptance 经 accept_scope 返回带 task_key 的 scope_ready。依据 scope_action，保留片更新 scope_ref，implementing 通过 rework，否则原负责人走 delivery_scope_revision。planning 归 Activation、checking 归 Branch Review、reviewing/publishing 归实际中断步骤。进入 Author delivery_active_task_scope_change 和架构至激活链。整片退役由 implementing 执行 stop，其余原负责人走 delivery_scope_withdrawal，停止结果交 Completion。历史交付保留，未变范围继续原步骤。

## 7. 真实兼容、事务衔接与切片集成（按需）

未知副作用先查原事务，不重复发送。已知失败保留原结果和身份。复入只刷新受影响事实。等待核责任人、条件和复查时点。到期读取真实状态，未变静默，失效重判。DAG 保留合同局部限制、槽位和两种失败策略，Sequence 严守 complete-before-next。无可行工作且全部安全 IDLE、操作结清并核旧计时器后才返回 dag_blocked 或 chain_blocked，按 PRD C 报告同运行恢复条件。无新兼容层。

## 8. 验证设计

V1 对应 AC01，两个真实 Agent 独立从双包入口做合成多轮处置，先给失败事实，再按实际选择返回查证和执行结果。观察同路径外部改动在建议、明文、修订和真实调用下的差异，核验退草稿、重规或范围更新。V2 对应 AC02，改变故障类型、输入和等待条件，核对静默、单点裁决、独立推进和保位。V3 对应 AC03，既有发现与安装单测加共享区段可达性检查，检查投影和 CI。结构不能证明语义，合成判断不证明真实宿主或生产效果。证据充分即止。

## 9. Canonical 引用、本轮差额与实际未决项

按 PRD §7 列出的 docs/{requirements,design,test}/current/issue-orchestration.md 更新 R932-01、R731-02..05、D932-01、D731-02..04、T731-01..04。docs/architecture/contributions/1081-orchestration-unblocking.md 拟写 ARCH-DOM-DAG-LOCAL-DISPOSITIONS 完整职责，原负责人在提交前整合并读回。现有 ADR 的调度与写入分工不变。无待决项。
