# D1：采纳上游 castbox/Trellis#75 Hook 能力、同步四平台投影与 #734 追溯收敛实施与验证计划

## 1. 输入与引用

- **整体范围**：`.trellis/tasks/12-15-734-adopt-upstream-hooks-traceability/prd.md`（`R734-01..R734-04` 及 `#734` 原始条目收敛映射总表）。
- **本批规划与来源设计处置**：
  - `deliveries/98c5150f-00d1-45f3-87f5-74ca11a0c229/prd.md`（本批目标、起点、边界与 AC734-01..04）。
  - `deliveries/98c5150f-00d1-45f3-87f5-74ca11a0c229/design.md` §3（唯一来源设计处置矩阵，不在此重复）及 §4–§8。
- **共享写作与规划合同**：
  - `.trellis/spec/workflow/clear-technical-writing.md`（清晰技术写作规则）。
  - `.trellis/guru-team/skills/packages/guru-author-task-plan/references/planning-body.md` 及 Delivery 模板。
  - `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 与 `#validation-scope-ownership`（定向验证边界）。
  - `.trellis/guru-team/skills/packages/guru-upgrade-tools/references/contract.md`（单 checkout tools-only 维护合同）。
  - `.trellis/guru-team/skills/packages/guru-maintain-requirements-design-test-ssot/references/current-knowledge.md`（RDT 完整单元整合规则）。
- **起点与前序事实**：本批为首个切片 D1，无前序 Delivery；开发基线 `B = origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`；前置子项 `#778`、`#779`、`#975`、`#976` 与 `castbox/Trellis#75`（`d58304c6`、CI `49316054576`）均已验证关闭。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 原责任 Owner | 实际文件 / 目标 | 改动行为与完成观察 |
| --- | --- | --- | --- | --- |
| `S1` | Phase 1 Activation (`delivery_started`) | Canonical source lock 维护 | `trellis/presets/guru-team/source/trellis-source.json` | 更新 `commit=d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`、`parents=["51c4adcfa9358bc0994bd42258fae6fb8a67c222","54c031b1b5091c2536642adfea8159d3fc41162b"]`、`tree=cb4be58ab9f928d4d7ded60e0807b0fb30619984`、`ci_run_id=49316054576`（保留 `cli_version=0.7.0-castbox.6`、`package_manager=pnpm@10.32.1`）；每次写入前执行 `check-task-checkout-boundary.sh` |
| `S2` | `S1` | 隔离 Fork 构建准备 | 仓库外临时目录 `/tmp/trellis-fork-d58304c6` | 按 `trellis/presets/guru-team/README.md#构建所选-fork` 克隆 `https://github.com/castbox/Trellis.git`，detach 检出 `d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`，执行 `pnpm install --frozen-lockfile && pnpm build`，写 `packages/cli/dist/.guru-source-commit`，并运行 `validate_fork_source` 通过；不触碰 `/Users/wumengye/Documents/GoProjects/Trellis` |
| `S3` | `S1`, `S2` | `guru-upgrade-tools`（source-loaded `install` + `local_candidate`） | 本 worktree `.codex/hooks.json`、`.codex/hooks/session-start.py`、`.claude/settings.json`、`.agents/.claude/.codex/.cursor/hooks/inject-subagent-context.py`、`.trellis/.template-hashes.json`、`.trellis/guru-team/trellis-source.json`、`.trellis/guru-team/extension.json` 等受管资产 | 依次运行 `preview.sh` -> 审阅构造 `private-prepare.json`（保留 `AGENTS.md` 用户指令且 `action=custom`，显式采用 `d58304c6` 官方 Hook 配置更新且核对无用户键丢失，四默认平台 `[antigravity,claude,codex,cursor]`）-> `prepare.sh` -> `invoke.sh`，取得 `tools_upgraded`（`unverified=["formal_fork_source_lock"]`）；确认零 `.new`/`.bak` sidecar |
| `S4` | `S3` | 工程自检 | 见 §3 `V1`–`V4` | 执行全部定向校验与相关单测，记录真实命令、输入与观察结果；如有失败先修复并复测受影响项 |
| `S5` | `S4` | `guru-maintain-requirements-design-test-ssot`（`task_impact_sync` -> `promotion`） | `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/{manifest.yaml,requirements.md,design.md,test.md,traceability.md}` 与 `docs/{requirements,design,test}/current/native-compatibility.md` | 编写隔离 contribution 并经原 RDT owner 整合至三层 `native-compatibility.md`（新增 `R734/D734/T734` 记录 `d58304c6` 来源锁采纳与 `#734` 全量条目收敛映射），完成全部文件回读并保持共享 README 不变 |
| `S6` | `S4`, `S5` | `guru-create-task-commit` -> 独立 `guru-review-branch` -> `guru-publish-task-delivery` | 固定本地候选 commit `H` -> Ready PR（`Refs #734`） | 按原副作用确认边界执行本地提交、构造固定 `B..H` 候选并 `begin_check`、派发新独立 Reviewer 完成 committed Architecture 与完整 Branch Review、完成 Publication 准备与确认发布 Ready PR，等待 `Targeted native CI` 全绿及 `MERGEABLE / CLEAN` 后在 PR 合并前停止 |

