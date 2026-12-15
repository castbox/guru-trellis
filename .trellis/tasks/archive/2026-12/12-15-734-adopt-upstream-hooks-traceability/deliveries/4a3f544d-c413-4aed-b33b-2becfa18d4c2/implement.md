# 第 1 代 D1：实施与验证计划

## 1. 切片标识、Policy 与基线

- **Task / Delivery**：`734-adopt-upstream-hooks-traceability`（`lifecycle_generation: 1`）/ `4a3f544d-c413-4aed-b33b-2becfa18d4c2`（`profile: pull_request`）
- **Delivery Policy**：`full`（本代唯一业务切片，完整覆盖第 1 代全部已接受范围 `R734-05..R734-08`，`remaining_work_refs: []`）
- **固定基线 `B`**：`origin/main@01585d86b3b0a11fecee96f7f13e857b40bebbcd`
- **目标分支与隔离 worktree**：`feat/734-adopt-upstream-hooks-traceability-gen1` / `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/734-adopt-upstream-hooks-traceability-gen1`

## 2. 实施步骤清单

1. **S1（更新两项 canonical 源文件）**：
   - 更新 `trellis/presets/guru-team/source/trellis-source.json` 锁定至 `castbox/Trellis@313ff7a0f3a3f900d30e417d13d6675225c72c14`（`parents: ["d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9","abbde9f27b66de205e215a112ddcad9dac330a7a"]`、`tree: "61c350435ec041fe2f516aeb3a1b1a1f1eb3689e"`、`ci_run_id: 49478440307`、`cli_version: "0.7.0-castbox.6"`、`package_manager: "pnpm@10.32.1"`）。
   - 更新 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md`（~L308–315）明确跨仓通用子代理 Hook `actual prelude` 不变量（允许精简指针、禁止内联 PRD/叙事/先前 pass/scope defense 与跨会话 `TRELLIS_CONTEXT_ID` 借用、永不覆盖显式审查对象或活动任务定位、Antigravity `browser`/`image-generator` 纯透传与 Cursor 通用静默、单一可复用合同与重评条件）。
2. **S2（隔离构建上游 `313ff7a0` 并验证源锁）**：
   - 在仓库外临时目录 `/tmp/trellis-fork-313ff7a0` 克隆检出 `313ff7a0f3a3f900d30e417d13d6675225c72c14`，运行 `pnpm install --frozen-lockfile && pnpm build`，写入 `packages/cli/dist/.guru-source-commit`。
   - 运行 `validate_fork_source(Path("."), Path("/tmp/trellis-fork-313ff7a0"))` 验证 commit/parents/tree/CI `49478440307`/模板数/CLI 版本全部通过。
3. **S3（经 `guru-upgrade-tools` 同步四默认平台与 dogfood 投影）**：
   - 执行 `trellis/skills/guru-team/packages/guru-upgrade-tools/scripts/{preview,prepare,invoke}.sh`（`install` + `local_candidate`，四默认平台 `antigravity`, `claude`, `codex`, `cursor`，`AGENTS.md` 保持 `action=custom` 原文），验证返回 `tools_upgraded`，零 `.new`/`.bak` sidecar、`.codex/skills/` 无 `guru-*`。
4. **S4（定向工程校验与四平台真实 Hook 冒烟 V1–V4）**：
   - 执行 `design.md` §8 全部 `V1`–`V4` 校验与四平台全部冒烟用例（Claude `PreToolUse(Agent)` + `SessionStart(resume)` + 跨会话隔离；Antigravity `PreToolUse(invoke_subagent)` `browser`/`image-generator` 纯透传 + `self`/`research` 精简注入 + 跨会话隔离；Cursor `preToolUse(Subagent)` 通用透传 + `trellis-research` 对照；Codex `SessionStart` + `SubagentStart(default)`）。
   - 验证完成后清理 `/tmp/trellis-fork-313ff7a0` 及临时调用文件。
5. **S5（Architecture 与 RDT 预提交 `final_integration` 与完整回读 V5）**：
   - 原 Architecture owner 保持隔离贡献文件 `docs/architecture/contributions/734-generic-subagent-prelude-invariant.md` 为 `proposed` 不可变（保留原始 `contribution_identity`），将完整 proposed leaf `docs/architecture/contributions/734-generic-subagent-prelude-invariant/proposed/docs/architecture/04-integrations/review-execution.md` 整合写入 `docs/architecture/04-integrations/review-execution.md`（标注 `integrated_pending_review`）并完整回读，随后经 `delivery_promotion(stage=final_integration)` 输出 `promotion_state=integrated_pending_review`。
   - 新建 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/` 5 文件（保持第 0 代贡献目录 0 修改），经 `guru-maintain-requirements-design-test-ssot` `task_impact_sync(3.0, phase2)` -> `candidate_ready`，整合写入 `docs/{requirements,design,test}/current/native-compatibility.md` 并完整回读 -> `promotion(3.0, final_integration)` -> `ssot_current`。
