# 准备 Guru Trellis v0.7.0-guru.14 发版

## 1. 来源与术语

| 标识 | 来源 | 角色及用途 |
| --- | --- | --- |
| S1 | [Issue #957](https://github.com/castbox/guru-trellis/issues/957)，发布目标、版本与来源、发版验收 | Direct Source。确定版本、准备责任、发布验收与关闭顺序。Task 对 Issue 的关系为 `reference_only`。 |
| S2 | [#956](https://github.com/castbox/guru-trellis/pull/956)，Antigravity 默认安装与升级 | 已合入的行为依据。 |
| S3 | [.13 Release](https://github.com/castbox/guru-trellis/releases/tag/v0.7.0-guru.13) | 正式前驱，用于差异审查和真实升级起点。 |
| S4 | [私有发版合同](../../../.agents/skills/release-guru-trellis-version/references/contract.md)，Two-Stage Lifecycle | 约束准备交付、归档与发布的职责分界。 |

狗粮采用指本仓库通过正式工具升级入口采用新版本的受管安装。

## 2. 背景与问题

准备基线为远端 `main` 的 `95409731`。该提交包含 Antigravity 默认安装与升级，以及设计验收证据、业务样本与批次规则、已开 PR 的返工与发布接续和正式审查固定基线读取修复。扩展版本仍为 `0.7.0-guru.13`。私有发版合同仍以三个平台描述安装与重复应用检查。

## 3. 目标与非目标

准备 Task 交付可分发的 `.14` 源码和说明，随后以已合入的干净来源采用受管安装。两次交付完成后归档。正式发版阶段负责冻结候选、运行发布验收、推送 tag、执行 tag 冒烟、发布 Release、核对主 checkout 并关闭 #957。扩展版本升级保留 Trellis CLI `0.7.0-castbox.6`。

## 4. 真实调用方、场景与流程

- SCE-1：发版维护者准备源码时，按固定基线更新版本、安装说明及私有发版合同。安装程序能以新版本提供默认四平台投影。
- SCE-2：首次准备交付已合入后，本仓维护者从该干净来源运行 `guru-upgrade-tools`。完成时本仓实际受管版本、平台投影和来源记录可核对，现有 Task、配置及会话状态保持可用。
- SCE-3：两次交付和归档都合入后，正式发版维护者冻结最新 `main`。缺少候选验收或 tag 冒烟结果时，停在对应发版步骤。

## 5. 行为要求

- R1：将扩展版本定为 `0.7.0-guru.14`。安装说明采用同版 tag，并保留仅在正式 Release 存在时使用的条件。私有发版 Skill 的检查覆盖 Antigravity、Claude、Codex、Cursor，各发现副本与定义一致。
- R2：先完成源码交付，再以该真实合入来源执行 `source_locked` 狗粮采用和实际安装验证。准备 PR 使用 `Refs #957`。准备 Task 在完成和归档时保留 Issue 开放。
- R3：发版阶段从实际前驱到同一冻结候选审查完整差异。保留 Codex 定向检查。默认新装同时覆盖四个平台。真实 `.13` 升级覆盖活动 Task 和空 Task 目录，核对配置、平台、workflow 和会话保留。补装只新增 Antigravity 原生模板哈希，再次升级能刷新 Trellis 和 Guru 投影。
- R4：发版阶段依序推送 annotated tag、执行固定到该 tag 的冒烟、发布 Release。验证已选主 checkout 采用 `.14` 后关闭 Issue。保留主 checkout 原有本地改动。

## 6. 约束与依赖

前驱 tag 为 `v0.7.0-guru.13`。目标 tag 为 `v0.7.0-guru.14`。CLI 版本保持 `0.7.0-castbox.6`。候选 Fork 锁定 `3afb4c160054f7363ea24628c493c883f40a1f97`。前驱锁定 `e3793251fad8bd261d0c370d408c7675b9f6a140`。各自构建用于对应阶段。准备变更沿公开 marketplace、preset 和私有 Skill 的现有职责执行。

## 7. 可观察验收与验证方式

| 验收 | 对应要求 | 入口与预期结果 |
| --- | --- | --- |
| AC-1 | R1 | 读取 canonical manifest、安装说明及各私有发现副本，验证版本映射和文本一致。用安装入口确认四平台投影。 |
| AC-2 | R2 | 核对两次交付的合入关系和实际采用来源，检验受管安装的版本、投影、锁定身份与保留结果。完成准备归档，检查 #957 仍开放。 |
| AC-3 | R3 | 从干净候选执行正式发版合同与 #957 指定的增量用例。核对完整差异、重复应用、执行权限、敏感信息和残留。 |
| AC-4 | R4 | 从 GitHub 核对指定 tag 的对象、指向和正式 Release 状态。记录该 tag 的冒烟结果和实际主 checkout 安装读回，然后验证 Issue 已关闭。 |

## 8. 实际未决项

本阶段没有未决需求。准备 Task 完成后，实际候选由正式发版阶段从最新 `main` 冻结。
