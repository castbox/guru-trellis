# D1 可分发源码需求

## 1. 整体来源与术语

本批规划位于 deliveries/46dacc08-f149-4bc4-b815-2b8cab0cb40a，scope_ref 选取 accepted_scope 的 R1、R3、AC1。

| 来源 | 角色与用途 |
| --- | --- |
| [整体需求](../../prd.md) 第 4–7 节 | 本批 S1 和准备阶段边界 |
| [#1063](https://github.com/castbox/guru-trellis/issues/1063) 发布目标与版本来源、交付与验收第 1 项 | 版本映射、来源锁及分批要求 |
| .agents/skills/release-guru-trellis-version/references/contract.md 的 Complete Source Before Actual Adoption | 约定先交付源码，后正式采用 |

## 2. 整体与本批目标、非目标

整体交付源码和本仓安装。本批让安装者能用匹配的 Fork 安装扩展 0.7.0-guru.18，升级调用者能消费对应版本的结果。不修改已安装副本、历史任务、Fork 源码、平台清单或 CLI 版本，不打标签、不发布、不关单。

## 3. 本批起点、前序结果、依赖与剩余责任

首次交付，无前序。main 的清单和升级目标为 .17，锁定 313ff7a0。#1053、#1057、#1056 的变更已在源码中。依赖整体需求第 6 节的 Fork 构建。合入后，D2 以干净合入源运行 source_locked 并验证 R2、AC2 和共同的 R3。两批交付后才可审核准备任务完成。

## 4. 本批调用方、场景与流程

- S1a 维护者读取清单与来源锁，构建匹配 CLI/Core，在干净仓初始化四默认平台并应用 preset。检查安装清单、入口、受管内容和来源。构建或安装无法验证时停止交付。
- S1b 升级调用方使用同一份完整源码。原升级流程成功后，公开 upgraded 输出和 stop 消费方须一致识别目标版本。已在目标或更高版本时仍按原前置条件处理，不能把更高版本降级。
- S1c 读者在正式 Release 出现前使用已发布版本，目标标签只在正式发布后用于固定安装。

## 5. 完整行为、条件与约束

R1 要求清单、目标常量、输出 schema、包内与共享 stop schema、示例和三份 README 同步到 .18。锁按整体需求第 6 节记录双亲、tree、提交和 CI 52283723887，保留 0.7.0-castbox.6、pnpm@10.32.1 与 22 平台清单。R3 要求独立审查、仅引用 #1063，必要检查失败、跳过或身份不符时停止后续动作。约定设计处置见本批 design.md 第 3 节。

## 6. 本批验收、验证方式与未决项

AC1a 以新锁构建并验证上游归属、源包和三个发现根，干净临时仓中的 Antigravity、Claude、Codex、Cursor 应具备可用投影、正确权限、来源和版本，无未解副本。AC1b 以升级包的实际入口、输出和消费校验检查 S1b，核对 S1c 的三处公开说明。AC1c 合并前读取 PR 对应 Linux、macOS、Windows 的 Targeted native CI 成功结果。临时仓不证明本仓采用。无未决产品选择。

## 7. Canonical 引用与本轮差额

docs/requirements/current/native-compatibility.md 的 R734-05、docs/design/current/native-compatibility.md 的 D734-05 和 docs/test/current/native-compatibility.md 的 T734-05 记录前驱采用。本次按 #1063 更新来源，继续区分源码、构建和安装，保留前驱观察。docs/architecture/04-integrations/distribution.md 的 ARCH-INT-060、063 规定来源锁和安装职责，仍由原 owner 分别维护。
