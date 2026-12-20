# Delivery D4 实施计划（Issue #1009 gen 3）

## 1. Delivery Policy

- **覆盖范围**：闭合 PR #1023 合并后 2 项 P3 Findings（`F-D4-1`、`F-D4-2`）及相邻 `CACHE_DIR_NAMES` 字面量收敛（`F-D4-3`）。
- **后续切片**：无（`remaining_work_state: "none"`）。本切片合并后直接进入 Whole-Task Completion、Source Closure（`already_closed_at_review`）、Finish 与 Cleanup。
- **Docs / Architecture 计划**：`no_architecture_impact` / `no_change`，不修改 `docs/architecture/` 或 `docs/requirements/current/`。

## 2. 实施步骤

1. 修改 `trellis/skills/guru-team/runtime/validate.py`（L317–L325 与 L510）。
2. 修改 `trellis/skills/guru-team/runtime/installed.py`（L158–L163）。
3. 修改 `trellis/presets/guru-team/scripts/python/skill_file_projection.py`（导出并复用 `CACHE_DIR_NAMES`）与 `apply_guru_team_trellis_preset.py`（L1764 复用）。
4. 修改 `trellis/presets/guru-team/scripts/python/test_public_skill_examples.py` 增加 `instruction_only` 包 `.pytest_cache/` 双校验器回归用例。
5. 通过 `guru-upgrade-tools` 同步 dogfood 运行副本。
6. 执行 `V-D4-1`–`V-D4-3`，清理 `__pycache__`，经 `guru-create-task-commit` 提交并经 `delivery.py begin-check` 绑定候选，移交独立 Branch Reviewer 复审。
