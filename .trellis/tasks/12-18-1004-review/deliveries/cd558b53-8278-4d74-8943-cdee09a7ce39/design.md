# 两波三视角审核设计

## 1. 目标与基线

D1 承接本批 PRD S1–S3、R1–R4 和 AC01–AC07。开发基线 B 取创建时 main 的 9a209649bb9eb08808a4a3eca4c7330662f38010，规划 H0 与 B 相同。正式审核固定 B..H，集成目标 main。独立候选评估根据 docs/architecture/README.md、00-foundation/design-constitution.md 和 06-governance/change-contract.md 判定 architecture_impact，按 target_native 演进。

## 2. 当前与差额

无前序交付。正式审核包已由主审先审架构再完成九维。只读审核包已有独立分工。将证据分工用于正式审核，保留正式结果权属。

## 3. 来源设计处置

下表逐项承接 [#1004 设计方案](https://github.com/castbox/guru-trellis/issues/1004)，均无上游变更。

|承诺|处置和落点|理由与影响|
|---|---|---|
|两波分治、独立入口|retain，§4、6 正式合同|隔离架构，不交叉调用 Skill|
|保持接口与脚本职责|retain，§5 原投影|消费者不变，无新状态或判断脚本|
|反证与机制来源|retain，§4 第 5 条与第 2 节|避免重复标准|
|输入口径|retain，§4 共享方法|两类审核可共用|
|受管分发|retain，§7 工具更新|安装与仓库采用同源|

## 4. 模块与取舍

trellis/skills/guru-team/packages 下 guru-review-branch 的入口和合同直接必读清洁规范并拥有正式派发规则。复用 guru-review-change/references/review-method.md，在此单写校验与消费的一致性。测试反证仅收紧 quality-guidelines.md 测试价值第 5 条的分支范围。所有视角引用 adopted-mechanism-review.md 第 2 节及清洁规范。同步修正独立方法和正式方法之间过时的排除表述。工作流 2.1、2.2 只规定上下文与自答，3.5 调用正式 owner。增加两个独立上下文有派发成本，能分离测试与实现假设。重复单人审核无法提供这种独立证据。

## 5. 接口与数据

delivery_branch_review 接收固定候选。只有主审执行 review-branch、check-review-gate、invoke，依次写 check 与 full_review，passed 进入发布准备。工作者只返回证据，计划外只报候选。沿用原发现、阻塞及恢复出口。

## 6. 执行与分支

实现期直接应用 R2，在提交前回答真实入口反证、输入一致性与机制依据。新主审按固定 B 权威、实际 H 和消费者先独立完成架构与清洁判断，随后读 Task 解释并派发不同的业务、测试只读工作者。三人均不得参与创作或实现。跨层、多模块装配、重构或新业务链路必须派发。只有纯措辞或极小单点可语义豁免，在原维度摘要及 delivery_review 体现三视角。派发受限分批或顺序，仍缺独立证据走 blocked 并列明缺口。主审核原证据、解矛盾、补足九维含运维、文档减法与发布影响。无发现可一次通过。修复联合相应视角复核增量和受影响消费者，无法界定则完整重审。

## 7. 兼容与集成

同一主审保留前驱与失败恢复。无持久化变化。通过 guru-upgrade-tools 同步匹配 workflow、规范和平台投影，保留 Task 与用户修改。冲突回原安装 owner。

## 8. 验证设计

V1 对读 S1–S3 及九维责任和规则出处。V2 真实安装、重应用和局部冲突验证分发，原审核包装测试验证两槽。V3 以本次真实跨模块提交观察新主审的实际工具顺序、独立工作者和证据引用。预先固定这些标准，不按发现数评价。仅报告该范围，不推断业务案例效果。

## 9. 现行引用与差额

docs/{requirements,design,test}/current/{behavior-validation-method,task-delivery-lifecycle}.md 的验证方法和提交后审核规则，以及 docs/architecture/{04-integrations/review-execution,03-domains/review-sufficiency,adr/postcommit-independent-review}.md 的隔离、充分性和单次审核决策。在 docs/architecture/contributions/1004-review.md 提议扩展既有 ADR 的职责边界，由原 Architecture owner 整合。无未决项。
