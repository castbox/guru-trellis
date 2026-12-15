# Issue #975（第 1 代续作）测试与验证增量

承接同目录 `requirements.md` 与 `design.md`，适用起点 `origin/main@f8f5a415fe53c4e73208bebe6b35902ce6addbe9`。

## 工程观察记录（隔离 worktree `feat/975-scope-allocation-purity-gen1`）

- **T975-01（单 SSOT 合同收敛与 RDT 承接核查）**：
  - 核对 `trellis/skills/guru-team/packages/guru-author-task-plan/references/authoring.md` diff：L219–230 已移除重复陈述的 3 条切片纯度规则，收敛为对 `[Delivery Creation](../../guru-create-delivery/references/contract.md)` 的简洁引用，保留 same-slice scope rework 触发复核与既有 `clarify_scope` 退回边界；`guru-create-delivery/references/contract.md` 与 `guru-clarify-requirements/references/contract.md` 保持只读未改；`interface.json`、`commands.json`、`schemas/*`、`runtime/*`、`docs/architecture/` 零改动。
  - RDT 第 1 代隔离贡献新建于 `docs/requirements-design-test-contributions/975-scope-allocation-purity-gen1/`，并在提交前 `final_integration` 整合 `R975`/`D975`/`T975` 至 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 末尾且完整保留 `#976` 第 1 代 `.trellis/.runtime/guru-team/evidence/<task-id>/` 更新与全部既有条目。
- **T975-02（受管同步、包单测、漂移与投影一致性验证）**：
  - 复用基于锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`，`cli_digest=fbc2bb778023f44deeb965d80146c975118d97df037389b06f2d44f153ef488b`）的只读隔离构建运行 `guru-upgrade-tools`（`install` + `local_candidate`），返回 `tools_upgraded`（`0.7.0-guru.14`，`recovery_ref=56b3ed59-5d8b-483b-b495-6e1bac52309d`）；`preview.sh` 实测 `PT_DIFF=[('.trellis/config.yaml', 'conflict')]`、`MANAGED_DIFF=[]`，零无关 Hook 漂移。
  - 受管 Python（`PYTHONPATH=$PWD/trellis/skills/guru-team`，`GURU_UPSTREAM_DELIVERY_SCRIPTS=<trellis-d58304c6>/packages/cli/dist/templates/trellis/scripts`，显式 `env -u ANTIGRAVITY_CONVERSATION_ID -u ANTIGRAVITY_TRAJECTORY_ID -u ANTIGRAVITY_AGENT`）运行受影响三包单元测试：
    - `guru-create-delivery/tests`：7/7 通过（4.035s）
    - `guru-author-task-plan/tests`：22/22 通过（22.902s）
    - `guru-clarify-requirements/tests`：39/39 通过（32.340s）
  - `.trellis/guru-team/scripts/bash/check-skill-packages.sh --mode source`（`active_packages=41`, `commands=122`, `package_test_count=203`）与 `--mode installed`（`conflict_count=0`, `sidecar_count=0`, `selected_platforms=["antigravity","claude","codex","cursor"]`, `errors=[]`）均 `passed`。
  - `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .` 返回 `status=ok`；`check-upstream-ownership.sh --repo . --json` 返回 `status=ok`（`descriptor_count=22`, `active_skill_count=41`, `errors=[]`）。
  - `authoring.md` 在 canonical、`.trellis/guru-team/skills/packages`、`.agents/skills`、`.claude/skills`、`.cursor/skills` 5 处路径逐字节 `cmp` 全部一致；`.codex/skills/` 仅含 `release-guru-trellis-version`；递归扫描 0 个 `.new`/`.bak` sidecar；`git diff --check` 通过；两共享主 checkout（`guru-trellis`、`Trellis`）均保持 0 dirty。
  - 第 0 代交付证据见 PR `#979`（merge commit `620b5b0b7b0bc8375ded7412788013474950d919`）与归档 PR `#981`（`bced9d227e95b1615415430b278617f3a36a0e08`）。

## 仍未验证边界

- `formal_fork_source_lock`（本次同步使用 `local_candidate` 隔离构建）。
- 静态合同审查与包级单元测试不替代真实多轮在线 Agent 行为实验。
- 完整多平台 Throwaway installer / 升级 / Release 矩阵按 `AGENTS.md` §6 属专门矩阵 Issue 范围。
- 最终语义放行与 CI/合并门禁归提交后全新独立子 Agent `guru-review-branch`、GitHub Targeted native CI 与协调者 Merge Gate 负责。
