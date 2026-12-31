# 标准流程方法与架构导航的分层

Task 1074-first-call-guidance，generation 0，D1 c2532c0e-c587-4f32-bb44-b8ba7e52d673。状态为 proposed。依据 [#1074](https://github.com/castbox/guru-trellis/issues/1074) 方案 1–3 和 main@89ab2408a253d0e5ffbb7ae8380748ccbca08c16。项目路径从仓库根解析。

## 现行定义与整合边界

在 docs/architecture 下按以下职责原位整合。每个主文独立说明当前条件，读者不需要回放历史才能判断正常路径。原 Task 的历史读法保留至完成、重新激活后重选或真实依赖变化。

- 01-current/system.md 前置实际 41 包及其类别、运行时与流程职责，区分中间回执、正式出口和已提交候选。既往包数和发布观察只在原时间范围成立。
- 03-domains/ownership.md 按当前职责定位唯一 writer、消费者和恢复入口。单步方法由所属包维护，工作流只接续。保留退役 owner 的原定位和迁移后继。
- 04-integrations/distribution.md 先给完整 provider、白名单投影、声明平台与重用条件。新增参考沿原 references 分发。固定旧版本仅支持原消费范围。
- 06-governance/change-contract.md 前置生效门禁、九项关注点及项目检查。保留阶段适用性、独立次序、旧操作恢复和已确认例外。下沉替代沿革，避免把历史执行路线放在正常路径上。
- 每个职责目录就近保留历史正文。主文维持可搜索的稳定标识、别名、状态、后继与相对定位。只替代失效部分，保留有效限定、来源、理由和观察截止。完整拟写先在隔离区形成，由 Architecture 维护者核实实际目标后一次整合，原文以固定 B 和相应 locator 追溯。

## 项目变更合同

|关注点|适用性和依据|
|---|---|
|authority-binding|applicable，guru-trellis-architecture 与 guru-trellis-architecture-change-contract-v1。规划双目的 3.0，整合及提交后阶段 6.0 / Delivery 4.0。|
|constitution-binding|applicable，00-foundation/design-constitution.md 的 guru-trellis-design-constitution-v1 当前五原则。直接复用既有方法和投影，避免新增状态。|
|boundary-and-decision|applicable，target_native。保留 ADR-005、ADR-009、ADR-035、ADR-SKILL-PROJECTION-WHITELIST、ADR-KNOWLEDGE-NAVIGATION-ISOLATION、ADR-POSTCOMMIT-INDEPENDENT-REVIEW。|
|owner-and-single-writer|applicable，Author 写隔离贡献，原 Architecture owner 整合。RDT 分别承接需求、设计和验证。|
|compatibility-and-exit|applicable，旧引用保留定位，不双写有效定义。不新增旧 API 或转换期。|
|gap-and-deviation|applicable，保留 ARCH-GAP-006、ARCH-GAP-008 原责任与退出条件，不推定关闭。保义失败回原写作方。|
|parallel-scope|applicable，普通写入限隔离范围，不改共享总索引、其他贡献、决策和 GAP。|
|evidence-and-freshness|applicable，按项目检查 guru-trellis-architecture-convergence:repository:1 比较现行有效条件、实际消费者、分发与首调观察。每个阶段绑定自己的对象。|
|review-and-promotion|applicable，规划后核真实工程结果、写前版本与完整候选。原 owner 写回并复读后为 integrated_pending_review，提交后由独立审核判断 B..H。|

只加摘要会保留互相干扰的旧入口。拆分增加历史导航维护成本，但现行调用只需读取所属职责。若命令、职责或分发机制改变，原 owner 重新评估对应单元。本文不宣称实际安装、验收或发布。
