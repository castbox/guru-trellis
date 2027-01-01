# 编排指令与步骤预览的衔接

## 1. 设计目标、需求承接与内容基线

D1 承担整体 R1–R4、S1–S3 及 AC01–AC03。显式选择 main 的 59148972329ad1cb6016cc3ac91dba0dcca9284e 为开发基线 B，规划时 H0 与 B 相同。内容范围固定为 B..实际提交 H，PR 目标独立选择 main。依据 docs/architecture/README.md、00-foundation/design-constitution.md 和 06-governance/change-contract.md，候选评估认定影响节点职责，采用 target_native 修订 ADR-DAG-LOCAL-DISPOSITIONS。

## 2. 当前系统、边界与目标差额

无前序。trellis/presets/guru-team/spec/workflow/issue-orchestration.md 的执行主干已有两段及中间盲审，当前授权节只默认覆盖本地，需求同步仅限 DAG。workflow-contract.md 和各步骤另有逐项确认。统一正式处理请求的含义，保留原预览、校验、选择与未覆盖动作的停点。独立单会话、手动操作、运行时及 #1080、#1081 不变。

## 3. 来源设计处置（唯一）

下列条款均来自 [#1079](https://github.com/castbox/guru-trellis/issues/1079)。逐项沿用，没有上游偏离。

|条款与承诺|处置|落点、依据和影响|
|---|---|---|
|根因 1–2、方案 1 行 1，处理、加单、恢复|retain|§4、6 共享入口与两包用例一同替换，消除本地截断|
|根因 3、方案 1 行 2，动态确认|retain|§4–6 单点定义匹配和动作摘要，九步无需复制规则|
|方案 1 行 2，正文及最小审核评论|retain|§6 复用原 Clarify 写入和回读，串行不获得注册清理权|
|方案 1 行 2，整合及原 PR 返工|retain|§5–7 保持两种预览标识与远端原值，避免先推送|
|方案 1 行 3，盲审、实时条件、终态|retain|§6–7 围绕同一候选和资源核证，防止提前释放|
|方案 1 行 4，真人例外与观察|retain|§6 按影响局部停止，独立节点不中断|
|根因 4、方案 2，分层与基线|retain|§8–9 保留标题选择、受检锚点和有效旧约束|
|架构与反防御约束|retain|§4–5 沿用原工具，不增加状态与协议|

## 4. 模块、职责与设计取舍

共享编排定义协调者如何从本轮人类消息确定终点、生成动作并验收。DAG 与 Sequence 的 SKILL.md 只保留入口、条件读取和调度差异。目标仓 workflow-contract.md 的 Interaction Budget 独占段内匹配条件。trellis/workflows/guru-team/workflow.md、references/routing.md 对齐规划激活、发布预览及收尾。各步骤只在原确认句定位共用判据，独占原执行顺序。

只改协调者仍会卡在激活和发布。把判断复制到每步会产生九份维护成本。共享 Markdown 供两个调度者和原步骤直接读取，工具无新增 I/O。目标仓规则变化时重新核对消费条件。

## 5. 接口与数据

显式段指令绑定 owner/repo、Issue、selected_base、专属 worktree 与分支，第二段再绑定 PR、expected_head。宿主预建资源须核对实际绑定。原负责人先做只读检查、语义判断、预览和前像比对，普通文本展示动作。仅严格匹配段和常规边界时满足当前对话确认。不传递授权字段。保持两个 Interface 1.9、各七出口和全部 CLI、Schema。

原发布包独占远端事务。delivery_prepare_publication 返回 preview_identity，delivery_execute_publication 使用它作为 --confirmed-preview-sha256。既有 Ready PR 先用 delivery_return_to_draft 的 confirmation_identity 同名参数退稿，恢复 implementing 后修复、提交、独立审核，再准备并执行更新。裸推送会使 remote_head 前像失效。

## 6. 执行顺序、正常分支与结构化错误返回

1. S1 按整体 R1 核定人类消息，检查基线三方 OID 和依赖。启动冲突返回 dry_run_blocked，dry-run 保持只读。正常批次展示影响后同轮发首段。加单仅核新增项及受影响边，恢复沿原消息与绑定。
2. S2 按当前段依次调用 guru-create-task、规划审批与 guru-activate-delivery、实施自检、知识整合、TaskCommit 和独立 Branch Review。真实整合条件触发必要 fetch 与 guru-reconcile-task-base 的 execute-base-reconciliation，复验后走 §5。命中已收敛修订才读恢复附录。guru-clarify-requirements 以 issue_body_edit 和最小评论规则核实时态、通过指定仓 gh 写入，核对回读字节并刷新 Intake/Readiness。
3. 首段以安全 IDLE、开放 Ready、Refs、head 和 CI 为信号。协调者对 merge_base_oid..headRefOid 经 guru-review-change 的 capture.sh、三名空历史只读代理和 invoke.sh 审核。退出 0、reviewed、覆盖充分、无待处置发现且 Fresh Merge Gate 核实目标、head、MERGEABLE、检查全绿、评审和线程条件才下发第二段。变化按实际影响复验。
4. 同仓单一集成负责人安排 guru-merge-task-delivery 按预期 head 合并，guru-review-task-completion 判断剩余切片。未完回第一段。完成则 guru-complete-task-closure 按 exact_source 与 --confirmed-close 或已审 retain_open/no_mutation 处置。经 task_impact_sync(stage=acceptance_finish) 后 guru-finish-task 用 --confirmed-finish 归档、提交推送记账 PR、按预期 head 合并并封存。清理见 §7。
5. S3 真实缺口按整体 R4 写前停报具体差异。子会话只发普通文本。协调者非终结询问，合并独立选择并去重，继续原生等待及独立节点。保留显式更早终点及资源，不把局部等待当全局阻塞。

## 7. 真实兼容、事务衔接与切片集成

未知结果由原事务恢复后再判剩余动作。清理切到同 Git common-dir 下外部保留工作区，guru-cleanup-task-resources 仅按匹配预览用 --confirmed-cleanup。normal 限已封存受管项。caller_owned 经 select_explicit_cleanup_targets 明确选择，专属干净且无进程或任务占用才删。保留其他资源。协调者跨源核对实际合并可达性、源单、归档树与活跃路径、工作树及两侧分支、空闲状态后释放依赖。保留 Squash/Rebase 关联及 Release 附加证明。旧安装沿用完整原提供方，成套更新后切换，无数据迁移或双读。

## 8. 验证设计

V1 对 AC01 用隔离双入口推演 E3/S3 全程与加单、修订、整合、返工、多切片。观察远端前不等待和每个阶段的独立信号。V2 对 AC02 比较 E4/S4、早停、真实冲突和例外。V3 对 AC03 从发现入口检查标题、安装目标和内容，复用既有宿主与调度断言。静态断言不判断自然语言。工程检查后核对文档关系，证据充分即止，真实宿主与跨仓效果另计。

## 9. Canonical 引用、本轮差额与实际未决项

按本批 PRD §7 更新 R731/883/932/965/1057、相应 D/T 和领域、ADR。docs/architecture/contributions/1079-orchestration-delegation.md 提供完整两处拟写。原负责人在 final_integration 整合，独立提交审核前保持待审。无未决项。
