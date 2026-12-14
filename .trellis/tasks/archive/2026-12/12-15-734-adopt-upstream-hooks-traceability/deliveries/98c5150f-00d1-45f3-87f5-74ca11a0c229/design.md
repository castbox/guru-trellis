# D1：采纳上游 castbox/Trellis#75 Hook 能力、同步四平台投影与 #734 追溯收敛设计

## 1. 设计目标、需求承接与内容基线

本设计承接 D1 需求 `R734-01..R734-04`、场景 `SC734-01..SC734-03` 与验收 `AC734-01..AC734-04`（见 `deliveries/98c5150f-00d1-45f3-87f5-74ca11a0c229/prd.md`），服务 Task 根 PRD 全部收敛范围。

- **Development Baseline `B`**：`origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`（由 `guru-sync-base:operation=read` 固定，`guru-create-task` 绑定至分支 `feat/734-adopt-upstream-hooks-traceability` 与隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/734-adopt-upstream-hooks-traceability`）。
- **Planning `H0`**：`fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`（初始规划时尚无业务提交）；后续 Phase 2 实施完成后通过 `guru-create-task-commit` 形成固定本地审查候选 `H`，PR 目标分支为 `castbox/guru-trellis:main`（`Refs #734`，不自动关闭 `#734`）。
- **阶段适用 Architecture Authority 与前置独立评估结果**：
  - Architecture Baseline：`docs/architecture/README.md`（`guru-trellis-architecture`、`active`）
  - Design Constitution：`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`、`current`）
  - Change Contract：`docs/architecture/06-governance/change-contract.md`（`guru-trellis-architecture-change-contract-v1`、`guru-trellis-architecture-change-concerns-v1`）
  - 独立 Architecture `candidate_assessment`（`c78adf70-2b32-46e2-8f1d-654cc9620213`）：返回 `baseline_current`、`impact_kind=no_architecture_impact`，确认来源锁更新、经 `guru-upgrade-tools` 同步四默认平台与 RDT `native-compatibility.md` 整合均遵循既有 `ARCH-INT-014/023/050/060` 边界，无架构变更或 ADR 负担；最终规划仍须经独立 `final_plan` 评估。

## 2. 当前系统、边界与目标差额

- **当前事实（基线 `fe7abe508`）**：
  - 本批为首个切片 D1，无前序 Delivery。
  - `trellis/presets/guru-team/source/trellis-source.json` 与 `.trellis/guru-team/trellis-source.json` 锁定于 `51c4adcfa9358bc0994bd42258fae6fb8a67c222`（tree `e86530eaff4bbb9b41589c211a4aa44d80c03057`，CI `49246005963`，`cli_version: 0.7.0-castbox.6`）。
  - 本仓 `.codex/hooks.json` 未注册 `SessionStart` 且 `SubagentStart` 带有窄白名单 `matcher: "^(?:trellis-implement|trellis-check|trellis-research)$"`；`.claude/settings.json` 的 `SessionStart` 仅含 `startup`/`clear`/`compact`（缺少 `resume`）；`.agents/.claude/.codex/.cursor/hooks/inject-subagent-context.py` 仍使用 `AGENTS_ALL` 硬白名单；`.codex/hooks/session-start.py` 尚未具备 `cwd` 上溯与非字符串守卫。
  - `docs/{requirements,design,test}/current/native-compatibility.md` 最新来源锁停留在历史记录，尚未登记 `d58304c6` 采纳与 `#734` 分拆收敛映射。
