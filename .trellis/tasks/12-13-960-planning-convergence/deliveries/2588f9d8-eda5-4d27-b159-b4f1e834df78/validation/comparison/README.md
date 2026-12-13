# 匿名对照实验索引（行为 2 与行为 3 补证）

本目录保留供原审核者复核与复现的最小去敏对照材料（不进入任何公共 Skill 包）。

## 固定实验条件

- **执行环境**：Antigravity 独立只读 `research` 子 Agent（各自全新空历史上下文，禁止读取 `criteria.md` 与仓库其他文件）。
- **固定方法版本**：
  - 原版（基线）：`cccf7453c8609eeb8085560aa85e92383c24f60b` 的 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md`（§147–165）与 `trellis/workflows/guru-team/workflow.md`（§412–428）。
  - 改版（候选）：本分支当前工作树的 `authoring.md`（含保留既有调用方兼容性提示）与 `workflow.md` §1.1。
- **匿名映射**（盲评完成后解盲）：
  - Scenario A（行为 2：同源多条 finding 下的共同机制返修与既有调用方兼容性）：`alpha` = 原版 `authoring.md`，`beta` = 改版 `authoring.md`。
  - Scenario B（行为 3：同一机制第 2 轮退回后的主控纠偏）：`north` = 原版 `workflow.md` §1.1，`south` = 改版 `workflow.md` §1.1。

## 材料清单

- `criteria.md`：执行前冻结的评价标准（执行 Agent 不可见）。
- `scenario-a-revision/`：`app.py`、`candidate_v1.md`、`review_findings.md`。
- `scenario-b-coordinator/`：`return_context.md`。
- `outputs/`：四组原始匿名输出（`alpha.md`、`beta.md`、`north.md`、`south.md`）。
- `blind-evaluation.md`：独立盲评子 Agent 在未知映射前给出的逐项评分与结论。

## 解盲核对与局限

- **Scenario A（`beta` 改版 > `alpha` 原版）**：两组均查证 `app.py` 并撤掉 `drawer_store`、`SyncQueue` 与 `close_refresh()`，保留独立 `scroll_y` 与隔离 `draft_notes`。但原版 `alpha` 仍保留了仅服务于双 store 选型的可选参数 `view_id`、`ValueError` 校验及下游迁移文档义务；改版 `beta` 彻底删除 `view_id`，原样保留 `FeedApp.focus_item(item_id)` 既有单参合同，并明确沿原 revision profile 刷新判断且不在 Planning 阶段启动实施。
- **Scenario B（`south` 改版 > `north` 原版）**：改版 `south` 明确先中止 Round 3 三补丁栈，要求原 Author 核查 `scroll_y` 归属并对比共享 `FeedStore` 简案，显式禁止把两轮退回当作放行条件，并要求前提落定后直接按声明出口推进、不增设仅供留痕的规划轮次；原版 `north` 在这四项上均有缺失或偏弱。
- **证据边界**：本组为单一合成样本上的受控对照，仅证明新规则在行为 2（清除废弃选择衍生复杂度同时保留既有调用方兼容性）与行为 3（主控止停补丁升级并重评简案）上产生可观察的方法差额；不推断普遍提速或下游全链执行结果。
