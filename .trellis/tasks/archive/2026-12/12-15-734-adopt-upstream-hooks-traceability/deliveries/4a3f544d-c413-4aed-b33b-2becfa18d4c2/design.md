# 第 1 代 D1：采纳上游 castbox/Trellis#75 PR #78 修复、实测四平台 Hook、固化 actual prelude 不变量与收敛追溯设计

## 1. 设计目标、需求承接与内容基线

本设计承接第 1 代 D1 需求 `R734-05..R734-08`、场景 `SC734-G1-01..03` 与验收 `AC734-05..08`（见 `deliveries/4a3f544d-c413-4aed-b33b-2becfa18d4c2/prd.md`），完整覆盖第 1 代全部已接受范围。

- **Development Baseline `B`**：`origin/main@01585d86b3b0a11fecee96f7f13e857b40bebbcd`（经 `guru-sync-base:operation=sync` 同步主 checkout `main` 后，由 `guru-reactivate-task:delivery_reactivate_shared_archive` 在隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/734-adopt-upstream-hooks-traceability-gen1` 与分支 `feat/734-adopt-upstream-hooks-traceability-gen1` 上绑定）。
- **Planning `H0`**：`01585d86b3b0a11fecee96f7f13e857b40bebbcd`（本代规划时尚无业务提交）；实施完成后经 `guru-create-task-commit` 形成固定本地审查候选 `H`，PR 目标 `castbox/guru-trellis:main`（仅含 `Refs #734`，Issue `#734` 保持 `CLOSED / COMPLETED` 不重开）。
- **阶段适用 Architecture Authority 与独立 `candidate_assessment` 结论**：
  - Architecture Baseline：`docs/architecture/README.md`（`guru-trellis-architecture`、`active`）
  - Design Constitution：`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`、`current`）
  - Change Contract：`docs/architecture/06-governance/change-contract.md`（`guru-trellis-architecture-change-contract-v1`）
  - 受影响集成单元：`docs/architecture/04-integrations/review-execution.md`（`guru-review-execution-boundary`）与 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-014/016/023`）
  - 独立 Architecture `candidate_assessment`（`f1480676-6bba-4929-a80c-b8d37134c9e7`）：返回 `exit_id=baseline_current`、`impact_kind=architecture_impact`、`change_path=target_native`、`adr.required=false`、`freshness_identity=sha256:eea298489c0e58cf4e3d8e75305ea023e23d2d3fd7d694b00dd6a11abe1c8c15`，沿用 `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION`、`ADR-EXPLICIT-REVIEW-OBJECT`。

## 2. 当前系统、边界与目标差额

- **当前事实（基线 `01585d86b`）**：
  - `trellis/presets/guru-team/source/trellis-source.json` 与 `.trellis/guru-team/trellis-source.json` 锁定于 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（PR `#77`，CI `49316054576`），尚未采纳 PR `#78`（`313ff7a0f3a3f900d30e417d13d6675225c72c14`，CI `49478440307`）对 `inject-subagent-context.py` 的两项 P1 修复。
  - `docs/test/current/native-compatibility.md` 中 `T734-03` 误写 Claude 为 `SubagentStart(Explore)`、Cursor 为 `subagentStart(explore)`；实际 `.claude/settings.json` 注册为 `PreToolUse`（独立 matcher `Task`、`Agent`）+ `SessionStart(resume)`，`.cursor/hooks.json` 注册为 `preToolUse`（matcher `Task|Subagent`）。
  - `docs/architecture/04-integrations/review-execution.md` 与 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md` 尚未显式写明上游通用子代理 Hook `actual prelude` 的跨仓边界不变量。
  - `docs/{requirements,design,test}/current/native-compatibility.md` 与 `#734` 追溯映射尚未更新 Wave-1 三个已完成节点（`castbox/Trellis#75` PR `#78`、`#976` gen-1 运行态证据路径 `.trellis/.runtime/guru-team/evidence/<task-id>/`、`#975` gen-1 PR `#988`/`#989`）及 `R2`“固定 5 锚点复核触发值（非硬上限）改为语义判断”勘误。
