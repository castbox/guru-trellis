# #942 需求拟写

状态：integrated_pending_review。以下完整新增定义已整合至 `docs/requirements/current/task-delivery-lifecycle.md`；链接按最终 current 位置解析。适用前驱为 Git `400d3d00fe147195aa8b83a798046000d66bf07e` 的同名完整单元。未替代条件保持。

## R942：同一明确 PR 返工与再发布

来源为 [Issue #942](https://github.com/castbox/guru-trellis/issues/942)及其[审核评论](https://github.com/castbox/guru-trellis/issues/942#issuecomment-7512818569)。本节细化 R635 的共享 PR 恢复、R531 的同切片返工与 R815 的已完成事务退役，不改变原 Task/Delivery、公共模型或发布门禁。

- **R942-01 / BEH942-IDENTITY**：已有 Delivery 对应唯一明确 Open PR 时，Publication 返工和后续发布优先沿该真实关系读取同一 repository/PR，核目标、实际远端 head、候选及 Task/Delivery 归属。本地绑定分支名与 PR head 名不同不否定已成立的关系，也不改变本地绑定。归属关系尚未建立、只有明确共享 PR/source 时，先由原 Shared Open PR recovery 核对并承接；初次同分支发现仍可用。
- **R942-02 / BEH942-REWORK**：公开 return-to-Draft 核同一 PR 与被返工候选后，退 Draft 并合法回 implementing，清除受影响 check/full_review/readiness，保 Planning、身份及历史。响应丢失由原 same-plan resume 读回已完成 Draft 并补原 rework/输出，不重复动作或创建第二个 PR。未知或未完操作仍归原事务恢复；已完成事务由原退役路径核验后承接后继动作。
- **R942-03 / BEH942-SUCCESSOR**：实现修订后须取得新候选适用的 Check/full Review/readiness，再向原 PR 的实际远端 ref 发布。历史 Publication 只定位原 PR 和既有事实，不产生当前通过。Task、Delivery、PR 和本地绑定保持。
- **R942-04 / BEH942-DIAGNOSTIC**：候选实质变化、关系歧义或 repository/target/head/归属失配时，停止依赖动作并保具体诊断，交原 owner；不猜选其他 PR，不把旧 gate 升格。只有工作流 metadata 的后继提交可按原内容比较保留同一候选，不能以此接受实现内容变化。

设计见 [D942](../../design/current/task-delivery-lifecycle.md#d942沿既有关系解析原-pr)，验证见 [T942](../../test/current/task-delivery-lifecycle.md#t942同-pr-连续路径与诊断)。精确输入、出口及恢复步骤仍由 Publication canonical package 单写；本节不新增映射账本、public 字段、schema 或 owner。原同分支成功域和全部未替代条件保持。
