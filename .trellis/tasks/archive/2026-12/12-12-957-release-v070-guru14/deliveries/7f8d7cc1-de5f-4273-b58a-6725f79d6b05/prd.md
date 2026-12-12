# .14 可分发源码交付需求

## 1. 整体来源与术语

| 来源 | 章节 | 角色及用途 |
| --- | --- | --- |
| [整体需求](../../prd.md) | R1、AC-1 | 本批 scope_ref 指向公共已接受范围中的源码交付。 |
| [Issue #957](https://github.com/castbox/guru-trellis/issues/957) | 发布目标、版本与来源、发版验收 | 约束版本、四平台检查及本批和后继采用的顺序。 |
| [#956](https://github.com/castbox/guru-trellis/pull/956) | 默认安装与升级 | 确认现有 Antigravity 平台支持和目标仓安装投影。 |

本批的可分发源码包括 canonical 扩展清单、公开安装文档和私有发版 Skill 的正文与发现副本。

## 2. 整体与本批目标、非目标

本批交付 `0.7.0-guru.14` 的分发源和对应文档，更新正式发版合同的检查。整体狗粮采用、准备归档和冻结发布由后继阶段执行。本批不修改 Trellis Fork、CLI 版本或其锁。

## 3. 本批起点、前序结果、依赖与剩余责任

这是第一批交付，尚无前序交付。起点是 `main` 的 `95409731`。已有安装器支持 Antigravity 并保留其他平台。只有本批合入后，后继交付才可使用本批已交付的干净源码执行 `source_locked` 采用。整体完成还要求后继交付与归档。

## 4. 本批调用方、场景与流程

- D1-S1：发版维护者更新 canonical 版本和安装说明后，从当前源码执行临时安装，看到 Antigravity、Claude、Codex、Cursor 的受管投影。
- D1-S2：发版检查者从任一私有发现入口加载合同，看到相同的四平台检查和保留的 Codex 定向检查。正式安装命令仅在对应版本正式发布后使用。

## 5. 完整行为、条件与约束

- D1-R1：canonical manifest 的扩展版本为 `0.7.0-guru.14`。README 和 workflow/preset 安装文档引用同一版本或 tag。已发布的旧版本说明保留原历史语义。
- D1-R2：私有合同要求四平台投影、归属、重复应用和 #957 的候选默认新装与真实前驱升级。Codex 定向检查继续适用。核对公共同步 Skill 用 `.agents/skills`，Antigravity 用 `.agent/skills`。
- D1-R3：私有合同与其已有发现副本按字节一致。仅更新此 Skill 自身。不得把 private Skill 纳入公共 registry、preset 或业务仓安装。
- D1-R4：准备 PR 引用 `Refs #957`。本批验证本批源码，正式发版验收对最终冻结候选重跑。

## 6. 本批验收、验证方式与未决项

- D1-AC1：读取 canonical manifest 和相关文档。扩展和正式安装示例分别指向 `.14` revision 和 tag，CLI 和 Fork lock 保持已确认值。
- D1-AC2：以本批源码执行源包与声明平台投影验证、临时默认安装和重复应用。验证四平台内容归属、执行权限和预期安装结果。
- D1-AC3：检查私有正文和发现副本、保留的 Codex 定向检查、候选四平台检查与 #957 要求。发布进度和未执行的正式候选验证不写入本批通过结论。

没有需要用户选择的事项。后继采用的来源身份由实际合入结果建立。

## 7. Canonical 引用与本轮差额

- [公开安装文档规范](../../../../spec/docs/public-docs.md) 约束 README 的版本与安装入口。本批更新当前版本引用。
- [安装器规范](../../../../spec/preset/installer.md) 约束安装职责和安装证明。本批复用现有安装器与平台机制。
- [私有发版合同](../../../../../.agents/skills/release-guru-trellis-version/references/contract.md) 约束准备与发布顺序。本批补齐实际平台覆盖。
