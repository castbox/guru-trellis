# D2 — 本仓正式采用（v0.7.0-guru.20）实施与验证计划

## 1. 输入与引用

- 整体范围权威：`.trellis/tasks/01-02-1089-release-v070-guru20/prd.md`（`REQ-05`、`REQ-06`、`AC-03`）
- 本批需求与设计：`deliveries/49c0201a-994b-4ba4-9d0c-9d3eaeb91a97/prd.md` 与 `design.md`（含第 3 节唯一来源设计处置矩阵）
- 工具维护合同：`/Users/wumengye/Documents/GoProjects/guru-trellis/trellis/skills/guru-team/packages/guru-upgrade-tools/references/contract.md`
- 公共规范：`.trellis/spec/workflow/clear-technical-writing.md`、`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`、`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`
- 前序交付输入：D1 合并提交 `17a21feae72dbf89a413f8c680601ab5d79c2671`（PR `#1090`），锁定 Fork `93f0a8492147d572af65e51057be86bf29e51426`。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块 | 实际文件/对象 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- | --- |
| `STEP-D2-01` | D1 合入 `17a21feae` | `guru-upgrade-tools`（只读预览） | 源仓 `/Users/wumengye/Documents/GoProjects/guru-trellis`、`preview.sh` | 预览目标工作区 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/1089-release-v070-guru20` 的上游模板、旧清单与差异 | `preview.sh` 退出码 0，无冲突或未完成旧操作 |
| `STEP-D2-02` | `STEP-D2-01` | `guru-upgrade-tools`（冻结计划与执行） | `.trellis/guru-team/extension.json` 及受管升级包/投影 | 运行 `prepare.sh` 冻结 `source_locked` 计划并运行 `invoke.sh` 执行升级 | 返回 `tools_upgraded`（`unverified=[]`），`extension.version=0.7.0-guru.20`，`source.tree_state=clean`，`.trellis/.version=0.7.0-castbox.6` |
| `STEP-D2-03` | `STEP-D2-02` | 工程验证 | 无额外改动 | 执行 `VAL-D2-01`–`VAL-D2-03`，核验受管清单、漂移、归属及 Task/归档/配置完整保留 | 全部校验通过，工作区无 `.new`/`.bak` 残留 |

## 3. 验证入口、输入与预期观察

1. **`VAL-D2-01`**：`guru-upgrade-tools` `invoke.sh` 返回 `exit_id=tools_upgraded` 且 `unverified=[]`；读取 `.trellis/guru-team/extension.json` 与 `.trellis/.version` 核实版本与干净来源。
2. **`VAL-D2-02`**：运行 `./.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json`、`./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`、`./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`，全部退出码 0。
3. **`VAL-D2-03`**：运行 `./trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .` 与 `git diff --check`，全部退出码 0。
4. **未验证边界**：三平台 Targeted native CI 在 D2 PR 创建后执行；主工作区本地收敛、阶段二候选门禁、打 tag、固定标签冒烟、GitHub Release 与关闭 `#1089` 在阶段一归档合入 `main` 后执行。

## 4. 停止条件与适用回退点

- 若 `guru-upgrade-tools` 返回 `blocked` 或恢复出口，严格按其原 owner 合同处理，不手工覆盖受管文件或绕过历史任务守卫。
- 若校验发现异常漂移或 `.new`/`.bak` 冲突，留在 Phase 2 核查并由原 owner 解决。

## 5. Delivery Policy（唯一）

- **strategy**：`staged`（阶段一准备第 2/2 阶段：本仓 `source_locked` 正式采用；D1 已交付）。
- **当前阶段范围与退出条件**：完成 `REQ-05`、`AC-03`，通过 `VAL-D2-01`–`VAL-D2-03`、独立 Branch Review（零未关闭 P0–P3 发现）、以 `Refs #1089` 发布 PR 并通过三平台 Targeted native CI 合入 `main`。
- **整项 Task Completion 条件**：D2 合入 `main` 后，阶段一全部业务准备要求（`REQ-01`–`REQ-05`）完成，进入整项 Task Completion（`completed`）、`reference_only` Closure（`no_mutation`）与 Finish 归档合入 `main`（`REQ-06`）。

## 6. Docs SSOT Plan（唯一）

- **strategy**：`no_docs_update_needed`
- **依据**：本批仅同步受管工具安装产物（`.trellis/guru-team/` 等），不涉及仓库 Requirements/Design/Test SSOT 或 Architecture Baseline 变更。
