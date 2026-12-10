# 修复既有 PR 返工身份链：整体需求

## 1. 来源与术语

| 来源 | 章节 | 角色与用途 |
| --- | --- | --- |
| https://github.com/castbox/guru-trellis/issues/942 | 全文，尤其目标、验收与边界 | Direct Source，定义整体要求 |
| https://github.com/castbox/guru-trellis/issues/942#issuecomment-7512818569 | 审核结论 | 已有需求审核材料；不代替本次规划审查 |
| `trellis/skills/guru-team/packages/guru-publish-task-delivery/references/contract.md` | Shared Open PR recovery (#635) | 已有设计约束：复用明确 PR 的恢复、保留归属检查 |

Task 本地绑定是当前环境的分支关系。PR head 是原 PR 的实际远端分支；两者可以不同。明确 PR 指经仓库、目标、候选及 Task/Delivery 归属核对后唯一确定的既有 PR。

## 2. 背景与问题

来源中的礼物任务本地分支为 `codex/574-gift-rankings`，PR #610 的远端 head 为 `codex/574-gift-rankings-dev`。该 PR 当前已合并，仅作为历史问题来源。

固定开发基线 `400d3d00fe147195aa8b83a798046000d66bf07e` 的 Publication 返工入口在 `runtime/draft.py` 按 Task 本地分支查 PR；后续正常发布也存在相同查找方式。已有 Shared Open PR recovery 可核对明确 PR，但返工及后续发布未统一承接该关系。

## 3. 目标与非目标

完整交付同一明确 PR 的返工、恢复及后续发布接续，保持 Task/Delivery 和本地绑定。同步受影响公开合同、示例及受管分发投影。

不另建分支映射平台；不重建 Task/Delivery；不处理 Reconcile、多共同祖先、锁文件或 #943—#945。真实 GitHub 发布、部署及现场业务恢复不属于本任务验收副作用。

## 4. 真实调用方、场景与流程

- S1：Publication owner 处理已存在且归属明确的 Open PR，本地分支与 PR head 不同。从公开返工入口核对同一 PR/HEAD 后退为 Draft，合法返工回 implementing；实现修订、当前 Check/Review/readiness 完成后，原发布 owner 继续同一 PR 到 Ready。
- S2：同分支调用继续使用原公开入口。返工远端动作成功但响应丢失时，由原事务恢复已完成事实，不重复 PR 创建或已完成动作。
- S3：实际 HEAD 改变、目标或归属不符、无法唯一确认 PR 时，原 owner 返回具体诊断，不误用其他 PR，不继承旧审核通过。

## 5. 行为要求

- R1（S1）：优先承接 Delivery 唯一明确的 PR；核对 repository、base、远端 head 与该 Task/Delivery 的关系，不以本地分支名相等为必要条件。
- R2（S1、S2）：返工和再次发布均保持同一 PR、Task、Delivery、本地绑定；远端读写使用实际 PR head，不创建第二个 PR。
- R3（S1、S2）：复用 Shared Open PR recovery 及既有事务与 public rework；返工清除受影响 check/full_review/readiness，保持 Planning 和历史。新候选需原阶段当前有效审核。
- R4（S3）：候选变化、身份歧义或关系不符时保留明确诊断，返回原 owner；不得把历史事实升级为当前 pass。
- R5（全部）：同分支兼容，公开输入/输出保持明确兼容合同；更新受影响合同、示例与 canonical/dogfood/installed 投影。

## 6. 约束与依赖

开发基线固定为上述提交，集成目标 `main`。Guru Markdown 负责语义判断，脚本仅执行确定性核对和副作用。不改上游、全局包或 node_modules；不绕过原门禁。

已有 PR 归属核对和受支持事务恢复是可复用能力，不依赖其他 Issue。仅在当前任务必要范围内修改 Publication。没有数据库或业务 API 变更。

## 7. 可观察验收与验证方式

- AC1（R1—R3，S1）：从公开 Publication 入口，构造本地绑定与原 PR head 不同的合法状态，观察原 PR Ready → Draft → 修订后 Ready；Task/Delivery、本地分支保持，PR 创建不重复。使用真实公共 Task/Delivery store 与状态化 GitHub 端口替身，不向真实业务 PR 写入。
- AC2（R3—R5，S2、S3）：验证同分支仍可用、已成功 Draft 的响应丢失恢复、候选变更及归属不明确诊断；旧 gate 不成为新候选通过。
- AC3（R5）：受影响公开合同/示例及分发投影一致，定向 package、安装更新/漂移检查及 `git diff --check` 通过。仅承担本项定向验证，不承担完整多平台 Release 矩阵。

## 8. 实际未决项

当前没有阻塞需求的产品问题。具体身份承接、兼容输入和事务收敛方案由后续 Delivery Author 与 Architecture 决定；此 PRD 不预先给机制通过结论。
