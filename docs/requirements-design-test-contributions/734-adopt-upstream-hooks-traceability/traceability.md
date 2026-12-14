# Issue #734 收敛追踪与整合关系

适用起点：`origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`。
来源：[Issue #734](https://github.com/castbox/guru-trellis/issues/734)、Task 根 PRD（`734-adopt-upstream-hooks-traceability`）、D1 规划（`98c5150f-00d1-45f3-87f5-74ca11a0c229`）及下述已交付与退出证据。

## 跨层追溯表

| Requirement / behavior | Design / contract | Test / scenario | 归属 Current 单元 |
| --- | --- | --- | --- |
| `R734-01 / BEH734-SOURCE` | `D734-01 / CON734-SOURCE` | `T734-01` | `native-compatibility.md` |
| `R734-02 / BEH734-HOOKS` | `D734-02 / CON734-TOOLS-SYNC` | `T734-02`、`T734-03` | `native-compatibility.md` |
| `R734-03 / BEH734-TRACEABILITY` | `D734-03 / CON734-TRACEABILITY` | `T734-04` | `native-compatibility.md` |
| `R734-04 / BEH734-NONDEFENSIVE` | `D734-04 / CON734-BOUNDARY` | `T734-04` | `native-compatibility.md` |

## `#734` 原始条款全量收敛映射

| `#734` 原条款 / AC | 归属状态 | 对应交付 / 退出证据 |
| --- | --- | --- |
| R1 新增责任归属、后继片 Policy 与 phase 流转 | 已交付 | `castbox/guru-trellis#778`（PR `#784`）+ `castbox/guru-trellis#975`（PR `#979` `620b5b0b7`、归档 PR `#981` `bced9d227`） |
| R2 切片规模复核与 QA 职责纯粹性（非硬上限） | 已交付 | `castbox/guru-trellis#975`（PR `#979` / `#981`） |
| R2 `scope_too_large` 第五出口 / 固定 5 锚点硬上限 | 明确退出 | 分拆收敛阶段退出；不新增公开出口或固定锚点硬拦截 |
| R3 验收失败三类归口与因果驱动纪律 | 已交付 | `castbox/guru-trellis#976`（PR `#980` `cec3a54db`、归档 PR `#982` `fe7abe508`） |
| R3 固定重跑上限、轮询阶梯、排他锁与设施兜底 | 明确退出 | 分拆收敛阶段退出 |
| R4 原始运行态证据分离（`.trellis/.runtime/guru-team/<task-id>/evidence/`） | 已交付 | `castbox/guru-trellis#976`（PR `#980` / `#982`） |
| R4 单一职责、显式独立上下文子代理协作与委托介入边界 | 已交付 | `castbox/guru-trellis#779` + `castbox/guru-trellis#976`（PR `#980` / `#982`） |
| B4 注册 Codex `SessionStart`、Claude `SessionStart(resume)`、移除 `SubagentStart` matcher 与注入脚本角色白名单 | 上游已交付 + 本轮采纳落地 | 上游：`castbox/Trellis#75`（PR `#77` @ `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`、CI `49316054576`）；本仓：本次 `R734-01..02` 上游锁更新与 `guru-upgrade-tools` 四默认平台同步 |
| B1–B4 调用预算、活动/压缩阈值、5 批上限、消息/派工台账、20+3 收尾门禁、`handoff-write`、30 KB 整读守卫、spawn 参数守卫 | 明确退出 | 分拆收敛阶段统一退出；`castbox/Trellis#76` 已按 `NOT_PLANNED` 关闭 |
| AC9 分发与四默认平台投影验证 | 本轮采纳落地 | 本次 `T734-01..04` 定向验证与独立 Review |
| AC10 含已退出预算/重跑的历史重放实验 | 随防御性收敛调整边界 | 预算/重跑机械重放随 B1–B4 退出；外部业务仓部署保留为未验证边界 |

## 窄增加与不替代边界

- 本次仅追加 `#734` 上游来源采纳与收敛映射，不改写 `#630`、`#687`、`#752` 在 `docs/{requirements,design,test}/current/native-compatibility.md` 中的既有条款、前驱身份与历史观察。
- Architecture Baseline（`docs/architecture/README.md`，`guru-trellis-architecture`）经独立 `candidate_assessment` 与 `final_plan` 判定为 `no_architecture_impact`（`no_change`），本整合不修改 `docs/architecture/` 或共享 README 导航。
- 本整合由原 RDT owner 在定向工程验证完成后、本地 `TaskCommit` 前完成写入与全部回读，状态为 `integrated_pending_review`，待提交后独立 `guru-review-branch` 审核。
