# Delivery D4 需求说明书（Issue #1009 gen 3：PR #1023 合并后两项 P3 与缓存常量收敛）

## 1. 需求权威与范围

- **源权威**：`issue:castbox/guru-trellis#1009`（`REQ-1`、`REQ-4`、`AC-4`）、任务根需求 `.trellis/tasks/12-19-1009-tighten-skill-projection-whitelist/prd.md`、架构基线 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-006`、`ARCH-INT-012`）及 `docs/architecture/adr/skill-projection-whitelist.md`（`ADR-SKILL-PROJECTION-WHITELIST`）。
- **切片目标**：在 `ef4924e0f` 上闭合 PR #1023 合并后的 2 项 P3 Findings 并顺带将相邻脚本中的 `{"__pycache__", ".pytest_cache"}` 字面量收敛至单一权威 `CACHE_DIR_NAMES`，不改变公共 Skill/Schema/DTO 接口或架构边界。

## 2. 本切片需求明细

| 编号 | 严重度 | 问题描述与需求目标 |
| --- | --- | --- |
| `F-D4-1`（P3-1） | P3 | `trellis/skills/guru-team/runtime/validate.py` 中 `validate_instruction_package()`（L317–L325）仍硬编码 `"__pycache__"` 且位于 `path.is_symlink()` 之前，L510 的 runtime inventory 扫描亦硬编码 `"__pycache__"`。改为先判 `path.is_symlink()` 再用 `CACHE_DIR_NAMES.intersection(relative.parts)` 跳过缓存目录，L510 同步复用 `CACHE_DIR_NAMES`，并补齐 `instruction_only` 包存在 `.pytest_cache/` 时的回归校验。 |
| `F-D4-2`（P3-2） | P3 | `trellis/skills/guru-team/runtime/installed.py:collect_files()` 在 `names` 循环（L156）已剪枝全部真实 `CACHE_DIR_NAMES` 目录，`filenames` 循环（L160）再次判断 `CACHE_DIR_NAMES.intersection(...)` 属不可达死分支且位于 `lstat_path(..., kind="file")` 之前会静默跳过同名非目录条目。精简 `filenames` 循环：先经 `lstat_path(..., kind="file")` 校验，再仅跳过 `.pyc`/`.pyo`，由 L156 承担唯一缓存目录剪枝职责。 |
| `F-D4-3`（相邻收敛） | P3 | `trellis/presets/guru-team/scripts/python/skill_file_projection.py:35` 与 `trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py:1764` 仍写局部字面量 `{"__pycache__", ".pytest_cache"}`，收口为复用 `runtime.installed.CACHE_DIR_NAMES`（经现有 `_INSTALLED_RULES` / `skill_file_projection` 单向加载），并经 `guru-upgrade-tools` 同步 dogfood。 |

## 3. 验收标准

- **AC-D4-1**：当 `instruction_only` 包（如 `guru-orchestrate-issue-dag`）目录内存在 `.pytest_cache/v/cache/lastfailed` 时，`runtime.validate.validate` 与 `runtime.installed.validate` 均通过不误报 `contract_asset_invalid`。
- **AC-D4-2**：`installed.py:collect_files()` 不再在 `filenames` 循环重复检查 `CACHE_DIR_NAMES`，且保留对普通/平台目录 `.pytest_cache/` 的对称跳过与对 symlink 的拒绝。
- **AC-D4-3**：`skill_file_projection.py` 与 `apply_guru_team_trellis_preset.py` 复用单一 `CACHE_DIR_NAMES` 常量；本仓 dogfood 运行副本与 canonical 一致、零漂移。
