# D1：同一 PR 的返工与发布接续

## 1. 整体来源与术语

整体 authority 为本 Task `prd.md` 的公共 accepted_scope；本批 scope_ref 选择 R1—R5、AC1—AC3，planning_root 为 `deliveries/60db224c-2c8c-4eb4-8fdc-66156d14e46f`。

| 来源 | 章节与角色 | 本批用途 |
| --- | --- | --- |
| https://github.com/castbox/guru-trellis/issues/942 | 全文，需求 | 同一 PR 连续返工结果与兼容 |
| `../../prd.md`（相对本批目录） | 整体要求、场景、验收 | 完整全量 D1 范围 |
| `trellis/skills/guru-team/packages/guru-publish-task-delivery/references/contract.md` | Shared Open PR recovery、Early Draft and Ready revision，已有设计约束 | 复用原 owner、明确 PR、原事务与 gate 失效关系 |

本地绑定分支与 PR 实际远端 head 是不同事实；明确 PR 的含义沿整体 PRD。规范性来源设计的具体处置由本批 design 第3节维护。

## 2. 整体与本批目标、非目标

本批一次交付 #942 全范围：Publication 返工入口、事务恢复与后续发布统一承接明确既有 PR。核心可观察结果是不同本地/远端分支情况下同一 PR Ready→Draft→修订→Ready，Task、Delivery 和本地绑定保持。

不新增映射系统、不重建任务、不扩大到 Reconcile、多共同祖先、锁文件或其他 Issue；不要求真实业务 PR 写入作为组件验收。

## 3. 本批起点、前序结果、依赖与剩余责任

首次 D1，无前序 Delivery。开发固定 B=`400d3d00fe147195aa8b83a798046000d66bf07e`，PR 目标 main。已有 Shared Open PR recovery 具有明确 PR/source 核对能力和原执行器；draft.py、owner.py 的本地分支查询仍造成差额。

本批输入为 accepted whole scope、当前公共 Task/Delivery、原 PR 事实与必要可获取提交。全量完成后无其他实现切片责任；整体完成仍须全部 AC 的定向证据、必要独立评审和精确本地提交。

## 4. 本批调用方、场景与流程

S1：发布 owner 已有唯一归属明确的 Open PR，本地绑定名不同。调用公开返工入口，核原 PR/HEAD，退 Draft 并合法 rework 到 implementing；修订后经新 Check/full Review/readiness，由原发布 owner 继续同一 PR。

S2：同分支原调用无额外输入仍可执行；Draft 动作已成功但响应丢失，原 same-plan resume 读回完成事实并完成公共 rework，不重复 Draft 或建 PR。

S3：候选已变或 PR/目标/Task/Delivery 关系不明确，入口停止依赖动作并返回具体诊断；不按分支相近、标题或任意 PR 猜关系。

## 5. 完整行为、条件与约束

R1：承接归属已成立的明确 PR。读取 repository、base、远端 head、候选与 Task/Delivery；本地分支不同不否定关系。

R2：远端操作使用实际 PR head。Task/Delivery、本地绑定不变；返工、恢复、再次发布不误建第二 PR。

R3：复用原 Shared Open PR recovery、Publication 事务与公共 rework；退 Draft 使 check/full_review/readiness 失效而保留 Planning/历史，新候选不能使用旧 gate。

R4：身份不唯一、候选变化或 live 关系不符时保留原具体诊断和原 owner；恢复仅证明已完成事实。

R5：保留同分支旧输入和原恢复；必要 public contract 变化提供明确兼容说明，匹配 canonical 和安装投影。Markdown 作语义判断，脚本只确定性核对和执行。

## 6. 本批验收、验证方式与未决项

AC1：通过公开返工/当前发布入口，真实公共 store 加状态化 GitHub 端口，验证不同本地/PR head、同一 PR 完整往返，检查实际目标 ref、Task/Delivery 和本地绑定。

AC2：复用同分支现有覆盖，增加或扩展 Draft 成功响应丢失恢复、当前候选变化和身份不明确检查；确保无重复已完成远端动作、无旧 gate 升格。

AC3：定向 package 测试、公开输入与示例、matching projection/reapply/drift/sidecar 和 diff 检查；不扩为 Release 全矩阵。

需求无待决项。实现机制尚待原 Architecture candidate assessment 和最终规划，不预填通过。测试端口证据不声称真实 GitHub 生产效果。

## 7. Canonical 引用与本轮差额

行为来源为 Issue #942。设计 authority 为 Publish package contract 的 Shared Open PR recovery/Ready revision；现状 implementation 为该 package runtime/draft.py、owner.py、current.py、remote_recovery.py；测试起点为 tests/test_current_entry.py、test_remote_recovery.py、test_early_draft.py。

Architecture 从 `docs/architecture/README.md`、`00-foundation/design-constitution.md`、`06-governance/change-contract.md` 及适用 Publication 完整单元读取；本批差额是同一 PR 的正常路径承接，不改公共 Task/Delivery 模型。RDT/Architecture 的具体维护责任由原 owner 评估，不为填充文档预建共享索引。
