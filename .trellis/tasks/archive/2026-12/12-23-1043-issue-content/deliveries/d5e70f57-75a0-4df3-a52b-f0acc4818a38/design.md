# D1 设计

## 1. 设计目标、需求承接与内容基线

覆盖 D1 的 S1–S4、R1–R4 及 AC1–AC3。首次开发基线 B 取 Intake 固定的 main 提交 f2256d948a7ce95a32279ed9aa87cb042785451e，规划 H0 与之相同。审查 B 到实际提交的完整变更，PR 目标 main。依据 docs/architecture/README.md、00-foundation/design-constitution.md 和 06-governance/change-contract.md，候选评估为 no_architecture_impact，保持原职责。

## 2. 当前系统、边界与目标差额

无前序。trellis/workflows/guru-team/workflow.md 已分五通道，启动表和无任务提示未给出精确加载顺序。trellis/skills/guru-team/packages 下的内容规范已区分设计角色，缺少已查明事实的保留标准与隔离备忘。只改这些 Markdown 入口、受管分发、测试及文档。

## 3. 来源设计处置（唯一）

下表均来自 [#1043](https://github.com/castbox/guru-trellis/issues/1043)，完整采用，无需上游变更。

|条款与承诺|处置|落点、理由及影响|
|---|---|---|
|一.1 单仓、粒度与人工备忘|retain|issue-content.md 第 3 节限制普通 PR，避免混合交付或外部执行|
|一.2 精确事实和七段模板|retain|第 2、3 节区分删冗余和丢失契约，保留短单裁剪|
|一.3 零问题通过|retain|第 4 节只接纳必要纠错，避免复审制造变更|
|二.1 建单|retain|guru-create-issue 的描述和写前检查阻止遗漏|
|二.2 审改|retain|guru-clarify-requirements 描述与正文承接编号、链接、多单和直接审改|
|二.3 就绪|retain|guru-review-change-request 与 references/issue-intake.md 以原两维审查过宽和遗漏|
|二.4 规划|retain|guru-author-task-plan 的 references/planning-body.md 第 2 节排除备忘|
|三.1 入口|retain|Gate、Phase Index 和 no_task 指向对应 Skill 与正文，覆盖启动及每轮|
|三.2 文档和测试|retain|三份 current 说明变化，真实投影验证防止漏发|
|架构与反防御约束|retain|共享规范保留六项正向、九类负向及其例外，不加 Hook 或状态|

## 4. 模块、职责与设计取舍

Gate 选择动作，原 Skill 读取同源内容。仅增强描述不能覆盖未自动匹配的请求。只在实际启动及无任务入口保留短指令，避免每个平台维护一套规则。只读和写入共用内容判断，各自保留原副作用边界。日后入口改变时同步其提示与观察测试。

## 5. 接口与数据

需求审核和显式就绪分别沿 standalone_issue_requirements 和 standalone_issue_readiness 返回 issue_reviewed。创建沿 issue_creation_direct，修订沿 issue_body_edit。原十维内 delivery_unit_consistency 核交付边界，requirement_completeness 核遗漏。无需新增 DTO、状态或出口。

## 6. 执行顺序、正常分支与结构化错误返回

按意图加载 Skill 与正文，缺失则停止。再以原始来源核对本仓责任、已定与未定信息。复审没有问题即通过，发现越界或遗漏按原职责修订或退回，未经原写入流程不得修改。人工备忘不产生交付义务。明确联合任务保留实际约定。无新错误码。

## 7. 真实兼容、事务衔接与切片集成

原位演进 Markdown，受管工具成套同步。无数据变更或新事务，保留原冲突处理和选择。下游升级不在本批。

## 8. 验证设计

V1 对 AC2 观察四平台 SessionStart、三平台每轮输出，区分两类 owner 和写前条件。V2 对 AC1 通过真实 writer 安装与重跑核对字节、链接和用户文件。V3 对 AC1、AC3 用确定字段及外部备忘案例走读到规划，验证短单、指定发布和只读分支，运行受影响回归和远端 CI。证据只覆盖相应层级。

## 9. Canonical 引用、本轮差额与实际未决项

按本批 PRD 第 7 节补充 R986、D986、T986 的当前适用边界。docs/architecture/03-domains 下 ownership.md 的 ARCH-DOM-056 和 workflow-context.md 的 ARCH-CONTEXT-001 职责不变，无 Architecture 贡献、ADR 或未决项。
