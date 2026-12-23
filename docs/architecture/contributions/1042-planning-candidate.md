# #1042 两种独立 Planning 评估的对象边界

[来源](https://github.com/castbox/guru-trellis/issues/1042) 对应 Task 1042-planning-candidate 第 0 代、Delivery b0abfb9c-4a8a-46c7-99f4-ca9deee38da9。固定前态 f2256d948，拟采用 target_native。

| Concern（均 applicable） | 本批判断 |
| --- | --- |
| authority-binding | guru-trellis-architecture、guru-trellis-architecture-change-contract-v1 和 Planning 3.0 约束显式输入与两条消费路径。 |
| constitution-binding | guru-trellis-design-constitution-v1 的职责隔离和最小复杂度要求删除无执行消费者的选择写入。 |
| boundary-and-decision | [ADR 候选](1042-planning-candidate/adr.md) 扩展原例外。ARCH-CUR-058、ARCH-DOM-019/043/045、workflow-context 的 #912 接收规则、guru-review-execution-boundary 和 Current Planning boundary 一起收敛。 |
| owner-and-single-writer | Architecture 核对象并评估。Bind 与 Selection 继续独占执行选择。预检查能力，不能授予选择。 |
| compatibility-and-exit | 更新同源包和工作流后删除候选补绑要求。既有匹配会话继续工作。无数据迁移。 |
| gap-and-deviation | 解决候选有上下文时依赖写权限的差额，不触及其他 GAP。 |
| parallel-scope | 只在本贡献准备拟写内容，原维护方整合前核实时目标，保留其他任务的变化。 |
| evidence-and-freshness | 事实摘要与文件字节分别核验。按 D1 的 V1–V3 对照原限制、实际入口与安装副本，不能由预检推断正式通过。 |
| review-and-promotion | final_plan 评估本贡献及 ADR，工程验证后原维护方整合读回，提交后由独立审查核对完整前后差异。 |
