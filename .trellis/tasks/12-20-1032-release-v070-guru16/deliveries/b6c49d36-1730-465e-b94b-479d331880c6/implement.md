# D1 分发源码实施与验证

## 1. 输入与引用

无前序。从整体 PRD §5、本批 prd.md §6、design.md §3 和 §5 确认目标及升级输出约束。按 preset README 的构建所选 Fork 一节定位匹配构建。

## 2. 有依赖顺序的步骤与文件责任

I1 原位更新扩展清单、升级执行器、三份结果 schema 和示例。I2 按 public-docs.md 同步三份 README 的版本、前驱与发布条件。I3 执行下列验证，为后继采用提供可合入的分发源。

## 3. 验证入口、输入与预期观察

- V1（AC1）执行 trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json、升级包 test_contract.py 的目标与输出消费用例、私有发版测试、git diff --check 和受影响的文档链接及 shell 语法检查。确认生产与消费端一致。
- V2（AC1）在空临时仓用锁定构建执行 trellis init -y，选择四个默认平台和本批 workflow。执行两次 trellis/presets/guru-team/scripts/bash/apply.sh --repo 指向该仓。用安装包校验和 check-upstream-ownership.sh 核对平台入口、版本、可执行位及无未解决的 .new/.bak。清理本次临时仓。远端标签和真实前驱升级由发布阶段验证。

## 4. 停止条件与适用回退点

环境缺失时报告受影响验证，先定位失败原因。来源、内容、权限或消费不一致时由实施方修正本批并复测。保留并行工作。AC1 证据充分后停止，无历史迁移或发布回滚。

## 5. Delivery Policy

staged。已接受整体范围后启动 D1。AC1 满足并合入后，由本 Task 的 D2 使用干净来源更新本仓仍在使用的 .15 安装并验证 AC2。两批交付齐备才能完成准备。PR 仅 Refs #1032。

## 6. Docs SSOT Plan

no_docs_update_needed 用于 RDT 和架构。prd.md §7 所列 R724-01、D724-01、T724-01 和 ARCH-INT-015、023 未变。实施者维护安装方使用的三份 README。提交前由原知识维护方核对差额，若出现变化则先整合读回，再交独立审查。
