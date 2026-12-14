# D1：采纳上游 castbox/Trellis#75 Hook 能力、同步四平台投影与 #734 追溯收敛需求

## 1. 整体来源与术语

- **公共 `accepted_scope`**：`.trellis/tasks/12-15-734-adopt-upstream-hooks-traceability/prd.md`（经 `guru-clarify-requirements:task_scope_requirements_acceptance` 发布为 `task.json.accepted_scope`）。
- **当前 Delivery 身份**：`delivery_id=98c5150f-00d1-45f3-87f5-74ca11a0c229`、`planning_root=deliveries/98c5150f-00d1-45f3-87f5-74ca11a0c229`、`scope_ref.anchors=["R734-01","R734-02","R734-03","R734-04"]`、`delivery_profile=pull_request`。

| 标识 | 可解析定位 | 章节 / 条款 | 来源角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| Task 根 PRD | `.trellis/tasks/12-15-734-adopt-upstream-hooks-traceability/prd.md` | §1–§8、`R734-01..R734-04`、`#734` 收敛映射总表 | 要求 | 本批全量承接的整任务范围权威 |
| Direct Source `#734` | https://github.com/castbox/guru-trellis/issues/734 | 核心诉求与当前范围、一、范围归属与验收执行、非目标（结合分拆收敛事实） | 要求 | 追溯映射的原始条目来源 |
| 上游 `castbox/Trellis#75` / PR `#77` | https://github.com/castbox/Trellis/pull/77 | 合并提交 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`、CI `49316054576`） | 约定设计约束 | 锁定目标上游提交及需要经 `guru-upgrade-tools` 同步的四平台 Hook 模板变更 |
| 采纳先例 `#971` / PR `#972` | https://github.com/castbox/guru-trellis/pull/972 | 上游锁更新与 `guru-upgrade-tools` dogfood 同步先例 | 参考建议 | 参照 `trellis-source.json` 字段与验证集合（不含本批不涉及的 Antigravity 目录结构迁移） |

本批沿用 Task 根 PRD §1 术语定义（上游来源锁、四默认平台投影、已退出防御性机制）。

## 2. 整体与本批目标、非目标

**问题背景与整体目标**：`#734` 保留的非防御性流程规范已通过 `#778`、`#779`、`#975`、`#976` 合入 `origin/main`，上游多平台生命周期 Hook 与无角色白名单通用子代理注入已通过 `castbox/Trellis#75`（PR `#77`）合并至 `castbox/Trellis@d58304c6`。当前 `castbox/guru-trellis` 仍锁定于旧上游 `51c4adcf`，缺少上述上游 Hook 模板同步以及 `#734` 收敛追溯与 RDT SSOT 整合。

**本批（D1，全量覆盖）独立交付目标**：
1. 覆盖整体全部四项要求 `R734-01`、`R734-02`、`R734-03`、`R734-04`：更新 `trellis/presets/guru-team/source/trellis-source.json` 至 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`；在隔离构建环境中取得精确上游 CLI/Core 并通过 `guru-upgrade-tools` 完成本 worktree dogfood 与四默认平台投影同步；编写隔离 RDT contribution 并经原 RDT owner 整合至 `docs/{requirements,design,test}/current/native-compatibility.md`（记录本轮上游来源采纳与 `#734` 全量条目收敛映射）。

**本批排除项（保留整体非目标）**：
- 不重新引入任何已退出的防御性机制（B1–B4 预算/台账/20+3/`handoff-write`/30 KB 整读守卫/spawn 参数守卫/并发锁/重跑预算/轮询阶梯/`scope_too_large` 第五出口/基础设施兜底）。
- 不修改共享主 checkout `/Users/wumengye/Documents/GoProjects/guru-trellis` 或 `/Users/wumengye/Documents/GoProjects/Trellis`；不修改未变更的 `ai-tools.ts` pinned inventory（`51c4adcf` / `trellis-ai-tools-2026-12-14`）；不改公共 Skill Interface、schema 或生命周期模型。
- 不执行完整多平台 Release / Throwaway installer 矩阵、软件发版（Tag/npm Release）、PR 合并、Closure、Finish 或 Cleanup。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序 Delivery 事实**：本批为 Task 首个交付切片（D1），尚无前序 Delivery。
- **本批起点与已验证前置依赖**：
  - 开发基线 `B`：`origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`（隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/734-adopt-upstream-hooks-traceability`，分支 `feat/734-adopt-upstream-hooks-traceability`）。
  - 上游前置：`castbox/Trellis#75`（PR `#77`）已合并于 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`、parents `[51c4adcfa9358bc0994bd42258fae6fb8a67c222, 54c031b1b5091c2536642adfea8159d3fc41162b]`、push CI `49316054576` success）；`castbox/Trellis#76` 已按 `NOT_PLANNED` 关闭。
  - 本仓前置：`#778`（PR `#784`）、`#779`、`#975`（PR `#979` `620b5b0b7` / `#981` `bced9d227`）、`#976`（PR `#980` `cec3a54db` / `#982` `fe7abe508`）均已合并关闭。
