# D2 本仓 `source_locked` 工具采用需求

## 1. 整体来源与术语

本批规划位于 `deliveries/a8c3e6ce-2ff3-47ba-8dc0-5dc187fecbeb`，`scope_ref` 选取 `accepted_scope` 的 `R2`、`R3`、`AC2`。

| 来源 | 角色与用途 |
| --- | --- |
| [整体需求](../../prd.md) 第 4–7 节 | 本批 S2、R2、R3 与 AC2 验收边界 |
| [#1070](https://github.com/castbox/guru-trellis/issues/1070)「交付与验收」第 1 项 D2 | 本仓 `source_locked` 采用范围与保留项要求 |
| `.agents/skills/release-guru-trellis-version/references/contract.md` 的 Complete Source Before Actual Adoption | 约定从干净已合入 D1 提交运行 `guru-upgrade-tools` |

## 2. 整体与本批目标、非目标

本批从 D1 实际合入 `main` 的干净提交 `537f64969523e6e584d3a2c2ef4d7e602c3fef28`（PR #1071）及匹配构建的 `castbox/Trellis@93f0a8492147d572af65e51057be86bf29e51426` 加载 `guru-upgrade-tools`（`dependency_mode=source_locked`），将本仓 `.trellis/guru-team/`（含 `extension.json` 从 `0.7.0-guru.18` 收敛至 `0.7.0-guru.19` 与干净 `source_locked` 来源记录、`trellis-source.json` 与受管包）、四默认平台投影（Antigravity、Claude、Codex、Cursor）、原生 `.trellis/scripts/common/` 模板脚本与 `.trellis/.template-hashes.json` 同步至最终版本。不修改 `.trellis/.version`（保持 `0.7.0-castbox.6`）、不转换历史归档任务、不修改用户配置与活动会话、不打标签、不发布 Release、不关闭 #1070。

## 3. 本批起点、前序结果、依赖与剩余责任

前序 D1（`b96d9bb9-c8df-4118-b196-7e713fb8f1de`）已通过 PR #1071 合入 `main`（`537f64969523e6e584d3a2c2ef4d7e602c3fef28`，`delivery:537f64969523e6e584d3a2c2ef4d7e602c3fef28`）。本仓当前 `.trellis/guru-team/extension.json` 仍为 `0.7.0-guru.18`（脏源 `446e5994`），尚未采用 D1 合入源码与 `93f0a849` 原生模板。依赖干净检出的 `537f64969523e6e584d3a2c2ef4d7e602c3fef28` 源码及匹配构建的 `93f0a849` Fork。D2 交付后，本准备任务全部业务范围（R1/R2/R3）完成，进入整任务 Completion、`reference_only` Closure（`no_mutation`）、Finish 归档与清理，随后由 #1070 阶段二承接正式发版。

## 4. 本批调用方、场景与流程

- S2 维护者从干净已合入提交 `537f64969523e6e584d3a2c2ef4d7e602c3fef28` 加载 `guru-upgrade-tools`，经 `preview.sh`、`prepare.sh`、`invoke.sh`（`dependency_mode=source_locked`）完成本仓受管工具、四平台投影与原生脚本同步，保持活动任务、历史归档、会话与用户配置不变。

## 5. 完整行为、条件与约束

R2 要求通过原 `guru-upgrade-tools` 完整合同执行 `source_locked` 采用，不得手工编辑受管安装副本或用普通重装绕过历史保护。R3 要求本批独立完成工程验证、本地提交、独立 `guru-review-branch`、PR（仅 `Refs #1070`）及 expected-head 合并。禁止任务内发布说明、正文交接文件、动态勾选表、发布状态提交或发布账本。

## 6. 本批验收、验证方式与未决项

- AC2：核验升级后 `.trellis/guru-team/extension.json` 为 `0.7.0-guru.19` 且 `source` 指向干净已合入提交 `537f64969523e6e584d3a2c2ef4d7e602c3fef28`（`tree_state=clean`），`.trellis/guru-team/trellis-source.json` 指向 `93f0a8492147d572af65e51057be86bf29e51426`，`.trellis/.version` 保持 `0.7.0-castbox.6`；通过 `check-skill-packages.sh --mode installed`、四平台投影与 `check-dogfood-overlay-drift.sh`、原生脚本/哈希与保留项核验，以及 PR 三平台 `Targeted native CI`。无未决产品选择。

## 7. Canonical 引用与本轮差额

沿用 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-014`、`ARCH-INT-015`、`ARCH-INT-060`、`ARCH-INT-063`）与 `guru-upgrade-tools/references/contract.md`。本批仅执行受管工具同步，不改变架构边界或共享 RDT/Architecture 文档职责。
