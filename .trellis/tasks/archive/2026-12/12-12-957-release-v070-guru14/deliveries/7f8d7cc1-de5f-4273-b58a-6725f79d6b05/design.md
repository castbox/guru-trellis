# .14 可分发源码交付设计

## 1. 设计目标、需求承接与内容基线

完成 D1-R1 至 D1-R4。开发基线 B 和 Planning H0 均为 `95409731b48a5778b8e26426c6ef7f9387769ec6`，来自已核对的 `origin/main`。PR 目标为 `castbox/guru-trellis:main`。候选 Architecture 判断为 `no_architecture_impact`。沿现行 ARCH-INT-015 和 ARCH-INT-023 分发源码及选用平台。

## 2. 当前系统、边界与目标差额

当前 canonical 为 `.13`，CLI 已是 `0.7.0-castbox.6`。#956 已扩展平台入口而保留 CLI 版本。首批改动 canonical 版本与文档，并使私有合同检查现有四平台。现有受管安装及其来源由后继采用交付处理。

## 3. 来源设计处置（唯一）

| 来源及原承诺 | 处置 | 落点与理由 |
| --- | --- | --- |
| #957 安装说明、版本映射和 CLI 版本 | retain | 第4、5节。明确正式安装条件和两个版本轴。 |
| #957 四平台检查、Codex 定向检查和实际前驱验收 | retain | 第4、8节。复用现有验证与安装入口。 |
| 私有发版合同 Stage 1 的干净已交付来源 | retain | 第6、7节。实际采用从已合入的源码执行。 |
| ARCH-INT-023 的安装及升级行为 | retain | 第4、8节验证受管投影。保持能力和现有平台选择。 |

## 4. 模块、职责与设计取舍

版本生产者是 `trellis/guru-team-extension.json`。公开安装入口由根 README、preset README、workflow README 分别说明。当前版本及其示例迁移到 `.14`，历史观察保持原版本。说明 #72 提供的补装哈希行为，来源以 lock 为准。

私有合同从 `.agents/skills/release-guru-trellis-version/` 同步到已存在的 Codex、Claude、Cursor 私有发现副本。正式候选检查增加 Antigravity 公共投影 `.agent/skills`，并在完整 reapply 中纳入该平台。使用既有临时安装与工具升级入口覆盖真实前驱路径。避免增加公共 Skill 或新的发版执行脚本。

## 5. 接口与数据

仅更新 canonical 版本值和人类可读合同。preset 仍以现有 manifest 字段、配置和所有权规则生成受管文件。Trellis CLI、Fork 源锁和公共 Schema 保持既有合同。D1 输出是可分发的源码，D2 输入是其真实已合入的干净 Git 来源。

## 6. 状态、顺序、正常与失败流程

按版本和文档更新、私有合同检查与同步、实际临时安装和自检的顺序执行。经独立 Review 和准备 PR 合入，D1 才建立已交付事实。后继读取该事实后进入实际采用。安装检查失败或版本／平台不一致时，停在 D1 处理对应原因。

## 7. 恢复、兼容、迁移与集成

本批无项目数据迁移。公开安装命令继续使用同一 immutable Guru tag 配对 marketplace 和 preset。在对应版本正式发布前，使用实际已发布版本，或明确选用远端可定位候选作试用。真实采用和正式发布验收仍由后继执行。

## 8. 验证设计

- D1-V1：读取 manifest、三处安装文档和现有私有发现副本。比较版本轴、平台验证入口和双方来源、发现副本字节。运行私有合同回归和 source 验证及四平台公共根校验。
- D1-V2：用匹配 Fork 构建，在独立临时仓走 README 的默认安装。D1 的 marketplace 工作流内容与固定远端基线一致，先核对字节，再用固定基线入口及本批 preset。安装后核对 `.14`、四个平台、受管权限、重复应用、installed 验证和 sidecar。该结果只证明 D1 源码。
- D1-V3：保留 Codex 定向验证。最终候选额外验证前驱升级的活动 Task 和空 Task 目录样本，以及 enrollment 哈希与再次升级。读取目标仓的 实际平台和保留结果。

## 9. Canonical 引用、本轮差额与实际未决项

`docs/architecture/04-integrations/distribution.md` 的 ARCH-INT-015、ARCH-INT-023 保持适用。本批不产生 Architecture contribution 或 ADR。公开文档策略按 [public-docs.md](../../../../spec/docs/public-docs.md) 执行。没有实际未决问题。