- **剩余责任与整体 Completion 条件**：
  - 本批（D1）完整覆盖 `R734-01..R734-04`，交付范围上无业务遗留切片。
  - D1 PR 经协调方 Fresh Merge Gate 合并至 `main` 后，由后续整任务 `guru-review-task-completion`、`guru-complete-task-closure`、`guru-finish-task` 与 `guru-cleanup-task-resources` 完成整体 Completion 与 `#734` 终态收口（Delivery 合并不等于 Task Completion）。

## 4. 本批调用方、场景与流程

- **SC734-01（上游来源锁更新）**：维护者更新 `trellis/presets/guru-team/source/trellis-source.json` 至 `d58304c6`，触发 source / ownership / platform-inventory 校验，验证锁定字段合法且未无依据改动 `ai-tools.ts` pinned inventory。
- **SC734-02（`guru-upgrade-tools` dogfood 与四平台投影同步）**：维护者在隔离临时目录克隆并构建 `castbox/Trellis@d58304c6` CLI/Core，调用本 worktree 的 `guru-upgrade-tools`（`install` + `local_candidate`）执行 `preview -> prepare -> invoke`，更新四平台官方模板（Codex `SessionStart`、无白名单 `SubagentStart`、`.codex/hooks/session-start.py`、Claude `SessionStart(resume)`、四平台通用 `inject-subagent-context.py` 与 `.trellis/.template-hashes.json`）及 `.trellis/guru-team/trellis-source.json` 与受管投影，保留 Task/session 与 `AGENTS.md` 用户指令，校验零 drift、零 sidecar、`.codex/skills/` 干净。
- **SC734-03（`#734` 追溯收敛与 RDT SSOT 整合）**：在工程验证完成后、本地 `TaskCommit` 前，由原 RDT owner 基于隔离 contribution 整合 `docs/{requirements,design,test}/current/native-compatibility.md` 并完整回读，随后纳入同一次提交并交由独立 `guru-review-branch` 审核。

## 5. 完整行为、条件与约束

- **R734-01（精确来源锁）**：更新 `trellis/presets/guru-team/source/trellis-source.json` 的 `commit`、`parents`、`tree`、`ci_run_id`，保留 `repository`、`cli_version: "0.7.0-castbox.6"`、`package_manager: "pnpm@10.32.1"`。因为 `packages/cli/src/types/ai-tools.ts` 在 `51c4adcf..d58304c6` 未变更，`guru_platform_inventory.py`、`platform_projection_contract.py`、`upstream-ownership.json`、`trellis/guru-team-extension.json` 中的 `inventory_source` / `inventory_version` / `inventory_sha256` 保持不变。
- **R734-02（四默认平台同步与零污染）**：
  - 仅通过 `guru-upgrade-tools`（上游公有维护 API + Guru preset）更新受管资产与官方 Hook 模板，严禁手工复制或 patch 上游 Hook。
  - 若上游维护更新导致 `.new`/`.bak` sidecar 或受管冲突，必须按原 owner 逐项审阅并消除，未解决 sidecar 阻断提交。
  - `.codex/skills/` 不得出现 Guru Skill 残留（保持 `#724` 共享 `.agents/skills/` 投影边界）。
  - 两个共享主 checkout（`/Users/wumengye/Documents/GoProjects/guru-trellis`、`/Users/wumengye/Documents/GoProjects/Trellis`）保持原 `HEAD` 且无未提交变更。