- **目标状态与本批差额**：
  1. `trellis/presets/guru-team/source/trellis-source.json` 更新为 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`、parents `[51c4adcfa9358bc0994bd42258fae6fb8a67c222, 54c031b1b5091c2536642adfea8159d3fc41162b]`、CI `49316054576`、`cli_version: 0.7.0-castbox.6`、`package_manager: pnpm@10.32.1`）。
  2. 在隔离临时目录 `/tmp/trellis-fork-d58304c6` 检出并构建 `castbox/Trellis@d58304c6`（不改动 `/Users/wumengye/Documents/GoProjects/Trellis` 主 checkout），经 `guru-upgrade-tools`（`install` + `local_candidate`）更新本 worktree 的上游模板与 Guru 受管投影：
     - 四默认平台（`antigravity`、`claude`、`codex`、`cursor`）同步接收上游模板与 `.trellis/.template-hashes.json` 更新；
     - 精确行为边界：`.codex/hooks.json` 新增 `SessionStart` 并移除 `SubagentStart` 角色白名单 matcher；`.codex/hooks/session-start.py` 获得 `cwd` 上溯与非字符串守卫；`.claude/settings.json` 新增 `SessionStart(resume)`；四平台共享的 `inject-subagent-context.py` 文件同步至 `d58304c6` 版本，其中通用子代理上下文注入（`GENERIC_SUBAGENT_PLATFORMS = ("codex", "claude", "antigravity")`）在 Codex、Claude Code、Antigravity 生效（Antigravity 所有 `PreToolUse` 出口显式返回 `decision: allow`），Cursor 通用子代理保持原静默行为不回归；
     - `.trellis/guru-team/trellis-source.json` 与 canonical 同步，`.trellis/guru-team/extension.json` 由原 installer 重新生成。
  3. 新增隔离 RDT 贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 并经原 RDT owner 整合至 `docs/{requirements,design,test}/current/native-compatibility.md`。
- **不改边界**：不改 `ai-tools.ts` pinned inventory（`guru_platform_inventory.py`、`platform_projection_contract.py`、`upstream-ownership.json`、`trellis/guru-team-extension.json`）；不改公共 Guru Skill Interface/schema/workflow；不改 `docs/architecture/`；不触碰共享主 checkout；不回流任何已退出防御性机制。

## 3. 来源设计处置（唯一）

本批唯一规范性来源设计约束为上游 `castbox/Trellis#75`（PR `#77` @ `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`）交付的模板与构建合同，以及 `#734` 收敛后的非防御性范围约束。逐项处置如下：

| 来源定位 / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由与影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- |
| `castbox/Trellis` PR `#77` (`d58304c6`) `codex/hooks.json` + `codex/hooks/session-start.py` | 注册 Codex `SessionStart`、移除 `SubagentStart` 角色白名单 matcher、硬化 `cwd` 根目录上溯 | `retain` | 本设计 §2/§4/§6、`implement.md` Step S2/S3、V2/V3 | 上游已合并且 CI `49316054576` 通过；经 `guru-upgrade-tools` 直接由上游公有维护 API 投影到 `.codex/`，无 Guru patch | 已合并关闭（`castbox/Trellis#75`） |
| `castbox/Trellis` PR `#77` (`d58304c6`) `claude/settings.json` | 在 `SessionStart` 新增 `resume` matcher（与 `startup`/`clear`/`compact` 并列） | `retain` | 本设计 §2/§4/§6、`implement.md` Step S2/S3、V2/V3 | 经 `guru-upgrade-tools` 投影到 `.claude/settings.json`，保留既有用户/平台键 | 已合并关闭（`castbox/Trellis#75`） |
| `castbox/Trellis` PR `#77` (`d58304c6`) `shared-hooks/inject-subagent-context.py` | 解耦 `AGENTS_ALL` 白名单；`KNOWN_TRELLIS_AGENTS` 保持原隔离注入；`codex`/`claude`/`antigravity` 通用子代理接收简洁工作区定位（不内联 PRD/任务叙事），Antigravity 显式 `decision: allow`，Cursor 保持原静默 | `retain` | 本设计 §2/§4/§8、`implement.md` Step S3、V3 | 经 `guru-upgrade-tools` 同步到 `.agents/.claude/.codex/.cursor/hooks/inject-subagent-context.py`，不破坏独立评审首读隔离 | 已合并关闭（`castbox/Trellis#75`） |
| `castbox/Trellis` `packages/cli/src/types/ai-tools.ts#AI_TOOLS`（PR `#77` 未变更） | 22 个上游平台描述符未变化 | `retain` | 本设计 §2/§4 | 保留既有 `51c4adcf / trellis-ai-tools-2026-12-14` pinned inventory，避免无依据改动四个清单文件 | 无需上游改动 |
| 原 `#734` 草稿 B1–B4 防御性机制与 `scope_too_large` 第五出口 | 调用预算、消息台账、20+3、`handoff-write`、30 KB 守卫、spawn 守卫、锁、重跑上限、轮询阶梯、第五出口 | `reject` | Task 根 PRD §5 映射总表、RDT `native-compatibility.md` `R734-03/04` | 已于分拆收敛阶段明确退出（`castbox/Trellis#76` 关闭 `NOT_PLANNED`），本轮严禁回流 | 已由提出人/协调收敛及 `castbox/Trellis#76` (`NOT_PLANNED`) 处理完毕 |

