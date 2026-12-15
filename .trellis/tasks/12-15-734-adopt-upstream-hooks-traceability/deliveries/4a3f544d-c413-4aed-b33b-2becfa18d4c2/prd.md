# 第 1 代 D1：采纳上游 castbox/Trellis#75 PR #78 修复、实测四平台 Hook、固化 actual prelude 不变量与收敛追溯需求

## 1. 所属 Task、切片定位与来源依据

- **所属 Task**：`734-adopt-upstream-hooks-traceability`（`lifecycle_generation: 1`，TaskRef `.trellis/tasks/12-15-734-adopt-upstream-hooks-traceability`）
- **当前 Delivery**：`4a3f544d-c413-4aed-b33b-2becfa18d4c2`（`profile: pull_request`，本代唯一业务切片，`Policy=full`）
- **已接受整体范围**：根 `prd.md`（`sha256:60d595121721ec5bdefd2322cfb398d2c011ae8827e3a382aa8a6a46851d78ea`）第 9 节 `R734-05..R734-08`
- **前序交付事实**：
  - 第 0 代（`lifecycle_generation: 0`，PR `#983` `32727d38e1345d1e849a1031af7db29539dcb1b1`、归档 PR `#984` `b87c24257461109d611225a2159049a0890bf759`）已采纳 `castbox/Trellis@d58304c6` 并关闭 `#734`（`CLOSED / COMPLETED`）。
  - Wave-1 三个前置节点均已合并并清理：`castbox/Trellis#75` PR `#78`（`313ff7a0f3a3f900d30e417d13d6675225c72c14`、CI `49478440307` 5/5 success）、`#976` gen-1（PR `#985`/`#987`）、`#975` gen-1（PR `#988`/`#989`）。
- **固定基线**：`origin/main@01585d86b3b0a11fecee96f7f13e857b40bebbcd`（PR 目标 `castbox/guru-trellis:main`，正文仅含 `Refs #734`，不重开也不再次关闭 `#734`）。

## 2. 本切片范围与非范围

**本切片承接锚点（`R734-05..R734-08`）：**
1. **R734-05（采纳上游 PR `#78` 两项 P1 修复并同步四平台 dogfood 投影）**：
   - 更新 `trellis/presets/guru-team/source/trellis-source.json` 至精确上游合并提交 `313ff7a0f3a3f900d30e417d13d6675225c72c14`（`parents=["d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9","abbde9f27b66de205e215a112ddcad9dac330a7a"]`、`tree=61c350435ec041fe2f516aeb3a1b1a1f1eb3689e`、`ci_run_id=49478440307`、`cli_version=0.7.0-castbox.6`、`package_manager=pnpm@10.32.1`）。
   - `packages/cli/src/types/ai-tools.ts` 在 `d58304c6..313ff7a0` 未变更，现有 22 平台 pinned inventory（`51c4adcf` / `trellis-ai-tools-2026-12-14`）保持不变。
   - 在独立隔离临时目录构建 `castbox/Trellis@313ff7a0`（绝不触碰共享 `/Users/wumengye/Documents/GoProjects/Trellis`），经 `validate_fork_source` 核验后，通过 `guru-upgrade-tools`（`preview -> prepare -> invoke`，四默认平台 `antigravity`、`claude`、`codex`、`cursor`）同步 `.trellis/guru-team/trellis-source.json`、四平台受管 hooks 与全部 dogfood 投影（同步完成后清理临时隔离构建目录）。
2. **R734-06（[P2-1] 修正 `T734-03` 真实平台 Hook 事件名并实测验证两项 P1 修复）**：
   - 修正 `docs/test/current/native-compatibility.md` 中 `T734-03` 及本代 RDT 贡献 `test.md`：Claude 使用 `.claude/settings.json` 的 `PreToolUse(Agent|Task)` + `SessionStart(resume)`；Cursor 使用 `.cursor/hooks.json` 的 `preToolUse(Subagent|Task)` + `trellis-research` 对照（移除不存在的 `SubagentStart` / `subagentStart` 名称）。
   - 对同步后的真实 dogfood Hook 脚本执行直接冒烟验证并如实记录输出：
     - Claude：`PreToolUse(Agent)`、`SessionStart(resume)`、外部 `TRELLIS_CONTEXT_ID` 跨会话隔离（不借用其他会话任务）；
     - Antigravity：`PreToolUse(invoke_subagent)` 下 `browser` 与 `image-generator` 纯透传（`{"decision":"allow"}` 且零 `Prompt` 改写）、`self` 与 `research` 正常注入精简上下文、外部 `TRELLIS_CONTEXT_ID` 跨会话隔离；
     - Cursor：`preToolUse(Subagent)` 通用透传（`GENERIC_SUBAGENT_PLATFORMS` 不含 `cursor`）与 `trellis-research` 角色注入对照；
     - Codex：`SessionStart` 与 `SubagentStart(default)`。