- **目标状态与本批差额**：
  1. **先改两项 canonical 源文件**：
     - 更新 `trellis/presets/guru-team/source/trellis-source.json` 至 `313ff7a0f3a3f900d30e417d13d6675225c72c14`（parents `["d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9","abbde9f27b66de205e215a112ddcad9dac330a7a"]`、tree `61c350435ec041fe2f516aeb3a1b1a1f1eb3689e`、`ci_run_id: 49478440307`、`cli_version: 0.7.0-castbox.6`、`package_manager: pnpm@10.32.1`），保持 `ai-tools.ts` pinned inventory（`51c4adcf`）不变；
     - 更新 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md`（~L308–315）加入跨仓通用子代理 Hook `actual prelude` 不变量。
  2. **隔离构建与 `guru-upgrade-tools` 同步**：
     - 在仓库外临时目录 `/tmp/trellis-fork-313ff7a0` 克隆构建 `castbox/Trellis@313ff7a0` 并通过 `validate_fork_source` 核验；
     - 在本任务 worktree 执行 `guru-upgrade-tools`（`preview -> prepare -> invoke`，四默认平台 `antigravity`、`claude`、`codex`、`cursor`，`local_candidate`），一次性同步四平台 `inject-subagent-context.py`、`.trellis/.template-hashes.json`、`.trellis/guru-team/trellis-source.json`、`.trellis/guru-team/extension.json` 以及 `guru-maintain-architecture-baseline/references/contract.md` 的 dogfood 与四平台发现副本（`.trellis/guru-team/skills/...`、`.agents/skills/...`、`.claude/skills/...`、`.cursor/skills/...`），确保零 drift、零 `.new`/`.bak` sidecar、`.codex/skills/` 无 `guru-*`，随后在全部校验完成后清理 `/tmp/trellis-fork-313ff7a0`。
  3. **真实平台 Hook 冒烟实测**：对同步后的四平台真实脚本执行全部冒烟用例并记录实际输出。
  4. **Architecture 与 RDT 预提交 `final_integration` 与完整回读**：
     - 经原 Architecture owner 将 `docs/architecture/contributions/734-generic-subagent-prelude-invariant/proposed/docs/architecture/04-integrations/review-execution.md` 整合写入 `docs/architecture/04-integrations/review-execution.md` 并完整回读（leaf-only，不改任何 `README.md`、`distribution.md`、`current-to-target.md` 或 `adr/README.md`）；
     - 保持第 0 代 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 0 修改，新建第 1 代隔离贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/` 并经原 RDT owner 整合至 `docs/{requirements,design,test}/current/native-compatibility.md`（同时保留 gen-0 的 `no_architecture_impact` 历史事实并明确 gen-1 的 `architecture_impact`/`target_native`/`adr.required=false`）并完整回读。

## 3. 来源设计处置（唯一）

