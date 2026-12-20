# D1 归档完整性设计

## 1. 设计目标、需求承接与内容基线
S1–S3 对应 R1–R4 和 AC01–AC03，覆盖整体任务。开发基线 B 取创建时 main 的 75a539c95f53eeb5cbe4190ce702b50126f66d63，规划 H0 与之相同。审查 B 到提交 HEAD 的完整内容，PR 目标 main。
docs/architecture 下的 00-foundation/baseline.md、design-constitution.md 及 06-governance/change-contract.md 要求原职责内直接演进。独立候选评估为 no_architecture_impact。

## 2. 当前系统、边界与目标差额
无前序交付。正式投影生成摘要，目标回读检查两文件和原活动记录。手动移动没有生成步骤。当前发布前只看目录，续办将两项存在性合并为提交错误。本批修复这三处差额。

## 3. 来源设计处置
[直接来源 #1027](https://github.com/castbox/guru-trellis/issues/1027) 的目标与职责边界逐项如下。

|条款|承诺|处置与落点|理由、影响和上游处置|
|---|---|---|---|
|入口|分开报告手动结果和正式状态|retain，第4节工作流与双入口|避免误报，原顺序及确认不变|
|Finish|唯一写入、发布前检查|retain，第6节 invoke.py|阻止不完整归档外发，保留回读|
|手动合并|无事务走逐案维护|retain，第7节|不能推导正式事务，不回填历史|
|Reactivate|双入口共用只读诊断|retain，第5节 shared_finish.py|消除换 SHA 误导，原字段可承载多个路径|
|公共约束|不增加接口和额外机制|retain，第4至7节|原消费方直接使用，无上游变更|

## 4. 模块、职责与设计取舍
trellis/workflows/guru-team/workflow.md 只明确 3.7 与 Manual Git/GitHub Operations 的完成与分流。trellis/skills/guru-team/packages 下 guru-finish-work 和 guru-finish-task 说明入口条件。由 AI 判断正式完成，执行器只查事实。只改提示仍会外发缺件，只看 PR 无法证明生成摘要。

## 5. 接口与数据
guru-reactivate-task/runtime/shared_finish.py 的 read_shared_archive 服务 delivery_reactivate_shared_archive 和 delivery_reactivate_existing_implementation。保留提交解析与 target_ref 祖先判断，再复用两次 Git 文件读取。对返回 None 的文件收集归档相对路径，交 runtime/invoke.py 输出 reactivate_blocked、shared_archive_mismatch、reason_refs 数组。单缺一项，双缺两项。无效提交或目标历史错误保留原诊断。文件齐全继续原内容与资格检查。无新公共状态或迁移。

## 6. 执行顺序、正常分支与结构化错误返回
活动 Task 有当前 Completion、Closure 时按 closure_completed 投影。guru-finish-task/runtime/invoke.py 在本地归档待发布时核对 task.json 与 finish-summary.json，缺件沿现有错误通道指出实际文件。缺 task.json 导致身份无法解析时也须提示该文件，不用目录推导身份。不得进入 publish 或补写。完整归档继续原确认、提交、推送、PR 合并及 verify_target。共享读取失败在申请资源和写下一代之前退出。

## 7. 真实兼容、事务衔接与切片集成
正式投影释放活动会话后由 Finish 持有收尾责任。按原 resume_finish、Closure 和对应投影唯一恢复时用 finish_reentry，首次发布前不要求已有 publish_prepared 文件。已手动合并且无正式事务时分报 Git 结果和流程残留，由逐案手动处置或适用的 guru-maintain-legacy-task 承接，不进标准 Finish 或 Reactivate。无需新增恢复状态。

## 8. 验证设计
V1 对应 AC01，逐项审查手动、活动及可恢复场景和受管副本。V2 对应 AC02，先验证正式生成、目标回读和正常续办，再验证本地单缺、双缺时的诊断及零发布。V3 对应 AC03，两个公开入口验证三种缺件、无效提交及非祖先，观察完整错误和仓库不变。真实 Git 配合受控 GitHub，不能推导业务仓生产效果。覆盖完成即止。

## 9. Canonical 引用、本轮差额与实际未决项
本批 PRD 第7节三份 completion-closure.md 分别补明确切前置、检查位置和测试场景。ARCH-DOM-028、054、060 单写关系不变，无架构贡献或 ADR。无未决项。
