# D1 分发源码需求

## 1. 整体来源与术语

|来源|角色与用途|
|---|---|
|[整体 PRD](../../prd.md) §4–7|当前目录对应 task.json 中的分发切片，选择 accepted_scope 的 R1、R3、AC1|
|[#1032](https://github.com/castbox/guru-trellis/issues/1032) 发布目标和验收第 1 项|要求，更新扩展版本并保留 CLI 与 Fork|
|.agents/skills/release-guru-trellis-version/references/contract.md Stage 1|设计约束，先交付干净来源|

## 2. 整体与本批目标、非目标

整体交付源码与仓库安装。D1 交付可独立安装的 .16 源，不修改仓库安装、不迁移任务、不发布标签。

## 3. 本批起点、前序结果、依赖与剩余责任

首次交付，无前序。main 仍标识 .15。保持现有锁定构建。D1 合入后，D2 才能从干净来源完成 R2 与 AC2，届时方可判断整体完成。

## 4. 本批调用方、场景与流程

S-A 维护者使用锁定构建在空仓初始化，应用本批预设并重装。安装结果应识别 .16 且四平台入口保持完整。升级调用方应可消费同一目标版本的结果。

## 5. 完整行为、条件与约束

R1 清单、升级运行时、结果约束、示例与安装说明一致。只有正式 Release 可见后才使用对应标签，否则选择已有正式版。R3 保持 CLI 0.7.0-castbox.6、Fork 313ff7a0 和平台选择。出现冲突或版本不匹配时停止交付。设计约束处置见 design.md §3。

## 6. 本批验收、验证方式与未决项

AC1 验证分发包和升级结果消费。对本批源执行临时四平台安装与重装，核对版本、发现根、运行时文件、可执行权限及冲突文件，运行安装校验。临时结果只证明来源能力。无未决需求。

## 7. Canonical 引用与本轮差额

docs/{requirements,design,test}/current/codex-skill-distribution.md 的 R724-01、D724-01、T724-01 约束公共投影和运行时分层。docs/architecture/04-integrations/distribution.md 的 ARCH-INT-015、023 规定交付顺序及默认平台，均保持不变。按 .trellis/spec/docs/public-docs.md 的 Document Responsibilities 更新三份 README 的版本选择。
