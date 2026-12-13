## R960-01 / BEH960-PLANNING：在决定前核实关键前提

[规划选型与返修要求](https://github.com/castbox/guru-trellis/issues/960)适用于三个决定点。作者在选型前核实足以改变方案的事实，独立架构评审在接受取舍前检验该前提。资源需要隔离，不代表业务状态也要复制；共享会破坏已有行为时，必须保留必要隔离。

多项发现源于同一选择时，原作者在逐项修补前重审该选择，完整保留各项必要结果与既有调用方兼容性。若返修仍未解决关键疑问，或方案持续变复杂，主控在再次派工前与原作者比较更简单的方案。连续两轮同源退回只是信号，既无须等满两轮，也不能据此放行。问题解决且原门禁满足后，按原出口推进。

对应 [D960-01](../../design/current/task-delivery-lifecycle.md#d960-01--con960-planning在原规划入口完成三次判断) 和 [T960-01](../../test/current/task-delivery-lifecycle.md#t960-01--sc960-planning区分规划行为与方法效果)。原独立评审与有效覆盖的承接仍按 [R717](review-sufficiency.md) 执行，架构基线评估边界见 [knowledge-maintenance](knowledge-maintenance.md)。新增关系及适用起点见 [#960 追踪](../../requirements-design-test-contributions/960-planning-convergence/traceability.md)。
