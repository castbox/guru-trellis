# Issue #975（第 1 代续作）追踪与整合关系

适用起点：`origin/main@f8f5a415fe53c4e73208bebe6b35902ce6addbe9`。
来源：Task `975-scope-allocation-purity`（`lifecycle_generation=1`）根 PRD（第 0 代 `REQ-01..04` / `AC-01..02` 与第 1 代 `REQ-05..07` / `AC-03..04`）及 Delivery D2 规划（`e7084660-d126-464f-b7a7-4f27e242c910`）。

## 跨层追溯表

| Requirement / behavior | Design / contract | Test / scenario | 归属 Current 单元 |
| --- | --- | --- | --- |
| `R975-01 / BEH975-ALLOCATION-BOUNDARY` | `D975-01 / CON975-CLARIFY-ALLOCATION` | `T975-01`、`T975-02` | `task-delivery-lifecycle.md` |
| `R975-02 / BEH975-GAP-AND-SEPARATE-SLICE` | `D975-01 / CON975-CLARIFY-ALLOCATION`、`D975-03 / CON975-AUTHOR-REWORK-BOUNDARY` | `T975-01`、`T975-02` | `task-delivery-lifecycle.md` |
| `R975-03 / BEH975-SLICE-PURITY-SSOT` | `D975-02 / CON975-CREATION-PURITY-SSOT`、`D975-03 / CON975-AUTHOR-REWORK-BOUNDARY` | `T975-01`、`T975-02` | `task-delivery-lifecycle.md` |

## 前驱与不可变边界

- 前驱完整单元为 Git `f8f5a415fe53c4e73208bebe6b35902ce6addbe9:docs/{requirements,design,test}/current/task-delivery-lifecycle.md`（已含 `#976` 第 1 代 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新）。本整合仅在三份 Current 单元末尾追加 `R975`/`D975`/`T975`，完整保留 `#976` 第 1 代与全部既有条目。
- 全部历史贡献目录与 Architecture Baseline（`docs/architecture/README.md`，`guru-trellis-architecture`）保持不可变；独立 Architecture `candidate_assessment` 与 `final_plan` 均判定 `no_architecture_impact`（`no_change`），不修改 `docs/architecture/` 或根/current `README.md` 索引。
- 本整合由原 RDT owner 在定向工程验证完成后、本地 `TaskCommit` 前完成写入与全部回读，状态为 `integrated_pending_review`，待提交后全新独立子 Agent `guru-review-branch` 审核。
