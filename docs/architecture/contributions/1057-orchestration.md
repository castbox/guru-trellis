# 1057 编排职责候选

Task 1057-orchestration，D1 0f520bc7-1a38-4f13-b2b4-71bab7de404b。状态 proposed。依据 [#1057](https://github.com/castbox/guru-trellis/issues/1057) 及 RDT-REQ-ISSUE-ORCHESTRATION。以下两节分别给出完整目标正文，标题降一级存放，链接按目标位置解释。

下列九项均为 applicable。规划按 guru-maintain-architecture-baseline:planning:3.0 的 candidate_assessment 和 final_plan 依次判断。后者绑定本批设计和贡献的实际原始字节。并行任务各写自身隔离贡献，禁止并行修改同一共享正文。

- authority-binding / constitution-binding：dev@f52e54e75f1e20b60f1b83ef8832f69b4ed112d3，guru-trellis-architecture、guru-trellis-design-constitution-v1、guru-trellis-architecture-change-contract-v1。按职责内聚与最小必要复杂度选择 target_native。
- boundary-and-decision / owner-and-single-writer：从逐步确认改为共享连续段，协调者新增合并前独立审查，原目标仓执行者不变。
- compatibility-and-exit / gap-and-deviation：两个消费者同步退出旧握手，保留原接口及例外。无并行旧实现或新偏移。
- parallel-scope / evidence-and-freshness / review-and-promotion：只合入以下两处，原 owner 在真实工程检查后按目标现值写入读回。按 guru-trellis-architecture-convergence@1 核查，提交后独立对比。分发结果不证明实机表现。

## 编排中的节点处置职责

**协调者决定何时推进，目标仓原负责人执行每项写入。** DAG 和 Sequence 共用[编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)。每个节点占用独立顶层会话和专属工作树。当前对话决定执行终点，目标仓的直接真人确认条件继续生效。

1. 协调者核实身份、依赖和所选基线，按实际范围一次派发至 Ready PR 或更早边界。原 Create Task 负责人核对预检、写入并恢复同一结果。节点用普通文本报告，协调者只对未决选择或真实阻塞介入。
2. 协调者在稳定停点组织三名独立只读代理，核对分叉点至当前 PR head 的同源快照、发现及实时合并条件。问题由原节点在原 PR 修复。只读代理不承担开发或目标仓正式门禁。
3. 当前范围允许时，原节点连续执行合并及适用收尾。多切片先续接。清理只处理本单可清理资源。协调者跨源核验证据后才释放硬依赖或推进串行链，同仓一次只安排一个集成负责人。
4. DAG 的失效注册清理和已收敛正文修订仍分别由原 Git 执行者、Issue 负责人核证并执行。局部暂停按依赖影响传播，Sequence 保持严格串行。

Identity 为 ARCH-DOM-DAG-LOCAL-DISPOSITIONS。原维护者 guru-maintain-architecture-baseline，版本 issue-orchestration-1057，整合待提交审查。见 [ADR-DAG-LOCAL-DISPOSITIONS](../adr/dag-local-dispositions.md) 与 RDT-DES-ISSUE-ORCHESTRATION。来源 #883、#932、#965、[#1057](https://github.com/castbox/guru-trellis/issues/1057)。

## ADR-DAG-LOCAL-DISPOSITIONS：按连续执行段协调节点

**采用 target_native。** 两个入口共享[执行方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)，包内保留图与串行调度差异。协调者从对话判定范围，在两段之间复用同源审核和实时检查。目标仓原负责人执行本地和远端操作并恢复结果。缺少直接确认或证据时，仅暂停受影响的动作。

逐项交接会在已覆盖的常规操作间引入等待。只凭 CI 和子会话结论无法证明审查对象与最新 PR 一致。三视角增加只读工作，但按分叉点隔离差额、复用仍适用覆盖，可避免无变化重审。按需读取单宿主与条件附录减少无关上下文。保留原生等待和事务恢复，不增加调度器、授权记录或公共字段。

当宿主、作用域、执行接口或职责变化时重新评估。实际运行与分发证据分开报告。依据 ARCH-FND-002、ARCH-FND-005 及[原 Intake 决定](issue-review-intake.md)。#883 的两项 DAG 局部例外继续有效。#932 的逐节点预览二次派发由 [#1057](https://github.com/castbox/guru-trellis/issues/1057) 的连续段替代，保留创建前检查与读回。#965 的双宿主适配扩至串行。原维护者 guru-maintain-architecture-baseline，版本 issue-orchestration-1057，整合待提交审查。
