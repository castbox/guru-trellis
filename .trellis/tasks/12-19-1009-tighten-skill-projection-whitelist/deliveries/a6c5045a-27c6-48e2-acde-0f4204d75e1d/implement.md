# Delivery D3 实施计划（Issue #1009 gen 2）

## 1. Delivery Policy

- **覆盖范围**：闭合 PR #1021 合并后独立审查提出的全部 3 项跟进 Findings（`P2`、`P3-1`、`P3-2`）。
- **后续切片**：无（`remaining_work_state: "none"`）。本切片合并后直接进入 Whole-Task Completion、Source Closure（`already_closed_at_review`）、Finish 与 Cleanup。
- **Docs / Architecture 计划**：`no_architecture_impact` / `no_change`，不修改 `docs/architecture/` 或 `docs/requirements/current/`。

## 2. 实施步骤

1. **修复 `F-D3-1`（P2）**：修改 `trellis/presets/guru-team/scripts/python/test_verify_trellis_upgrade_contract.py`，将 L2013–L2025 提取为独立测试方法 `test_capability_projection_distribution_matches_extension_whitelist`，原方法 L2005–L2008 保持不动。
2. **修复 `F-D3-2`（P3-1）**：在 `trellis/skills/guru-team/runtime/installed.py` 定义 `CACHE_DIR_NAMES = frozenset({"__pycache__", ".pytest_cache"})`，在 `collect_files()`、`_validate()` 及 `trellis/skills/guru-team/runtime/validate.py` 中统一复用，并在 `trellis/presets/guru-team/scripts/python/test_public_skill_examples.py` 补齐双校验器 `.pytest_cache/` 回归测试。
3. **修复 `F-D3-3`（P3-2）**：删除 `trellis/skills/guru-team/adapters/eval/native_adapter.py:24-25` 已安装布局回退分支并更新 L20–L21 注释为 `source-only` 语义。
4. **同步 dogfood**：通过 `guru-upgrade-tools`（`preview -> prepare -> invoke`）同步本仓受管运行副本。
5. **定向验证与提交**：执行 `V-D3-1`–`V-D3-4`，清理 `__pycache__`，经 `guru-create-task-commit` 提交并经 `delivery.py begin-check` 绑定候选，移交独立 Branch Reviewer 复审。
