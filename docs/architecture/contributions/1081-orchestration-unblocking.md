# 节点处置职责候选

Task 1081-orchestration-unblocking，D1 7116c9f9-3d38-431c-b844-5c5e01dd0e52。状态 proposed。以下九项均 applicable。

- authority-binding、constitution-binding。main@59148972329ad1cb6016cc3ac91dba0dcca9284e，guru-trellis-architecture、guru-trellis-design-constitution-v1、guru-trellis-architecture-change-contract-v1。按 guru-maintain-architecture-baseline:planning:3.0 两次绑定各自候选。规划沿用当时的 v1。整合 main@df695f1874dfa8253f83e2fd8044734942d2eafc 后按 guru-trellis-design-constitution-v2 核对职责内聚、无投机机制与低耦合。
- boundary-and-decision、owner-and-single-writer。依据 #1081 与 RDT-REQ-ISSUE-ORCHESTRATION，target_native 延续 ADR-DAG-LOCAL-DISPOSITIONS。由协调者补充排障前判断，目标仓执行职责不变。
- compatibility-and-exit、gap-and-deviation。双包同步替换笼统的升级条件，保留现有入口和七个出口。以合成反例验证实际判断差额，无旧路径并存或新增 GAP。
- parallel-scope、evidence-and-freshness、review-and-promotion。仅拟写 docs/architecture/03-domains/dag-local-dispositions.md。其他任务隔离。原维护者按 guru-trellis-architecture-convergence@1 核实当前目标和工程结果，提交前整合并回读，提交后独立对比。分发和合成场景不证明外部效果。

下节为目标完整正文，标题升一级使用，链接按目标位置解释。

## 编排中的节点处置职责

**协调者只读查证、决定分流并跟踪结果。同一子会话的原负责人改代码、执行目标仓阶段命令并复验。** DAG 和 Sequence 共用[编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)。每个节点占用独立顶层会话和专属工作树。授权只在当前对话内有效，不持久化。保留目标仓直接真人确认要求。

1. 协调者按仓核实身份、依赖和 selected_base，派发至 Ready PR 或更早终点。原 Create Task 负责人核对预检、写入并恢复同一结果。节点用普通文本报告。
2. 常规错误由原负责人静默修复。外部依赖存疑、附带失败重复、拟接受阻塞或盲审发现跨单耦合或无消费者机制时，协调者在派发处置前核实现行来源、全仓调用和失败事实。说明省去步骤会破坏哪项承诺，再向原节点发送证据与具体指令。涉及明文承诺或规范性约束的取舍、真实冲突或未决硬前置时，协调者携证据提请一次裁决。
3. 原节点按现行约束简化无消费者的派生方案，保留并修复有调用的承诺。改已审候选前，原发布负责人按实际阶段返工。已有开放 PR 时先确认同一 PR 为 Draft 且阶段已回到实施。若须改来源，由原 Clarify 写回并刷新上下文。修订已生效而本地滞后时直接刷新范围和切片。整片停止后由 Completion 核整项义务。
4. 稳定停点由协调者组织三名独立只读代理，核对分叉点至当前 PR head 的同源快照、发现及实时合并条件。原节点在原 PR 修复。只读代理不承担开发或正式门禁。
5. 当前范围允许时，原节点连续执行合并及适用收尾，多切片先续接。清理只处理本单可清理资源。同仓一次只安排一个集成负责人。协调者跨源核证后才释放硬依赖或推进串行链。
6. DAG 按失败策略传播局部暂停，工作输入只约束消费工作。失效注册清理和验收不变的正文修订仍限 DAG，由原 Git 执行者、Issue 负责人分别核证执行。Sequence 保持严格串行。协调者通过原生有界等待核实执行结果，到期复查实际外部条件。仅在无可推进工作、无有效等待且所有节点和操作均安全停妥后报告整体阻塞。

共享判断避免两包各自解释承诺，额外检索限于触发点。主干保留判断和核验信号，返工与范围刷新的阶段细节按需加载。来源职责、调度或阶段接口变动时复评。见 [ADR-DAG-LOCAL-DISPOSITIONS](../adr/dag-local-dispositions.md) 与 RDT-DES-ISSUE-ORCHESTRATION。

ARCH-DOM-DAG-LOCAL-DISPOSITIONS · guru-maintain-architecture-baseline · issue-orchestration-1081。来源 #883、#932、#965、[#1057](https://github.com/castbox/guru-trellis/issues/1057)、[#1081](https://github.com/castbox/guru-trellis/issues/1081)。由 1081-orchestration-unblocking 隔离贡献整合，提交后审查与实际执行结果另核。
