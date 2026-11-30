# D2 冷启动审查设计

## 1. 设计目标与基线

承接 R929-01 至 R929-03 的最小写集和恢复。开发起点和 PR 目标为 `main`，规划时 HEAD 为 `920de37b28cc3f386f865e61cf0bfd8a5326ed87`。原 Candidate 构造入口按已交付的祖先选择 D1 PR head `20687d3156eb1eb31650a584eb2ef32b4ce5a678` 作为 D2 内容基线。当前 Architecture 确认该补交付沿用既有边界。

## 2. 差额

预检与公开 invoke 已使用原运行时的无提示写入模式。正式 recorder 和 checker 使用同一个解析器，但仍请求保存解释器提示。缓存目录只读时，两个入口可能在有效运行时已找到后退出。

## 3. 来源设计处置

保留当前 Architecture 的候选内容只读、同 Delivery checkpoint、正式 Task 结果单写和原恢复顺序。D2 对齐这两个现有入口的启动方式。

## 4. 职责与选择

在 `review-branch.sh` 和 `check-review-gate.sh` 复用现有 `GURU_TEAM_SKIP_SELECTION_HINT_WRITE=1`，与原预检和 invoke 入口使用相同解析策略。管理入口仍可安装或修复运行时。正式语义判断和结果写入继续由 Branch Review 的原所有者完成。

## 5. 接口与数据

输入、退出码、公开结果和 checkpoint 格式沿用当前合同。提示文件属于同一受管解释器选择机制。

## 6. 执行顺序

解析匹配解释器并校验必要依赖。之后 recorder 写原 checkpoint，checker 检查该 checkpoint，invoke 按原先后写入正式结果。缺依赖时报告原运行时错误。缺 checkpoint 时报告原审查结果缺失。

## 7. 恢复与采用

同候选只补缺步。原 checkpoint 退休后重调 invoke 应还原同一结果。使用原工具采用入口同步安装投影。

## 8. 验证

在可解析运行时、提示目录只读且没有选择提示的样本中，执行原 recorder、checker、invoke 和 readback。验证结果身份、前驱、正式文件保留和提示目录无变化。独立实测仍须按整体要求执行。

## 9. 文档差额

现有 Architecture 和 RDT 已定义目标最小写集。实现恢复该合同。验证结果沿原 Task 和 PR 返回。
