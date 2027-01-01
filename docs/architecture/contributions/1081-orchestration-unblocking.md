# 节点处置职责候选

Task 1081-orchestration-unblocking，D1 7116c9f9-3d38-431c-b844-5c5e01dd0e52。状态 proposed。以下九项均 applicable。

- authority-binding、constitution-binding。main@59148972329ad1cb6016cc3ac91dba0dcca9284e，guru-trellis-architecture、guru-trellis-design-constitution-v1、guru-trellis-architecture-change-contract-v1。按 guru-maintain-architecture-baseline:planning:3.0 两次绑定各自候选。职责内聚与最小必要复杂度支撑共用方法。
- boundary-and-decision、owner-and-single-writer。依据 #1081 与 RDT-REQ-ISSUE-ORCHESTRATION，target_native 延续 ADR-DAG-LOCAL-DISPOSITIONS。由协调者补充排障前判断，目标仓执行职责不变。
- compatibility-and-exit、gap-and-deviation。双包同步替换笼统的升级条件，保留现有入口和七个出口。以合成反例验证实际判断差额，无旧路径并存或新增 GAP。
- parallel-scope、evidence-and-freshness、review-and-promotion。仅拟写 docs/architecture/03-domains/dag-local-dispositions.md。其他任务隔离。原维护者按 guru-trellis-architecture-convergence@1 核实当前目标和工程结果，提交前整合并回读，提交后独立对比。分发和合成场景不证明外部效果。

下节为目标完整正文，标题升一级使用，链接按目标位置解释。

## 编排中的节点处置职责

**协调者核实承诺与依赖，目标仓原负责人执行写入并复验。** DAG 和 Sequence 共用[编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)。每个节点占用独立顶层会话和专属工作树。授权只在当前对话内有效，不持久化。保留目标仓直接真人确认要求。

1. 协调者按仓核实身份、依赖和 selected_base，派发至 Ready PR 或更早终点。原 Create Task 负责人核对预检、写入并恢复同一结果。节点用普通文本报告。
2. 常规错误由原负责人静默修复。对可疑外部依赖、重复附带失败、拟升级的阻塞或盲审耦合，协调者用现行来源、全仓调用和失败事实说明省去哪一步会破坏哪项承诺。同一节点可在原约束内简化无消费者的方案，须修复仍有消费者的承诺能力。改明文承诺、真实冲突或未决硬前置由协调者携证据单点提请裁决。原负责人按决定刷新来源、范围和切片或处理真实前置。按原阶段实际复验，指令送达不解除障碍。
3. 在稳定停点，协调者组织三名独立只读代理，核对分叉点至当前 PR head 的同源快照、发现及实时合并条件。原节点在原 PR 修复，未审改动先退 Draft。只读代理不承担开发或正式门禁。
4. 当前范围允许时，原节点连续执行合并及适用收尾，多切片先续接。清理只处理本单可清理资源。同仓一次只安排一个集成负责人。协调者跨源核证后才释放硬依赖或推进串行链。
5. DAG 按失败策略传播局部暂停，工作输入只约束消费工作。失效注册清理和验收不变的正文修订仍限 DAG，由原 Git 执行者、Issue 负责人分别核证执行。Sequence 保持严格串行。有界等待到期核实外部条件。无可推进路径且所有节点安全停妥才报告整体阻塞。

共享判断避免两包各自解释承诺，额外检索限于触发点。来源职责、调度或阶段接口变动时复评。见 [ADR-DAG-LOCAL-DISPOSITIONS](../adr/dag-local-dispositions.md) 与 RDT-DES-ISSUE-ORCHESTRATION。

ARCH-DOM-DAG-LOCAL-DISPOSITIONS · guru-maintain-architecture-baseline · issue-orchestration-1081。来源 #883、#932、#965、[#1057](https://github.com/castbox/guru-trellis/issues/1057)、[#1081](https://github.com/castbox/guru-trellis/issues/1081)。由 1081-orchestration-unblocking 隔离贡献整合，提交后审查与实际执行结果另核。
