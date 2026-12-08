# #942 设计拟写

状态：integrated_pending_review。以下完整新增定义已整合至 `docs/design/current/task-delivery-lifecycle.md`；链接按最终 current 位置解析。前驱为 Git `400d3d00fe147195aa8b83a798046000d66bf07e` 的同名完整单元。

## D942：沿既有关系解析原 PR

承接 [R942](../../requirements/current/task-delivery-lifecycle.md#r942同一明确-pr-返工与再发布)。原 `guru-publish-task-delivery` 仍独占远端事务及当前 readiness，公共 Task/Delivery store 仍拥有发布事实；C4 只拥有当前本地绑定。

- **D942-01 / CON942-RELATION**：返工与普通发布准备共用原 Publication 内的既有 PR 关系解析。来源为同一 Delivery 的公共 PublicationFact 或原合法事务，明确关系并存时须一致。按 repo/PR 读取 live PR，保 same repository、base、owner、head/lineage 与候选核对，再取实际远端 head branch。无已成立关系才进入原同分支发现。只有共享 PR/source 时复用 D635 的显式恢复，不向 return-to-Draft 增加另一种公开输入。
- **D942-02 / CON942-TRANSACTION**：原 Draft writer 绑定被返工候选的发布 head。仅工作流 metadata 的本地后继仍须原 reviewed-content 比较一致；实现内容变化回当前候选 owner。Draft 成功后公共 rework 清受影响 gates，Planning/身份/历史保持。same-plan resume 接受原 preimage 或已完成 postimage，读回同一 PR，补尚缺投影，不重做已成动作。原 `retire_completed` 核验前一操作完成后退役其私有事务，公共发布事实保留。
- **D942-03 / CON942-SUCCESSOR**：新候选经当前独立质量判断和 Publication readiness 后，后继准备仍使用同一 PR 与实际远端 ref。原远端/PR head 一致性、可支持的 fast-forward 关系、精确载荷、预览与确认保持。历史关系不能满足新 gate。真实候选、目标或关系变化保原 stale/identity 诊断及唯一 owner。

选择复用公共发布事实、原事务和 Shared Open PR recovery，是因为这些来源已拥有所需归属；额外 branch mapping 会复制责任并增加同步成本。维护成本限定于两个生产消费者、共享解析、公开说明及定向回归。若所需归属无法由现有公共事实表达，或需要改变 public I/O、持久化和 owner，返回原 Author/Architecture 重新判断，不扩展映射平台。

精确合同由 [Publication package](../../../trellis/skills/guru-team/packages/guru-publish-task-delivery/references/contract.md) 单写。原 tools owner 成套同步 matching canonical/受管投影，沿原路径保 Task/session；无 Task/schema 迁移。对应 T942。Planning 已有 no_architecture_impact 判断；本节不产生独立质量通过或实际 GitHub 效果。
