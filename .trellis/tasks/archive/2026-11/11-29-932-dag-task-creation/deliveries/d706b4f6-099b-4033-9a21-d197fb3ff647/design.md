# Delivery D1 设计

## 1. 设计目标、需求承接与内容基线

承接本批 PRD 的 S1、S2 与 AC01、AC02。D1 development baseline B 固定为实际 Intake 的 main 对象 0adc41a657d974e9de73fb9945cec82ccc5c26a7。Planning H0 与 B 相同。PR 目标为 castbox/guru-trellis 的 main。原独立候选评估选择 target_native，沿 ADR-DAG-LOCAL-DISPOSITIONS 延伸原职责。

## 2. 当前系统、边界与目标差额

D1 无前序。共享 Issue Orchestration Method 已定义 DAG 的局部授权处置和观察。普通 prompt 的执行段缺少 Task 创建特定交接。补齐派发边界、原 owner 预检结果、协调者精确指令和结果回读。Sequence 仍按自己的执行段处理。

## 3. 来源设计处置

| 来源 | 承诺 | 处置 | 落点 |
| --- | --- | --- | --- |
| #932 行为要求、#883 局部处置 | 复用原委托判断与目标政策。由原 owner 承接写入。 | retain | §4–§7 |
| #932 验收与验证 | 通过公开入口观察两个独立节点及停止条件。 | retain | §8 |

## 4. 模块、职责与设计取舍

在 canonical issue-orchestration.md 的 DAG Action Authorization And Handoff 单写 Task 创建的语义。Minimal Child Prompt 按 DAG 条件引用该规则。DAG package 的派发和处置位置按需薄引用。协调者复用现有消息与观察。目标仓库 Create Task owner 负责预检、写入及恢复。脚本推断委托会移走 AI 判断，因此验证工具仅提供事实和执行隔离动作。

## 5. 接口与数据

保留现有公开 DAG 入口、调度状态及 typed exits。预览和定向指令使用当前节点的对话与既有工具。预览包括 Issue、任务标识、分支、基线、worktree、预期写入和适用前置。Create Task 的正式结果仍由原 owner 产生。不增加 API 或持久字段。

## 6. 状态、顺序、正常与失败流程

派发时协调者判断已委托的节点本地边界。Child 取得精确预览后向协调者交接。协调者逐节点复核实际委托、现行目标政策、前置和预览，满足时给同一 owner 精确创建指令。原 owner 复核当前事实并创建一次。协调者保留原节点、会话及预览联系直至完成回读。未知结果先观察或恢复同一结果。发现真实选择、目标或写入范围变化、scope 或 authority 变化、direct-human-only 或远端边界时按原步骤暂停受影响节点，其他独立节点继续。

## 7. 恢复、兼容、迁移与集成

原 observation 和 Create Task result recovery 承接不确定结果。当前受管安装通过原 tools owner 成套同步。没有数据迁移或 wire 迁移。原恢复仍在原节点与原操作内继续。

## 8. 验证设计

V1 从公开 DAG 入口启动两名真实 Codex child。通过隔离工具观察两个实际预览、两条具体指令、一次创建和原结果回读，并检验 Issue、Task、分支和工作树对应。V2 同源恢复真实停止条件，受限节点未写入，另一独立节点完成。两场均无需后续用户回复。Git 与状态写入限定在隔离场景。V3 用源、安装 package、受管漂移及 reapply 检查验证分发，不以其证明 Agent 行为。原始对话和轨迹保留在外部验证目录。

## 9. Canonical 引用、本轮差额与实际未决项

当前 R883-01、D883-01、T883 补充 #932 的适用切面。Architecture 目标是现有 DAG 局部处置 domain 和 ADR 的责任增量。拟议内容由本 Delivery 的 research 提供，原 owner 在最终整合阶段应用。没有新增 ADR 编号或根身份变化。未决需求为空。
