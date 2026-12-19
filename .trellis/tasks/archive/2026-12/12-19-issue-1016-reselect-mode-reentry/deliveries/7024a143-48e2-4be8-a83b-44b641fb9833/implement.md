# D1 实施计划（Issue #1016）

严格按 `ARCH-GOV-008` 顺序执行，本次 RDT 判定 `no_docs_update_needed`、Architecture 判定 `no_architecture_impact`：

## Step 1：修改 4 份 canonical 合同（9 处精确变更）
- `trellis/workflows/guru-team/workflow.md`：更新 L186–196、L416、L431、L1061–1068、L1299–1304。
- `trellis/presets/guru-team/spec/workflow/workflow-contract.md`：更新 L463–469、L535–543。
- `trellis/skills/guru-team/packages/guru-select-workflow-mode/SKILL.md`：更新 L19–45，与 L106–107 保持自洽。
- `trellis/skills/guru-team/packages/guru-select-workflow-mode/references/contract.md`：更新 L7–25，移除一刀切排除全部 `established workflow exits` 的表述。

## Step 2：更新 2 组回归测试
- `trellis/skills/guru-team/packages/guru-select-workflow-mode/tests/test_contract.py`：移除过宽排除断言，新增负向反回归断言与正向 7 分支/typed-exit 消费断言（显式覆盖 `reselect_mode` 重入、`created` 走 `guru-sync-base`、`explicit_choice_required` 留执行方）。
- `trellis/skills/guru-team/tests/test_no_task_breadcrumb.py`：更新 L102 与 L128 断言对齐新文案，保持 4 平台消费字段与五路径完整检查。

## Step 3：通过 `guru-upgrade-tools` 同步受管投影
- 在 worktree 中使用 `dependency_mode=local_candidate`、`cli_package_root=/Users/wumengye/Documents/GoProjects/Trellis/packages/cli`、`selected_platforms=["antigravity","claude","codex","cursor"]`、`guru_decisions=[]` 运行 `preview.sh -> prepare.sh -> invoke.sh`，同步 dogfood 与 4 平台受管投影（不并发运行 Trellis CLI 测试）。

## Step 4：执行定向工程验证（在提交前完成全部真实验证）
1. 过宽措辞零残留扫描：`git grep -n "established workflow exit"` 确认 `trellis/` 与 `.trellis/`（除历史 archive/测试负向反回归断言外）零残留；
2. Python 回归单测（`/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12`，`PYTHONPATH=trellis/skills/guru-team:trellis/presets/guru-team/scripts/python`）：
   - `packages.guru-select-workflow-mode.tests.test_contract` & `packages.guru-select-workflow-mode.tests.test_runtime`（以对应目录运行）
   - `packages.guru-execute-task-free-change.tests.test_contract`
   - `tests.test_no_task_breadcrumb`
   - `tests.test_manual_git_fallback_contract`
   - `tests.test_active_task_continuation_integration`
   - `tests.test_clear_technical_writing`
3. 漂移与包检查：
   - `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`
   - `trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh`（源码与已安装双检查）
   - `git diff --check`

## Step 5：TaskCommit 与 Phase 3 交付闭环
- `guru-create-task-commit` -> `construct-delivery-candidate.sh` -> `delivery.py begin-check` -> 新开独立两波三视角 Branch Review Lead -> Publication Architecture 同步 -> `guru-publish-task-delivery` -> 等待 3/3 `Targeted native CI` -> `guru-merge-task-delivery` -> Acceptance Architecture 同步 -> Completion -> Closure -> Finish（3 步）-> 主仓 Cleanup。
