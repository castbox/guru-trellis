# D2 #976 验收后三项 P2 修复 实施与验证计划

## 1. 输入与引用

| 标识 | 路径与章节 | 用途 |
| --- | --- | --- |
| IN-01 | `.trellis/tasks/12-14-976-acceptance-evidence-subagent/prd.md`（gen-1 全文） | 整任务已接受范围（`sha256:1cb5259142eb9f93a424e73eafa7592f05a7e0ecca05d4187e09c74b88ff3e1a`） |
| IN-02 | `.trellis/tasks/12-14-976-acceptance-evidence-subagent/deliveries/57cbb058-8693-4f66-8d39-5466803de79d/prd.md` | D2 需求与验收标准 |
| IN-03 | `.trellis/tasks/12-14-976-acceptance-evidence-subagent/deliveries/57cbb058-8693-4f66-8d39-5466803de79d/design.md`（含第 3 节唯一处置矩阵） | D2 精确落点、去重与验证设计 |
| IN-04 | `.trellis/spec/workflow/clear-technical-writing.md` | 英文规范与中文文档清晰写作要求 |
| IN-05 | `trellis/presets/guru-team/spec/workflow/{workflow-contract,quality-guidelines}.md` 与 `trellis/workflows/guru-team/workflow.md` | 目标编辑基线 |

本批起点：`origin/main@b87c24257461109d611225a2159049a0890bf759`，隔离 worktree `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/976-acceptance-evidence-subagent-gen1`，分支 `feat/976-acceptance-evidence-subagent-gen1`。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任 Owner | 目标文件 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- | --- |
| STEP-01 | D2 规划批准与激活 | 实施协调者（canonical） | `trellis/presets/guru-team/spec/workflow/workflow-contract.md`、`trellis/workflows/guru-team/workflow.md`、`trellis/presets/guru-team/spec/workflow/quality-guidelines.md` | 落地三项 P2 修复：（1）路径改 `.trellis/.runtime/guru-team/evidence/<task-id>/` 并移除碰撞警告；（2）补齐两条 `#734` R3 正常非防御条款；（3）更新 4 处过期 3 平台 dogfood 措辞为 4 平台 | 完整通读 diff 与上下文，确认语义准确且未触及历史段落 |
| STEP-02 | STEP-01 | `guru-upgrade-tools` | `.trellis/workflow.md`、`.trellis/spec/workflow/*`、`.trellis/guru-team/extension.json` 及 4 平台投影 | 以 `local_candidate` 模式（只读 `/Users/wumengye/Documents/GoProjects/Trellis/packages/{cli,core}`）同步 dogfood 与 4 平台受管投影 | `tools_upgraded`，`cmp` 3/3 一致，`check-dogfood-overlay-drift.sh` 通过，零 sidecar |
| STEP-03 | STEP-02 | 原 RDT Owner（`guru-maintain-requirements-design-test-ssot`） | `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/*`、`docs/{requirements,design,test}/current/{task-delivery-lifecycle,behavior-validation-method}.md` | 按 `delta_first` 新建 gen-1 隔离贡献并执行 `task_impact_sync(stage=phase2)` → `promotion(stage=final_integration)` 整合更新两份 current 单元并完整回读（保留 gen-0 历史贡献不变） | `ssot_current`，全部写入已回读 |
| STEP-04 | STEP-03 | 实施协调者 | 只读验证 | 运行 `VAL-D2-01`、`VAL-D2-02`、`VAL-D2-03` 本地部分 | 所有确定性校验与受管 Python 定向单测通过 |
| STEP-05 | STEP-04 | TaskCommit → 独立 Review → Publication | 本地提交、远端分支与面向 `main` 的 Ready PR（停在合并前） | 执行 `guru-create-task-commit` → `construct-delivery-candidate.sh` + `begin-check` → 独立 `guru-review-branch`（含 `stage=branch_review` & `stage=publication` Architecture 评估）→ `guru-publish-task-delivery` 发布 Ready PR（`Refs #976`）并等待 3/3 `Targeted native CI` 通过与 `MERGEABLE / CLEAN` | 独立评审 `passed`，PR 实时 `MERGEABLE / CLEAN`，3/3 CI `SUCCESS`，停在合并前 |

每次写盘前先执行只读 `check-task-checkout-boundary.sh --json --task .trellis/tasks/12-14-976-acceptance-evidence-subagent`。

## 3. 验证入口、输入与预期观察

| 验证 ID | 顺序 | 命令 / 入口 | 预期可观察结果 | 对应 AC | 未验证边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-D2-01 | 1 | 通读全部 canonical 与 RDT diff，核对 `#734` R3、`ARCH-CUR-045`、`ADR-ANTIGRAVITY-DEFAULT-PLATFORM` 与 `clear-technical-writing.md` | 三项 P2 修复完整准确，零预算/阶梯/锁扩张，未误改历史段落 | AC-05..AC-07 | 最终语义放行由独立 Branch Reviewer 判定 |
| VAL-D2-02 | 2 | `cmp` 3 组 canonical/dogfood、`check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh --repo . --json`、`check-dogfood-overlay-drift.sh --repo .`、`git diff --check`、递归 `*.new`/`*.bak`、`.codex/skills/` | 全部退出码 0，4 默认平台零漂移、零 sidecar、`.codex/skills/` 洁净 | AC-04、AC-07 | 未执行完整多平台 Throwaway 矩阵 |
| VAL-D2-03 | 3 | 受管 Python 运行 `test_dogfood_platform_selection.py`、`test_tools_only_installer.py`、`test_upstream_ownership.py`；推送 PR 后等待 3 平台 `Targeted native CI` | 本地单测与 3/3 CI 全部通过 | AC-04、AC-07 | `formal_fork_source_lock` 与真实多平台 Agent 对照实验未验证 |

## 4. 停止条件与适用回退点

- 边界失效、非预期 sidecar、校验失败或超范围发现均立即停止并按原 owner 处置，不无新信息重复空跑。
- 发布 Ready PR 且 3 平台 `Targeted native CI` 全部通过、实时 `MERGEABLE / CLEAN` 后，**严格停在 PR 合并前**向协调者回报。
- 本批仅涉及文档与受管投影，无数据库迁移、无线上配置或脚本逻辑变动，回退仅需撤销对应提交。

## 5. Delivery Policy（唯一）

- **策略**：`full`（generation 1 唯一全量修复 Delivery，覆盖全部 `REQ-06..REQ-08`、`REQ-05`、`AC-05..AC-07`/`AC-04`，无预留后继切片；合并后仍由 `guru-review-task-completion` 独立判断整体 Task Completion）。

## 6. Docs SSOT Plan（唯一）

- **策略**：`delta_first`
- **实际差额与目标文件**：
  1. 新建 gen-1 隔离贡献 `docs/requirements-design-test-contributions/976-acceptance-evidence-subagent-gen1/`（保留 gen-0 贡献不变）。
  2. 更新 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md`（`R976-02`/`D976-02`/`T976` 路径改为 `.trellis/.runtime/guru-team/evidence/<task-id>/` 并移除碰撞警告说明）。
  3. 更新 `docs/{requirements,design,test}/current/behavior-validation-method.md`（`R976-01`/`D976-01`/`T976` 补齐两条 `#734` R3 正常非防御条款与 gen-1 验证记录）。
- **Architecture Baseline**：`no_architecture_impact`（`no_change`），不修改 `docs/architecture/`。
- **写入方与晋升时点**：由原 RDT owner 在本地 `TaskCommit` 前完成 `final_integration` 整合与完整回读（状态 `integrated_pending_review`），纳入同一提交交独立 `guru-review-branch` 审核。
