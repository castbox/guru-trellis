# D1 独立候选接入需求

## 1. 整体来源与术语

| 来源 | 角色和用途 |
| --- | --- |
| [整体需求](../../prd.md) §4–7 | accepted_scope。当前目录为所选 planning_root，scope_ref 覆盖 AC01、AC02、AC03 |
| [#1042](https://github.com/castbox/guru-trellis/issues/1042) 背景与目标、验收 | 界定接收会话和显式对象。对照实验是历史证据，实施方案是建议 |

## 2. 整体与本批目标、非目标

D1 让只有读取权限的候选评估者直接返回正式结果。当前预检仍列出会话写目标，正式入口要求先选中 Delivery。仅处理 Planning 的候选用途，保留普通执行、其他架构阶段和正式审查的会话要求。

## 3. 本批起点、前序结果、依赖与剩余责任

首次交付，无前序。以 main 的 f2256d948 和当前公开 Task/Delivery API 为起点。评估依赖已接受范围、当前注册工作树和 Author 的候选。完成全部验收并合入后交整体完成审核，无另行分配的功能。

## 4. 本批调用方、场景与流程

S1 主会话已选择 Delivery。独立评估者收到显式对象，先预检，再按权威来源优先顺序独立判断，正式返回结果。S2 遇到冲突或过期输入时报告具体原因，原有选择保持不变。

## 5. 完整行为、条件与约束

- R1 对 S1 的 workflow 和 standalone，无上下文、未绑定、只绑定同 Task 和代次、已选中同 Delivery 均可只读进入。即使要求写探测也不探测 sessions，不修改仓库或选择。
- R2 对 S2 保留 Task、代次、C4 分支、唯一注册工作树、Delivery 归属和非终态 planning、范围、目录与候选新鲜度校验。拒绝其他 Task、代次、Delivery、终态、损坏、查询失败与对象过期。
- R3 候选只有事实和约束引用时预检读 prd.md，无需未来方案。给定 design_locator 时校验字节。预检和人工摘要不能代替原出口。成功只交 Author 编写方案，最终评估成功只交相邻 Approval。

## 6. 本批验收、验证方式与未决项

AC01 经预检（含 --probe-writes）和正式入口核四态的写目标、结果和调用前后状态。AC02 经冲突和失效样本核具体错误及状态保留。AC03 核两种候选、四类非成功出口和成功路由，回归 final_plan、执行绑定与 Branch Review 写探测，检查安装副本和文档一致。无未决项。

## 7. Canonical 引用与本轮差额

docs/{requirements,design,test}/current/task-delivery-lifecycle.md 的 679、694、929 分别定义接收、显式对象和写探测。将 694 的只读边界扩至候选并补相应验证。docs/architecture/adr/explicit-review-object.md 与 04-integrations/review-execution.md 需同步修改候选选择职责。
