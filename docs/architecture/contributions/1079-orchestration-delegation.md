# 节点处置职责修订提案

Task 1079-orchestration-delegation，D1 e7d97494-c6f2-4724-a992-0d7a7fc89988。下列两节为 proposed，分别对应 docs/architecture/03-domains/dag-local-dispositions.md 和 docs/architecture/adr/dag-local-dispositions.md，标题降一级，链接按目标目录解析。

|关注点|适用性和依据|
|---|---|
|authority-binding、constitution-binding|applicable。main@59148972329ad1cb6016cc3ac91dba0dcca9284e 的 guru-trellis-architecture、guru-trellis-design-constitution-v1、guru-trellis-architecture-change-contract-v1。整合 df695f1874dfa8253f83e2fd8044734942d2eafc 后按 [v2](../00-foundation/design-constitution.md) 核对职责与依赖。两次规划按 guru-maintain-architecture-baseline:planning:3.0，整合与提交审核按 6.0 / Delivery 4.0。|
|boundary-and-decision、owner-and-single-writer|applicable。R731、R883、R932、R965、R1057 的两端职责共同变化。原步骤保留写权，原架构维护者独占整合。|
|compatibility-and-exit、gap-and-deviation|applicable。target_native 同时替换两包和九步冲突条款，保留手动和无段确认。无新偏移，无旧路径并行维护。|
|parallel-scope、evidence-and-freshness、review-and-promotion|applicable。此贡献只拟写上述两处。按 guru-trellis-architecture-convergence:repository:1 对照候选、设计及当前版本。工程验证后核实目标现值并写回读回，提交后独立核实完整差额。分发与真实执行分开取证。|

## 编排中的节点处置职责

**协调者判定终点并核证结果，目标仓原步骤执行写入。** DAG 和 Sequence 共用[编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)。本轮人类明确要求执行处理时，常规两段交付随选定节点和各仓 selected_base 生效。明确早停、保留及直接真人条件优先。委托只存在于当前对话。

1. 协调者核实身份、模型、依赖和基线，展示影响后同轮派发就绪节点，增量核对加单。各节点独占顶层会话、工作树和分支。原步骤完成语义判断与前像核对，按 [Interaction Budget](../../../trellis/presets/guru-team/spec/workflow/workflow-contract.md#interaction-budget) 展示预览。每次只执行本段匹配的调用，核对正式出口和实时结果，直至 Ready PR 或更早终点。恢复保持原身份。
2. 两包均由 Clarify 核对并同步本单已收敛正文和最小审核评论，回读后按当前入口的公开出口返回局部就绪审核、全链 Intake 或任务范围续接。仅 DAG 允许原 Git 执行者处理失效注册。越界写前停报，协调者合并同类请求并继续独立工作和观察。
3. 安全空闲后，协调者组织三名独立只读代理审核分叉点至当前 head 的同源快照。原节点退稿修复并重推，重新核验。只读代理不能代替开发或正式门禁。
4. 盲审和实时合并条件通过后，同仓唯一集成负责人安排绑定 PR 与预期 head 的连续合并和收尾。若 Completion 返回 additional_delivery_required，在原节点、基线与专属工作树和分支上切回第一段。新 PR 在合并前重新盲审并核验实时条件。原步骤仅清理专属、干净、未占用且未要求保留的资源。协调者跨源核实交付、源单、归档和资源处置后，才释放硬依赖或推进串行链。

ARCH-DOM-DAG-LOCAL-DISPOSITIONS · guru-maintain-architecture-baseline · issue-orchestration-1079。对应 [ADR-DAG-LOCAL-DISPOSITIONS](../adr/dag-local-dispositions.md) 与 RDT-DES-ISSUE-ORCHESTRATION。来源 #883、#932、#965、#1057、[#1079](https://github.com/castbox/guru-trellis/issues/1079)。整合与独立审核分别核证。

## ADR-DAG-LOCAL-DISPOSITIONS：按连续执行段协调节点

**采用 target_native。** [共享方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md) 定义处理请求和两段派发，两个入口分别维护图与链的调度。原负责人依目标仓统一判据，在精确预览与本段匹配时消费段指令，保留语义判断、事务校验和恢复。无段指令沿原确认。真实例外只暂停受影响动作。每次调用单独核对预览。下一切片可沿同一节点继续交付，合并仍须绑定新 PR 和新 head。

逐项等待会截断常规交付。仅改协调者仍会留下步骤停点，复制到各包又增加维护成本。集中判据、按标题读取一个宿主及所需附录，可让步骤保持简短。按入口区分澄清出口，可避免局部补充误启全链或丢失当前任务。三视角增加只读工作，但能核对 CI 和子会话声明无法证明的候选覆盖。复用仍适用证据，变化后复验。沿用原生等待和工具，不增加调度器、授权记录或公共字段。

依据 ARCH-FND-002、ARCH-FND-005 及[原 Intake 决定](issue-review-intake.md)。[#1079](https://github.com/castbox/guru-trellis/issues/1079) 将 #883 的收敛正文处置扩至双包及最小评论，失效注册仍限 DAG。保留 [#1057](https://github.com/castbox/guru-trellis/issues/1057) 对 #932 逐次派发的替换、创建核验及 #965 双宿主。宿主、范围、接口或职责变化时复评。原维护者 guru-maintain-architecture-baseline，版本 issue-orchestration-1079，分发与实际运行分别取证。
