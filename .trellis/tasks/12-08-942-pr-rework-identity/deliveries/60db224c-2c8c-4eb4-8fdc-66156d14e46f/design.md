# D1：既有 PR 身份连续承接设计

## 1. 设计目标、需求承接与内容基线

覆盖本批 R1—R5、S1—S3、AC1—AC3。开发 B 与 Planning H0 均为 `400d3d00fe147195aa8b83a798046000d66bf07e`，由用户指定 main 的固定远端提交；最终 H 是实施后精确提交，目标 main 与 B 分开。

Architecture authority 为 `docs/architecture/README.md`（guru-trellis-architecture）、`00-foundation/design-constitution.md`（guru-trellis-design-constitution-v1）、`06-governance/change-contract.md`。实际独立 candidate_assessment 返回 baseline_current/no_architecture_impact：现有 Publication/C4/公共模型职责不变，必须同时覆盖返工与再次发布，无 contribution/ADR 责任。最终方案仍须 final_plan。

## 2. 当前系统、边界与目标差额

首次 D1，无前序。draft.plan 与 owner.plan_from_input 各以 task.branch 查询 PR，错误地把当前本地绑定当作原 PR 远端身份。remote_recovery.plan 已可按明确 pr_ref/source 校验同一 Task/Delivery/Planning，使用实际 head_branch；find_bindable_pr 已支持 existing_pr_number。

目标是在原 Publication package 内共享已成立 PR 关系的解析。该关系来自公共 publication_result 或原事务；关系不存在时仍由原同分支查找或 Shared Open PR recovery 建立，不按名称猜测、不增加映射记录。

## 3. 来源设计处置（唯一）

| 来源与原承诺 | 处置与落点 | 理由、影响、上游处置 |
| --- | --- | --- |
| Issue942 问题与来源：复用 Shared Open PR recovery，不另建映射 | retain；第4、5节 | 原明确 PR/source 关系与现有事务足够，无新账本 |
| Shared Open PR recovery：核 repository/base/head/owner、Task/Delivery/Planning/source，远端 head 与本地绑定分开 | retain；第4—7节 | 已有共享恢复的准入保持；后续使用原关系，不放松归属 |
| Early Draft and Ready revision：同 PR/HEAD 退 Draft、公共 rework 清失效 gates；响应丢失原事务恢复 | retain；第6、7节 | 原 executor、rework 和 consumer 不变，无上游例外 |

## 4. 模块、职责与设计取舍

在 remote_recovery.py 中复用/提取 owner 内的明确 PR 事实核对，并提供已成立关系的解析，供 draft.plan 和普通 owner.plan_from_input 使用。解析 public publication_result 与传入原事务的 bound_pr/candidate_pr；两个关系同时存在必须指向同 repo/PR。无关系返回无绑定，原同分支查询仅用于初次发现。

公共发布事实由原 public store 归属到精确 DeliveryKey；原事务通过 task_ref/key 校验。按明确号码 read_pr，再核 same_repo_pr、base 与既有 transaction head_branch、publication target/head lineage 和 remote head。返回 PR 的实际 head_branch，供远端读写及 preview 使用。改变本地绑定不能修复身份事实源；新映射台账复制现有事实，均不采用。

draft.plan 优先当前返工事务；尚无返工事务时可读取同 Delivery 原 Publication 事务或公共发布事实。未完成原 action 仍须原恢复，不允许新动作覆盖。initial 保存现有 existing_pr_number 和实际 head_branch，原 ensure_draft/find_bindable_pr 执行。普通准备/执行从同一解析取得原 PR，保持 current._context 的原身份比较和 fresh preview。保留原初次同分支创建路径。

## 5. 接口与数据

不新增 public profile、字段或出口。delivery_return_to_draft 旧输入保持；已成立公共 publication_result 足以提供 repo/PR。私有事务不可得且无公共事实时，先使用已有 delivery_remote_ready_recovery 的明确 pr_ref/source_commit 经原归属核对建立公共事实，再返工；不把 pr_ref 塞入旧闭合输入。

