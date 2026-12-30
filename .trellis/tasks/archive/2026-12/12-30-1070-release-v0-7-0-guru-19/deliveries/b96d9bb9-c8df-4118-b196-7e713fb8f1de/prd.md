# D1 可分发源码需求

## 1. 整体来源与术语

本批规划位于 `deliveries/b96d9bb9-c8df-4118-b196-7e713fb8f1de`，`scope_ref` 选取 `accepted_scope` 的 `R1`、`R3`、`AC1`。

| 来源 | 角色与用途 |
| --- | --- |
| [整体需求](../../prd.md) 第 4–7 节 | 本批 S1 和准备阶段边界 |
| [#1070](https://github.com/castbox/guru-trellis/issues/1070)「发布目标与版本来源」「交付与验收」第 1 项 | 版本映射、来源锁及分批要求 |
| `.agents/skills/release-guru-trellis-version/references/contract.md` 的 Complete Source Before Actual Adoption | 约定先交付源码，后正式采用 |

## 2. 整体与本批目标、非目标

整体交付可分发源码（D1）与本仓 `source_locked` 采用（D2）。本批让安装者能用锁定的 `93f0a849` Fork 安装扩展 `0.7.0-guru.19`，升级调用方能消费对应版本的结果。不修改本仓已安装副本、历史归档任务、Fork 源码、22 平台 pinned inventory 或 CLI 版本（`0.7.0-castbox.6`），不打标签、不发布 Release、不关闭 #1070。

## 3. 本批起点、前序结果、依赖与剩余责任

首次交付，无前序 Delivery。当前 `main`（`7a4a83ef4c709f97d37c2b0c07fea9eda45d316c`）的扩展清单与升级目标仍为 `0.7.0-guru.18`；`#1067` / PR `#1068` 的变更及 canonical `trellis/presets/guru-team/source/trellis-source.json`（锁定 `93f0a8492147d572af65e51057be86bf29e51426`）已在源码中。依赖整体需求第 6 节的匹配 Fork 构建。D1 合入 `main` 后，D2 从干净合入提交运行 `guru-upgrade-tools`（`source_locked`）并验证 R2、AC2 与共同的 R3。两批均交付后才可审核整体准备任务完成。

## 4. 本批调用方、场景与流程

- S1a 安装者读取清单与来源锁，使用匹配的 `93f0a849` Fork CLI/Core，在干净项目初始化默认四平台并应用 preset，核对安装清单、入口、受管内容与来源。构建或安装无法验证时停止交付。
- S1b 升级调用方使用同一份完整源码。原升级流程成功后，公开 `upgraded` 输出和两处 stop consumer schema 与示例须一致识别 `0.7.0-guru.19`。已在目标或更高版本时仍按原前置条件处理，不降级更高版本。
- S1c 读者在正式 Release 出现前使用已发布版本，`v0.7.0-guru.19` 仅在对应的非 draft、非 prerelease Release 存在时用于固定安装。

## 5. 完整行为、条件与约束

R1 要求同步 `trellis/guru-team-extension.json`、`guru-upgrade-installation` 的 `TARGET_GURU` 常量、公开输出 schema、包内与共享 stop consumer schema、示例和三份公开 README（`README.md`、`trellis/presets/guru-team/README.md`、`trellis/workflows/guru-team/README.md`）至 `0.7.0-guru.19`；保持 canonical `trellis-source.json` 锁定 `93f0a8492147d572af65e51057be86bf29e51426`、CLI `0.7.0-castbox.6`、`pnpm@10.32.1` 与 22 平台清单。R3 要求独立审查、仅使用 `Refs #1070`，必要检查失败、跳过或身份不符时停止后续动作。约定设计处置见本批 `design.md` 第 3 节。

## 6. 本批验收、验证方式与未决项

- AC1a：以匹配 `93f0a849` Fork 构建运行来源验证、上游归属、源包校验及 `.agents/skills` / `.claude/skills` / `.cursor/skills` 三个发现根投影检查；在干净临时仓安装默认四平台（Antigravity、Claude、Codex、Cursor），核对清单、来源锁、入口、权限及无未解 sidecar 或残留。
- AC1b：执行升级包 `tests/test_contract.py` 升级合同与回归测试，校验示例通过三处 schema，检查三份 README 的版本条件、有效链接与 shell 语法，并运行 `git diff --check`。
- AC1c：建 PR 后核对 `Targeted native CI` 在 `ubuntu-24.04`、`macos-15`、`windows-2025` 全部成功。临时仓不证明本仓采用。无未决产品选择。

## 7. Canonical 引用与本轮差额

`docs/requirements/current/native-compatibility.md`、`docs/design/current/native-compatibility.md`、`docs/test/current/native-compatibility.md` 与 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-014`、`ARCH-INT-015`、`ARCH-INT-060`、`ARCH-INT-063`）规定来源锁单写、分批交付与安装职责。本批仅更新发布目标版本号与对应公开说明，不改变既有架构边界或权威文档职责。
