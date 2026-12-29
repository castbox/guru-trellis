# 单次查重架构提案

proposed，Task 1067-single-preflight 第 0 代，Delivery 6c0f9ca2-4bf2-49e2-84b4-a0e0205d004c。以 0539aa043d7f6f4750edbd6bc9da87f1f5082549 为 before。范围由 [#1067](https://github.com/castbox/guru-trellis/issues/1067) 实施方案和本批 design.md §3–7 限定。

## docs/architecture/03-domains/ownership.md 拟替换单元

- ARCH-DOM-026 表格职责列拟为「C6 组合 reviewed target 与 C2–C5。Fork 独占提议身份查重与原生写入，Guru 建立 TaskId/generation 0 的绑定、资源记录及可选无路径会话。恢复核对原结果。输入准备核基线连续性，Issue 草稿、规划和激活由各自 owner 负责。」
- ARCH-DOM-031 拟为「Guru 在轻量校验后调用目标 Fork。计划独立只读，正式创建在一次上下文中检查提议 TaskId/TaskRef，再核目标资源、获取 checkout 并定向写入。以一次完整查重、无重复写入、失败仅回滚本次资源为验证信号。架构与 RDT 各自串行晋升，发布只消费结果。取舍见 ADR-SINGLE-PREFLIGHT。」
- ARCH-DOM-033 拟为「Guru 拥有 C6 正式输入和恢复。Fork 单写 task.json 与 prd.md。保留 exact_source 和 reference_only，后者不授予关闭权限。follow_up 与 parent 不用于创建。Closure、session、branch、checkout、resource 的职责不变。#490 的 .70 → .71 是历史晋升。」

## ADR-SINGLE-PREFLIGHT 拟写 docs/architecture/adr/single-preflight.md

创建使用目标 Fork 的公共 task_creation。上下文入口检查工作树和分支，单次 writer 仅复核目标。Guru 在上下文内核资源、获取工作树并在回调中核上海日期、调用写入及建立控制态。失败由回调恢复本次目录与控制态，获取方处理标记和本次 Git 资源。退出后才绑定会话，绑定失败可按原结果恢复。只读计划独立调用 preflight_task_creation。

跨进程写入会重扫，跨调用缓存会错用计划后的旧占用。接受一次全量检查和一次定向检查的成本，删除重复扫描器。依赖含 Trellis #82 的安装，缺失即提示升级。接口的唯一性范围、目标检查或错误定位变化时重评。沿用 ARCH-DOM-030/032，窄替代 031/033 的创建入口描述。

## 项目检查

- authority-binding、constitution-binding 均 applicable。按 guru-trellis-architecture、guru-trellis-design-constitution-v1、guru-trellis-architecture-change-contract-v1 使用 Planning 3.0 和非规划 6.0，复用既有公开能力。
- boundary-and-decision、owner-and-single-writer、compatibility-and-exit 均 applicable。target_native，按上述 ADR 划分身份与资源，切换时删除旧路，不变更 Guru 公共接口。
- gap-and-deviation 为 not_applicable。直接替换，不保留偏移。
- parallel-scope、evidence-and-freshness、review-and-promotion 均 applicable。规划仅写隔离提案，按当前设计与提案字节核验。原架构维护方在工程验证后对实际目标整合读回。提交后独立审查完整区间和 AC01–03 适用证据，区分工程、CI 与发布事实。
