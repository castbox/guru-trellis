# Issue #976（第 1 代续作）测试与验证增量

承接同目录 `requirements.md` 与 `design.md`，适用起点 `origin/main@b87c24257461109d611225a2159049a0890bf759`。

## 工程观察记录（隔离 worktree `feat/976-acceptance-evidence-subagent-gen1`）

- **T976-01（第 1 代规范文本与路径隔离检查）**：
  - `git grep "guru-team/<task-id>/evidence"` 核验所有活动 canonical、dogfood 与 current RDT 文件均已切换至 `.trellis/.runtime/guru-team/evidence/<task-id>/`，仅保留不可变历史归档与第 0 代贡献记录。
  - `quality-guidelines.md#failure-attribution-and-infrastructure-limits` 完整落位两条 `#734` R3 非防御性条款，无新增重跑预算、轮询阶梯、并发锁或特定栈预检兜底；直接改动文件内 4 处旧三平台措辞已更新为四默认平台，无关历史测试段落（L1372/L1413/L1706）未改动。
- **T976-02（第 1 代分发、投影、drift 与定向单测验证）**：
  - 使用隔离构建的锁定上游 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（tree `cb4be58ab9f928d4d7ded60e0807b0fb30619984`）运行 `guru-upgrade-tools`（`install` + `local_candidate`）返回 `tools_upgraded`（`0.7.0-guru.14`），零无关 Hook 改动。
  - `cmp` 验证 3 对 canonical/dogfood 文件字节完全一致（`workflow-contract.md`、`quality-guidelines.md`、`workflow.md`）。
  - 递归 sidecar 扫描 0 个 `.new`/`.bak`；`.codex/skills/` 仅含 `release-guru-trellis-version`。
  - `check-skill-packages.sh --mode source` 与 `--mode installed` 均 `passed`（0 errors）；`check-upstream-ownership.sh` 返回 `ok`（22 descriptors，41 active packages，4 默认平台）；`check-dogfood-overlay-drift.sh` 通过。
  - 受管 Python 3 个定向单测套件共 23/23 通过（`test_dogfood_platform_selection.py`、`test_tools_only_installer.py`、`test_upstream_ownership.py`）；`git diff --check` 与 `task.py validate` 均通过；两共享主 checkout（`guru-trellis`、`Trellis`）保持零修改。

## 仍未验证边界

- `formal_fork_source_lock`（本次使用 `local_candidate` 隔离构建）。
- 完整多平台 Throwaway installer / 升级 / Release 矩阵。
- 真实多平台端到端 Agent 对比实验。
- 最终语义放行与 CI/合并门禁归提交后独立 `guru-review-branch`、GitHub CI 与协调者 Merge Gate 负责。