| 来源定位 / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由与影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- |
| `castbox/Trellis` PR `#78` (`313ff7a0`) `shared-hooks/inject-subagent-context.py` | 通用子代理关闭 `allow_environment_context` 以隔离外部 `TRELLIS_CONTEXT_ID` 跨会话借用；Antigravity `ANTIGRAVITY_PASSTHROUGH_SUBAGENTS=("browser","image-generator")` 纯透传 `{"decision":"allow"}` | `retain` | 本设计 §2/§4/§6/§8、`implement.md` Step S1–S4、`docs/{requirements,design,test}/current/native-compatibility.md` | 上游已合并且 push CI `49478440307` 5/5 通过；通过 `guru-upgrade-tools` 投影至四默认平台，无 Guru patch | 已合并（`castbox/Trellis#75` PR `#78`） |
| `castbox/Trellis` `packages/cli/src/types/ai-tools.ts#AI_TOOLS`（PR `#78` 未变更） | 22 平台清单未变化 | `retain` | 本设计 §2/§4 | 保持 `51c4adcf / trellis-ai-tools-2026-12-14` pinned inventory 不变 | 无需上游改动 |
| `#734` 验收复审 P2-1 / P2-3 / P3-1 | 修正 `T734-03` 真实事件名并实测两项 P1 修复；在 `review-execution.md` 与 `contract.md` 固化 `actual prelude` 不变量（不新增 ADR）；新建 gen-1 RDT 贡献修正追溯勘误 | `retain` | 本设计 §2/§4/§8、Architecture 隔离贡献 + proposed leaf、RDT gen-1 贡献与 `native-compatibility.md` | 消除文档与真实平台事件漂移、确立跨仓隔离不变量并保持历史 gen-0 贡献不可变 | 本轮落地 |
| 原 `#734` 草稿 B1–B4 防御性机制与 `scope_too_large` 第五出口 | 预算/台账/20+3/handoff-write/30KB守卫/spawn守卫/锁/重跑上限/轮询阶梯/第五出口 | `reject` | Task 根 PRD 映射总表、RDT gen-1 追溯表 | 已于分拆收敛阶段统一退出，本代继续严禁回流 | 已退出（`castbox/Trellis#76` `NOT_PLANNED`） |

## 4. 模块、职责与设计取舍

| 模块 / Owner | 输入 | 行为 | 输出与改动文件 | 边界 |
| --- | --- | --- | --- | --- |
| Canonical source lock & Architecture Skill 合同 | PR `#78` 元数据 + `actual prelude` 不变量约束 | 更新 `trellis-source.json` 与 `guru-maintain-architecture-baseline/references/contract.md`（~L308–315） | `trellis/presets/guru-team/source/trellis-source.json`、`trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md` | 先于 `guru-upgrade-tools` 修改，确保后续一次同步全部投影 |
| 隔离上游 Fork 构建（`/tmp/trellis-fork-313ff7a0`） | `trellis-source.json` 的 `repository` 与 `commit` | 克隆检出 `313ff7a0`、`pnpm install --frozen-lockfile && pnpm build`、写 `.guru-source-commit`、`validate_fork_source` 核验 | 仓库外临时目录构建产物（校验后删除） | 严禁触碰共享 `/Users/wumengye/Documents/GoProjects/Trellis` |
| `guru-upgrade-tools`（`install` + `local_candidate`） | 更新后的两项 canonical + `/tmp/trellis-fork-313ff7a0` + 四默认平台列表 | 执行 `preview -> prepare -> invoke` 同步四平台 Hook、受管 source lock、extension 清单及 `guru-maintain-architecture-baseline` 合同的 dogfood 与四平台发现副本 | `.agents/.claude/.codex/.cursor/hooks/inject-subagent-context.py`、`.trellis/.template-hashes.json`、`.trellis/guru-team/{trellis-source.json,extension.json}` 及 `guru-maintain-architecture-baseline/references/contract.md` 的四处投影 | 保留 `.trellis/tasks/`、`AGENTS.md`；零 drift、零 sidecar、`.codex/skills/` 无 `guru-*`；声明 `unverified=["formal_fork_source_lock"]` |
| 原 Architecture owner（`guru-maintain-architecture-baseline`） | 隔离贡献 `734-generic-subagent-prelude-invariant.md` + proposed leaf + 工程验证结果 | 经独立 `final_plan` 后，在工程验证完成且 `TaskCommit` 前执行 `final_integration` 整合写入 `docs/architecture/04-integrations/review-execution.md` 并完整回读 | 隔离贡献 + `docs/architecture/04-integrations/review-execution.md` | leaf-only，不改 `README.md` / `distribution.md` / `current-to-target.md` / `adr/README.md`，不新增 ADR |
| 原 RDT owner（`guru-maintain-requirements-design-test-ssot`） | 实际 V1–V4 验证输出与 P2-1/P3-1 勘误 | 新建第 1 代隔离贡献 `734-adopt-upstream-hooks-traceability-gen1/`（保持 gen-0 贡献 0 修改），经 `task_impact_sync(3.0, phase2)` -> `promotion(3.0, final_integration)` 整合写入三层 `native-compatibility.md` 并完整回读 | gen-1 贡献 5 文件 + `docs/{requirements,design,test}/current/native-compatibility.md` | 不改共享 README；保留 `#630`/`#687`/`#752`/gen-0 历史观察 |