## 3. 验证入口、输入与预期观察

按 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 排序执行以下定向检查（规划阶段不预填通过）：

1. **`V1`（来源锁、构建与清单校验，对应 `AC734-01`）**：
   - `python3 -m json.tool trellis/presets/guru-team/source/trellis-source.json`
   - `cmp -s trellis/presets/guru-team/source/trellis-source.json .trellis/guru-team/trellis-source.json`
   - Python 调用 `verify_trellis_compatibility_matrix.validate_fork_source(Path("."), Path("/tmp/trellis-fork-d58304c6"))`
   - `trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`
   - `python3 -m unittest discover -s trellis/presets/guru-team/scripts/python -p "test_guru_platform_inventory.py"` / `test_upstream_ownership.py` / `test_fork_preparation.py`
   - 预期观察：来源锁与隔离构建/CI `49316054576` 匹配；canonical 与 installed 字节一致；ownership 与全部相关单测通过。
2. **`V2`（Dogfood 投影、官方模板 hash 与零 sidecar，对应 `AC734-02`）**：
   - `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`
   - `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=.trellis/guru-team bash .trellis/guru-team/runtime/resolve-python.sh . .trellis/guru-team/runtime -m runtime.validate --root . --mode installed --json`
   - `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=trellis/skills/guru-team bash trellis/skills/guru-team/runtime/resolve-python.sh . trellis/skills/guru-team/runtime -m runtime.validate --root . --mode source --json`
   - `python3 trellis/presets/guru-team/scripts/python/verify_dogfood_platform_selection.py --repo . --json`
   - `python3 trellis/presets/guru-team/scripts/python/verify_dogfood_upstream_projection.py --repo-root . --fork-source /tmp/trellis-fork-d58304c6 --json`
   - 递归检查无 `.new`/`.bak` sidecar 且 `.codex/skills/` 无 `guru-*` 目录或文件。
   - 预期观察：全部返回 `ok`/`passed`、`errors: []`，零漂移、零 sidecar、`.codex/skills/` 干净。
3. **`V3`（Hook 脚本行为抽测与相关单测，对应 `AC734-02`）**：
   - 核对 `.codex/hooks.json`（含 `SessionStart`、无白名单 `SubagentStart`）、`.claude/settings.json`（`SessionStart` 含 `resume`）、`.codex/hooks/session-start.py` 及四平台 `inject-subagent-context.py`。
   - 用本地临时 JSON stdin 实际执行 `.codex/hooks/session-start.py`、`.codex/hooks/inject-subagent-context.py`（通用 `default` 角色）、`.claude/hooks/inject-subagent-context.py`（通用 `Explore` 角色）与 `.agents/hooks/inject-subagent-context.py`（通用 `research` 角色），验证真实输出含简洁 `# Trellis Workspace Context` 且 Antigravity 显式输出 `"decision": "allow"`，不伪造 `trellis-*` 角色。
   - 运行 `test_dogfood_platform_selection.py`、`test_verify_dogfood_upstream_projection.py`、`test_codex_shared_skill_migration.py`。
   - 预期观察：所有 Hook 抽测与单测通过。
4. **`V4`（隔离边界、语法与规范校验，对应 `AC734-03`）**：
   - 检查 `/Users/wumengye/Documents/GoProjects/guru-trellis` 与 `/Users/wumengye/Documents/GoProjects/Trellis` 的 `git status --short` 与 `git rev-parse HEAD`。
   - `git diff --check`、`python3 ./.trellis/scripts/task.py validate .trellis/tasks/12-15-734-adopt-upstream-hooks-traceability`。
   - 预期观察：两个共享主 checkout 保持原 `HEAD` 且 clean；diff 零格式错误；task 校验通过；完整 diff 无任何已退出防御性机制。
