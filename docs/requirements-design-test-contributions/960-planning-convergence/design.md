## D960-01 / CON960-PLANNING：在原规划入口完成三次判断

[R960-01](../../requirements/current/review-sufficiency.md) 的三个决定点由现有入口分别承担：

- [Architecture 的 Adopted-mechanism review](../../../trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md#adopted-mechanism-review) 供作者与独立评审核对选型前提。优先使用适用证据，关键缺口才需要查源码或做当前阶段允许的小型验证。
- [Author 的候选与修订入口](../../../trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md#requirements-and-candidate-before-substantive-solution-writing) 负责一并修订受影响的读写、直接调用和恢复路径，撤掉只为旧选择服务的补偿。机制改变时回到候选评估。
- [workflow §1.1](../../../trellis/workflows/guru-team/workflow.md#11-unique-author-and-global-sequence) 由主控在再次派工前纠偏。主控不代写规划，也不替代原独立评审。

把调查放在选择之前，可避免围绕错误前提逐项增加协调和维护成本。既有理由与修订出口已能承接这些判断，无须增加轮数状态或审批。实际调用或生命周期约束改变时，重评受影响的选择。验证见 [T960-01](../../test/current/review-sufficiency.md)。
