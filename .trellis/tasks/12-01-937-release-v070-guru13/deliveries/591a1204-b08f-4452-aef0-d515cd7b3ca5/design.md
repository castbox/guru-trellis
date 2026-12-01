# D1 完整发布源码设计

## 1. 目标与内容基线

交付 D1-R1 至 D1-R3。开发基线 B 与规划 H0 均为 Readiness 固定的 `f02d1338e23d5c87b71eb3245a8288d685da211e`，PR 目标为 `castbox/guru-trellis:main`。提交后的 Review 固定本批完整 B..H。Architecture 候选评估认为版本和分发职责沿用现有基线。

## 2. 当前边界与目标差额

首个 Delivery 无前序。当前 manifest、升级发布结果和安装说明指向 `.12`。本批同步这些完整来源至 `.13`。Installed runtime 与平台发现副本由正式采用 Delivery 经原工具维护入口更新。临时安装在本批验证这套源码的真实投影。

## 3. 来源设计处置

| 来源 | 原承诺 | 处置 | 落点与影响 |
| --- | --- | --- | --- |
| #937 准备与验收 1 | `.13` 使用已锁 Fork 与 CLI | retain | 第4、5节保持两个版本轴，现有锁和构建继续适用。 |
| 发布合同 Stage 1 / Complete Source Before Actual Adoption | 独立完整源码先交付 | retain | 第6、7节划定源码提交和实际采用交接。 |
| #937 准备与验收 1–4 | 准备 PR 引用 Issue，正式候选另行验证 | retain | 第6、8节从源码证据到最终候选保持独立边界。 |

## 4. 模块、职责与设计取舍

`trellis/guru-team-extension.json` 继续为 canonical 版本。升级 Skill 的 `runtime/owner.py` 维护被支持的目标，`runtime/delivery_upgrade.py` 复用该版本字段。同步包级公开输出 schema、示例和两处现有 workflow 停止消费者 schema。三份 README 分别维护用户入口、preset 安装和 workflow 使用说明。通过已有可分发来源和 installer 验证以上变更，维持现有版本机制。

## 5. 接口与数据

已有 `upgraded.installed_version` 的目标值变为 `0.7.0-guru.13`，生产者、输出校验和消费者一致。保留 schema 结构、升级边界与恢复方式。CLI 继续按 source lock 构建和解析 `0.7.0-castbox.6`。公开安装前检查目标为已正式发布的 Release，按同一 ref 选择 workflow 和 preset。

## 6. 正常与失败流程

先同步源码和版本文档，再运行合约与安装验证。验证通过后经正式 TaskCommit、独立 Review、Publication 和 Merge，保留 `Refs #937`。安装或版本验证失败时退回本批修订。后继 Delivery 从已交付的干净源码执行实际采用，完成后由原 Closure 和 Finish 处理准备归档。

## 7. 恢复、兼容、迁移与集成

上游 source lock 及工作流入口字节保持原身份。现有正式 `.12` 来源继续由其 tag 提供。升级目标常量与现有消费者一起前进。D1 候选的临时项目验证不改历史 Task 和本机主 checkout。D2 在实际采用前独立检查其输入版本、所有权、来源和保留条件。

## 8. 验证设计

用已有 migration contract suite 检查实际 upgraded 生产者和现有接收合同。运行源码及声明平台 package 验证、ownership 和 diff 检查。在候选索引及 workflow 与固定基线字节一致时，以该固定 SHA 取 marketplace，由 verifier 从实际候选运行 Codex clean/init、update/reapply、native load 和 session 检查。该验证证明候选源码的可分发性。D2 和 Stage 2 核对各自的实际目标。

## 9. Canonical 引用与未决项

沿用当前 native compatibility 的 R630-05、D630-05、T630-06/07 及 Architecture ARCH-INT-001、008、009、014、015。公开说明按 `.trellis/spec/docs/public-docs.md` 更新。本批未引入架构机制、职责或 RDT 行为变化。无待定范围。