## 4. 模块、职责与设计取舍

| 模块 / Owner | 输入 | 行为 | 输出与改动文件 | 边界 |
| --- | --- | --- | --- | --- |
| Canonical source lock (`trellis/presets/guru-team/source/trellis-source.json`) | 上游精确合并提交 `d58304c6` 元数据与 CI run `49316054576` | 更新单一来源锁 JSON | `trellis/presets/guru-team/source/trellis-source.json` | 唯一框架来源锁；不改 `ai-tools.ts` pinned inventory |
| 隔离上游 Fork 构建（`/tmp/trellis-fork-d58304c6`） | `trellis-source.json` 的 `repository` 与 `commit` | 按 `trellis/presets/guru-team/README.md#构建所选-fork` 克隆、检出、`pnpm install --frozen-lockfile && pnpm build`、写入 `packages/cli/dist/.guru-source-commit` | 仓库外临时目录中的匹配 CLI/Core 包与 build marker | 不触碰 `/Users/wumengye/Documents/GoProjects/Trellis` 主 checkout；不入仓 |
| `guru-upgrade-tools`（source-loaded `install` + `local_candidate`） | 本 worktree canonical source + 隔离上游 `d58304c6` CLI/Core descriptor + `selected_platforms=[antigravity,claude,codex,cursor]` + 审阅后的 `tools_input`（含 `AGENTS.md` `action=custom` 基线） | 执行 `preview.sh` -> `prepare.sh` -> `invoke.sh`；上游公有维护 API 更新四平台官方 Hook 模板与 `.trellis/.template-hashes.json`，Guru preset 更新 `.trellis/guru-team/trellis-source.json`、`extension.json` 及受管投影 | 本 worktree 的 `.codex/hooks.json`、`.codex/hooks/session-start.py`、`.claude/settings.json`、`.agents/.claude/.codex/.cursor/hooks/inject-subagent-context.py`、`.trellis/.template-hashes.json`、`.trellis/guru-team/trellis-source.json`、`.trellis/guru-team/extension.json` | 保留 `.trellis/tasks/`、当前 session、peer worktree pointer 与 `AGENTS.md` 用户指令；声明 `unverified=[formal_fork_source_lock]`；不手工 patch 上游文件 |
| `guru-maintain-requirements-design-test-ssot` (`task_impact_sync` + `promotion`) | 工程验证完成后的实际采纳结果与 `#734` 收敛映射 | 先写隔离 contribution（`docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/`），再在 `TaskCommit` 前整合至 `docs/{requirements,design,test}/current/native-compatibility.md` 并完整回读 | contribution 5 文件 + `docs/{requirements,design,test}/current/native-compatibility.md` | 不改 `docs/{requirements,design,test}/README.md`、`current/README.md` 或 `docs/architecture/`；整合态为 `integrated_pending_review` |

**设计取舍**：
- 选择在 `/tmp/trellis-fork-d58304c6` 独立克隆构建而非直接 `git fetch` 到 `/Users/wumengye/Documents/GoProjects/Trellis`：彻底满足“不改动共享主 checkout”的硬约束，且 `validate_fork_source` 与 `verify_dogfood_upstream_projection.py` 均接受显式 `--fork-source` 路径。
- 选择保留 `ai-tools.ts` pinned inventory（`51c4adcf`）而不机械修改 4 个清单文件：PR `#77` 未触及 `ai-tools.ts`，且所有校验器均未将其与 `trellis-source.json` 耦合，符合 `minimum-necessary-complexity`。
- 选择经 `guru-upgrade-tools` 的 `local_candidate` 同步本 worktree 而非直接 `apply.sh` 或手工复制 Hook：既满足单 checkout 保留当前活跃 Task/session 状态的要求，又确保全部官方模板通过上游公有维护 API 写入并由 `.trellis/.template-hashes.json` 精确追踪。

## 5. 接口与数据

本批无新增或变更的公共 Guru Skill Interface、typed exit、JSON schema、Task/Delivery 数据字段或配置项。

