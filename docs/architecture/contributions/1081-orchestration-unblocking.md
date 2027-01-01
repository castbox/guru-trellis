# 节点处置职责候选

Task 1081-orchestration-unblocking，D1 7116c9f9-3d38-431c-b844-5c5e01dd0e52。状态 proposed。以下九项均 applicable。

- authority-binding、constitution-binding。main@59148972329ad1cb6016cc3ac91dba0dcca9284e，guru-trellis-architecture、guru-trellis-design-constitution-v1、guru-trellis-architecture-change-contract-v1。按 guru-maintain-architecture-baseline:planning:3.0 两次绑定各自候选。规划沿用当时的 v1。整合 main@df695f1874dfa8253f83e2fd8044734942d2eafc 后按 guru-trellis-design-constitution-v2 核对职责内聚、无投机机制与低耦合。整合 main@31509a14fda6aa3c8b0af6ab140d6e154b291871 时保留 #1079 的两段委托与双包同步边界。
- boundary-and-decision、owner-and-single-writer。依据 #1081 与 RDT-REQ-ISSUE-ORCHESTRATION，target_native 延续 ADR-DAG-LOCAL-DISPOSITIONS。由协调者补充排障前判断，目标仓执行职责不变。
- compatibility-and-exit、gap-and-deviation。双包同步替换笼统的升级条件，保留现有入口和七个出口。以合成反例验证实际判断差额，无旧路径并存或新增 GAP。
- parallel-scope、evidence-and-freshness、review-and-promotion。仅拟写 docs/architecture/03-domains/dag-local-dispositions.md。其他任务隔离。原维护者按 guru-trellis-architecture-convergence@1 核实当前目标和工程结果，提交前整合并回读，提交后独立对比。分发和合成场景不证明外部效果。

下节为目标完整正文，标题升一级使用，链接按目标位置解释。

## 编排中的节点处置职责

**协调者判定终点、只读查证并跟踪结果。同一子会话的原负责人改代码、执行目标仓阶段命令并复验。** DAG 和 Sequence 共用[编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)。本轮人类明确要求执行处理时，常规两段交付随选定节点和各仓 selected_base 生效。明确早停、保留及直接真人条件优先。委托只存在于当前对话。

1. 协调者核实身份、模型、依赖和基线，展示影响后同轮派发就绪节点，增量核对加单。各节点独占顶层会话、工作树和分支。原步骤完成语义判断与前像核对，按 [Interaction Budget](../../../trellis/presets/guru-team/spec/workflow/workflow-contract.md#interaction-budget) 展示预览。每次只执行本段匹配的调用，核对正式出口和实时结果，直至 Ready PR 或更早终点。恢复保持原身份。
2. 两包均由 Clarify 核对并同步本单已收敛正文和最小审核评论，回读后按当前入口的公开出口返回局部就绪审核、全链 Intake 或任务范围续接。仅 DAG 允许原 Git 执行者处理失效注册。越界写前停报，协调者合并同类请求并继续独立工作和观察。
3. 常规错误由原负责人静默修复。外部依赖存疑、附带失败重复、拟接受阻塞或盲审发现跨单耦合或无消费者机制时，协调者在派发处置前核实现行来源、全仓调用和失败事实。说明省去步骤会破坏哪项承诺，再向原节点发送证据与具体指令。涉及明文承诺或规范性约束的取舍、真实冲突或未决硬前置时，协调者携证据提请一次裁决。
4. 原节点按现行约束简化无消费者的派生方案，保留并修复有调用的承诺。改已审候选前，原发布负责人按实际阶段返工。已发布候选先退稿并回到实施。尚未推送的后继候选由发布准备负责人接续，保留原草稿和远端头。若须改来源，由原 Clarify 写回并刷新上下文。修订已生效而本地滞后时直接刷新范围和切片。整片停止后由 Completion 核整项义务。
5. 安全空闲后，协调者组织三名独立只读代理审核分叉点至当前 head 的同源快照。原节点退稿修复并重推，重新核验。只读代理不能代替开发或正式门禁。
6. 盲审和实时合并条件通过后，同仓唯一集成负责人安排绑定 PR 与预期 head 的连续合并和收尾。若 Completion 返回 additional_delivery_required，在原节点、基线与专属工作树和分支上切回第一段。新 PR 在合并前重新盲审并核验实时条件。原步骤仅清理专属、干净、未占用且未要求保留的资源。协调者跨源核实交付、源单、归档和资源处置后，才释放硬依赖或推进串行链。
7. DAG 按失败策略传播局部暂停，工作输入只约束消费工作。Sequence 保持严格串行。协调者通过原生有界等待核实执行结果，到期复查实际外部条件。仅在无可推进工作、无有效等待且所有节点和操作均安全停妥后报告整体阻塞。

共享判断避免两包各自解释承诺，额外检索限于触发点。主干保留判断和核验信号，返工与范围刷新的阶段细节按需加载。来源职责、调度或阶段接口变动时复评。

ARCH-DOM-DAG-LOCAL-DISPOSITIONS · guru-maintain-architecture-baseline · issue-orchestration-1081。对应 [ADR-DAG-LOCAL-DISPOSITIONS](../adr/dag-local-dispositions.md) 与 RDT-DES-ISSUE-ORCHESTRATION。来源 #883、#932、#965、#1057、[#1079](https://github.com/castbox/guru-trellis/issues/1079)、[#1081](https://github.com/castbox/guru-trellis/issues/1081)。整合与独立审核分别核证。