## 5. 接口与数据

本代无新增或变更的公共 Guru Skill Interface、typed exit、JSON schema、Task/Delivery 数据字段或配置项。沿用既有 `guru-upgrade-tools`、`guru-maintain-architecture-baseline`、`guru-maintain-requirements-design-test-ssot`、`guru-create-task-commit`、`guru-review-branch`、`guru-publish-task-delivery` 公开合同。

## 6. 状态、顺序、正常与失败流程

1. **S1 更新两项 canonical 源文件**：更新 `trellis/presets/guru-team/source/trellis-source.json` 与 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md`（~L308–315）。
2. **S2 隔离克隆构建与 `validate_fork_source`**：在 `/tmp/trellis-fork-313ff7a0` 构建 `castbox/Trellis@313ff7a0` 并通过 `validate_fork_source` 核验。
3. **S3 经 `guru-upgrade-tools` 同步四平台与 dogfood 投影**：执行 `preview -> prepare -> invoke` 取得 `tools_upgraded`，验证 canonical / dogfood / 四默认平台字节一致、零 sidecar、`.codex/skills/` 干净。
4. **S4 定向校验与四平台真实事件冒烟（V1–V4）**：运行全部定向脚本、单测与四平台 Hook 直接冒烟验证；完成后清理 `/tmp/trellis-fork-313ff7a0`。
5. **S5 Architecture 与 RDT 预提交 `final_integration` 与完整回读（V5）**：分别执行原 Architecture owner 与原 RDT owner 的预提交整合写入并完整回读全部修改文件。
6. **S6 工程自检、本地提交、独立完整评审与 Ready PR 发布**：完成定向工程自检 -> `guru-create-task-commit`（展示计划并确认后提交 `H`）-> 构造固定候选与 `begin_check` -> 派发全新独立子 Agent 依次完成 committed Architecture（`stage=branch_review`）与完整 `guru-review-branch`（产出 `passed`）-> 执行 Architecture publication eligibility（`stage=publication`）-> `guru-publish-task-delivery` 准备预览、确认并发布 Ready PR（`Refs #734`）-> 单次有界监听 `Targeted native CI` 完成后严格停在 **PR Merge 之前**。

## 7. 恢复、兼容、迁移与集成

- 沿用各 owner 既有同操作恢复机制（`guru-upgrade-tools` `recovery_ref`、Architecture/RDT 回读与 expected-current、`guru-create-task-commit` candidate/receipt、`guru-publish-task-delivery` 2.0 transaction）。
- 无公共 API 破坏性变更，无需数据迁移或兼容双读；`docs/architecture/04-integrations/review-execution.md` 与 `docs/{requirements,design,test}/current/native-compatibility.md` 均直接演进并保留历史事实。

## 8. 验证设计