- **沿用的既有公开接口链路**：
  - `guru-upgrade-tools`: `preview.sh --root <worktree> --input <install-input> --upstream-source <descriptor>` -> `prepare.sh` -> `invoke.sh --root <worktree> --input <install-input> --plan <frozen-plan>` -> `tools_upgraded`（`unverified=["formal_fork_source_lock"]`）。
  - `guru-maintain-requirements-design-test-ssot`: `task_impact_sync(schema_version="3.0", stage="phase2")` -> `candidate_ready` -> `promotion(schema_version="3.0", stage="final_integration")` -> `ssot_current`。
  - `guru-create-task-commit:delivery_pre_review_commit` -> `construct-delivery-candidate.sh` + `begin_check` -> 独立 `guru-review-branch:delivery_branch_review` -> `guru-maintain-architecture-baseline(stage=publication)` -> `guru-publish-task-delivery`。

## 6. 状态、顺序、正常与失败流程

执行严格按以下顺序串联（无新增状态机）：
1. **S1 更新 canonical source lock**：写入 `trellis/presets/guru-team/source/trellis-source.json` 并核对 JSON 合法性。
2. **S2 准备隔离上游 Fork 构建**：在 `/tmp/trellis-fork-d58304c6` 克隆并检出 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`，执行 `pnpm install --frozen-lockfile && pnpm build`，写入 `packages/cli/dist/.guru-source-commit`，运行 `validate_fork_source` 验证 commit/parents/tree/CI `49316054576`/templates/CLI 版本全部通过。
3. **S3 经 `guru-upgrade-tools` 同步 dogfood 与四平台投影**：
   - 正常路径：计算隔离构建的 `cli_digest`/`core_digest` -> 运行 `preview.sh` 检查所有上游待更新文件（`.codex/hooks.json`、`.codex/hooks/session-start.py`、`.claude/settings.json`、四平台 `inject-subagent-context.py`）与 Guru 受管差额（`.trellis/guru-team/trellis-source.json`）及 `AGENTS.md` 原文 -> 审阅构造 `private-prepare.json`（对预期更新的官方 Hook 配置文件若因可编辑配置默认 preserve 则显式选择更新到上游新模板、同时核对不丢失用户自定义键；`AGENTS.md` 使用 `action=custom` 原文）-> 运行 `prepare.sh` 冻结计划 -> 运行 `invoke.sh` 执行并验证 `tools_upgraded`。
   - 失败/冲突路径：若产生 `resume_required` 或任何 `.new`/`.bak` sidecar，停止不覆盖，按 `guru-upgrade-tools` 原恢复/冲突合同逐项审阅处置，确保零 sidecar 后再进入校验。
4. **S4 定向工程验证**：执行 §8 全部定向检查与单测，确认零漂移、零 sidecar、`.codex/skills/` 干净、新 Hook 行为符合 `d58304c6`、共享主 checkout 零变更。
5. **S5 RDT SSOT 整合与回读**：编写隔离 contribution 并通过 `guru-maintain-requirements-design-test-ssot`（`task_impact_sync` -> `promotion`）整合至 `docs/{requirements,design,test}/current/native-compatibility.md` 并完整回读。
6. **S6 固定提交与独立完整 Review / 发布**：`guru-create-task-commit`（展示精确提交计划并按合同确认）-> 独立 `guru-review-branch`（含 committed Architecture 评估）-> Publication 准备与确认发布 Ready PR（`Refs #734`）-> 等待 `Targeted native CI` 全绿且 `MERGEABLE / CLEAN` 后在 **PR 合并前停止**。

## 7. 恢复、兼容、迁移与集成

- **恢复点**：`guru-upgrade-tools` 若中断保留 git-private `recovery_ref` 供同源 `resume` / `rollback`；RDT `promotion` 按 expected-current 与完整回读校验，无部分写入容忍；`guru-create-task-commit` 与 `guru-publish-task-delivery` 各自保留同操作恢复合同。
- **已发布 consumer 兼容**：无公共 Skill API、schema、typed exit 或 Task/Delivery 数据模型变化，因此无需数据迁移或兼容双读；已发布旧版本（如 `v0.7.0-guru.14`）升级迁移路径不受影响。
- **前后 Delivery 集成**：本批 D1 完整覆盖全部收敛范围，无后继业务切片集成接口；合并后由整任务 Completion 与 Closure 承接收口。

## 8. 验证设计

按 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 与 `#validation-scope-ownership`，仅执行证明本轮差额所需的最小充分定向验证集，不重复无依据断言，不扩展为完整多平台 Release / Throwaway 矩阵：

