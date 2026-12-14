# #734 上游 Hook 能力采纳与收敛追溯设计责任增量

适用起点：`origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`。
承接本贡献 [Requirements](requirements.md) `R734-01..R734-04`，整合目标为 `docs/design/current/native-compatibility.md`。公开 Architecture Baseline（`docs/architecture/README.md`、`guru-trellis-architecture`）经独立 `candidate_assessment` 与 `final_plan` 判定为 `no_architecture_impact`（`no_change`）。

| Identity | 原 owner、输入→行为→输出及边界 |
| --- | --- |
| D734-01 / CON734-SOURCE | canonical source owner 更新 `trellis/presets/guru-team/source/trellis-source.json` 至 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（parents、tree、CI `49316054576`、`cli_version: 0.7.0-castbox.6`）。隔离临时目录完成 `pnpm install --frozen-lockfile && pnpm build` 并写入 `packages/cli/dist/.guru-source-commit`，由 `validate_fork_source` 核验。因 `ai-tools.ts` 未在 PR `#77` 变更，pinned inventory 元数据保持现状。 |
| D734-02 / CON734-TOOLS-SYNC | 原 `guru-upgrade-tools`（`install` + `local_candidate`）在隔离任务 worktree 执行 `preview -> prepare -> invoke`，消费隔离构建的精确 `d58304c6` CLI/Core 包与四默认平台列表（`antigravity`、`claude`、`codex`、`cursor`）。上游公有维护 API 写入四平台 Hook 模板与 `.trellis/.template-hashes.json`，Guru preset 同步 `.trellis/guru-team/trellis-source.json` 与 `.trellis/guru-team/extension.json`，`AGENTS.md` 按 `custom` 原文保留，`.trellis/tasks/` 与 session 状态保持不变。本地未提交变更按合同声明 `unverified: ["formal_fork_source_lock"]`。 |
| D734-03 / CON734-TRACEABILITY | 原 RDT owner 通过隔离贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 记录 `#734` 原始条款逐项归属映射，并在工程验证后、`TaskCommit` 前整合至 `docs/{requirements,design,test}/current/native-compatibility.md` 并完整回读；不修改共享 README 导航或 `docs/architecture/`。 |
| D734-04 / CON734-BOUNDARY | 实现与同步严格限定于上游锁更新、上游公有 Hook 模板投影、Task 规划与 RDT SSOT 追溯；所有已退出的 B1–B4 防御性机制与 `scope_too_large` 均保持排除，由 diff 审查与独立 Branch Review 核实。 |

无新增公共 Guru Skill Interface、typed exit、JSON schema、Task/Delivery 数据字段或 ADR；原 source/installer/maintenance owner 职责边界保持不变。
