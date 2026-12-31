# ADR-1077 独立演进与原则兼容

由 Architecture owner 在 `final_integration` 整合，状态 `integrated_pending_review`。适用于 [ARCH-FND-004/006](../00-foundation/baseline.md) 和 [ARCH-CUR-050](../01-current/system.md)。来源见[隔离贡献](../contributions/1077-design-guardrails.md)。

按消费者、变化原因与生命周期划分上层职责。只删旧措辞仍缺少划分方法。由[宪法](../00-foundation/design-constitution.md)定义当前必要性与低耦合准入，跨栈规范提供生成动作、约束边界与可验证信号，Skill 只说明本职责如何执行。验证见 [T1077](../../test/current/behavior-validation-method.md)。

## 适用与退出

直接替换第四项会拒绝仍适用旧版的调用。新示例采用 v2 原则对。项目消费自身适用的宪法，既有项目和在途 Task 可按原版本继续使用完整旧对。公共 Schema 2.0 及后续输入与结果沿用五项结构，仅第四项允许两种完整取值。交叉组合无效。代价是同一校验合同维护两个合法值，无新增状态或处理链。

旧项目与在途 Task 完成、重选或迁移且公开支持期结束后，Architecture 包维护方核实旧调用方退出，再按公开迁移合同移除旧对。原则扩项或投影结构变化须重新评估公开版本。既有贡献、ADR 和归档保持原义。
