# Architecture Change Contract 历史与替代范围

[返回现行定义](./change-contract.md) · [原文与行号](https://github.com/castbox/guru-trellis/blob/89ab2408a253d0e5ffbb7ae8380748ccbca08c16/docs/architecture/06-governance/change-contract.md)（`89ab2408a253d0e5ffbb7ae8380748ccbca08c16`）。以下记录仅解释原观察、旧安装及被替代的部分。原文中的“当前”“本次”、验证结果和缺口均截至各自标注的对象与阶段。旧 Task 仅在原阶段适用范围内读取固定版本，至 Finish、合法 Reactivate 重选或真实依赖变化为止。

## Planning

固定旧完整安装中的 #292 private4/scope_ready1、active_task_scope_change Author、Task-status activation/resume 与 planning2.0 无 purpose 入口已退出。新路径见 [ADR-035](../adr/035-current-continuation-scope-routing.md)、[ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md) 和 [MIGRATION-657](../../../trellis/presets/guru-team/MIGRATION-657.md)，不得回退。

#531以ADR-024迁移的历史Planning责任为：Task整体scope-only由Author写作后Clarify审查；Delivery candidate/final两目的独立Architecture、Wording、Approval与Activation保持原owner，同DeliveryKey/planning_root回程。Task-only Completion/Finish仍使用task_impact_sync，不将Delivery与Task结果换标签。该句记录#531前驱含义；#850当前只退役独立Wording及专属前置，保留上述唯一writer、双Architecture目的、Approval与Activation。

## Review

本合同直接给出当前顺序；[ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md) 拥有本地提交后一次独立完整审核决定，[MIGRATION-794](../../../trellis/presets/guru-team/MIGRATION-794.md) 定位公共版本和在途恢复。ADR-KNOWLEDGE-FINAL-INTEGRATION 的 single-writer、完整 targets、expected-current、readback、before authority 和普通恢复保留；其重复候选/最终 Check 时机被窄替代。旧 `.100`、ADR-005 及原证据仍可追溯，不成为当前执行前置。

ADR-033 的 early Draft 新发布边已退出，旧 profile 不改变含义。仅按 [现行事务恢复](./change-contract.md#审查前远端路径退出与原事务恢复adr-033-的窄替代) 处理已开始的动作。[ADR-034](../adr/034-candidate-applicability-and-coverage.md) 仅替代无因更换 reviewer 和重复相同完整审核。[ADR-030](../adr/030-promotion-before-final-check.md) 与 [ADR-033](../adr/033-early-draft-feedback.md) 的相应时机由 ADR-POSTCOMMIT-INDEPENDENT-REVIEW 接续。ADR-028、九项关注点、唯一写入方和完整质量覆盖仍适用。

## Integration

#964 规划局部修订薄路由边界由原 Architecture owner 在 `final_integration` 整合并读回（状态 `integrated_pending_review`，待提交后独立 committed Review 判定 `reviewed_promoted`；隔离贡献见 [964-plan-revision-stale-identity.md](../contributions/964-plan-revision-stale-identity.md)）。该状态仅指该次读回。[修订入口](./change-contract.md#current-planning-boundary) 保留三种 profile 的现行条件。

按上述置顶首尾注意力治理原则（#986 第 0 代与第 1 代 Delivery D2 `final_integration` 整合并读回，状态 `integrated_pending_review`；隔离贡献见 [986-design-iron-laws.md](../contributions/986-design-iron-laws.md) 与 [986-design-iron-laws-gen1.md](../contributions/986-design-iron-laws-gen1.md)），日常权威维护在对应主题首部直接合入通用原则与职责边界，仅在文末或独立历史文件保留批次溯源说明，禁止在文档首部逐轮堆叠历史补丁稀释核心约束注意力。
