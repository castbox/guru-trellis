# DAG 局部处置职责

Identity：`ARCH-DOM-DAG-LOCAL-DISPOSITIONS`。来源：[Issue #883](https://github.com/castbox/guru-trellis/issues/883)。状态为已整合，待独立提交审查。决定来源为 [ADR-DAG-LOCAL-DISPOSITIONS](../adr/dag-local-dispositions.md)。

运行合同由 [共享编排方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md) 唯一定义。DAG 入口消费现有会话授权并负责安排、观察和回读。动作受限时，DAG 调度仍根据原依赖与剩余工作维持观察。Sequence 只消费原共享职责，保留串行边界。

两项 DAG 局部处置的原执行职责不变：节点执行者拥有共享 Git 仓库的注册事实、限定清理与回读；原 Issue owner 拥有内容审核、精确写回和后继 Intake 刷新。协调者不取得 Git/GitHub 写入者职责，不替代真实范围决定。目标仓库的直接确认要求继续约束协调者。全部执行条件、限定范围和恢复行为在共享方法中维护，本文只约束职责归属。

作用域、原 owner、执行接口或权限来源发生实际变化时交原 Architecture owner 重评，不预设额外的调度或数据机制。

## Task 创建交接

[Issue #932](https://github.com/castbox/guru-trellis/issues/932) 补齐 DAG 局部处置。协调者通过既有消息和观察，向原节点派发精确的本地 Task 创建指令，并核对实际结果。目标仓库的 Create Task owner 持有预检、写入及同结果恢复责任。局部暂停按原依赖影响节点，不改变其他独立节点的目标。