| 验证 ID | 对应要求 / AC | 测试层 | 入口与输入 | 预期可观察结果 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| `V1` | R734-01 / AC734-01 | 确定性来源锁与清单校验 | `validate_fork_source(worktree, /tmp/trellis-fork-d58304c6)`、`test_guru_platform_inventory.py`、`test_upstream_ownership.py`、`check-upstream-ownership.sh --repo . --json`、`test_fork_preparation.py` | 上游 commit/parents/tree/CI `49316054576`/build marker/模板字节/CLI `0.7.0-castbox.6` 匹配；canonical 与 installed `trellis-source.json` 字节一致；inventory 与 ownership 校验全通过 | 证明来源锁与本地隔离构建匹配，不代替远端 npm 发布或完整兼容矩阵 |
| `V2` | R734-02 / AC734-02 | Dogfood 投影与漂移校验 | `check-dogfood-overlay-drift.sh --repo .`、`runtime.validate --root . --mode source --json`、`runtime.validate --root . --mode installed --json`、`verify_dogfood_platform_selection.py --repo . --json`、`verify_dogfood_upstream_projection.py --repo-root . --fork-source /tmp/trellis-fork-d58304c6 --json`、递归 `.new`/`.bak` 扫描与 `.codex/skills/` 检查 | 全部返回 `ok`/`passed` 且 `errors: []`；官方模板 hash 与 `d58304c6` 一致；零 sidecar；`.codex/skills/` 无 `guru-*` 残留 | 证明本 worktree dogfood 同步完整；`local_candidate` 保留 `unverified=[formal_fork_source_lock]` |
| `V3` | R734-02 / AC734-02 | 同步后 Hook 行为与相关单测 | 检查 `.codex/hooks.json`、`.codex/hooks/session-start.py`、`.claude/settings.json`、四平台 `inject-subagent-context.py` 实际内容，并用本地最小输入直接执行 `.codex/hooks/session-start.py` 与 `.agents/hooks/inject-subagent-context.py` / `.codex/hooks/inject-subagent-context.py` / `.claude/hooks/inject-subagent-context.py` 验证通用子代理注入与 Antigravity `decision: allow`；运行 `test_dogfood_platform_selection.py`、`test_verify_dogfood_upstream_projection.py`、`test_codex_shared_skill_migration.py` | Codex `SessionStart` 正常输出会话上下文；Codex/Claude/Antigravity 通用子代理接收简洁工作区定位且不伪造 `trellis-*` 角色；Antigravity 返回 `decision: allow`；全部单测通过 | 证明本仓同步的 Hook 脚本可执行行为，不代替真实外部业务仓部署验证 |
| `V4` | R734-02 / R734-04 / AC734-03 | 工作区隔离与非防御性审查 | 检查 `/Users/wumengye/Documents/GoProjects/guru-trellis` 与 `/Users/wumengye/Documents/GoProjects/Trellis` 的 `git status`/`HEAD`；`git diff --check`；`task.py validate`；审查完整 diff | 两共享主 checkout 保持原 `HEAD` 且 clean；diff 零空白错误且零已退出防御性机制 | — |
| `V5` | R734-03 / AC734-04 | RDT SSOT 整合与回读 | 完整回读 contribution 与 `docs/{requirements,design,test}/current/native-compatibility.md`，核对 `#734` 映射完整性与共享 README 未改动 | 三层当前单元及追溯表一致，共享 README 未改动，状态为 `integrated_pending_review` 待独立 Review 审查 | 知识整合不替代独立 Branch Review |

停止条件：V1–V5 全部满足且无未解释失败即停止追加实验；若任一检查失败，定位具体原因修复并仅重跑受影响校验。

## 9. Canonical 引用、本轮差额与实际未决项

- **Requirements / Design / Test SSOT**：命中 `docs/{requirements,design,test}/current/native-compatibility.md`（接续 `R687/R752`、`D687/D752`、`T687/T752`）；本轮在 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 编写隔离提案，于工程验证后、`TaskCommit` 前由原 RDT owner 整合写入三层 `native-compatibility.md` 并完整回读，不改根/current README。
- **Architecture Baseline**：命中 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-014/023/050/060`），经独立 `candidate_assessment` 判定 `no_architecture_impact`，不创建 Architecture contribution 或 ADR，不修改 `docs/architecture/`。
- **实际未决项**：无。
