# D2 本仓实际采用需求

## 1. 整体来源与术语

本批位于 deliveries/ccf3c1c2-99ec-4d8d-ad6f-0154b399d486，scope_ref 选取 accepted_scope 的 R2、R3、AC2。

| 来源 | 角色与用途 |
| --- | --- |
| [整体需求](../../prd.md) 第 4–7 节、[#1063](https://github.com/castbox/guru-trellis/issues/1063) 交付与验收第 1 项 | 本仓实际采用与保留条件 |
| [PR #1064](https://github.com/castbox/guru-trellis/pull/1064) 及 task.json 的 D1 delivery_result | 已合入的完整分发源 |
| trellis/skills/guru-team/packages/guru-upgrade-tools/references/contract.md 的 Forward behavior 和 Deterministic execution and target evidence | 约定的工具升级和目标验证方式 |

## 2. 整体与本批目标、非目标

整体交付版本源码与实际安装。本批使本仓任务工作树采用 0.7.0-guru.18 和对应原生模板，不变更分发源、CLI 版本或平台选择，不转换任务，不处理其他工作树。归档、标签及发布后的主仓核验另行执行。

## 3. 本批起点、前序结果、依赖与剩余责任

D1 的交付结果指向 main 合并提交 42a504c000686f01e64eafe316a5da9f247a86a8。目标安装仍为 .17 和 313ff7a0。依赖干净 D1 来源和整体需求第 6 节的 5bac960a 构建。D2 合入且两批验收齐备后才可审核整体完成。保留 #1063 的后续发布责任。

## 4. 本批调用方、场景与流程

S2 维护者从 D1 源预览任务工作树的实际安装。核对来源与写集后准备一次计划，执行安装，随后从目标自身运行校验与原生入口。若有未完操作，按原来源和恢复引用处理，不能重复准备覆盖原操作。

## 5. 完整行为、条件与约束

R2 使用 source_locked 同步 .trellis/guru-team/ 的升级包、清单与来源锁，检查 Antigravity、Claude、Codex、Cursor 四平台投影，更新原生 common 模板与 .template-hashes.json。CLI 保持 0.7.0-castbox.6。保留任务、归档、会话、工作日志、用户配置、其他工作树与共享运行指针。来源不匹配、冲突未解决或验证缺失时停止，禁止手补受管文件。R3 保持仅引用和独立交付，约定方案处置见 design.md 第 3 节。

## 6. 本批验收、验证方式与未决项

AC2a 从原公开入口取得 tools_upgraded 且 unverified 为空。安装清单指向实际 D1 来源，版本、锁、模板、模式、哈希与四平台投影一致。AC2b 使用目标解释器、installed 检查和原生查询验证工具可用，比较升级前后保留项，无未解副本或漂移。AC2c 核对 D1 与 D2 实际合入结果及仅引用语义。无未决选择。

## 7. Canonical 引用与本轮差额

docs/{requirements,design,test}/current/native-compatibility.md 的 R687-02、D687-02、T687-03 规定工具更新和保留边界。docs/architecture/04-integrations/distribution.md 的 ARCH-INT-014/015 分离构建和采用。仅变更本仓已安装内容，保留前驱观察及职责。
