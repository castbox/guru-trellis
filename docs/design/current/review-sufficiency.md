# 审核充分性的设计职责

导航别名：`R717/D717/T717`。原语义 owner：`guru-maintain-requirements-design-test-ssot`。这些检索别名继承自 Git `f75f0f5dd078a0c2c4c9a54ac861383774162806:docs/design/current/README.md` 的原 current 条目；该来源定位原晋升状态及所属完整正文，不将知识状态扩大为实现/安装通过。原定义、来源与关系保持。

Identity：`RDT-DES-REVIEW-SUFFICIENCY`；状态：`current`。需求来源：[R717](../../requirements/current/review-sufficiency.md)。

## D717-01 / CON717-COMMON：规则与阶段的依赖方向

`trellis/presets/guru-team/spec/workflow/review-sufficiency.md` 是共同正文；原审核 Skill 是执行语义判断的 consumer。shared `guru-review-change/references/review-method.md` 只组合工程审核的专业/Architecture/RDT 方法，退出对 Check/Branch 私有阶段方法的读取。阶段保留自己的 formal entry、通过、结果、资格和副作用；共享规则不调用生命周期，也不读取阶段 private artifacts。

专题方法继续由其原 SSOT 拥有。重复共同段在同一候选内删除改引用；仍有独立阶段职责的内容保持原位。当前检查集合和迁移差额由本 Task 规划及真实验证承接，不建立长期扫描/维护列表。

## D717-02 / CON717-PROVIDER：读取和专业证据

canonical provider 的 workflow-spec root 是 `trellis/presets/guru-team/spec/workflow`，installed provider 为其 `.trellis/spec/workflow`。原入口定位当前完整 provider 后加载正文，target authority 另行读取。缺源或真实适用性缺口由原 owner 处理，不能回退到 target 中另一版本的框架副本或伪造专业覆盖。外部专业 Skill 仍独立维护；本项只实现 Guru 侧加载与证据消费。

## D717-03 / CON717-OBSERVE：行为采集与验收

现有 eval/观察能力采集真实 Agent 对同一或严格等价对象的原生产入口、工具调查、findings 和结论。具体样本和可比条件在执行前固定，期待由验收侧持有。collector 只运输输入和保留实际输出，AI 逐例判断语义；没有评分器替代充分性。后继候选沿实际会话恢复，检查完整增量与实际影响，保留仍有效覆盖。

## D717-04 / CON717-DISTRIBUTE：受管采用

沿现有 managed-spec/package/preset 机制分发；已有 checkout 使用原 tools maintenance owner 保护 Task/session 和用户内容。源、安装投影和模型行为各自提供本层证据。新配置、公共字段、兼容双读或状态协调不属于该设计。

完整架构归属由 [ARCH-REVIEW-SUFFICIENCY](../../architecture/03-domains/review-sufficiency.md) 定义；本单元不复制宪法或原 Architecture 判断方法。历史固定版本沿其原适用合同使用，不向旧 current 双写新能力。

## D747-D1-02 / CON747-REVIEW

承接 R747-D1-02。共用 `review-sufficiency.md` 的 Form and cross-check coverage 承接从来源或职责权威形成关键问题的共用方法。原 reviewer 对照候选时检查阶段、交接顺序和消费者前提。Architecture 保持独立首读 baseline、constitution 和 change contract。Approval 在原规划审核内消费共用方法。各原 owner 保留实际通过条件、证据复用和修订路由。

本批沿用 [ARCH-REVIEW-SUFFICIENCY](../../architecture/03-domains/review-sufficiency.md) 和既有 managed-spec/package 分发。结果写回所属 PRD、design 或 implement，验证见 [T747-D1-02](../../test/current/review-sufficiency.md)。

## D960-01 / CON960-PLANNING：在原规划入口完成三次判断

[R960-01](../../requirements/current/review-sufficiency.md) 的三个决定点由现有入口分别承担：

- [Architecture 的 Adopted-mechanism review](../../../trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md#adopted-mechanism-review) 供作者与独立评审核对选型前提。优先使用适用证据，关键缺口才需要查源码或做当前阶段允许的小型验证。
- [Author 的候选与修订入口](../../../trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md#requirements-and-candidate-before-substantive-solution-writing) 负责一并修订受影响的读写、直接调用和恢复路径，撤掉只为旧选择服务的补偿。机制改变时回到候选评估。
- [workflow §1.1](../../../trellis/workflows/guru-team/workflow.md#11-unique-author-and-global-sequence) 由主控在再次派工前纠偏。主控不代写规划，也不替代原独立评审。

把调查放在选择之前，可避免围绕错误前提逐项增加协调和维护成本。既有理由与修订出口已能承接这些判断，无须增加轮数状态或审批。实际调用或生命周期约束改变时，重评受影响的选择。验证见 [T960-01](../../test/current/review-sufficiency.md)。