复用 private transaction2.0 的 head_branch、candidate_pr、bound_pr、existing_pr_number。head_branch 始终表示实际远端 ref，不表示 C4 本地绑定。无 schema 版本变化或新持久化。原 output task/key/repo/PR 与 consumer 保持。

## 6. 状态、顺序、正常与失败流程

1. publishing 的当前 Delivery 及原候选合法，解析唯一原 PR 和实际远端 ref；返工要求当前 HEAD、PR head 与被返工候选一致。候选已变时先交原 owner，不能用当前 HEAD 替换历史原候选。
2. 展示原 PR Draft 动作；执行器记录原 preimage，调用 gh ready --undo 并读回。同一 PR 从 publishing rework 到 implementing，清 check/full_review/readiness，保留 Planning、candidate 与历史 Publication。
3. 响应丢失由 same_plan_resume 接回原事务，接受已完成 Draft postimage，补公共 rework/输出；不重复副作用。
4. 修订后原 owner 完成新 candidate、Check/full Review/readiness，再准备原 PR 的实际远端 ref。原 PR head 必须与新候选有支持的 fast-forward 关系，remote 与 PR head 一致。preview 只列剩余 push/edit/Ready；本地绑定不变。
5. exact PR 身份冲突、目标变化、remote/PR mismatch、候选失效保留原 pr_identity_stale/publication_stale 或 review_stale。不存在已成立关系时，不把其他分支 PR 当替代候选。

交接不释放原 PR 关系：public Publication 保持，原事务在后继动作前由 retire_completed 验真后退休。失败时原事务继续持有恢复输入；不手工删除、不造 gate pass。

## 7. 恢复、兼容、迁移与集成

直接修正两个生产消费者的事实源，不增加旧/新双路径。初次发布的同分支发现仍承担原本功能，不是 legacy fallback。原 input/output 字节含义和 public API 保持；现有事务本身的 head_branch/PR 继续约束原操作。已完成旧同分支返工事务、Shared Open PR recovery 和 same-plan resume 保持，不转换历史 gate。

Matching canonical package 经原 guru-upgrade-tools 在本隔离 checkout 同步，保 Task/session/peer；显式 local_candidate 保留正式 source lock 未验证边界。contract、SKILL 和示例补清新路径，安装/managed manifests 由原 installer 生成，不手抄受管投影。无 DB 或 Task schema 迁移。

## 8. 验证设计

V1（AC1）：以 test_current_entry/test_remote_recovery 真实 public store 和公开 dispatcher 构造独立 clone 或同等 C4 本地绑定差异，经过 Shared Ready recovery 定位原 PR；公开返工到 implementing，修订并形成新 gate 后公开 preparation/execution Ready。观察同 PR号/Task/key、原本地分支、实际 push ref、Draft/Ready、gate失效。

V2（AC2）：采用现有同分支 Ready-Draft-Ready 与响应丢失覆盖；新不同分支场景覆盖成功 Draft 丢响应的 same-plan resume。检查候选真实前进、错误目标或不一致 PR身份时零错误远端动作，不继承旧 readiness。

V3（AC3）：完整受影响 Publication package tests（managed resolver，TRELLIS_DELIVERY_API_COMMON 指向当前安装公共 API）；schema/examples 与公开入口、原 private migration 回归。定向 source/installed package、projection/drift、mode/sidecar、Python syntax 与 diff 检查。GitHub 外部端口替身不证明生产远端效果；不增加真实PR写入或完整Release矩阵。

首个最小复现已在原 draft.plan 观察到 pr_identity_stale；设施失败不计行为失败。证据覆盖上述独立结果后停止，不追加无关矩阵。

## 9. Canonical 引用、本轮差额与实际未决项

canonical Publish package contract/SKILL、runtime/draft.py、owner.py、current.py、remote_recovery.py 及 package tests 是实际行为差额。RDT 当前生命周期三层单元中必要的同 PR承接定义，由原 RDT owner 在本地提交前整合；不改共享根导航。Architecture 独立候选判断不需要改架构authority，最终方案确认前不冒充 final_plan。

当前无产品未决项。具体实施若发现 public source 无法表达必要归属、或方案改变持久化/owner，应回原 Author/Architecture；不绕过门禁。