5. **`V5`（RDT 整合回读，对应 `AC734-04`）**：
   - 完整回读 contribution 5 文件与 `docs/{requirements,design,test}/current/native-compatibility.md`，核对 `git diff --name-only` 未修改任何 `README.md`。
- **未验证边界**：不执行完整多平台 Throwaway installer 升级/Release 矩阵、npm/tag 发布与真实外部业务仓部署；`guru-upgrade-tools` 的 `local_candidate` 同步保留 `unverified=["formal_fork_source_lock"]` 边界。

## 4. 停止条件与适用回退点

- **停止条件**：
  - 隔离 Fork 克隆/构建失败、commit/tree/CI 校验失配或 `guru-upgrade-tools` 遇到无法自动消解的受管冲突/sidecar 时立即停止并报告原诊断。
  - 若 `V1`–`V5` 全部通过且无未解释失败，即停止追加验证并进入 `TaskCommit` 与独立 `guru-review-branch`。
  - 在 `guru-create-task-commit`、`guru-publish-task-delivery`（远端 push/PR 创建）及 **PR 合并前** 严格遵守各自副作用确认边界与执行段停止边界。
- **适用回退点**：`guru-upgrade-tools` 写入前冻结完整 preimage 与 `recovery_ref`，如发生异常可由同源 `rollback` 恢复；无数据库或已发布数据结构迁移，因此无需数据回滚脚本；共享主 checkout 全程只读不受影响。

## 5. Delivery Policy（唯一）

- **Policy 类型**：`full`
- **Task 整体范围**：`R734-01`（精确更新上游来源锁至 `castbox/Trellis@d58304c6`）、`R734-02`（经 `guru-upgrade-tools` 同步 dogfood 与四默认平台投影）、`R734-03`（`#734` 追溯收敛与 RDT SSOT 整合）、`R734-04`（严守非防御性收敛边界）。
- **本批（D1）覆盖与独立交付条件**：本批完整覆盖 `R734-01..R734-04`，无剩余业务切片（`remaining_work = []`）；经 `V1`–`V5` 工程验证、RDT 整合回读、固定本地提交、独立 committed Architecture & `guru-review-branch` 通过、`Targeted native CI` 全绿后即具备独立交付与合并条件。
- **验证边界与整体 Completion 条件**：定向验证覆盖本轮差额，完整多平台 Release 矩阵与外部业务部署维持未验证边界；D1 PR 合并不等于 Task Completion，合并后仍须由整任务 `guru-review-task-completion`、`guru-complete-task-closure`、`guru-finish-task` 与 `guru-cleanup-task-resources` 完成终态收口。

## 6. Docs SSOT Plan（唯一）

- **Strategy**：`delta_first`
- **命中的 Canonical Authority 与实际差额**：
  - Requirements：`docs/requirements/current/native-compatibility.md`（新增 `R734-01..04` 接续 `R687/R752` 来源锁采纳并记录 `#734` 收敛映射）
  - Design：`docs/design/current/native-compatibility.md`（新增 `D734-01..02` 记录来源锁与 `guru-upgrade-tools` 同步边界）
  - Test：`docs/test/current/native-compatibility.md`（新增 `T734-01..03` 定向验证策略；实际命令与结果单写于 contribution `test.md`）
  - Architecture：`docs/architecture/04-integrations/distribution.md`（经独立 `candidate_assessment` 判定 `no_architecture_impact`，不改 `docs/architecture/`，不创建空 Architecture contribution 或 ADR）
- **原 Writer、直接 Consumer 与晋升时点**：
  - 原 Writer：`guru-maintain-requirements-design-test-ssot`（先写隔离贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/`，在 `S4` 工程验证完成后、本地 `TaskCommit` 前执行 `promotion(stage=final_integration)` 写入三层 `native-compatibility.md` 并完整回读，状态为 `integrated_pending_review`）。
  - 直接 Consumer：本地 `TaskCommit` -> 固定 `B..H` 独立 `guru-review-branch`（复核实际 before/after 与全部 RDT 写入）-> 后续整任务 `guru-review-task-completion`。
  - 导航约束：不修改 `docs/{requirements,design,test}/README.md` 与 `current/README.md`。