- **R734-03（追溯收敛与 RDT SSOT 整合）**：在 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 编写完整 contribution，并经原 RDT owner 在本地 `TaskCommit` 前整合至 `docs/{requirements,design,test}/current/native-compatibility.md`，新增 `R734/D734/T734` 节记录 `d58304c6` 来源锁采纳与 `#734` 原条款收敛映射，保留 `#630`/`#687`/`#752` 历史前驱定义，不改动 `docs/{requirements,design,test}/README.md` 或 `current/README.md`。
- **R734-04（非防御性约束）**：分支全部 diff 仅含上述来源锁、上游 Hook 模板/受管投影同步、Task 规划与 RDT SSOT 追溯更新，零防御性机制回流。
- 约定设计承诺（`castbox/Trellis@d58304c6` 模板集合）的唯一来源设计处置由本批 `design.md` §3 维护。

## 6. 本批验收、验证方式与未决项

- **AC734-01（对应 R734-01 / SC734-01）**：检查 canonical 与 `.trellis/guru-team/trellis-source.json` 字节一致且精确指向 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` / `cb4be58ab9f928d4d7ded60e0807b0fb30619984` / `49316054576`；`test_guru_platform_inventory.py`、`test_upstream_ownership.py`、`validate_upstream_ownership.py` 全部通过。
- **AC734-02（对应 R734-02 / SC734-02）**：检查 `.codex/hooks.json`（含 `SessionStart` 且 `SubagentStart` 无角色白名单 matcher）、`.codex/hooks/session-start.py`（`cwd` 上溯与非字符串守卫）、`.claude/settings.json`（`SessionStart` 含 `resume` matcher）、四平台 `inject-subagent-context.py`（移除 `AGENTS_ALL` 硬白名单，支持通用子代理上下文注入且 Antigravity 显式 `decision: allow`）；运行 `check-dogfood-overlay-drift.sh --repo .`、`runtime.validate --root . --mode source --json`、`runtime.validate --root . --mode installed --json`、`verify_dogfood_platform_selection.py`、`verify_dogfood_upstream_projection.py`、`test_dogfood_platform_selection.py`、`test_verify_dogfood_upstream_projection.py`、`test_codex_shared_skill_migration.py`，全部通过；递归检查零 `.new`/`.bak` sidecar 且 `.codex/skills/` 无 Guru Skill 残留。
- **AC734-03（对应 R734-02 / R734-04）**：检查 `/Users/wumengye/Documents/GoProjects/guru-trellis` 与 `/Users/wumengye/Documents/GoProjects/Trellis` 状态保持原 `HEAD` 且 clean；审查完整 diff 无任何已退出防御性机制。
- **AC734-04（对应 R734-03 / SC734-03）**：检查 RDT contribution 与 `docs/{requirements,design,test}/current/native-compatibility.md` 整合回读一致，`#734` 全部原条款均有清晰唯一映射，未改动共享 README 导航。
- **未决项**：无。

## 7. Canonical 引用与本轮差额

| Canonical Authority | 具体章节 / 定位 | 本轮用途与实际差额 |
| --- | --- | --- |
| Requirements SSOT | `docs/requirements/current/native-compatibility.md`（`R687-01/02`、`R752-05`） | 已有上游来源锁采用与 tools-only 同步要求；本轮新增 `R734-01..04` 接续 `d58304c6` 来源锁并登记 `#734` 收敛追溯 |
| Design SSOT | `docs/design/current/native-compatibility.md`（`D687-01/02`、`D752-05`） | 已有 source owner 与 `guru-upgrade-tools` 责任边界；本轮新增 `D734-01..02` 记录 `d58304c6` 采纳与追溯落点 |
| Test SSOT | `docs/test/current/native-compatibility.md`（`T687-01/02/05`、`T752-04`） | 已有定向 source/installed/ownership/drift/sidecar 策略；本轮新增 `T734-01..03` 策略，实际执行记入 `#734` contribution `test.md` |
| Architecture Baseline | `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-014`、`ARCH-INT-023`、`ARCH-INT-050`、`ARCH-INT-060`） | 本轮完全沿用既有 `trellis-source.json` 单一来源锁、`guru-upgrade-tools` 单 checkout 维护与四默认平台分发边界，预期对共享 Architecture Baseline 无架构边界改动（待独立 Architecture `candidate_assessment` 与 `final_plan` 正式判定） |
| Workflow / Quality Specs | `.trellis/spec/workflow/quality-guidelines.md`（`Test And Validation Value`、`Validation Scope Ownership`） | 约束本批仅执行证明本轮差额所需的定向验证，不扩展为完整多平台 Throwaway/Release 矩阵 |
