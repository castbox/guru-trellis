## R944：标准续跑调用方收敛与同会话共享合同复用

来源为 [Issue #944](https://github.com/castbox/guru-trellis/issues/944) 及其[审核评论](https://github.com/castbox/guru-trellis/issues/944#issuecomment-7512840539)。本节在 R899、R912 与 R929 基线上收敛调用方衔接，不改变既有公开 API、脚本参数、状态模型或跨会话独立读取底线。

- **R944-01 / BEH944-BREADCRUMB**：9 个活动态 `[workflow-state:*]` 面包屑区分同会话无变化续跑与变化/丢失刷新。8 个常规活动态在 Task、Delivery 与阶段未变且续接上下文仍有效时直接复用；首次进入、状态变化或上下文丢失时加载唯一 `[trellis-continuation]` 并解析精确对象与原 owner。`task_error` 明确加载诊断并仅在同一错误上下文未变时复用已核实诊断。保留非门禁通过声明与 `[workflow-state:no_task]`。
- **R944-02 / BEH944-CONTRACT-REUSE**：全局续接与阶段入口呼应唯一共享读取规范（`clear-technical-writing.md`、`companion-scripts.md#reading-required-contracts-in-full`、`review-sufficiency.md`）：同会话内已完整持有未压缩的当前共享合同正文时，跨轮次与同会话切换 Skill 直接复用；首次、压缩、截断、上下文丢失或新开/子会话（无完整未截断原生注入）时完整重读。不在各 Skill 顶部批量复制第二套读取规则。
- **R944-03 / BEH944-CALLER-CONVERGENCE**：`guru-bind-task-session` 绑定成功与 `task-carrier-recovery` 恢复完成后，统一调用 `#899` 只读入口 `read-continuation-context.sh`（需门禁适用性时辅以 `--delivery-record -`），仅在当前会话尚未持有 `[trellis-continuation]` 正文时按需加载 `get_context.py --mode continuation`，消除旧 `task.py current --json` 与 `delivery.py current --json` 双命令拼接。
- **R944-04 / BEH944-RECEIVING-ORDER**：`Explicit receiving-session continuation` 先调用 `read-continuation-context.sh --root .` 核对当前会话事实，再按实际缺口单步进入对应 owner：已匹配直接复用；仅缺 Delivery 选择复用已校验 `task_ref` 与 `checkout_path` 直进 `guru-create-delivery:delivery_selection`；`no_current_task` 且缺失 `task_ref` 先经 `guru-ensure-task-checkout` 解析后再发 `continue_session` 显式三元组查询；`binding_required` 完整保留 `#912` Ensure（或 `task-carrier-recovery`）+ Identity 前置再进 Bind；`mode=explicit` 需显式 DeliveryKey 时同步校验目标 Delivery 记录、profile 与阶段。

对应 [D944](../../design/current/task-delivery-lifecycle.md#d944调用方收敛至-899-只读入口与单向阅读职责) 与 [T944](../../test/current/task-delivery-lifecycle.md#t944续跑调用方收敛与定向验证)。追溯与起点见 [#944 追踪](../../requirements-design-test-contributions/944-continuation-caller-convergence/traceability.md)。
