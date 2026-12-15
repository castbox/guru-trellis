# Issue #976（第 1 代续作）设计增量

承接同目录 `requirements.md`，适用起点 `origin/main@b87c24257461109d611225a2159049a0890bf759`。

## 拟修订 Current 单元

### 1. `docs/design/current/task-delivery-lifecycle.md`（修订 `D976-02 / CON976-EVIDENCE-SUBAGENT`）

- `trellis/presets/guru-team/spec/workflow/workflow-contract.md#phase-2--implementation-and-check` 与 `trellis/workflows/guru-team/workflow.md#21-implementation` 统一使用 `.trellis/.runtime/guru-team/evidence/<task-id>/`（单一安全 `<task-id>` 路径段），取代旧路径 `.trellis/.runtime/guru-team/<task-id>/evidence/` 并移除碰撞口头提醒，消除与顶层 runtime 控制子目录的命名空间冲突；`.trellis/.runtime/` 已由 `.gitignore`、`reviewed_content.py` 与 preset 事务忽略规则覆盖。
- 同步将直接修改的 `workflow-contract.md`（L935、L953）与 `quality-guidelines.md`（L88、L1864）中的旧三平台 dogfood 表述更新为当前四默认平台（`Antigravity, Claude, Codex, and Cursor` / `four-platform dogfood`），不触及无关历史测试段落。

### 2. `docs/design/current/behavior-validation-method.md`（修订 `D976-01 / CON976-FAILURE-ATTRIBUTION`）

- 在 `trellis/presets/guru-team/spec/workflow/quality-guidelines.md#failure-attribution-and-infrastructure-limits` 直接补充两项简洁条款：无法归类时按潜在产品缺陷退回原 owner 做有界诊断并说明预期工作量；对测试基础设施机制本身的真实修复保留适用正确性与根因判断、不按路径豁免。不新建文件、Skill、DTO、schema、预算或锁。
- 受管 dogfood 副本与四默认平台投影唯一经 `guru-upgrade-tools`（`install` + `local_candidate`）使用隔离构建的锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 同步；独立 Architecture `candidate_assessment` 与 `final_plan` 均判定 `no_architecture_impact`，不改 Architecture Baseline。
