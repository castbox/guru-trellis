# D2 实施与验证计划

## 1. 输入

使用本 Delivery PRD、设计、固定 main 起点和原独立审查发现。已接受整体范围以根 PRD 为准。

## 2. 实施顺序

在原 Review 公开 wrapper 统一使用无提示写入模式。在现有冷运行时测试中覆盖原 recorder 和 checker，并保留原公开结果恢复断言。原工具采用 owner 生成受管投影。

## 3. 验证

运行冷运行时与部分结果恢复定向测试，检查 canonical 与 installed 一致及 dogfood 漂移。在隔离 linked worktree 上用原独立入口验收固定候选，记录实际结果与适用性。

## 4. 停止条件

有效运行时、受管安装、固定候选或正式输入缺失时按原 owner 恢复。真实审查结果和工程结果分别核验。

## 5. Delivery Policy

partial。D2 处理实际冷运行时权限差额并补其验收。原已合并交付和全部验收由整体 Completion 汇总。

## 6. Docs SSOT Plan

strategy=no_docs_update_needed。当前最小写集与结果恢复合同已定义预期。本次配套测试和交付记录提供实际验证。
