# 编排中的节点处置职责

**协调者决定何时推进，目标仓原负责人执行每项写入。** DAG 和 Sequence 共用[编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)。每个节点占用独立顶层会话和专属工作树。当前对话决定执行终点，目标仓的直接真人确认条件继续生效。

1. 协调者核实身份、依赖和所选基线，按实际范围一次派发至 Ready PR 或更早边界。原 Create Task 负责人核对预检、写入并恢复同一结果。节点用普通文本报告，协调者只对未决选择或真实阻塞介入。
2. 协调者在稳定停点组织三名独立只读代理，核对分叉点至当前 PR head 的同源快照、发现及实时合并条件。问题由原节点在原 PR 修复。只读代理不承担开发或目标仓正式门禁。
3. 当前范围允许时，原节点连续执行合并及适用收尾。多切片先续接。清理只处理本单可清理资源。协调者跨源核验证据后才释放硬依赖或推进串行链，同仓一次只安排一个集成负责人。
4. DAG 的失效注册清理和已收敛正文修订仍分别由原 Git 执行者、Issue 负责人核证并执行。局部暂停按依赖影响传播，Sequence 保持严格串行。

Identity 为 ARCH-DOM-DAG-LOCAL-DISPOSITIONS。原维护者 guru-maintain-architecture-baseline，版本 issue-orchestration-1057，整合待提交审查。见 [ADR-DAG-LOCAL-DISPOSITIONS](../adr/dag-local-dispositions.md) 与 RDT-DES-ISSUE-ORCHESTRATION。来源 #883、#932、#965、[#1057](https://github.com/castbox/guru-trellis/issues/1057)。
