# #734 上游 Hook 能力采纳定向验证策略与实际观察

适用起点：`origin/main@fe7abe5087ae30fde04fdcef4ecfb0b58ed44f1e`。
承接本贡献 [Requirements](requirements.md) `R734-01..R734-04` 与 [Design](design.md) `D734-01..D734-04`，测试策略整合目标为 `docs/test/current/native-compatibility.md`；实际执行记录与未验证边界由本文件单写。

## 策略表

| Identity / 对应 | 入口、输入与可观察结果 |
| --- | --- |
| T734-01 → R734-01 / D734-01 | 核对 canonical 与 installed `trellis-source.json` 字节一致；使用隔离构建 `/tmp/trellis-fork-d58304c6` 运行 `validate_fork_source` 核验 commit/parents/tree/CI `49316054576`/build marker/`template_count=213`/CLI `0.7.0-castbox.6`；运行 `check-upstream-ownership.sh --repo . --json` 及 `test_guru_platform_inventory`、`test_upstream_ownership`、`test_fork_preparation`。 |
| T734-02 → R734-02 / D734-02 | 通过 `guru-upgrade-tools` 完成 `preview -> prepare -> invoke` 并核验 `tools_upgraded`；运行 `check-dogfood-overlay-drift.sh --repo .`、`runtime.validate --root . --mode source --json`、`runtime.validate --root . --mode installed --json`、`verify_dogfood_platform_selection.py --repo . --json`、`verify_dogfood_upstream_projection.py --repo-root . --fork-source /tmp/trellis-fork-d58304c6 --json`；递归扫描 `.new`/`.bak` sidecar 为 0；检查 `.codex/skills/` 无 `guru-*`。 |
| T734-03 → R734-02 / D734-02 | 检查同步后的 `.codex/hooks.json`、`.codex/hooks/session-start.py`、`.claude/settings.json` 与四平台 `inject-subagent-context.py`，并以最小标准输入直接冒烟调用：Codex `session-start.py`、Codex `SubagentStart(default)`、Claude `SubagentStart(Explore)`、Antigravity `PreToolUse`（`toolCall.name=invoke_subagent`, `TypeName=research`）与 Cursor `subagentStart(explore)`；运行 `test_dogfood_platform_selection`、`test_verify_dogfood_upstream_projection`、`test_codex_shared_skill_migration`（设置 `GURU_UPSTREAM_DELIVERY_SCRIPTS` 指向隔离构建模板目录）。 |
| T734-04 → R734-03 / R734-04 / D734-03 / D734-04 | 核对两共享主 checkout 保持原 `HEAD` 且 clean；运行 `git diff --check` 与 `task.py validate`；完整回读本贡献与三层 `native-compatibility.md`，核对 `#734` 映射完整性、共享 README 未修改、无已退出防御性机制引入。 |

## 实际执行观察（观察截止：提交前工程验证，工作区 `734-adopt-upstream-hooks-traceability`）

- **上游隔离构建与来源校验（V1）**：
  - `cmp -s trellis/presets/guru-team/source/trellis-source.json .trellis/guru-team/trellis-source.json`：通过（字节一致）。
  - `validate_fork_source(Path("."), Path("/tmp/trellis-fork-d58304c6"))`：通过（`commit=d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`、`tree=cb4be58ab9f928d4d7ded60e0807b0fb30619984`、`ci_run_id=49316054576`、`cli_version=0.7.0-castbox.6`、`template_count=213`）。
  - `check-upstream-ownership.sh --repo . --json`：通过（`status=ok`、`errors=[]`、`active_skill_count=41`、`dogfood_platforms=["antigravity","claude","codex","cursor"]`、`inventory_source=castbox/Trellis@51c4adcfa9358bc0994bd42258fae6fb8a67c222:packages/cli/src/types/ai-tools.ts#AI_TOOLS`）。
  - 托管 Python 单测 `test_guru_platform_inventory` + `test_upstream_ownership` + `test_fork_preparation` + `test_dogfood_platform_selection` + `test_verify_dogfood_upstream_projection`：43/43 通过；首次组合运行 `test_codex_shared_skill_migration` 中 3 项因未设置 `GURU_UPSTREAM_DELIVERY_SCRIPTS` 抛出夹具前置 `RuntimeError`，显式传入 `/tmp/trellis-fork-d58304c6/packages/cli/dist/templates/trellis/scripts` 后单独运行 `test_codex_shared_skill_migration` 8/8 全部通过。
