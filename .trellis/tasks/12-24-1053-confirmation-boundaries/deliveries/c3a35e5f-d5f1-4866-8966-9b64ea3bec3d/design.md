# D1 提交与收尾设计

## 1. 设计目标、需求承接与内容基线

承接整体 R1–R3 和 AC1–AC4。首次交付以开工时固定的 main 对象 a2e3756b386221e48cac9f9fe52188965b4f3b33 为开发基线 B，规划 H0 恰好相同。内容审核覆盖 B 到实际提交，业务 PR 目标为 main。候选评估认为权属和数据交接不变。

## 2. 当前系统、边界与目标差额

无前序交付。当前提交合同默认暂停，Finish 在投影后返回，发布和合并又分开等待，Cleanup 另行确认。保留执行阶段、业务发布与合并、源单处置等门禁，只调整交互与一次调用能走到的阶段。

## 3. 来源设计处置（唯一）

|[#1053 实施方案](https://github.com/castbox/guru-trellis/issues/1053)|处置与落点|理由、影响与上游处理|
|---|---|---|
|1 区分三类边界|retain，工作流 3.7 与全局交互规范|保留独立业务选择，原要求无偏离|
|2 隔离本地提交|retain，提交技能与合同|已有边界检查和分类足以限定暂存，不改变审核职责|
|3 单参数与断点|retain，Finish 命令、run 和测试|移除冗余等待，不引入兼容别名，包内调用同步更新|
|4 联合预览与失败隔离|retain，Finish 预览和 Cleanup 接收|仅对话内承接，实际漂移停下，无新数据传递|

## 4. 模块、职责与设计取舍

工作流仅编排。guru-create-task-commit 在工程自检和知识整合后核对隔离检出、非基线和非目标分支，语义审核全部路径。只暂存 task-reviewed，保留 unrelated-preserved，直接 prepare 后 invoke。未审、歧义、检出不符或非标准提交停止交用户决定。保留后续独立审核。
guru-finish-task 执行前从 common-dir 和实时 Git 得到受管清单，展示归档目录、仅 .trellis/ 白名单、记账提交、推送、仓库与 base/head、建 PR 和按预期 HEAD 合并，以及成功后删除的工作树路径、本地分支与远端 ref。一次确认只覆盖这些效果。合并脚本会让归档承担资源删除，因此保留两个执行入口。

## 5. 接口与数据

调用方统一只传 --confirmed-finish，删除发布和合并两个旧开关及三处旧返回。命令定义、技能与包内测试同步切换。原 ResourceSealRefDTO 只定位资源，不承载许可。没有新增字段或数据迁移。

## 6. 执行顺序、正常分支与结构化错误返回

投影、发布、合并各自即将执行时缺参数则 resume_finish (confirmation_required)。有参数则投影后直接读取事务，按阶段记账提交、推送、建 PR、expected-head 合并。success 校验远端目标，按记账提交封存，退出绑定。成功只读恢复不再要求参数。保留原身份、闭环条件和结构化错误。

## 7. 真实兼容、事务衔接与切片集成

中断后 finish_reentry 从归档已投影但尚无事务文件的状态，或现有 publish_prepared、committed、pr_open 阶段 继续剩余动作。无原对话依据须重新预览确认。成功后切至保留检出，核对封存集合和实时状态，仅正常匹配时直接调用 guru-cleanup-task-resources 的 normal 与 --confirmed-cleanup。目录变脏、HEAD 偏离记账提交、无保留检出、清单变化或 manual_cleanup_required 均停止、报告并重新确认。不得自删或触碰调用方和未知资源。部分失败由 Cleanup 保留剩余责任，远端归档有效。

## 8. 验证设计

V1 对照合同验证 S1 和高价值确认不变。V2 先跑 Finish 正常旅程，观察一次返回成功与远端封存，再测缺参数、正常中断续接及成功恢复。V3 复用清理和提交包边界测试，结合合同审查验证 S3。V4 检查受管安装和漂移。测试替身只能证明命令行为，不能证明生产合并。

## 9. Canonical 引用、本轮差额与实际未决项

按 prd.md 第 7 节更新交互合同和 tests/test_finish_contract.py、test_adopt_merged_pr_journey.py。docs/architecture/00-foundation/design-constitution.md 的职责隔离、最小复杂度与单向收敛及 06-governance/change-contract.md 继续适用。无架构增量、ADR 或未决事项。