6. **S6（工程自检、本地提交、独立完整评审与 Ready PR 发布）**：
   - 完成定向工程自检、`git diff --check`、`task.py validate`；
   - 经 `guru-create-task-commit` 展示精确提交计划并确认后提交固定候选 `H`，通过 `construct-delivery-candidate.sh` + `delivery.py begin-check` 绑定固定候选；
   - 派发全新独立子 Agent 先完成 committed Architecture（`stage=branch_review`）与完整 `guru-review-branch`（产出 `passed`），再执行 Architecture publication eligibility（`stage=publication`）；
   - 通过 `guru-publish-task-delivery` 准备 PR 预览（中文、仅含 `Refs #734`），确认后发布 Ready PR 指向 `main`，单次有界监听 `Targeted native CI` 三平台全通过并核验 `MERGEABLE / CLEAN`，严格停在 **PR Merge 之前**。

## 3. Docs SSOT Plan

- **模式**：`delta_first`
- **Architecture SSOT**：隔离贡献 `docs/architecture/contributions/734-generic-subagent-prelude-invariant.md` + proposed leaf -> 提交前 `final_integration` 至 `docs/architecture/04-integrations/review-execution.md`（leaf-only，沿用既有 ADR，不新增 ADR，不修改共享 README/index）。
- **RDT SSOT**：保持 gen-0 贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability/` 不可变；新建 gen-1 隔离贡献 `docs/requirements-design-test-contributions/734-adopt-upstream-hooks-traceability-gen1/` -> 提交前 `final_integration` 至 `docs/{requirements,design,test}/current/native-compatibility.md`（不修改共享 README/index）。

## 4. 上下文与验收映射

| 要求 / AC | 设计责任 | 实施步骤 | 验证编号 |
| --- | --- | --- | --- |
| R734-05 / AC734-05 | D734-05（上游 `313ff7a0` 来源锁与 `guru-upgrade-tools` 四平台同步） | S1, S2, S3, S4 | V1, V2, V4 |
| R734-06 / AC734-06 | D734-06（真实注册事件修正与四平台两项 P1 修复冒烟） | S4, S5 | V3, V5 |
| R734-07 / AC734-07 | D734-07（`review-execution.md` 与 `contract.md` `actual prelude` 不变量） | S1, S3, S5 | V2, V5 |
| R734-08 / AC734-08 | D734-08（gen-1 隔离贡献与 `#734` 追溯勘误整合） | S5 | V4, V5 |

## 5. 风险与停止条件

- **风险控制**：修改 `guru-maintain-architecture-baseline/references/contract.md` 必须先于 `guru-upgrade-tools` 执行，确保 dogfood 与四默认平台发现副本一次对齐；`check-skill-packages.sh` 同时覆盖 `--mode source` 与 `--mode installed`；全程不触碰共享主 checkout。
- **停止条件**：V1–V5、独立 committed Architecture + `guru-review-branch`、Ready PR 发布及 `Targeted native CI` 三平台全通过后，严格停在 **PR Merge 之前**向协调者回报。

## 6. 未验证边界

- 不执行完整多平台 Throwaway installer 升级/Release 矩阵、npm/tag 发布或外部业务仓生产升级；
- `guru-upgrade-tools` 的 `local_candidate` 模式保留 `unverified=["formal_fork_source_lock"]` 边界（本地已对隔离构建单独运行 `validate_fork_source` 与 `verify_dogfood_upstream_projection`）；
- Hook 脚本直接冒烟不代替多平台真实 IDE 生产会话端到端验收。
