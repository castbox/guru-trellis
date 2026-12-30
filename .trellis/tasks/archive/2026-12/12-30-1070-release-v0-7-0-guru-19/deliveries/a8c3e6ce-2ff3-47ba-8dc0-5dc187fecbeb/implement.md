# D2 本仓 `source_locked` 工具采用实施与验证计划

## 1. 输入与引用

依整体 `prd.md` 第 5–7 节（`R2`、`R3`、`AC2`）、本批 `prd.md`、`design.md` 与 `trellis/skills/guru-team/packages/guru-upgrade-tools/references/contract.md` 执行。前序 D1 已合入 `main`（`537f64969523e6e584d3a2c2ef4d7e602c3fef28`，PR #1071）。

## 2. 有依赖顺序的步骤与文件责任

1. 在临时目录创建指向 `537f64969523e6e584d3a2c2ef4d7e602c3fef28` 的干净只读源检出（detached worktree），核验其 `HEAD` 与干净状态及匹配构建的 `/Users/wumengye/Documents/GoProjects/Trellis`（`93f0a8492147d572af65e51057be86bf29e51426`）。
2. 从该干净源运行 `guru-upgrade-tools` 的 `scripts/preview.sh`、`scripts/prepare.sh` 与 `scripts/invoke.sh`（`dependency_mode=source_locked`），将目标工作树 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/1070-release-v0-7-0-guru-19` 升级至 `0.7.0-guru.19`，随后清理临时源检出。
3. 执行 V1 安装与保留项验证，确认无知识文档更新缺口后经 `guru-create-task-commit` 提交，交独立 `guru-review-branch` 完整审查，再经 Publication 创建 `Refs #1070` PR、核验三平台 `Targeted native CI` 通过并合入 `main`。

## 3. 验证入口、输入与预期观察

- V1（`AC2`）：核对 `.trellis/guru-team/extension.json`（`version=0.7.0-guru.19`、`source.commit=537f64969523e6e584d3a2c2ef4d7e602c3fef28`、`source.tree_state=clean`）、`.trellis/guru-team/trellis-source.json`（`commit=93f0a8492147d572af65e51057be86bf29e51426`）与 `.trellis/.version`（`0.7.0-castbox.6`）；执行 `.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json`、`trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .` 与 `git diff --check`，确认无 `.new`/`.bak`/字节码残留，且保留项完整无损。
- V2（`AC2`）：建 PR 后通过 `gh pr checks` 确认 `Targeted native CI` 在 `ubuntu-24.04`、`macos-15`、`windows-2025` 全部成功。

## 4. 停止条件与适用回退点

`guru-upgrade-tools` 返回阻断或恢复要求、必要检查失败或身份不匹配时立即停止并走原恢复合同，不手工编辑安装副本。

## 5. Delivery Policy（唯一）

`staged`。当前为 D2（准备任务最终业务切片）。本批通过 `source_locked` 采用、本地验证、独立 `guru-review-branch`、PR 三系统 CI 并合入 `main` 后，整体准备任务进入 Completion、`reference_only` Closure（`no_mutation`）、Finish 归档与清理；正式发版由 `#1070` 阶段二承接。

## 6. Docs SSOT Plan（唯一）

`no_docs_update_needed` 适用于共享 RDT 与 Architecture 基线。本批仅同步本仓受管工具副本与模板哈希，不改变架构或规范权威。
