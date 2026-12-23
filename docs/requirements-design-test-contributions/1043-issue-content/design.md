## D1043-01 / CON1043-ISSUE：共用内容规则与入口

承接 [R1043-01](../../requirements/current/issue-content.md)。[工作流](../../../trellis/workflows/guru-team/workflow.md) 的 Gate、Phase Index 和 no_task 在审核、起草或调用写命令前定位同一份 [内容规范](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/issue-content.md)。Lane 2 由 Clarify 只读审核，明确就绪审核交 Readiness。Lane 4 的创建交 Create Issue，标题或正文审改交 Clarify。

仅靠描述自动匹配可能漏掉直接审改。显式路由让不同平台共用同一读取顺序，维护成本限于原入口及其投影。共享正文第 2–4 节拥有保真、模板、隔离与复审方法。创建写前和澄清审改时对照来源。Readiness 用 delivery_unit_consistency 检查越界，用 requirement_completeness 检查已定契约遗漏。Author 读取来源时隔离备忘。保留 D880、D887、D986 的原接口、十维和反防御边界。入口或责任归属改变时重核加载顺序及 [T1043-01](../../test/current/issue-content.md)。
