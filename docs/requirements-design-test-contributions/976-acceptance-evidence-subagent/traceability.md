# Issue #976 追踪与整合关系

适用起点：`origin/main@cec9945db1194a4453a6c8d672c972aced066658`。
来源：[Issue #976](https://github.com/castbox/guru-trellis/issues/976)、[复审收敛评论](https://github.com/castbox/guru-trellis/issues/976#issuecomment-7700747912)、Task 根 PRD（`976-acceptance-evidence-subagent`）与 D1 规划（`462672ec-3e81-4457-b9a2-b3758a0a7002`）。

## 跨层追溯表

| Requirement / behavior | Design / contract | Test / scenario | 归属 Current 单元 |
| --- | --- | --- | --- |
| `R976-01 / BEH976-FAILURE-ATTRIBUTION` | `D976-01 / CON976-FAILURE-ATTRIBUTION` | `T976-01 / SC976-GUIDELINES`、`T976-02 / SC976-DISTRIBUTION` | `behavior-validation-method.md` |
| `R976-02 / BEH976-RUNTIME-EVIDENCE` | `D976-02 / CON976-EVIDENCE-SUBAGENT` | `T976-01 / SC976-GUIDELINES`、`T976-02 / SC976-DISTRIBUTION` | `task-delivery-lifecycle.md` |
| `R976-03 / BEH976-SUBAGENT-COLLAB` | `D976-02 / CON976-EVIDENCE-SUBAGENT` | `T976-01 / SC976-GUIDELINES`、`T976-02 / SC976-DISTRIBUTION` | `task-delivery-lifecycle.md` |

## 窄增加与不替代边界

- 本次仅追加 `#976` 三项通用规范与验证观察，不删除、替换或重定义 `R735`/`R747`/`R779`/`R826`/`R945` 及其对应 Design/Test 单元中的既有条款与历史观察。
- Architecture Baseline（`docs/architecture/README.md`，`guru-trellis-architecture`）经独立 `candidate_assessment` 与 `final_plan` 判定为 `no_architecture_impact`（`no_change`），本整合不修改 `docs/architecture/` 或根/current README 导航。
- 本整合由原 RDT owner 在定向工程验证完成后、本地 `TaskCommit` 前完成写入与全部回读，状态为 `integrated_pending_review`，待提交后独立 `guru-review-branch` 审核。
