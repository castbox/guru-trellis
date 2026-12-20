# D1 归档发布与续办需求

## 1. 整体来源与术语
本目录为本次 planning_root。scope_ref 选择 [整体 PRD](../../prd.md) 的 AC01、AC02、AC03。
|来源|章节与角色|用途|
|---|---|---|
|[直接来源](https://github.com/castbox/guru-trellis/issues/1027)|行为要求、验收与验证（要求）|完成判断、发布与续办|
|同单|目标与职责边界（约定设计）|限定写入方与接口|

## 2. 整体与本批目标、非目标
D1 解决手动归档误报及续办错误定位，覆盖 R1–R4。不补写摘要或迁移旧归档。

## 3. 本批起点、前序结果、依赖与剩余责任
首批无前序。main 已有正式摘要生成和目标回读，缺少发布前检查与逐文件错误。D1 覆盖全部范围，合并后仍须整体核验三项验收。

## 4. 本批调用方、场景与流程
S1 Agent 看到手动归档 PR 合并，报告真实结果并选择恢复边界。
S2 Finish 从活动记录生成归档，发布前若缺件则停下，完整时继续发布和目标核验。
S3 两个 Reactivate 调用方选择归档提交，先区分历史错误，再定位缺件。完整且其余前提成立时继续续办。

## 5. 完整行为、条件与约束
R1、R2 手动移动及合并即使有交付、Completion、Closure 记录也不能代替正式生成和目标核验。摘要缺失须说明未完成。活动任务满足当前 Completion、Closure 后走 closure_completed，唯一正式投影事务走 finish_reentry，已手动合并无事务则逐案手动或历史维护，不直接重跑或续办。
R3 任缺 task.json 或 finish-summary.json 都须明确指出，禁止提交、推送和开归档 PR。
R4 共享归档和已有实现两入口都保留 reactivate_blocked 和 shared_archive_mismatch，在 reason_refs 列出缺件，不改仓库或创建下一代。保留原确认和公开合同。约定设计处置见 design.md 第3节。

## 6. 本批验收、验证方式与未决项
AC01 审查工作流两节及两个 Finish 入口和投影的 S1 路由。
AC02 用正式 S2 验证两文件生成、目标回读及可续办，缺件验证发布前阻断及无副作用。
AC03 两入口分别验证两种单缺、双缺、无效提交和非祖先，核对引用及仓库无变化。无未决项。

## 7. Canonical 引用与本轮差额
docs/{requirements,design,test}/current/completion-closure.md 中 Finish、Reactivate 与终态恢复段需明确手动边界、检查顺序和诊断覆盖。docs/architecture/03-domains/ownership.md 的 ARCH-DOM-028、054、060 保持原职责。
