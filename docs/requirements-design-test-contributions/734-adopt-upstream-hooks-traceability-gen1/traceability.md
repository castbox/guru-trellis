# Issue #734 第 1 代收敛追踪与勘误关系

适用起点：`origin/main@01585d86b3b0a11fecee96f7f13e857b40bebbcd`。
来源：[Issue #734](https://github.com/castbox/guru-trellis/issues/734)（Task `734-adopt-upstream-hooks-traceability/g1`、Delivery `4a3f544d-c413-4aed-b33b-2becfa18d4c2`）及 Wave-0/Wave-1 全部已交付与退出证据。第 0 代贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 保持不可变历史记录。

## 第 1 代跨层追溯表

| Requirement / behavior | Design / contract | Test / scenario | 归属 Current 单元 |
| --- | --- | --- | --- |
| `R734-05 / BEH734-PR78-SOURCE` | `D734-05 / CON734-PR78-SYNC` | `T734-05`、`T734-06` | `native-compatibility.md` |
| `R734-06 / BEH734-REAL-HOOK-SMOKE` | `D734-06 / CON734-REAL-HOOK-SMOKE` | `T734-07` | `native-compatibility.md` |
| `R734-07 / BEH734-PRELUDE-INVARIANT` | `D734-07 / CON734-PRELUDE-CONTRACT` | `T734-06`、`T734-07`、`T734-08` | `native-compatibility.md` + `docs/architecture/04-integrations/review-execution.md` |
| `R734-08 / BEH734-G1-TRACEABILITY` | `D734-08 / CON734-G1-RDT-TRACEABILITY` | `T734-08` | `native-compatibility.md` |

## `#734` 原始条款全量收敛映射（第 1 代勘误后最新口径）

| `#734` 原条款 / AC | 归属状态 | 对应交付 / 退出证据 |
| --- | --- | --- |
| R1 新增责任归属、后继片 Policy 与 phase 流转 | 已交付 | `castbox/guru-trellis#778`（PR `#784`）+ `castbox/guru-trellis#975`（gen-0 PR `#979` `620b5b0b7` / 归档 PR `#981` `bced9d227`；gen-1 PR `#988` / 归档 PR `#989`） |
| R2 切片规模复核与 QA 职责纯粹性（非硬上限） | 已交付 | `castbox/guru-trellis#975`（gen-0 PR `#979` / `#981`；gen-1 PR `#988` / `#989`） |
| R2 `scope_too_large` 第五出口；固定 5 锚点复核触发值（非硬上限）改为语义判断 | 明确退出 / 语义化收敛 | 分拆收敛阶段退出 `scope_too_large` 第五出口；原固定 5 锚点复核触发值（非硬上限）改为语义判断，不新增公开出口或固定锚点机械拦截 |
| R3 验收失败三类归口与因果驱动纪律 | 已交付 | `castbox/guru-trellis#976`（gen-0 PR `#980` `cec3a54db` / 归档 PR `#982` `fe7abe508`；gen-1 PR `#985` / 归档 PR `#987`） |
| R3 固定重跑上限、轮询阶梯、排他锁与设施兜底 | 明确退出 | 分拆收敛阶段退出 |
| R4 原始运行态证据分离（`.trellis/.runtime/guru-team/evidence/<task-id>/`） | 已交付 | `castbox/guru-trellis#976`（gen-0 PR `#980` / `#982`；gen-1 PR `#985` / `#987` 落地现行路径 `.trellis/.runtime/guru-team/evidence/<task-id>/`） |
| R4 单一职责、显式独立上下文子代理协作与委托介入边界 | 已交付 | `castbox/guru-trellis#779` + `castbox/guru-trellis#976`（PR `#980` / `#982` / `#985` / `#987`）+ 本第 1 代 `R734-07` 跨仓 `actual prelude` 不变量固化 |
| B4 注册 Codex `SessionStart`、Claude `SessionStart(resume)`、移除 `SubagentStart` matcher 与注入脚本角色白名单，以及 P1 跨会话 `TRELLIS_CONTEXT_ID` 隔离与 Antigravity `browser`/`image-generator` 纯透传修复 | 上游已交付 + gen-0/gen-1 采纳落地 | 上游：`castbox/Trellis#75`（PR `#77` @ `d58304c6` CI `49316054576`；PR `#78` @ `313ff7a0f3a3f900d30e417d13d6675225c72c14` CI `49478440307`）；本仓：gen-0 PR `#983`（`32727d38`）+ 本第 1 代 `R734-05..07` 上游锁更新、`guru-upgrade-tools` 四默认平台同步与直接冒烟验证 |
| B1–B4 调用预算、活动/压缩阈值、5 批上限、消息/派工台账、20+3 收尾门禁、`handoff-write`、30 KB 整读守卫、spawn 参数守卫 | 明确退出 | 分拆收敛阶段统一退出；`castbox/Trellis#76` 已按 `NOT_PLANNED` 关闭 |
| AC9 分发与四默认平台投影验证 | gen-0 + gen-1 采纳落地 | gen-0 `T734-01..04` 与本第 1 代 `T734-05..08` 定向验证与独立 Review |
| AC10 含已退出预算/重跑的历史重放实验 | 随防御性收敛调整边界 | 预算/重跑机械重放随 B1–B4 退出；外部业务仓生产部署与多平台真实 IDE 会话保留为未验证边界 |

## 窄增加与不替代边界

- 本第 1 代贡献仅追加 `R734-05..08` / `D734-05..08` / `T734-05..08` 及修正 `T734-03` 中错误平台事件名的勘误注释，不改写 `#630`、`#687`、`#752` 与第 0 代 `734-adopt-upstream-hooks-traceability` 历史贡献。
- 第 0 代的 `no_architecture_impact` 历史事实保持原样；本第 1 代经独立 Architecture 审查判定为 `architecture_impact`（`target_native`、`adr.required=false`），已由原 Architecture owner 预提交整合 `docs/architecture/04-integrations/review-execution.md` 并完整回读（`integrated_pending_review`）。
- 本整合由原 RDT owner 在定向工程验证完成后、本地 `TaskCommit` 前完成写入与全部回读，状态为 `integrated_pending_review`，待提交后独立 `guru-review-branch` 审核。
