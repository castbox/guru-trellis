# 归档完成判断与缺件诊断

## 1. 来源与术语
|来源|章节|用途|
|---|---|---|
|[直接来源 #1027](https://github.com/castbox/guru-trellis/issues/1027)|背景与复现、根因|手动归档的历史证据|
|同单|行为要求、验收与验证|R1–R4 和验收|
|同单|目标与职责边界|约定设计与排除项|

Finish 指正式生成归档并核验目标分支。Reactivate 从共享归档续办。

## 2. 背景与问题
手动移动目录不会生成摘要。现场将合并误报为完成。Finish 的 invoke.py 还允许本地缺件进入发布，Reactivate 的 shared_finish.py 把缺件误指为提交。

## 3. 目标与非目标
明确手动操作后能否接续，阻断不完整发布并定位缺件。交付包括受管副本和公开入口回归。不修补历史数据。

## 4. 真实调用方、场景与流程
S1 交付人员合并手动归档 PR 后，Agent 分开报告合并与正式归档状态。
S2 收尾人员执行或恢复 Finish，在发布前得知缺件，完整归档合并并回读后方可报告成功。
S3 续办人员选择共享提交，获得具体缺件或历史错误。其余条件满足时可从正式归档创建下一代。

## 5. 行为要求
- R1（S1）手动 git mv 和 PR 合并即使保有交付、Completion、Closure 记录也不能证明 Finish 成功。未正式生成并核验或缺少 finish-summary.json 时必须报告未完成。
- R2（S1、S2）活动任务具备当前 Completion 和 Closure 后走 closure_completed。有唯一可恢复的正式投影事务走 finish_reentry。已手动合并且无事务时报告实际缺件，不能直接 Finish 或标准续办，交既有逐案手动或历史维护。
- R3（S2）发布前检查 task.json 和 finish-summary.json，缺件指出文件，不提交、不推送、不创建归档 PR。
- R4（S3）delivery_reactivate_shared_archive 和 delivery_reactivate_existing_implementation 均先核验提交与目标祖先关系，再通过 read_shared_archive 报告所有缺件。保留 reactivate_blocked、shared_archive_mismatch 和 reason_refs，缺件不创建下一代或改仓库。无效提交和目标不包含提交时保留真实错误。

## 6. 约束与依赖
遵守 docs/architecture/03-domains/ownership.md 的 ARCH-DOM-028、054、060。沿用原阶段、确认、Skill、出口、错误码和字段。禁止自动补写、批量迁移及新增锁、幂等、回执、账本或预算。

## 7. 可观察验收与验证方式
- AC01 对照 R1、R2 审查 workflow 的 3.7 和手动操作段、两个 Finish Skill 及安装副本。
- AC02 按 R3 从具备 Completion、Closure 的活动任务验证生成两文件、目标回读及正常续办。缺件时核验诊断和发布副作用为零。
- AC03 按 R4 在两入口验证各单缺、双缺、提交无效和目标不包含，核对引用与仓库状态。

## 8. 实际未决项
无未决需求。
