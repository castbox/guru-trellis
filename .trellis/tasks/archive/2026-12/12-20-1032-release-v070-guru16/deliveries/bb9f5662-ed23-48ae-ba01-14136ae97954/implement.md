# D2 实际安装实施与验证

## 1. 输入与引用

整体 PRD §5、本批 prd.md §6、design.md §3 和已合入的 #1033 界定交付。读取该来源 guru-upgrade-tools/references/contract.md 中的安装、保留及恢复条件。

## 2. 有依赖顺序的步骤与文件责任

I1 核对来源、锁定构建和目标平台。I2 使用来源 preview.sh 检查当前内容和冲突，prepare.sh 固定单次计划，invoke.sh 更新受管文件、安装清单和本地运行指针。I3 检验实际输出后提交本批受管差异和任务文档。

## 3. 验证入口、输入与预期观察

- V3（AC2）从目标 .trellis/guru-team/extension.json 与 .trellis/.version 回读 .16、合入来源和原 CLI。比较工作流、包文件、权限、四平台及任务、配置、会话、其他工作区指针保留情况。
- V4（AC2）运行目标 check-skill-packages.sh --root . --mode installed --json、get_context.py、read-continuation-context.sh 和规范来源 check-dogfood-overlay-drift.sh --repo 指向目标，确认工具与任务可用，无未解决的 .new 或 .bak。

## 4. 停止条件与适用回退点

来源变化或冲突先停在原工具。安装中断按原操作恢复，不覆盖用户工作。缺失证据时检查环境与实际失败点。AC2 充分后停止，发布验证留到归档后。

## 5. Delivery Policy

staged 第二阶段。已合入 D1，AC2 满足且本批合入后复核全部准备责任。PR 仅 Refs #1032。归档后另行发布。

## 6. Docs SSOT Plan

no_docs_update_needed。安装方指引已由 D1 更新，prd.md §7 的 R724-01、D724-03、T724-01/02 及 ARCH-INT-015、023 无定义变化。提交前由原知识维护方检查，若有差额则先整合读回再交独立审核。
