# D1 分发来源实施与验证计划

## 1. 输入与引用

以整体 prd.md §5 R1、本批 prd.md §6 AC01 和 design.md §3 为准。无前序。按 preset README 的构建所选 Fork 一节使用 313ff7a0 构建。

## 2. 有依赖顺序的步骤与文件责任

I1 更新设计 §4 的扩展清单、升级目标与五处升级包及共享合同文件（含目标实现），核对上下游读取。I2 按 public-docs.md 更新三份 README 的标签、前驱和当前版本说明。保留历史语义。I3 执行 V1、V2，确认合入后能提供完整来源。

## 3. 验证入口、输入与预期观察

- V1 对应 AC01。运行 trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json，使用兼容 Python 执行 guru-upgrade-installation/tests 下适用的 unittest，覆盖来源和输出，检查 git diff --check。
- V2 对应 AC01。用匹配 Fork 的 trellis init -y 和本批 workflow，按公开默认平台安装。用本批 trellis/presets/guru-team/scripts/bash/apply.sh --repo 指向临时仓，重复应用。核对受管清单、CLI、四根内容及 mode、安装校验、check-upstream-ownership.sh 和 .new/.bak。只清理本次临时资源。不覆盖线上标签、完整矩阵和真实业务仓。

## 4. 停止条件与适用回退点

依赖缺失时保留未验证结论。安装或验证失败由原实施方定位并复测，设施问题先查原因。范围变化回 Clarify。只修订本批内容，保留并行工作。证据足以判断 AC01 后停止，无数据迁移或远端发版。

## 5. Delivery Policy

staged。第一阶段从整体范围生效开始，AC01 满足且来源交付后结束。第二阶段由本任务用已交付的干净来源完成 AC02，解除本仓仍用前驱安装的临时限制。两项合入后才能完成准备，PR 仅 Refs #1000。

## 6. Docs SSOT Plan

no_docs_update_needed 适用于 RDT 和架构。prd.md §7 的 R724-01、D724-01、T724-01 及 ARCH-INT-015、023 定义保持不变。实施者同步安装方直接使用的 README。提交前由原 RDT 和架构维护方核对是否出现实质差额，有变化先回对应阶段整合读回，再由独立审核核对提交。
