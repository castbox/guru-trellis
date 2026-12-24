# D2 更新仓库实际安装到 Guru Trellis v0.7.0-guru.17 实施与验证计划

## 1. 输入与引用

- 整体范围：`.trellis/tasks/12-24-release-v0-7-0-guru-17/prd.md`（`REQ-04`、`REQ-05`、`AC-03`、`AC-04`）
- 本批 PRD 与设计：`.trellis/tasks/12-24-release-v0-7-0-guru-17/deliveries/ff090e88-fef4-4f36-a7a6-6d83f62ef24b/{prd.md,design.md}`
- 前序 D1 已合入来源：`origin/main` `84199970812360b768476cbbce71820c585c95b9`（PR `#1050`）
- 工具维护合同：`.agents/skills/guru-upgrade-tools/references/contract.md`、`.agents/skills/release-guru-trellis-version/references/contract.md`

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任归属 | 实际文件 / 目标 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- | --- |
| STEP-01 | D2 规划批准并激活 | 干净来源准备 | 临时 detached worktree（`84199970812360b768476cbbce71820c585c95b9`） | 检出干净 D1 合入提交作为 `guru-upgrade-tools` 唯一执行源 | `git status --short` 为空，`HEAD == 84199970812360b768476cbbce71820c585c95b9` |
| STEP-02 | STEP-01 | `guru-upgrade-tools` | 目标工作树 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/release-v0-7-0-guru-17` | 运行 `preview.sh` -> `prepare.sh` -> `invoke.sh`（`dependency_mode=source_locked`，Fork `/Users/wumengye/Documents/GoProjects/Trellis`） | 返回 `upgraded`；`.trellis/guru-team/extension.json` 升级至 `0.7.0-guru.17` 且保留任务/配置 |
| STEP-03 | STEP-02 | 清理与验证 | 临时 detached worktree + 目标工作树 | 移除临时 worktree，运行 `VAL-D2-01`–`VAL-D2-03` | 全部验证通过，diff 干净 |

## 3. 验证入口、输入与预期观察

1. **VAL-D2-01（安装身份与来源核验，对应 AC-D2-01）**：核对 `.trellis/guru-team/extension.json` 的 `extension.version == "0.7.0-guru.17"`、`source.commit == "84199970812360b768476cbbce71820c585c95b9"`、`source.tree_state == "clean"`，以及 `.trellis/.version == "0.7.0-castbox.6"`。
2. **VAL-D2-02（已安装包与漂移校验，对应 AC-D2-02）**：运行 `./.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json` 与 `./trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`，确认退出码 0、零冲突、零 sidecar。
3. **VAL-D2-03（保留与 diff 卫生检查，对应 AC-D2-03）**：运行 `git diff --check`、`git status --short`，确认仅包含受管安装同步与 D2 规划文件，无 `.new`/`.bak` 残留。

## 4. 停止条件与适用回退点

- 若 `guru-upgrade-tools` 返回 `blocked`、`conflict` 或任一验证失败，停止后续提交并按原 owner 恢复/修复，禁止手工改写 `.trellis/guru-team/extension.json` 或绕过门禁。
- 本批受管更新失败时使用 `guru-upgrade-tools` 原生 rollback 恢复，不自造回滚逻辑。

## 5. Delivery Policy（唯一）

- **策略**：`staged`（阶段一准备的最终切片 D2/2）。
- **当前阶段（D2）**：从 D1 合入提交 `84199970812360b768476cbbce71820c585c95b9` 完成本仓 `source_locked` 实际安装采用与验证，并以 `Refs #1049` 合入 `main`。
- **退出与整体 Completion 条件**：D2 通过独立完整 Branch Review 与三平台 CI 并合入 `main` 后，本 Task 全部接受范围（D1 + D2）即全部交付，进入整体 Task Completion（`completed`）、`reference_only` Closure（`no_mutation`）与 Finish 归档。

## 6. Docs SSOT Plan（唯一）

- **策略**：`no_docs_update_needed`。
- **依据**：D2 仅通过 `guru-upgrade-tools` 同步已安装受管副本，无任何 RDT 或 Architecture Baseline 权威差额。
