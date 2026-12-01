# D2 实施与验证计划

## 1. 输入与引用

读取整体 PRD、本批 PRD、design 第3节、发布合同 Stage 1 和 canonical guru-upgrade-tools 合同。实际交付来源来自 #938 审核提交 `d129f4a49351764f639192f20f05e4db86bb7600`。Fork 使用该来源锁定的 `e3793251fad8bd261d0c370d408c7675b9f6a140`。

## 2. 步骤

1. 通过 canonical `guru-upgrade-tools` 的 `preview.sh` 核查真实目标、原工具和用户修改。按原合同准备选定平台、受管路径、上游工作流和用户内容。
2. 通过原 `prepare.sh` 取得冻结计划。复核工作区、来源和具体目标，使用原 `invoke.sh --plan` 应用同一操作。
3. 验证实际安装版本、来源和保留内容。把受管投影变化与本批正式规划纳入 TaskCommit，再由独立审核和 Publication/Merge 交付。PR 使用 `Refs #937`。

## 3. 验证

- V1：原工具 owner 返回 `tools_upgraded`，扩展为 `0.7.0-guru.13`，`unverified` 为空。
- V2：使用目标 `.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json`、真实 continuation 和运行时校验。以 canonical ownership 和 `check-dogfood-overlay-drift.sh --repo .` 检查文件、平台和模式。
- V3：核对 manifest 的完整来源 SHA、CLI 与锁、配置和 Task/session 保留；检查递归 sidecar 和 `git diff --check`。实际 native 与工具保留依赖原执行结果。

## 4. 停止与恢复

原工具事务未完成时保留原来源和计划，使用同一 recovery ref。若存在不可继续的正常冲突，报告实质原因并返回原工具 owner 处理。正式候选验证在准备归档后从真实 main 重新取证。

## 5. Delivery Policy

`staged`。D1 已交付 AC01。本批交付 AC02 的安装结果。安装交付后，Completion、Closure 和 Finish 承接 AC03。

## 6. Docs SSOT Plan

`no_docs_update_needed`。现有 RDT 和 Architecture 定义覆盖实际安装职责、保留和后续收尾。本批证据来自实际采用和变更后的受管工具输出。
