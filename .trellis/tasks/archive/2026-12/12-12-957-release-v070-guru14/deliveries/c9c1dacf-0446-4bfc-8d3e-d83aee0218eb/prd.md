# .14 狗粮采用需求

## 1. 整体来源与术语

[整体需求](../../prd.md) R2 和 AC-2 定义采用责任。[Issue #957](https://github.com/castbox/guru-trellis/issues/957) 规定正式源码来源和发版顺序。

## 2. 整体与本批目标、非目标

在当前 Task checkout 采用 .14，验证可运行的 Trellis 和 Guru 管理内容。本批完成后由原 Finish 归档，正式发布由发版阶段执行。

## 3. 本批起点、依赖与剩余责任

[PR #958](https://github.com/castbox/guru-trellis/pull/958) 已交付分发源码。[PR #959](https://github.com/castbox/guru-trellis/pull/959) 已修复 .14 版本配对。采用消费干净的 main `59444bb4daa693645a48440fc21747b01cdda397` 和锁定 Fork `3afb4c160054f7363ea24628c493c883f40a1f97`。

## 4. 调用方与流程

发版维护者通过原 `guru-upgrade-tools` 预览、准备并执行当前 checkout 的一次 source_locked 操作。随后从实际目标验证版本、来源、平台和保留结果。

## 5. 行为与约束

保留 Task、配置、会话、工作区及其他 checkout。核对四平台、受管文件、权限、来源和 CLI 轴。PR 使用 Refs #957。

## 6. 验收与验证

读回 .14 扩展和同源 CLI，核对目标 resolver、原生入口、source lock、平台、漂移和 sidecar。验证通过后将实际安装差额纳入本批。若安装需要恢复，使用同一操作的原 owner。目前无未决需求。

## 7. Canonical 引用

[分发架构](../../../../../docs/architecture/04-integrations/distribution.md) ARCH-INT-015 和 ARCH-INT-023，及[安装器规范](../../../../spec/preset/installer.md)的工具维护边界。
