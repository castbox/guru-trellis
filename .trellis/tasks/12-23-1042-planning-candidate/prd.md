# Planning 独立架构候选评估只读接入整体需求

## 1. 来源与术语

| 来源 | 章节与角色 | 用途 |
| --- | --- | --- |
| [#1042](https://github.com/castbox/guru-trellis/issues/1042) | 背景与目标、验收为要求 | 确定接收会话和显式对象边界 |
| 同单 | 对照实验为证据，建议实施方案为建议 | 定位分支，供规划比较 |

接收会话指取得主会话派发对象的独立架构评估者所在会话。显式对象指定 Task、代次、Delivery、范围、规划目录和候选内容。

## 2. 背景与问题

在 f2256d948，Architecture 的 _planning_current 仅对 final_plan 放宽选择要求。候选预检会列出会话写目标，正式调用依次要求绑定 Task、选择 Delivery。只读评估者因此无法交回正式结果。

## 3. 目标与非目标

只改变 delivery_task_impact_sync 在 planning 的 candidate_assessment 接入。同步流程、合同、架构基线和安装投影。普通执行、其他架构阶段、正式 Branch Review 保持现有要求。无需部署或重放业务仓事件。

## 4. 真实调用方、场景与流程

S1 主会话选中规划中的 Delivery，Author 派发候选。独立评估者先读权威来源，再核对候选并经正式入口返回判断。预检或口头意见不能代替判断。
S2 若接收选择冲突或对象失效，评估者向原调用方报告具体原因，保留现场。

## 5. 行为要求

- R1 对 S1 的 workflow 与 standalone，无上下文、无当前 Task、仅绑定匹配 Task 和代次、已选匹配 Delivery 均可接入。预检即使带 --probe-writes 也不得探测会话目录写权限。两入口不得改变仓库文件或会话。
- R2 对 S2 校验 Task、代次、C4 分支和唯一注册工作树、Delivery 归属、非终态 planning、accepted_scope、planning_root 和 freshness_identity。其他 Task、代次或 Delivery、终态选择、会话损坏、查询失败及过期对象必须报错。
- R3 对 S1 支持只有 design_facts 与 constraint_refs 的候选，也支持 design_locator 对应的文件字节。前者只需已有 prd.md。保留独立 AI 判断和各原出口。候选成功只交 Author 的 delivery_solution_planning，final_plan 成功只交相邻 Approval。

## 6. 约束与依赖

复用当前公开对象和正式评估结果。不得授予接收会话执行选择。Author、Approval、Activation、实施及 implementation_discovery、branch_review、publication、acceptance_finish 保留各自的绑定与选择规则。

## 7. 可观察验收与验证方式

- AC01 对 R1 从四种接收状态执行预检与正式调用，比较前后文件和选择，检查无会话写探测及正式结果。
- AC02 对 R2 经相同入口观察冲突、损坏、查询错误和失效对象的具体诊断与状态保留。
- AC03 对 R3 核对两类输入、contract_incomplete、architecture_conflict、sync_required、blocked 及成功消费方向。回归 final_plan、普通执行与正式审查，核对受管投影和架构文档。

## 8. 实际未决项

无未决需求。整体完成需覆盖 AC01、AC02、AC03 并合入 main。
