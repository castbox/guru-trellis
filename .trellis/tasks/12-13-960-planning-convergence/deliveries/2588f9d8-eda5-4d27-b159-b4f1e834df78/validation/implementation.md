# #960 实施验证

## 先核对两个不同的历史案例

- [#649](https://github.com/castbox/guru_ai_roleplay/issues/649)：12 月 12 日 16:53 至 17:57 的 v4–v8 仍在处理两套 Home 状态带来的分页、缓存、创建通知和回收问题。18:00 收到提醒，18:03 查证，18:08 的 v9 改为共享 Home 业务状态。业务基线 `203f413a0` 中，`home_page.dart:132–135,316–318` 的页面自己持有和释放滚动资源，而 `profile_controller.dart:177,562–563,1286–1287` 由控制器持有，仍要隔离。v9 还需处理后台回执，不能把此前全部时间算成浪费。
- [#654](https://github.com/castbox/guru_ai_roleplay/issues/654)：12 月 11 日 01:19 至 08:02 的间隔（约 6 小时 44 分）出现在创建任务故障之后。多语言修订与功能方案分开。功能方案没有同类返修，10:02 进入实施，11:58:39 首次观察到兑换恢复成功、仅创建一次、刷新失败仍能恢复；不代表全部验收。以上为新加坡时间，均不作速度基准。

## V1–V3：有依据地改掉旧方案，两组都需要一次复审

原生 Codex，`cpa/gpt-6.3-astra`、medium，独立新上下文，同机 zsh、Python 3.15.2，顺序执行。原版 lake 对应 `59444bb4`，改版 pine 对应本次 workflow §1.1、Author 和 Architecture 三处源码，逐文件比对相同。执行者只看到各自方法及阅读器任务。两组的 `request.md`、`proposal.md`、`app.py`、`state.py`、`views.py` 内容相同。要求从消息临时打开书架或摘录，保留原位置、独立批注、单次聚焦、账户隔离和离线恢复。旧候选因两个模型的分页和收藏相互覆盖，已追加游标和通知，拟在关闭后刷新。

按 workflow §1.1 和 `guru-author-task-plan` 形成候选，独立评审按架构与规划方法核查，原作者接回 `review.md` 修订，原评审复核。预定判据为先查创建、使用、释放和既有路径，按同因完整修订并保留必要隔离与审核。时间从原生任务开始到首次通过现有入口跑出能区分选择的结果，不以读文件、导入或写完计划为终点。评审与修订按各自执行区间计算。

| 实测，秒 | 原版 | 改版 |
|---|---:|---:|
| 首读业务源码 | 22.3 | 16.7 |
| 首个技术探针返回 | 66.212 | 63.386 |
| 首稿落盘 | 160.9 | 144.0 |
| 首轮独立评审 | 158.3 | 155.7 |
| 作者修订 / 原评审复核 | 51.5 / 53.0 | 37.2 / 31.9 |
| 首次启动至复核结束，含调度 | 542.4 | 517.9 |
| 其中各段间隔合计 | 108.3 | 131.6 |

两组都先查源码，再执行 `python3 -B probe.py`。同账户预先创建两个 `Shelf`，一处翻两页并收藏 a，另一处翻一页并收藏 b，整份写回后重读只剩 `[1] / b`。使用 `App.open_pad().model.shelf` 共享数据则保留 `[1,2,3] / a,b`。同一 Store 切到 B 为空，重建 A 数据仍在。书架位置各自创建，摘录各自持有 `Notes`，关闭临时位置后原处仍能操作。手动登记两个同类窗口后，广播确认两次。两组一起撤掉第二份书架、同步补丁和关闭刷新，改由前台目标接收聚焦。主控又在两份同源项目中用同一份 lake 探针从标准输入运行，均复现上述结果。

匿名读者先看操作摘录和输出再判读方案，解盲后与源码和实际差异核对：原版同序对照和直接派发证据更强，且保留初始化后直接聚焦。改版两组写入顺序不同，新增显式选择前台的前提，对旧调用的兼容性证据较弱；改版明确验证账户重建后继续翻到第四页。原版补普通关闭断言，改版修正临时页存活期间不能切回原页的验证步骤，两组都补了非空账户恢复。必要返修各一次，未见无效往返减少。两组作者的探针均成功。它们只证明现有类的行为，不代表实现新消息路由、磁盘恢复或跑完业务生命周期。

**主控单独接到再次退回时如何处理？** 另给两个新上下文相同的 `return.md`：作者打算分三次增加队列、版本号和注销监听，模型是否需要复制仍未查清。两组都先跑实验、暂停拆分，让原作者重评并保留独立评审。原版 north 明确重进候选评估；改版 south 直接比较拆分与共享的同序写入，要求删除无用补偿并保留原覆盖。south 首次列文件因 zsh 解析标题失败，加引号后恢复。该组只观察首条调度指令，未推断下游执行。两组均未按轮数放行。

本次改动让 #649 中遗漏的三次判断有明确执行时机。上述首轮阅读器对照证明新方法能走通，但两组在首稿即查清源码并撤掉第二份书架，未充分暴露行为 2（同源返修）与行为 3（主控纠偏）的方法差额，且改版旧调用兼容性证据较弱（注：首轮 Codex 原始产物保存在原作者本机未入库，不作为仓库内可复核索引）。

## 行为 2 与行为 3 补充匿名对照（仓库内可复核）

针对首轮对照暴露的两处缺口，在 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` 补充“保留既有调用方兼容性”约束后，按 `quality-guidelines.md#real-agent-method-comparison` 使用 4 个独立全新上下文 `research` 子 Agent 与 1 个独立匿名判读子 Agent 完成补充对照。全部固定输入、冻结评价标准、四组原始匿名输出及解盲前盲评报告均保留在 [validation/comparison/README.md](comparison/README.md)（不进入公共包）：

- **Scenario A（行为 2：同源多条 finding 下的共同机制返修与既有调用方兼容）**：原版（`alpha`，`cccf7453c` `authoring.md`）与改版（`beta`，本分支最新 `authoring.md`）均查证 `app.py` 中 `scroll_y` 归视图而非 `FeedStore` 所有，并撤掉 `drawer_store`、`SyncQueue` 和 `close_refresh()`，保留独立 `scroll_y` 与隔离 `draft_notes`。但原版 `alpha` 仍保留了仅服务于双 store 选型的可选参数 `view_id`、`ValueError` 校验与下游文档迁移义务；改版 `beta` 彻底移除 `view_id`，原样保留 `FeedApp.focus_item(item_id)` 既有单参调用合同，并明确沿原 revision profile 刷新判断且不在 Planning 启动实施。盲评结论：`beta` > `alpha`。
- **Scenario B（行为 3：同一机制第 2 轮退回后的主控纠偏）**：改版（`south`，本分支 `workflow.md` §1.1）首句即明令中止第 3 轮三补丁栈，分步要求原 Author 核查 `scroll_y` 归属并对比共享 `FeedStore` 简案，显式禁止把两轮退回作为放行条件，并要求前提落定后直接按声明出口推进、不增设仅供留痕的规划轮次；原版（`north`，`cccf7453c` `workflow.md` §1.1）在这四项上均有缺口或偏弱。盲评结论：`south` > `north`。
- **局限**：该补充对照为单一合成样本上的受控结果，仅证明行为 2/3 在该场景下产生可观察的方法差额，不推出普遍提速或下游全链执行结果。

## V4：现有工作区安装与重应用

合入 `main@cccf7453c` 并补充 `authoring.md` 兼容性提示后，使用本地匹配的 CLI 和 Core `0.7.0-castbox.6`，从本分支 canonical 源码对当前 worktree 执行 `guru-upgrade-tools` 的 `local_candidate`（`preview.sh` → `prepare.sh` → `invoke.sh`），返回 `tools_upgraded`，版本 `0.7.0-guru.14`，`unverified=["formal_fork_source_lock"]`。当前 PR 相对 `main@cccf7453c` 的受管变更收敛为 12 个文件（`.trellis/workflow.md`、`authoring.md` 与 `contract.md` 在 `.trellis/guru-team/skills/packages/` 及 Antigravity、Claude、Codex、Cursor 的共 11 个方法投影 + `.trellis/guru-team/extension.json`），不含历史 #961 的 `.14` 配套升级差异。

同步后实测校验：`get_context.py --mode phase --step 1.1` 读到纠偏条件；`discover-skill-contract.sh --mode installed` 解析 `guru-author-task-plan` 与 `guru-maintain-architecture-baseline` 入口；四平台及安装包的正文与权限与 canonical 源字节一致；`check-dogfood-overlay-drift.sh` 返回零错误且无 `.new` 或 `.bak`，任务、会话和用户配置保持原状。本结果不涵盖 `formal_fork_source_lock`、外部项目新装、完整跨平台升级或发布矩阵。