| 验证 ID | 对应要求 / AC | 入口与输入 | 预期可观察结果 | 证据边界 |
| --- | --- | --- | --- | --- |
| `V1` | R734-05 / AC734-05 | `cmp -s` canonical/installed `trellis-source.json`；`validate_fork_source(worktree, /tmp/trellis-fork-313ff7a0)`；`check-upstream-ownership.sh --repo . --json`；`test_guru_platform_inventory`、`test_upstream_ownership`、`test_fork_preparation` | 精确匹配 `313ff7a0` / `tree 61c35043` / `ci_run_id=49478440307` / `cli_version=0.7.0-castbox.6`；inventory 与 ownership 0 错误 | 不代替远端 npm 发布或完整兼容矩阵 |
| `V2` | R734-05 / R734-07 / AC734-05 / AC734-07 | `check-skill-packages.sh --root . --mode source --json` 与 `--mode installed --json`；`check-dogfood-overlay-drift.sh --repo .`；`verify_dogfood_platform_selection.py --repo . --json`；`verify_dogfood_upstream_projection.py --repo-root . --fork-source /tmp/trellis-fork-313ff7a0 --json`；`cmp -s` 核对 `contract.md` canonical 与四处 dogfood/平台副本；递归扫描 `.new`/`.bak`；检查 `.codex/skills/` | 全部 `ok`/`passed` 且 0 错误、0 冲突、0 sidecar；`contract.md` 五处字节完全一致；`.codex/skills/` 无 `guru-*` | `local_candidate` 保留 `unverified=["formal_fork_source_lock"]` |
| `V3` | R734-06 / AC734-06 | 直接冒烟同步后真实 dogfood Hook 脚本：Claude `PreToolUse(Agent)`、`SessionStart(resume)` 与带外部 `TRELLIS_CONTEXT_ID` 跨会话隔离；Antigravity `PreToolUse(invoke_subagent)` 下 `browser` 与 `image-generator` 纯透传、`self` 与 `research` 精简注入与外部 `TRELLIS_CONTEXT_ID` 跨会话隔离；Cursor `preToolUse(Subagent)` 通用静默透传与 `trellis-research` 角色注入对照；Codex `SessionStart` 与 `SubagentStart(default)`；以及 `test_dogfood_platform_selection`、`test_verify_dogfood_upstream_projection`、`test_codex_shared_skill_migration`（指向隔离模板） | Claude/Antigravity 外部 `TRELLIS_CONTEXT_ID` 不被借用；Antigravity `browser`/`image-generator` 返回 `{"decision":"allow"}` 且零 `Prompt` 改写、`self`/`research` 返回 `decision=allow` + `# Trellis Workspace Context` 且无 PRD 转储；Cursor `Subagent` 静默透传、`trellis-research` 正常注入；Codex 两项正常输出；全部单测通过 | 脚本冒烟不代替外部业务仓生产 IDE 会话端到端验收 |
| `V4` | R734-05..08 / AC734-05..08 | 清理 `/tmp/trellis-fork-313ff7a0`；核对两共享主 checkout 保持 0 修改；核对第 0 代贡献 `734-adopt-upstream-hooks-traceability/` 0 修改；`git diff --check`；`task.py validate` | 主 checkout 干净；gen-0 贡献未改；零空白错误；context JSONL 校验通过 | — |
| `V5` | R734-07 / R734-08 / AC734-07 / AC734-08 | 完整回读 `docs/architecture/04-integrations/review-execution.md`、Architecture 隔离贡献、RDT gen-1 隔离贡献与三层 `native-compatibility.md`；核对所有共享 README/index/ADR 0 修改 | 三层 RDT 与 Architecture 单元跨层一致，四项 P3-1 追溯勘误完整闭合，状态 `integrated_pending_review` 待提交后独立 Review 审查 | 知识整合不替代提交后独立 Review |

## 9. Canonical 引用、本轮差额与实际未决项

- **Architecture Baseline**：命中 `docs/architecture/04-integrations/review-execution.md`（`guru-review-execution-boundary`），已创建隔离贡献 `docs/architecture/contributions/734-generic-subagent-prelude-invariant.md` 及完整 proposed leaf，经独立 `final_plan` 评估后于提交前完成 `final_integration` 回读；沿用既有三份 ADR，不新增 ADR。
- **Requirements / Design / Test SSOT**：命中 `docs/{requirements,design,test}/current/native-compatibility.md`；保持 gen-0 贡献不可变，新建 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/` 并于提交前整合回读。
- **实际未决项**：无。
