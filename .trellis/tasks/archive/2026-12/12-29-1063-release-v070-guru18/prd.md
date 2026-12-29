# Guru Trellis v0.7.0-guru.18 发布准备整体需求

## 1. 来源与术语

| 标识 | 来源与条款 | 角色与用途 |
| --- | --- | --- |
| I | [#1063](https://github.com/castbox/guru-trellis/issues/1063)「发布目标与版本来源」「交付与验收」 | 唯一直接需求。第 1 项规定准备任务，第 2、3 项由归档后的发布流程负责 |
| R | [.agents/skills/release-guru-trellis-version/references/contract.md](../../../.agents/skills/release-guru-trellis-version/references/contract.md) 的 Two-Stage Lifecycle | 约定设计，规定源码交付、实际采用与正式发布的次序 |
| F | [Fork PR #81](https://github.com/castbox/Trellis/pull/81) 和 [构建 52283723887](https://github.com/castbox/Trellis/actions/runs/52283723887) | 已合入的外部依赖，提供来源锁依据 |

D1 指可分发源码，D2 指本仓实际安装。两者均以 main 为交付目标。

## 2. 背景与问题

前驱 v0.7.0-guru.17 对应 a2e3756b386221e48cac9f9fe52188965b4f3b33。其后本仓纳入 #1053 的隔离提交和归档清理、#1057 的双宿主编排与 #1056 的工作树发现优化。扩展清单和升级输出仍指向 .17，来源锁仍指向 313ff7a0。安装者还需要 Fork #80 的任务子树和 Blob 复用查重能力。

## 3. 目标与非目标

本任务交付可安装的 0.7.0-guru.18，并使本仓受管工具实际采用对应源码和 Fork。两批均交付后才能审核整体完成。保持 CLI 版本、22 平台清单和默认平台选择，不改 Fork 源码，不迁移历史任务。正式候选、标签、冒烟、GitHub Release、本地工作区核验及关单由 I 另行验收。

## 4. 真实调用方、场景与流程

- S1 安装者从完整分发源构建指定 Fork，在干净项目安装默认四平台。安装结果应显示目标扩展、正确来源和可用入口。源码未交付时只能做临时验证。
- S2 D1 合入后，维护者从干净合入源码运行工具升级，在保留任务及会话的同时取得本仓安装结果。升级中断由原工具按同一操作恢复，不能凭临时安装结果结束任务。

## 5. 行为要求

### R1 可分发源码

按 I 第 1 项同步 trellis/guru-team-extension.json、guru-upgrade-installation 目标常量、公开输出 schema、两处 stop 消费 schema 和示例。根、preset 和 workflow 的 README 须区分维护目标与已发布版本，只有非草稿、非预发布的正式 Release 存在时才使用对应标签。更新 trellis/presets/guru-team/source/trellis-source.json 至 F。D1 不改本仓已安装副本。

### R2 本仓采用

仅在 D1 交付后，从合入源加载 guru-upgrade-tools，以 dependency_mode=source_locked 同步 .trellis/guru-team/ 的清单、来源锁与受管内容，四平台投影、原生 .trellis/scripts/common/ 和 .trellis/.template-hashes.json。保留 .trellis/.version、任务、归档、工作日志、会话和用户配置。不得手改安装副本或用普通重装绕过历史保护。

### R3 交付边界

每批分别完成工程检查、独立审查和交付。准备和归档 PR 仅用 Refs #1063，reference_only 对应 Closure 的 no_mutation。任一必要验证失败、跳过或身份不符均停止依赖动作，修复后重验。禁止任务内发布说明、正文交接文件、动态勾选表、状态提交和发布账本。

## 6. 约束与依赖

F 的 commit 为 5bac960a719cb1fbe2c3087ca55b7ffc41d45f35，双亲依次为 313ff7a0f3a3f900d30e417d13d6675225c72c14 和 f6a9af50de5e44b72e1c2173b98e5d8da8955da0，tree 为 da161f29198a4a32878acbcab2f02f4d69c93706。保留 pnpm@10.32.1 声明及 CLI 0.7.0-castbox.6。缺少匹配构建时不能判定安装可用。

## 7. 可观察验收与验证方式

- AC1（S1、R1、R3）以 F 构建及 D1 源码运行源包、升级输出消费、上游归属与干净安装验证。Antigravity、Claude、Codex、Cursor 的受管投影、执行权限及版本来源与分发源一致，无未解冲突。PR 的 Targeted native CI 在 Linux、macOS、Windows 均须成功。
- AC2（S2、R2、R3）对照 D1 交付结果和升级前后实际内容，验证本仓安装清单、锁、原生入口、模板哈希、四平台内容及权限，检查漂移与遗留副本。保留项不因升级而变化。回读两批合入结果及引用语义。
- 归档合入后才可按 I 第 2、3 项从最新 main 冻结候选。此前的验证不替代前驱至候选全差异审查、安装升级、敏感信息与残留检查或标签冒烟。

## 8. 实际未决项

准备范围无未决选择。D2 的输入提交由 D1 实际合入结果确定，正式发布与关单仍由 #1063 负责。