3. **R734-07（[P2-3] 在 Architecture Baseline 与 `guru-maintain-architecture-baseline` 明确跨仓 generic subagent hook `actual prelude` 不变量）**：
   - 通过原 Architecture owner（沿用既有 ADR `ADR-POSTCOMMIT-INDEPENDENT-REVIEW`、`ADR-KNOWLEDGE-NAVIGATION-ISOLATION`、`ADR-EXPLICIT-REVIEW-OBJECT`，不新增 ADR）更新 `docs/architecture/04-integrations/review-execution.md` 及 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md`（约 L308–315，同步至 dogfood）：明确四平台 generic subagent hook 仅允许注入精简工作区/任务指针上下文，不得内联任务 PRD/叙事/先前 pass/scope defense，且不得覆盖显式指定的独立审查对象或活动任务定位。
   - 按本仓真实 Architecture 维护流程执行隔离架构贡献、独立架构评估（`candidate_assessment`、`final_plan`、`branch_review`、`publication`）与提交前 `final_integration` 完整回读。
4. **R734-08（[P3-1] 修正 `#734` 追溯映射并更新 RDT Current Unit）**：
   - 保持第 0 代历史贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 完全不可变；
   - 新建第 1 代隔离贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/` 并经原 RDT owner 整合至 `docs/{requirements,design,test}/current/native-compatibility.md`，准确记录：`R2` 退出项为“固定 5 锚点复核触发值（非硬上限）改为语义判断”；`R4` 运行态原始证据路径为 `.trellis/.runtime/guru-team/evidence/<task-id>/`（承接 `#976` gen-1 PR `#985`/`#987`）；`R1/R2` 增补 `#975` gen-1 PR `#988`/`#989` 证据；`B4` 增补 `castbox/Trellis#75` PR `#78`（`313ff7a0`、CI `49478440307`）采纳与两项 P1 修复实测验证。

**明确非范围：**
- 不手工 patch 任何上游 `trellis-*` / Hook 文件，不修改 `castbox/Trellis` 源码；
- 不引入任何已退出的防御性机制（B1–B4 预算/台账/20+3/handoff-write/30 KB 守卫/spawn 守卫/锁/重跑上限/轮询阶梯/`scope_too_large`/设施兜底）；
- 不新增 ADR、不修改公共 Guru Skill Interface/typed exit/schema 或共享 README 索引；
- 不重开 Issue `#734`；不执行完整多平台 Throwaway installer 升级/Release 矩阵、npm/tag 发布或外部业务仓生产升级；不在本执行段合并 PR。

## 3. 场景、边界与独立交付条件

- **SC734-G1-01（上游 PR `#78` 采纳与四平台同步）**：隔离构建 `313ff7a0` 并通过 `validate_fork_source`，结合 `guru-maintain-architecture-baseline/references/contract.md` canonical 更新，经 `guru-upgrade-tools`（`install` + `local_candidate`）一次同步四默认平台受管 hooks、`.trellis/guru-team/trellis-source.json` 与 dogfood Skill 投影，确保零 drift、零 sidecar、`.codex/skills/` 干净。
- **SC734-G1-02（真实平台 Hook 冒烟实测）**：直接执行同步后的四平台 Hook 脚本，覆盖真实注册事件（Claude `PreToolUse(Agent)` + `SessionStart(resume)`、Antigravity `PreToolUse(invoke_subagent)`、Cursor `preToolUse(Subagent|trellis-research)`、Codex `SessionStart` + `SubagentStart`）及两项 P1 修复（外部 `TRELLIS_CONTEXT_ID` 跨会话隔离与 Antigravity `browser`/`image-generator` 纯透传）。
- **SC734-G1-03（Architecture 与 RDT 隔离贡献及预提交整合）**：先在隔离目录分别形成 Architecture 与 RDT gen-1 提案，经独立 Architecture 评估后，在工程验证完成后、`TaskCommit` 前由原 owner 分别执行 `final_integration` 写入与全部文件回读。

## 4. 切片验收与验证要求

- **AC734-05**：canonical/installed `trellis-source.json` 字节一致且精确锁定 `313ff7a0f3a3f900d30e417d13d6675225c72c14` / `tree 61c350435ec041fe2f516aeb3a1b1a1f1eb3689e` / `ci_run_id=49478440307`；`validate_fork_source`、`check-skill-packages.sh`（source + installed）、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、`verify_dogfood_platform_selection.py`、`verify_dogfood_upstream_projection.py`、受影响单元测试全通过；0 `.new`/`.bak` sidecar；`.codex/skills/` 无 `guru-*`。
- **AC734-06**：`T734-03` 真实平台事件名修正准确，四平台全部冒烟用例直接执行并如实记录结果。
- **AC734-07**：`docs/architecture/04-integrations/review-execution.md` 与 canonical/dogfood `guru-maintain-architecture-baseline/references/contract.md` 均完整落地 `actual prelude` 不变量且字节一致，完成隔离架构贡献、独立架构评估（`candidate_assessment`/`final_plan`/`branch_review`/`publication`）与 `final_integration` 回读，不新增 ADR。
- **AC734-08**：第 0 代贡献目录 `734-adopt-upstream-hooks-traceability/` 0 修改，新建第 1 代贡献目录 `734-adopt-upstream-hooks-traceability-gen1/` 并完成三层 `native-compatibility.md` 整合回读；共享主 checkout 保持 0 修改。
