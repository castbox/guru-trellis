## R1027 手动归档与缺件

按 [#1027](https://github.com/castbox/guru-trellis/issues/1027)，手动 `git mv` 并合并归档 PR 只证明 Git 操作完成。即使 task.json 有交付、Completion 和 Closure 记录，未经正式生成和目标核验，或缺少 finish-summary.json，Agent 仍须分开报告已合并的内容和 Finish 未完成的原因。

活动任务具备当前 Completion、Closure 才能开始 Finish。正式投影后存在唯一可恢复的未完成事务时，恢复原 Finish。已手动合并且无事务时，报告实际缺件，按现有手动边界逐案处置或交适用的历史维护入口，不直接重跑 Finish 或标准 Reactivate。

本地归档缺少 task.json 或 finish-summary.json 时，Finish 必须在提交、推送或创建归档 PR 前指出缺件并停止。两个标准续办入口均须区分历史错误与缺件，列出全部缺件且不改仓库。两方均不得自动补写摘要。对应 D1027、T1027。
