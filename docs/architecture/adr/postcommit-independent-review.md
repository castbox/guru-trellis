# ADR-POSTCOMMIT-INDEPENDENT-REVIEW：本地提交后一次独立完整语义审核

状态：`accepted`。所属Task：`794-postcommit-review` / generation 0；Delivery：`8c5534bb-2d8a-4e3a-be58-4ad853a2e3e0`。本 ADR 保留 #794 的原始归属、决定 1–3/5–6、证据和历史观察。当前 Publication readiness、中文 Refs-only payload 与精确预览责任来自 R900/D900 和 #900 的后续窄替代。

## 问题与适用约束

[Issue #794](https://github.com/castbox/guru-trellis/issues/794)要求实现、自检、必要文档整合和本地提交后一次独立完整审核。固定before `4d565c97b5abf634d76ede2d18eed0a57f13bb76` 的活动链分设candidate Check、知识整合、final Check和committed Branch Review。原知识晋升依赖独立候选Check；原TaskCommit最终profiles依赖Check，early Draft另可提前远端发布。只删除一段workflow会留下消费者循环和不完整恢复。

必须保留上游Task schema2/API1的真实check/full_review/readiness及predecessor、固定B..H、新独立reviewer、Planning Architecture、原知识single-writer、阶段适用authority、工程采用、后继覆盖与终态责任。当前旧协议没有要求check/full_review由不同Skill或两次独立审核完成。

## 决定

1. 由原 `guru-review-branch` 同时拥有公开check/full_review角色。首次审查者新开且未参与实现，冻结已提交B/H，先读before Architecture authority，再读实际after和全部受影响consumers，最后读任务叙述解释归属。在本次先完成一次实现后Architecture before/after判断，再完整承担原Check九维及Branch Review职责。
2. 一次实际语义判断通过后顺序记录真实check和full_review；full_review以前一个check为predecessor。只有两槽均完成才输出passed。它们是上游必需结果投影，不能由脚本、同树、digest、历史pass或空白true代替判断。
3. 原RDT/Architecture maintenance在本地提交前根据Planning、完整实现和真实工程结果整合必要文档，保留完整拟写、expected-current、原writer、readback与普通部分操作恢复。整合事实明确为integrated_pending_review；独立提交后判断成功才形成reviewed_promoted。提交前不另做独立candidate Check/实现后Architecture pass。
4. 原TaskCommit新增版本化pre-review commit/clean reentry，复用exact executor、hooks、路径隔离与同提交恢复；去除Check前置，结果交固定候选审核。当前新链在独立通过前不push、不建PR。#794当时由Delivery Review记录readiness、Publication只消费ready的阶段责任，已由R900/D900与#900窄替代：完整Review通过并取得适用Architecture资格后，`guru-publish-task-delivery`完成readiness、中文Refs-only payload和精确预览，当前独立确认后执行发布。Merge和终态保持。
5. 原Reconcile判断Task/base归属、冲突与集成影响；caller不缩固定区间。原reviewer仍独立时可接续后继，保留可核验覆盖并补审差额/影响；覆盖丢失或影响不明时补足完整审查。工程事实先判适用性，只补真正缺口。
6. MIGRATION-794成套切换公共版本、workflow、packages、runtime、schemas、consumers及平台。完整旧provider处理真实旧阶段和已执行动作恢复；pending远端动作回当前审核/readiness。禁止current fallback、双authority或旧pass改名。已发生PR/HEAD/metadata保持，不重复副作用。

## 窄替代与保持

- 窄替代 ADR-KNOWLEDGE-FINAL-INTEGRATION 的独立candidate Check/提交前独立Architecture晋升前置，以及整合后再次完整Check的顺序。原writer、expected-current、完整targets/readback、before/after、普通恢复及真实审查职责保持。
- 窄替代 ADR-033 的审核前新Draft push/PR资格。旧事务已执行结果的恢复与准确历史保持；Draft不产生最终交付或通过语义。
- 原TaskCommit/Review中Check先验consumer迁入本决定的新版本，不静默改旧profile语义。
- 保持 ADR-028 固定内容、阶段适用authority、真实base阻塞判断；保持 ADR-034 工程采用、后继覆盖与合规独立reviewer复用。Planning candidate/final、Publication readiness/execute、Completion、Closure、Finish保持各自责任。

## 取舍与代价

选择直接演进原Review及原提交/维护owners。另建质量Skill没有新增独立consumer，却增加owner与迁移表；不采用。修改上游schema/phase扩大支持范围；不采用。保留两套开发Check路径会继续重复并增加语义分叉；不采用。以旧check自动复制full_review会丢失真实完整判断；不采用。

代价是必须同步迁移真实消费者，并在原Review中处理两个公开结果的中间恢复。短期private结果仅服务同owner恢复，消费后删除。不得新增授权字段、审计账本、覆盖DTO、锁、攻击模型或非常规crash协议。普通状态/HEAD不一致仍需按原owner处理。

## 验证与重评

D1设计V1–V7要求真实公开入口顺序、未审远端阻塞、后继/base覆盖、旧事务恢复、pending/真实review状态区别、实际Agent读取及matching安装采用。确定性测试不证明AI已审，源码/安装不证明外部采用。#794观察截止时只有候选方案，无实现或发布pass；该结论只描述#794当时状态。后续current事实由R900/D900、实际committed Review、Publication和Release原结果承接，本ADR不追写最终pass。

当上游真实结果协议、当前支持的旧事务、职责边界或accepted scope发生实质变化时，由原owner重评必要投影和迁移出口。不能从未来可能变化推导新接口或第二状态机。该accepted/current定义的后续修订仍由原Architecture owner在合法边界执行。

## #953 固定基线读取

正式 Branch Review 使用其 [固定基线读取合同](../../../trellis/skills/guru-team/packages/guru-review-branch/references/contract.md#fixed-baseline-reading-and-review-order)。项目在固定 B 已建立适用且验证过的现行架构入口时，审核者读取该完整入口及必要完整架构依据。项目采用沿 [现行知识发现 ADR](knowledge-navigation-isolation.md) 与原迁移规则。未验证采用时读取固定 B 的原完整架构入口。设计宪法、变更合同、固定范围和必要消费者仍须审核。截断按共享读法在相同固定 Git 对象补齐。正式审核的独立角色与前后版本比较保持决定 1。

## #1004 正式审核证据分工

[#1004](https://github.com/castbox/guru-trellis/issues/1004) 细化决定 1 和 5。主审本人先隔离完成架构和清洁设计判断，之后按[执行分工](../04-integrations/review-execution.md)收集独立的业务与测试证据。主审亲自核实证据并作最终判断，工作者没有正式结果写入权。

无发现可首轮通过。修复提交后，主审联合发现该类问题的相应视角复核增量和受影响消费者。影响无法界定时重新覆盖完整三视角。

独立的业务与测试视角能分别检查实现假设和测试观察，代价是额外的上下文读取与调度。共用审核方法并由主审统一判断，避免重复架构评估和新增结果交接。若独立执行能力或结果归属变化，重评上述分工。

本次职责调整见 [#1004 架构贡献](../contributions/1004-review.md)。原架构维护方在提交前整合并读回，当时状态为 `integrated_pending_review`。
