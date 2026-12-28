# ADR-DAG-LOCAL-DISPOSITIONS：按连续执行段协调节点

**采用 target_native。** 两个入口共享[执行方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md)，包内保留图与串行调度差异。协调者从对话判定范围，在两段之间复用同源审核和实时检查。目标仓原负责人执行本地和远端操作并恢复结果。缺少直接确认或证据时，仅暂停受影响的动作。

逐项交接会在已覆盖的常规操作间引入等待。只凭 CI 和子会话结论无法证明审查对象与最新 PR 一致。三视角增加只读工作，但按分叉点隔离差额、复用仍适用覆盖，可避免无变化重审。按需读取单宿主与条件附录减少无关上下文。保留原生等待和事务恢复，不增加调度器、授权记录或公共字段。

当宿主、作用域、执行接口或职责变化时重新评估。实际运行与分发证据分开报告。依据 ARCH-FND-002、ARCH-FND-005 及[原 Intake 决定](issue-review-intake.md)。#883 的两项 DAG 局部例外继续有效。#932 的逐节点预览二次派发由 [#1057](https://github.com/castbox/guru-trellis/issues/1057) 的连续段替代，保留创建前检查与读回。#965 的双宿主适配扩至串行。原维护者 guru-maintain-architecture-baseline，版本 issue-orchestration-1057，整合待提交审查。
