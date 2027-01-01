# ADR-DAG-LOCAL-DISPOSITIONS：按连续执行段协调节点

**采用 target_native。** [共享方法](../../../trellis/presets/guru-team/spec/workflow/issue-orchestration.md) 定义处理请求和两段派发，两个入口分别维护图与链的调度。原负责人依目标仓统一判据，在精确预览与本段匹配时消费段指令，保留语义判断、事务校验和恢复。无段指令沿原确认。真实例外只暂停受影响动作。每次调用单独核对预览。下一切片可沿同一节点继续交付，合并仍须绑定新 PR 和新 head。

逐项等待会截断常规交付。仅改协调者仍会留下步骤停点，复制到各包又增加维护成本。集中判据、按标题读取一个宿主及所需附录，可让步骤保持简短。按入口区分澄清出口，可避免局部补充误启全链或丢失当前任务。三视角增加只读工作，但能核对 CI 和子会话声明无法证明的候选覆盖。复用仍适用证据，变化后复验。沿用原生等待和工具，不增加调度器、授权记录或公共字段。

依据 ARCH-FND-002、ARCH-FND-005 及[原 Intake 决定](issue-review-intake.md)。[#1079](https://github.com/castbox/guru-trellis/issues/1079) 将 #883 的收敛正文处置扩至双包及最小评论，失效注册仍限 DAG。保留 [#1057](https://github.com/castbox/guru-trellis/issues/1057) 对 #932 逐次派发的替换、创建核验及 #965 双宿主。宿主、范围、接口或职责变化时复评。原维护者 guru-maintain-architecture-baseline，版本 issue-orchestration-1079，分发与实际运行分别取证。
