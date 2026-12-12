# Antigravity 默认平台候选贡献

Identity `architecture-contribution-antigravity-default-platform`。状态 proposed。归属 Task `antigravity-default-platform` generation 0 和 Delivery `9e0af830-2d81-493b-93bf-3fe8fce74de3`。

固定 before 为 `e265e915a8af578da071ce1bdc5a7ee0bcccf941` 的 Architecture Baseline。候选评估为 `architecture_impact` 与 `target_native`。适用 ARCH-INT-014、ARCH-INT-023、ADR-CODEX-SHARED-SKILLS 和 ADR-027。

拟更新 `docs/architecture/03-domains/ownership.md` 的 ARCH-DOM-020 和 `docs/architecture/04-integrations/distribution.md` 的 ARCH-INT-023。四平台默认选择与实际安装选择继续各有归属。Trellis 管原生模板和哈希。Guru 管受管投影。缺失 Antigravity 时，维护 owner 先核实版本和真实补装能力，再通过官方独立入口纳管并重新预览。已进入既有维护事务的目标沿原恢复规则继续，避免改写其原始观察状态。

本 Delivery 的 [设计](../../../.trellis/tasks/12-12-antigravity-default-platform/deliveries/9e0af830-2d81-493b-93bf-3fe8fce74de3/design.md) 说明已有仓的版本收敛、冲突和保留条件。原 Architecture owner 在实现后整合完整目标并读回。独立提交审查核对实际变更。

## 项目检查

| 关注点 | 本批判断 |
| --- | --- |
| 权威 | 采用固定基线的平台归属、设计宪章和项目变更合同 |
| 边界 | 默认集合归 Guru，原生纳管归 Trellis |
| 实现路径 | 通过 target_native 复用现有两个写入方 |
| 决定 | 独立平台纳管先于冻结维护计划，详见 [候选 ADR](antigravity-default-platform-adr.md) |
| 兼容 | 旧安装缺少 Antigravity 时按本次升级默认补装。新装显式选择照旧 |
| 状态 | 继续使用官方模板哈希、安装清单和现有事务的恢复点 |
| 失败与保留 | 维护前检查未完成事务，补装后重新观察预览输入 |
| 验证 | 分别核对两层投影、用户文件、空 Task 目录和已有会话 |
| 晋升 | 原 Architecture owner 整合共享定义，独立 Review 核对实际提交 |
