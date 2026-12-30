# Guru Trellis v0.7.0-guru.19 发布准备整体需求

## 1. 来源与术语

| 标识 | 来源与条款 | 角色与用途 |
| --- | --- | --- |
| I | [#1070](https://github.com/castbox/guru-trellis/issues/1070)「发布目标与版本来源」「交付与验收」 | 唯一直接需求。第 1 项规定准备任务，第 2、3 项由归档后的发布流程负责 |
| R | [.agents/skills/release-guru-trellis-version/references/contract.md](../../../.agents/skills/release-guru-trellis-version/references/contract.md) 的 Two-Stage Lifecycle | 约定设计，规定源码交付、实际采用与正式发布的次序 |
| F | [Fork PR #83](https://github.com/castbox/Trellis/pull/83) 和 [构建 52551418468](https://github.com/castbox/Trellis/actions/runs/52551418468) | 已合入的外部依赖，提供来源锁依据（已随 PR #1068 同步至 canonical source lock） |

D1 指可分发源码，D2 指本仓实际采用。两者均以 `main` 为交付目标。

## 2. 背景与问题

前驱 `v0.7.0-guru.18` 对应 `0539aa043d7f6f4750edbd6bc9da87f1f5082549`。其后本仓纳入 [#1067](https://github.com/castbox/guru-trellis/issues/1067) / [PR #1068](https://github.com/castbox/guru-trellis/pull/1068) 的任务创建单次完整身份查重与多工作树开销收敛，配套上游 [castbox/Trellis#82](https://github.com/castbox/Trellis/issues/82) / [PR #83](https://github.com/castbox/Trellis/pull/83)，且 canonical `trellis/presets/guru-team/source/trellis-source.json` 已同步锁定至 `93f0a8492147d572af65e51057be86bf29e51426`。当前扩展清单、升级目标常量与 schema/示例、三份公开 README 仍指向 `0.7.0-guru.18`，本仓 `.trellis/guru-team/` 仍为 `0.7.0-guru.18` 且带脏源记录 `446e5994`，需要按两阶段合同完成准备与本仓采用。

## 3. 目标与非目标

本任务交付可安装的 `0.7.0-guru.19` 分发源码（D1），并使本仓受管工具通过 `source_locked` 实际采用对应源码与 Fork（D2）。两批均交付后才能审核整体完成。保持 CLI 版本 `0.7.0-castbox.6`、22 平台 pinned inventory、默认四平台选择与 canonical Fork 来源锁 `93f0a849` 不变；不改 Fork 源码，不迁移历史归档任务。正式候选冻结、标签、冒烟、GitHub Release、选定本地工作区收敛核验及关单由 I 第 2、3 项另行验收。

## 4. 真实调用方、场景与流程

- S1 安装者从完整分发源构建锁定的 `93f0a849` Fork，在干净项目安装默认四平台。安装结果应显示目标扩展 `0.7.0-guru.19`、正确来源锁与可用入口。源码未交付时只能做临时验证。
- S2 D1 合入 `main` 后，维护者从干净合入源码运行 `guru-upgrade-tools`（`dependency_mode=source_locked`），在保留任务、归档、会话及用户配置的同时取得本仓安装结果。升级中断由原工具按同一操作恢复，不能凭临时安装结果结束任务。

## 5. 行为要求

### R1 可分发源码（D1）

按 I 第 1 项同步更新：
- `trellis/guru-team-extension.json` 的 `version` 为 `0.7.0-guru.19`；
- `guru-upgrade-installation` 目标版本常量（`runtime/owner.py`）、公开输出 schema（`schemas/public-upgraded-output.schema.json`）、两处 stop consumer schema（`trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json` 与 `trellis/skills/guru-team/packages/guru-upgrade-installation/consumers/stop/production/upgrade-installation-upgraded.schema.json`）及示例（`examples/public-upgraded-output.json`）为 `0.7.0-guru.19`；
- 三份公开 README（`README.md`、`trellis/presets/guru-team/README.md`、`trellis/workflows/guru-team/README.md`）更新维护目标、版本说明与 `.19` 正式 Release 执行条件；
- 保持 canonical `trellis/presets/guru-team/source/trellis-source.json` 锁定 `93f0a8492147d572af65e51057be86bf29e51426` 与 CLI `0.7.0-castbox.6`。
- D1 不修改本仓 `.trellis/guru-team/` 等已安装副本。

### R2 本仓 `source_locked` 采用（D2）

仅在 D1 交付合入 `main` 后，从干净已合入提交及匹配构建的 `93f0a849` Fork 加载 `guru-upgrade-tools`（`dependency_mode=source_locked`），同步本仓 `.trellis/guru-team/`（含 `extension.json` 收敛至 `0.7.0-guru.19` 与干净 `source_locked` 来源记录、`trellis-source.json` 与受管包）、四默认平台投影、原生 `.trellis/scripts/common/` 模板脚本与 `.trellis/.template-hashes.json`。保留 `.trellis/.version`（`0.7.0-castbox.6`）、任务、历史归档、工作日志、会话与用户配置。不得手改安装副本或用普通重装绕过历史保护。

### R3 交付与约束边界

每批分别完成工程检查、独立审查与交付。准备 Task 采用 `reference_only`（Closure 返回 `no_mutation`），准备与 Finish 归档 PR 均只使用 `Refs #1070`，不关闭 #1070。任一必要验证失败、跳过或身份不符均停止依赖动作，修复后重验。禁止创建 task-local `release-notes*.md`、PR/Release 正文交接文件、动态 `implement.md` 勾选表、发布状态提交或发布账本。

## 6. 约束与依赖

F 的 commit 为 `93f0a8492147d572af65e51057be86bf29e51426`，双亲依次为 `5bac960a719cb1fbe2c3087ca55b7ffc41d45f35` 和 `3b5d6d7baaa17588076da1f966c2ca5db68f6016`，tree 为 `91e7eb96fe7beaeb154f5da971122ec8642fcf06`，CI run 为 `52551418468`。保留 `pnpm@10.32.1` 声明及 CLI `0.7.0-castbox.6`。缺少匹配构建时不能判定安装可用。

## 7. 可观察验收与验证方式

- AC1（S1、R1、R3）：以 F 匹配构建及 D1 源码运行升级合同单测、源包与四平台源码投影检查、上游归属检查、干净临时仓四平台安装校验与文档检查。Antigravity、Claude、Codex、Cursor 的受管投影、执行权限及版本来源与分发源一致，无未解冲突。PR 的三平台 `Targeted native CI`（Linux、macOS、Windows）均须通过。
- AC2（S2、R2、R3）：对照 D1 实际合入提交与升级前后内容，验证本仓安装清单（`0.7.0-guru.19` 与干净 `source_locked` 来源记录）、来源锁（`93f0a849`）、原生入口与模板哈希、四平台投影与权限、漂移检查及保留项完整性。回读两批合入结果及 `Refs #1070` 语义。
- 归档合入后才可按 I 第 2、3 项从最新 `origin/main` 冻结候选，此前的验证不替代阶段二全差异审查、安装升级验证、敏感信息与残留检查、标签冒烟或本地工作区收敛核验。

## 8. 实际未决项

准备范围无未决选择。D2 的输入提交由 D1 实际合入 `main` 的结果确定；正式候选发布与关单仍由 #1070 阶段二与收敛门禁负责。
