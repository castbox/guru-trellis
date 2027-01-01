# D1 交付分支责任与退役判断设计

## 1. 设计目标、需求承接与内容基线

覆盖本批 PRD 的 S1–S3、R1–R4 与 AC1–AC3。选取已核实 main 的 59148972329ad1cb6016cc3ac91dba0dcca9284e 为开发基线 B。无前序，规划 H0 同 B。审查内容固定为 B..实现提交 H，PR 目标 main 独立核对。docs/architecture 下 README.md、00-foundation/design-constitution.md 和 06-governance/change-contract.md 约束本批。候选评估选择 target_native，补齐 ARCH-DOM-028，不新增 ADR。

## 2. 当前系统、边界与目标差额

trellis/skills/guru-team 下 C5 已能登记、推进、重绑退休、封存和解析资源。生产推送没有调用登记，导致未进入清单。显式清理只看候选快照，误拒未改动的异单。接入原有 writer，以 Git 历史取代一概拒绝。保持 #1053 的预览过滤与确认和 #635 的恢复隔离。

## 3. 来源设计处置（唯一）

下表来源均为 [#1080](https://github.com/castbox/guru-trellis/issues/1080)，逐项保留，无需上游变更。

|条款与承诺|处置与落点|理由和影响|
|---|---|---|
|方案 1 表 1，先验、推送及 Ready 后像|retain，§4–6 的 owner.py|没有首次快照无法区分新建与预有，恢复不得扩大删除权|
|表 1，记账收敛后、PR 前补登和推进|retain，§5–7 的 Finish|仅在封存时推断会丢失调用方责任和首次推送事实|
|表 1，重绑、封存、预览、两种删除边界|retain，§6–7|沿用原封存和条件删除，清单变化停止|
|表 2，活动检查、快速路径与按提交批读|retain，§6 的 Cleanup|保留占用保护，避免逐目录成本|
|表 2，锚点、基线、首亲与快进回溯|retain，§6|仅靠可达性会放行错误分支|
|表 2，自有区间及合并、末端子树|retain，§6|仅比较末端漏掉修改后还原，整段扫描会计入同步基线|
|方案 2 与架构约束，分层指令和知识原位更新|retain，§8–9|保持原接口、职责和稳定标识，避免平行定义|

## 4. 模块、职责与设计取舍

Agent 审核发布、联合预览与显式候选。packages/guru-publish-task-delivery/runtime/owner.py 统一处理发布侧同步。先检查 task.json，复用 runtime/bootstrap.py 的 repository_git_dirs 在本地读取主检出或 linked 的目录事实，使用原存储读绑定和账本。不满足、已封存、异名或 Ready 已登记相同修订和 HEAD 立即返回，不派生 Git。需写入时用 inspect_repository 校验有效根及 common-dir，避免在快速路径启动其 rev-parse。仅跳过不具备前提的场景，真实存储冲突沿原错误边界传播。

packages/guru-finish-task/runtime/invoke.py 使用本次记账实际快照，同样遵守绑定与账本前提。跨包只复用原生命周期能力，不引入包间私有事务依赖。packages/guru-cleanup-task-resources/runtime/invoke.py 拥有选择及占用条件，必要只读 Git 事实放 runtime/task_lifecycle。调用内缓存仅复用不可变提交信息，结束释放。

## 5. 接口与数据

用 TaskId 和 generation 定位 ResourceLedgerStore。current_branch 与 BranchBindingStore 的 binding_revision 和 branch_name 均须匹配本次 head_branch。record_remote_delivery 使用该修订、origin、repo_ref、refs/heads/<head_branch> 和实际收敛提交 expected_cleanup_head。已有 current_delivery 保留 ownership，仅向后代推进。无记录时 Guru 新建对应 guru_owned/publication，预有对应 caller_owned/caller_preexisting。无新增字段、公共出口、事务 schema 或数据迁移。

## 6. 执行顺序、正常分支与结构化错误返回

1. S1 在 push_content 的已收敛和推送成功核实两处同步。ready_output 含 _ready_postimage 恢复须先核实时远端等于 reviewed_head 才补登。优先读 original_action.initial_remote_head（含显式空），缺键才读事务初始值。仅初始不存在且非 delivery_remote_ready_recovery 可归 Guru。未达 Ready 后像的 prepare、preview 和 remote_recovery.plan 不写。
2. S2 保留 ls-remote 得到的空列表或 SHA/ref，非空必须为 parent_head 或 commit。需要时推送并核实 commit，查 PR 前登记或推进。缺记录且快照非空时保守归调用方，包括推送已成但未登记的重试。Finish 成功后 seal_for_finish 把 Guru 资源封为 cleanup_pending/retired_cleanup 并绑定记账 HEAD，调用方为 retained/manual_only，保留已推进值。
3. S3 普通清理保持原预览与精确租约删除。显式选择有账本只允许匹配 retained/manual_only 的调用方项，否则 resource_ownership_conflict。缺账本使用 require_missing_terminal。预检及逐项复检均先核 current 与活动绑定。按 head 用 ls-tree 和 TaskObjectReader 批读非归档 task.json，非法或不可读阻塞。异单集为空直接走原路径。按 (head, anchor_head, branch_ref) 复用血统判断，区分重绑前后资源。
4. 有账本锚点取对应行 expected_cleanup_head 或 ledger.finish_head，缺账本取 terminal.finish_head。优先从同代 manual 的 archive_ref/task.json 或 finish-summary.json 的 git.base_branch 取基线。无 manual 用锚点或封存树的本单同代活动或归档记录。最小夹具无基线信息用 origin/HEAD 或 main。排除目标 ref。用 rev-list --first-parent --parents 一次取候选首亲链和父对，锚点必须在链上。依次查 manual.target_head、origin/<base>、本地 base，取首亲不含锚点的首个 T，两条首亲链自锚点向前首交点为分叉。无独立 T 时须证明锚点含本单同代记录，再回溯至首个不含它的祖先。
5. 从分叉到 head 按时间切分第二父 S 在 T 首亲链的双亲同步 R。每段止于 R 第一父，下一段从 R 开始，末段至 head。非空段按 git log -c --format= --name-only 批查异单目录全部路径，含前序切片及锚点之后。逐个 R 与 S、末端与最新 S 或分叉以 ls-tree 批量比较异单子树 OID。任一自有修改、快照不符、实际占用、分叉或血统无法证明均返回 resource_in_current_use。保留 resource_head_unavailable、worktree_dirty、branch_checked_out、remote_repository_changed 和 cleanup_candidate_stale。

## 7. 真实兼容、事务衔接与切片集成

PR 未完成由原事务恢复，重准备不覆盖首次归属。rebind_current 退休旧记录。finish_reentry 不重开封存。联合预览后若首次记账新增远端导致集合变化，须重新确认再删除。保留 machine_handoff 及手选独立确认。清理失败保留终态，不自动认领未知历史分支。

## 8. 验证设计

V1 对 AC1 用生产执行入口和临时 Git 验证登记到封存、清理的引用和归属变化。V2 对 AC2 构造同步、还原、快进和错选，观察结构化结果和剩余引用。V3 对 AC3 执行既有回归、投影检查和 PR CI。复用已有漂移及占用覆盖，在真实行为有缺口时补证。具体命令与边界见 implement.md 第 3 节。

## 9. Canonical 引用、本轮差额与实际未决项

docs/{requirements,design,test}/current/completion-closure.md 的 Finish 和 Cleanup 段补充分支传递、基线继承与验证。docs/architecture/contributions/1080-cleanup-ownership.md 提出 ARCH-DOM-028 原位替换，保留 ARCH-DOM-025、030、060。原维护者工程验证后整合，提交后独立审核。无未决方案。
