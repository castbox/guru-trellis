# Delivery D4 技术设计（Issue #1009 gen 3）

## 1. 设计方案与架构边界

本切片属于既有 Architecture（`ARCH-INT-006`、`ARCH-INT-012`、`ADR-SKILL-PROJECTION-WHITELIST`）下的缓存目录过滤常量单向收敛与冗余分支清理，**无架构变更（`no_architecture_impact`）**，不改变公共 Skill ID、typed exit、Schema、manifest 结构或安装边界。

### 1.1 `F-D4-1`（P3-1）：`validate_instruction_package()` 与 L510 统一复用 `CACHE_DIR_NAMES` 且先判 symlink

- 文件：`trellis/skills/guru-team/runtime/validate.py`
- 变更：
  - L317–L325：
    ```python
    for path in package.rglob("*"):
        relative = path.relative_to(package)
        if path.is_symlink():
            raise CommandError("contract_asset_invalid", f"{package_id}/{relative.as_posix()}", "Install instruction-only Markdown, metadata and Interface assets; keep tests source-only and omit runtime wrappers or state.")
        if CACHE_DIR_NAMES.intersection(relative.parts) or path.suffix in {".pyc", ".pyo"}:
            continue
        if (
            relative.parts[0] not in allowed_roots
            and relative.as_posix() not in {"SKILL.md", "interface.json"}
        ):
            raise CommandError("contract_asset_invalid", f"{package_id}/{relative.as_posix()}", "Install instruction-only Markdown, metadata and Interface assets; keep tests source-only and omit runtime wrappers or state.")
    ```
  - L510：将 `"__pycache__" not in path.relative_to(kernel).parts` 改为 `not CACHE_DIR_NAMES.intersection(path.relative_to(kernel).parts)`。

### 1.2 `F-D4-2`（P3-2）：精简 `installed.py:collect_files()` 的 `filenames` 循环

- 文件：`trellis/skills/guru-team/runtime/installed.py`
- 变更：
  - L154–L164：保持 `names` 循环（L156）作为唯一缓存目录剪枝点（先经 `lstat_path(..., kind="directory")` 校验，再跳过 `name in CACHE_DIR_NAMES`）；将 `filenames` 循环精简为：
    ```python
    for name in filenames:
        path = parent / name
        if lstat_path(root, path, label, errors, kind="file") is not None and path.suffix not in {".pyc", ".pyo"}:
            files.append(path)
    ```
    这样对真实 `.pytest_cache/` 与 `__pycache__/` 目录由 L156 唯一剪枝，对非目录条目（含任何 symlink）均先经 `lstat_path(..., kind="file")` 校验，消除 L160 死分支并与 `validate.py` 保持一致。

### 1.3 `F-D4-3`（相邻收敛）：收口 preset 脚本中的缓存目录字面量并补回归用例

- 文件：
  - `trellis/presets/guru-team/scripts/python/skill_file_projection.py`：导出 `CACHE_DIR_NAMES = _INSTALLED_RULES.CACHE_DIR_NAMES`，并在 `skill_package_source_files()`（L35）复用 `CACHE_DIR_NAMES`。
  - `trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py`：在 `transaction_path_ignored()`（L1764）复用 `skill_file_projection.CACHE_DIR_NAMES`。
  - `trellis/presets/guru-team/scripts/python/test_public_skill_examples.py`：补充在 `instruction_only` 包（`.trellis/guru-team/skills/packages/guru-orchestrate-issue-dag/.pytest_cache/v/cache/lastfailed`）下运行 `runtime.validate.validate` 与 `preset.run_skill_package_validator` 均通过的回归用例。
  - 经 `guru-upgrade-tools` 同步本仓 dogfood 受管运行副本（`.trellis/guru-team/runtime/installed.py`、`.trellis/guru-team/runtime/validate.py`、`.trellis/guru-team/extension.json`）。

## 2. 验证计划

- **V-D4-1**：`test_public_skill_examples` + `test_bytecode_hygiene` + `test_dogfood_platform_selection`（13/13 OK，含 `instruction_only` 包与平台投影 `.pytest_cache/` 双校验器回归）。
- **V-D4-2**：`test_apply_guru_team_trellis_preset`（验证 `transaction_path_ignored` 复用 `CACHE_DIR_NAMES` 零回归）。
- **V-D4-3**：`check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh`（`--mode source` 与 `--mode installed`）及 `verify_throwaway_python_routing.py check-inventory`，工作树零 `__pycache__`/`.pyc`/`.new`/`.bak` 残留。
- **未验证边界**：不执行完整多平台 Throwaway 兼容性矩阵与 Release Gate 矩阵（按 `AGENTS.md` §6 归属专门矩阵/发布 Issue）。
