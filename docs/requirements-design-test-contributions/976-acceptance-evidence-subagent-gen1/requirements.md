# Issue #976（第 1 代续作）需求增量

来源：Task `976-acceptance-evidence-subagent`（`lifecycle_generation=1`，Delivery `57cbb058-8693-4f66-8d39-5466803de79d`），适用起点 `origin/main@b87c24257461109d611225a2159049a0890bf759`；基于 `#734` 验收复审发现的 3 项 `#976` 范围内 P2 问题收敛修订，不重开 `#976`，不修改第 0 代历史贡献 `976-acceptance-evidence-subagent/` 与 `734-*`。

## 拟修订 Current 单元

### 1. `docs/requirements/current/task-delivery-lifecycle.md`（修订 `R976-02 / BEH976-RUNTIME-EVIDENCE`）

- 将运行态原始证据目录从 `.trellis/.runtime/guru-team/<task-id>/evidence/` 调整为 `.trellis/.runtime/guru-team/evidence/<task-id>/`（仅使用单一安全 `<task-id>` 路径段），从路径结构上与顶层 runtime 控制子目录（如 `python/`、`owner-checkpoints/`、`evals/` 等）彻底隔离，并移除不可靠的命名碰撞口头提醒。
- 同步消除直接改动文件中残留的旧三平台 dogfood 表述，统一为当前四默认平台（`Antigravity, Claude, Codex, and Cursor` / `four-platform dogfood`）。

### 2. `docs/requirements/current/behavior-validation-method.md`（修订 `R976-01 / BEH976-FAILURE-ATTRIBUTION`）

- 补齐 `#734` R3 两条正常非防御性条款：
  1. 若在检查既有日志与观察后仍无法归类验收失败原因，按潜在产品缺陷处理，退回原修复 owner 做有界诊断，并说明预期工作量。
  2. 对测试基础设施机制本身的真实修复保留适用的正确性与根因判断，不因文件路径豁免。
- 继续严守非防御性边界，不新增重跑次数预算、轮询时间阶梯、并发锁或具体技术栈预检兜底。