- **Dogfood 同步与漂移校验（V2）**：
  - `guru-upgrade-tools` `invoke.sh` 返回 `{"exit_id":"tools_upgraded","installed_version":"0.7.0-guru.14","recovery_ref":"f127bc84-7d7b-4d5c-bd1d-edf23b63f99e","unverified":["formal_fork_source_lock"]}`。
  - `check-dogfood-overlay-drift.sh --repo .`：通过（`status=ok`，dogfood 与 canonical 一致）。
  - `runtime.validate --root . --mode source --json`：通过（`active_packages=41`、`commands=122`、`package_test_count=193`）。
  - `runtime.validate --root . --mode installed --json`：通过（`errors=[]`、`conflict_count=0`、`sidecar_count=0`、`overlay_conflict_count=0`、`overlay_sidecar_count=0`、`selected_platforms=["antigravity","claude","codex","cursor"]`）。
  - `verify_dogfood_platform_selection.py --repo . --json`：通过（`status=ok`）。
  - `verify_dogfood_upstream_projection.py --repo-root . --fork-source /tmp/trellis-fork-d58304c6 --json`：通过（`status=ok`、`checked_file_count=204`、`cli_version=0.7.0-castbox.6`、`fork_commit=d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`、`errors=[]`）。
  - 递归 `.new`/`.bak` 扫描结果为空（0 个）；`.codex/skills/` 仅保留仓库私有 `release-guru-trellis-version`，无 `guru-*` 残留。
- **同步后 Hook 冒烟验证（V3）**：
  - `.codex/hooks/session-start.py`：返回 `suppressOutput`/`systemMessage`/`hookSpecificOutput`，`additionalContext` 长度 5256 字符且包含 Trellis 工作区上下文。
  - `.codex/hooks/inject-subagent-context.py`（`SubagentStart`, `agent_type=default`）：返回 `hookSpecificOutput.additionalContext`（530 字符），含 `# Trellis Workspace Context`，未内联 PRD/验收文本（`has_prd_dump=False`）。
  - `.claude/hooks/inject-subagent-context.py`（`SubagentStart`, `agent_type=Explore`）：返回 `hookSpecificOutput.additionalContext`（530 字符），含 `# Trellis Workspace Context`，`has_prd_dump=False`；`.claude/settings.json` 已注册 `SessionStart(resume)`。
  - `.agents/hooks/inject-subagent-context.py`（`PreToolUse`, `toolCall.name=invoke_subagent`, `args.TypeName=research`）：返回 `decision=allow` 与 `overwrite.Prompt`（619 字符），含 `# Trellis Workspace Context`，`has_prd_dump=False`。
  - `.cursor/hooks/inject-subagent-context.py`（`subagentStart`, `subagent_type=explore`）：输出长度 0（保持 Cursor 通用子代理原静默行为）。
- **工作区隔离与基线校验（V4）**：
  - `guru-trellis` 共享主 checkout：`main@163dfd3d505659bf059f3fb0449ea83330da18a7`，工作区 0 修改。
  - `Trellis` 共享主 checkout：`main@51c4adcfa9358bc0994bd42258fae6fb8a67c222`，工作区 0 修改。
  - `git diff --check` 通过；`task.py validate` 校验 `implement.jsonl`（8 项）与 `check.jsonl`（8 项）通过。

## 未验证边界

- 本轮不执行完整多平台 Throwaway installer 升级矩阵、npm/tag 发布或真实外部业务仓库生产升级（归专门兼容性矩阵 / Release Issue）。
- 本轮 `guru-upgrade-tools` 采用本地未提交 canonical 变更，按合同运行 `local_candidate` 模式并保留 `unverified: ["formal_fork_source_lock"]` 边界（本地已单独对隔离构建完成 `validate_fork_source` 与 `verify_dogfood_upstream_projection` 校验）。
- 本轮 Hook 冒烟验证直接调用同步后的 Python 脚本入口，不代替在真实外部业务仓启动多平台 IDE 生产会话的端到端验收。
- 知识整合与本测试记录不替代提交后的独立 `guru-review-branch`、CI 执行或整任务 `Task Completion`。
