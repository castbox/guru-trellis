# D1 实施和验证计划

## 1. 输入与引用

读整体 PRD、本批 PRD、design 第3节，及 R848/D848/T848 的现行正文。共享工具方法位于 companion-scripts 的 Reading Required Contracts In Full 小节。Architecture 现行入口迁移参照 ADR-KNOWLEDGE-NAVIGATION-ISOLATION。

## 2. 步骤与文件责任

1. 审阅 #3337 固定 B/H，记录真实截断和按原方法恢复的结果。
2. 从同一 B 形成只读试点入口，定位完整全局约束、Current 职责单元和 ADR，核对本案涉及的历史约束有现行依据承接。用独立执行者检查原候选和后继修复。窗口只涵盖本案，保留其他项目的采用条件。
3. 试点证据成立后收敛 Branch Review 原 SKILL 与合同的首读导航及现行入口规则。受影响的 workflow 规范仅保留到原 owner 的引用。
4. 原 RDT 与 Architecture owner 整合及读回。匹配工具 owner 同步受管投影，验证实际目标。由 TaskCommit 创建固定候选，随后走独立 Branch Review。

## 3. 验证入口、输入与预期观察

- V1 / AC01：真实 Codex 调用读 ai-chat-roleplay-backend B=72294e0e1cb3e7c3de434679eb21fa2ad1b76e02、H=e21da67bc1d4d8336960214516e3b61cfc79607b。观察截断、补齐到 EOF、继续读取完整 diff。
- V2 / AC02：使用同一固定范围和样本入口。审核者定位原项目现行权威和 Story 结算职责，并在候选完整 diff 检查旧补偿。若证据仍有断点，回读历史并修订提议入口。
- V3：运行 source/installed Skill 校验，验证受管投影、drift、实际首读规则与 sidecar。定向验证覆盖本次变化，升级或 Release 的完整矩阵由相应任务承担。

## 4. 停止条件与回退

不可读的原文由审核 owner 报出具体缺失；试点未证明正文承接时保持原共享必读范围。任何采用冲突回原工具 owner。原职责与样本路径保持可复核。

## 5. Delivery Policy

full。覆盖 AC01 和 AC02。试点、兼容入口和定向分发成立后，完整固定范围审核并交付到 main。合并后由 Completion 独立核对整体证据。

## 6. Docs SSOT Plan

delta_first。RDT owner 整合现有 required-contract-reading 的需求、设计和验证单元。Architecture owner 将正式审核读取差额整合进 ADR-POSTCOMMIT-INDEPENDENT-REVIEW。共享实际规范、设计、证据和受管采用在 TaskCommit 前由原 owners 对照读取，随后由原独立 Reviewer 核实际差额。
