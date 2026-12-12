# Antigravity 默认安装与已有仓补装

`ADR-ANTIGRAVITY-DEFAULT-PLATFORM`。状态为 `integrated_pending_review`。归属 Task
`antigravity-default-platform` generation 0 和 Delivery `9e0af830-2d81-493b-93bf-3fe8fce74de3`。
原 Architecture 维护 owner 负责本决定。提交后的独立 Review 核对实际整合结果。原议案见
[Task 候选 ADR](../contributions/antigravity-default-platform-adr.md)。

## 决定

Guru 新仓默认安装和本仓 dogfood 采用 Antigravity、Claude、Codex、Cursor。显式新装继续按指定
平台安装。已有仓升级保留原有平台。当前升级未明确排除 Antigravity 时，维护 owner 将其加入目标选择。

Trellis 继续写原生模板和模板哈希。Guru 继续按目标选择写自己的受管投影。目标尚未纳管
Antigravity 时，原维护 owner 先核对已装版本、实际 Fork 来源和补装能力。若缺少匹配且具备
该能力的构建，先通过原维护入口收敛版本或 schema。用匹配构建执行
`trellis init --add-platforms --antigravity -y`，核对官方登记和模板后，再预览新的 Guru
维护计划。已纳管时沿原入口刷新。各次操作根据执行前的真实状态准备，由原 owner 处理冲突和恢复。

## 依据与后续调整

固定 Fork 提交 `3afb4c160054f7363ea24628c493c883f40a1f97` 包含
[会话续接](https://github.com/castbox/Trellis/pull/70)、
[独立平台补装](https://github.com/castbox/Trellis/pull/71)及
[补装哈希修复](https://github.com/castbox/Trellis/pull/72)。
该提交的[主分支 CI](https://github.com/castbox/Trellis/actions/runs/48969324135)已通过。
旧的重复 init 在已有空 Task 目录时会进入初始化恢复，可能创建 bootstrap Task 并改变已有
平台登记。修复后的独立补装保留原有 Trellis 模板哈希基线，仅为本次实际写入且符合纳管规则的
文件更新哈希记录。随后，原 Guru 计划读取已纳管的平台状态。

补装多一次预览和读回。需要版本收敛的仓库先完成原维护事务，再从新的安装状态继续。
各操作保留自身恢复所需的原始状态。Trellis 公共维护 API 可以在同一事务内新增平台并维护
其模板时，由原 Architecture owner 重新评估这两个步骤是否需要合并。
