# D1 分发来源需求

## 1. 整体来源与术语

|来源|角色及用途|
|---|---|
|[整体需求](../../prd.md) §4–7|task.json 的 accepted_scope，本 planning_root 选择 AC01|
|[#1000](https://github.com/castbox/guru-trellis/issues/1000) 版本和交付边界第 1 项|要求及约定设计，先分发后采用|
|.agents/skills/release-guru-trellis-version/references/contract.md Stage 1|规定实际采用所需的来源条件|

## 2. 整体与本批目标、非目标

整体完成源码与实际安装。本批解决主线仍指向 .14 的问题，交付可独立验证的 .15 分发源，覆盖 R1。保留整体 §3 排除项，不在本批更新本仓安装或发布标签。

## 3. 本批起点、前序结果、依赖与剩余责任

首次交付，无前序。依据 main 的扩展清单与 Fork 锁构建，交付后提供干净的合入来源。D2 仍须履行 R2 和 AC02，双方完成才可归档。

## 4. 本批调用方、场景与流程

S01 安装方取得本批来源和匹配构建后在空仓初始化并应用默认预设。重复应用后四个平台入口仍可使用。升级维护者使用同一来源时，扩展目标与公开结果保持一致。安装失败或有未解决冲突时留在本批修复。

## 5. 完整行为、条件与约束

R1 清单、维护目标、结果约束及公开安装指引共同指向 0.7.0-guru.15 及其 v 前缀标签。CLI 仍为 0.7.0-castbox.6。正式 Release 可见后才可按稳定标签安装。保留旧版示例的历史语义及默认平台集合。约定设计处置见 design.md §3。

## 6. 本批验收、验证方式与未决项

AC01 用锁定构建、匹配工作流和本批预设执行干净安装及重复应用。检查扩展和 CLI、Antigravity、Claude、Codex、Cursor 的实际入口、受管内容、权限、冲突文件及来源与安装校验。验证升级入口能识别当前目标并产出兼容结果。临时仓不证明实际采用或标签发布。没有需求未决项。

## 7. Canonical 引用与本轮差额

docs/{requirements,design,test}/current/codex-skill-distribution.md 的 R724-01、D724-01、T724-01 约束共享根、投影与安装验证，保持原行为。docs/architecture/04-integrations/distribution.md 的 ARCH-INT-015、023 保留分阶段交付与平台职责。.trellis/spec/docs/public-docs.md 的 Document Responsibilities 要求按各 README 分工更新版本入口。
