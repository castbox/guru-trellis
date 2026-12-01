# 准备 Guru Trellis v0.7.0-guru.13 发布

## 1. 来源与术语

| 来源 | 角色 | 用途 |
| --- | --- | --- |
| [#937](https://github.com/castbox/guru-trellis/issues/937) 的发布目标与准备验收第 1–4 项 | 直接需求 | 定义目标版本、两阶段顺序、准备范围和关闭条件。 |
| [仓库发布合同](../../../.agents/skills/release-guru-trellis-version/references/contract.md) 的 Stage 1 与 Stage 2 | 约定流程 | 定义完整源码交付、实际采用、归档和正式发布的责任。 |
| [v0.7.0-guru.12](https://github.com/castbox/guru-trellis/releases/tag/v0.7.0-guru.12) 与两个已合并变更 [#929](https://github.com/castbox/guru-trellis/issues/929)、[#932](https://github.com/castbox/guru-trellis/issues/932) | 历史事实与发布范围参考 | 正式范围以此前驱到被冻结候选的完整差异为准。 |

canonical 扩展版本由 `trellis/guru-team-extension.json` 定义。仓库自用安装的实际版本与来源由 `.trellis/guru-team/extension.json` 记录。CLI 版本由 Fork source lock 和 `.trellis/.version` 分别约束与记录。

## 2. 背景与问题

准备基线是远端 `main` 的 `f02d1338e23d5c87b71eb3245a8288d685da211e`。该树已包含独立审查启动与恢复改进，以及 Issue DAG 的 Task 创建接续修复。canonical 和仓库安装版本仍为 `0.7.0-guru.12`。需将这些改动纳入 `.13` 的可分发源码，并让仓库自用工具实际采用同一版本。

## 3. 目标与非目标

准备 Task 交付完整的 `0.7.0-guru.13` 源码和匹配的仓库受管安装。先交付源码，后采用并交付实际安装。全部准备 Delivery 合并后完成 Task 审核、引用式处置与归档。正式候选冻结、annotated tag、tag 冒烟、GitHub Release、本机安装验收和关闭 Issue 由后续发布阶段负责。保持 Issue 为 `reference_only`；准备 PR 使用 `Refs #937`。

## 4. 真实调用方、场景与流程

- S1：维护者以固定 `main` 树开始准备。源码 Delivery 更新版本生产者、直接消费者和公开安装说明，验证后合并到 `main`。安装者可用该已交付树作为完整、可验证的来源。
- S2：在 S1 已交付后，仓库维护者通过 `guru-upgrade-tools` 从该干净来源实际采用受管安装。安装结果经核验、审核和合并后，准备 Task 可进入 Completion 与归档。
- S3：发布负责人在归档合并后冻结新候选。候选验证通过后执行 tag、冒烟、Release 和指定本地 checkout 的核验。只有远端发布和本地验收都成立时才关闭 #937。

## 5. 行为要求

- R1：更新 canonical 扩展版本、受影响的升级输出合同和公开安装说明。正式安装示例以目标正式 Release 已存在为条件，记录 `.12` 为前驱。保持同一所选 Guru ref 供应 workflow 与 preset。
- R2：R1 实际合并后，从有真实 Git 来源和完整内容的干净树执行 `source_locked`。输出与受管 Skill、运行时、schema、平台投影、workflow 及版本记录一致。保留 Task、archive、workspace、session 与用户配置。
- R3：准备 Delivery 和归档遵循标准工作流各自的审核与交付条件。正式发布使用包含终态归档的最新远端 `main` commit/tree。

## 6. 约束与依赖

继续使用 `0.7.0-castbox.6` 及 Fork 提交 `e3793251fad8bd261d0c370d408c7675b9f6a140`。Git 来源、CLI 和 Guru 版本分别验证。实际采用只有在源码合并且干净匹配后开始。安装或候选验证发现不一致时返回对应步骤修复，保留历史记录。

## 7. 可观察验收与验证方式

- AC01：以源码 Delivery 的实际完整树为输入。manifest、升级输出和安装说明均标识 `.13`，source lock 与 CLI 仍匹配。验证源码、声明平台投影与定向安装，再通过标准 PR 交付到 `main`。
- AC02：以 AC01 的已交付树为来源运行 `guru-upgrade-tools`。目标显式读回 `.13`、真实来源、CLI、受管内容及原生入口，保留现有 Task 和会话数据。安装 Delivery 的结果可从 `main` 核对。
- AC03：Completion 与归档从实际交付结果核实 AC01 和 AC02；准备归档合并后保留 #937 为 OPEN，交给发布流程执行正式验收与关闭。

## 8. 实际未决项

准备范围没有待决定的需求。正式候选 SHA、运行结果与本地验收仍以发布阶段的实际观察为准。
