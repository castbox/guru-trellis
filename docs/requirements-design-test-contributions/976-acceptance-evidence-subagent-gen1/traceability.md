# Issue #976（第 1 代续作）追踪与整合关系

适用起点：`origin/main@b87c24257461109d611225a2159049a0890bf759`。
来源：Task `976-acceptance-evidence-subagent`（`lifecycle_generation=1`）根 PRD（`REQ-06..REQ-08` / `AC-05..AC-07`）与 Delivery D2 规划（`57cbb058-8693-4f66-8d39-5466803de79d`）。

## 跨层追溯表

| Requirement / behavior | Design / contract | Test / scenario | 归属 Current 单元 |
| --- | --- | --- | --- |
| `R976-01 / BEH976-FAILURE-ATTRIBUTION`（第 1 代补齐 `REQ-07`） | `D976-01 / CON976-FAILURE-ATTRIBUTION` | `T976-01`、`T976-02`（第 1 代观察） | `behavior-validation-method.md` |
| `R976-02 / BEH976-RUNTIME-EVIDENCE`（第 1 代路径隔离 `REQ-06` + 四平台措辞 `REQ-08`） | `D976-02 / CON976-EVIDENCE-SUBAGENT` | `T976-01`、`T976-02`（第 1 代观察） | `task-delivery-lifecycle.md` |

## 前驱与不可变边界

- 第 0 代贡献目录 `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent/` 与 `#734` 贡献目录 `734-adopt-upstream-hooks-traceability/` 保持不可变、原样保留；本次作为第 1 代隔离贡献新建于 `976-acceptance-evidence-subagent-gen1/`。
- Architecture Baseline（`docs/architecture/README.md`，`guru-trellis-architecture`）经独立 `candidate_assessment` 与 `final_plan` 判定为 `no_architecture_impact`（`no_change`），本整合不修改 `docs/architecture/` 或根/current README 导航。
- 本整合由原 RDT owner 在定向工程验证完成后、本地 `TaskCommit` 前完成写入与全部回读，状态为 `integrated_pending_review`，待提交后独立 `guru-review-branch` 审核。
