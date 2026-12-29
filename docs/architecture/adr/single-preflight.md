# ADR-SINGLE-PREFLIGHT · 创建任务时只做一次完整查重

决定适用于 [#1067](https://github.com/castbox/guru-trellis/issues/1067) 的计划与创建入口。它替代 [ARCH-DOM-026、031、033](../03-domains/ownership.md) 的旧创建描述，保留 030、032 的身份和控制态职责。

跨进程写入会再次扫描。计划后可能新增占用，因此计划独立调用 `preflight_task_creation`，正式创建重新进入目标 Fork 的 `task_creation`。缺少匹配 [Trellis #82](https://github.com/castbox/Trellis/issues/82) 的接口时停止并提示升级。

Fork 检查工作树和分支历史。Guru 随后检查资源并获取或采用工作树。回调复核上海日期，调用一次原生 writer 核对目标并写入，再建立分支绑定和资源账本。失败时回调恢复本次任务目录和控制态，获取方清理标记并回滚本次 Git 资源。上下文退出后才绑定会话，绑定失败保留原结果供恢复。

保留一次完整检查和写入前的目标检查，删除 Guru 重复扫描器。用正式入口核对查重次数、目标占用、回滚和恢复。若上游唯一性范围、目标检查或错误定位改变，重新评估适配边界。
