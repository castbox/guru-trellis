# 执行与验证

## 1. 输入与引用

首批以整体 PRD 第 5–7 节、本批 PRD S1–S3 和 design 第 3 节为准。按设计第 1 节的固定对象和第 4 节的规范执行，无前序依赖。

## 2. 步骤与职责

1. 实现者在正式审核包、共享方法、清洁规范和质量指南完成 R1–R3。检查独立入口仍保留原本职责。
2. 更新 trellis/workflows/guru-team/workflow.md、README 和受管分发测试。工具 owner 同步受管副本并核查 sidecar。
3. 完成工程验证及三问，按第 6 节整合文档。提交后由新独立主审完成 V3。

## 3. 验证

- V1 对读正式合同、两类入口、工作流与文档，逐项核查 AC01、02、05 和 S1–S3，包括轻量与不足分支。
- V2 在 preset scripts/python 运行 test_review_sufficiency_distribution.py，核对首次、重应用及本地修改保留。运行 check-dogfood-overlay-drift.sh 和受管包校验。为审核包 tests 指定 TRELLIS_DELIVERY_API_COMMON 指向匹配的 .trellis/scripts/common，运行 test_postcommit_review.py、test_contract.py，观察真实包装器与恢复行为（AC03、04）。
- V3 新开独立主审按正式入口读取固定 B..H。核查实际先后顺序、两名独立只读工作者及主审核对的原始证据与两槽结果（AC06）。能力不足按合同阻塞。AC07 业务仓库 #3798 对照单列，未执行则标未验证。

## 4. 停止与恢复

证据足够即止。设施失败先定位未到达的入口并换用可用的原入口，缺证不通过。规则缺陷返实现，机制或来源变化返规划或澄清。仅修复当前范围，保留并行工作。无数据迁移。

## 5. Delivery Policy

full。一次交付 R1–R4 与受管采用。必要验收 AC01–06 均满足并经交付、整体复核后完成。无后续切片，不要求多平台全矩阵。

## 6. Docs SSOT Plan

delta_first。docs/{requirements,design,test}/current/{behavior-validation-method,task-delivery-lifecycle}.md 的验证方法和提交后审核规则，以及 docs/architecture/{04-integrations/review-execution,03-domains/review-sufficiency,adr/postcommit-independent-review}.md 的隔离、充分性和单次审核决策。RDT owner 更新两组需求、设计与测试完整单元，Architecture owner 更新三个架构单元。两者以隔离贡献和预期现行版本在提交前整合并回读，供提交后审核及后续执行者使用。保留历史版本。
