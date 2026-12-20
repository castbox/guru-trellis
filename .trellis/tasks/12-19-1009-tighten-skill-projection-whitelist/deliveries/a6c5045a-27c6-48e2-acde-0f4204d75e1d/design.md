# Delivery D3 技术设计（Issue #1009 gen 2）

## 1. 设计方案与架构边界

本切片属于既有 Architecture（`ARCH-INT-006`、`ARCH-INT-012`、`ADR-SKILL-PROJECTION-WHITELIST`）下的纯缺陷收敛与测试可达性修复，**无架构变更（`no_architecture_impact`）**，不改变任何公共 Skill ID、typed exit、Schema、manifest 结构或安装边界。

### 1.1 `F-D3-1`（P2）：独立化白名单分布回归测试

- 文件：`trellis/presets/guru-team/scripts/python/test_verify_trellis_upgrade_contract.py`
- 变更：
  - 保留 `test_capability_projection_is_compact_and_complete` 的 L2000–L2012 历史断言不变（并将 L2022–L2025 `managed_asset_files_and_modes > 0` 同样纳入新独立方法，或保留原处并同步在独立方法校验）。具体做法：将 L2013–L2025 整体移至独立测试方法 `test_capability_projection_distribution_matches_extension_whitelist(self) -> None`，由该方法直接调用 `self.matrix.capability_projection(REPO)` 并校验：
    - `projected_files` 非空且长度等于 `.trellis/guru-team/extension.json` 中 `skill_packages.files` 长度；
    - 每一项不含 `/evals/`，平台投影目录下不含 `.json`；
    - `managed_asset_files_and_modes` 非空。
  - 原 `test_capability_projection_is_compact_and_complete` 仅保留原有工作流计数及平台列表断言（不触碰历史 L2005–L2008）。

### 1.2 `F-D3-2`（P3-1）：统一 `CACHE_DIR_NAMES` 缓存目录跳过规则并同步 dogfood

- 文件：
  - `trellis/skills/guru-team/runtime/installed.py`
  - `trellis/skills/guru-team/runtime/validate.py`
  - `trellis/presets/guru-team/scripts/python/test_public_skill_examples.py`
  - dogfood 受管副本（经 `guru-upgrade-tools` 自动同步：`.trellis/guru-team/runtime/installed.py`、`.trellis/guru-team/runtime/validate.py`、`.trellis/guru-team/extension.json`）
- 变更：
  - 在 `runtime/installed.py` 定义模块常量 `CACHE_DIR_NAMES = frozenset({"__pycache__", ".pytest_cache"})`。
  - 在 `collect_files()` 中将 `if "__pycache__" in path.relative_to(tree).parts or path.suffix in {".pyc", ".pyo"}:` 改为 `if CACHE_DIR_NAMES.intersection(path.relative_to(tree).parts) or path.suffix in {".pyc", ".pyo"}:`，并在 `os.walk` 遍历子目录列表时保持对普通目录 symlink 的 `lstat_path` 校验（不放行伪装为缓存名的 symlink，正常真实 `.pytest_cache` 目录及子文件被统一跳过）。
  - 在 `_validate()` L524 复用 `CACHE_DIR_NAMES.intersection(rel.parts)`。
  - 在 `runtime/validate.py` 导入并复用 `CACHE_DIR_NAMES`（替换 L395 的局部字面量集合 `{"__pycache__", ".pytest_cache"}`），确保双校验器共用同一常量。
  - 在 `test_public_skill_examples.py` 中新增 `.pytest_cache/v/cache/lastfailed` 测试场景，验证 `runtime.installed.validate` 与 `runtime.validate.validate` 均通过且不误报 `does not match allowlist` 或 `unexpected directory`。

### 1.3 `F-D3-3`（P3-2）：删除 `native_adapter.py` 已退役的 installed-layout 回退分支

- 文件：`trellis/skills/guru-team/adapters/eval/native_adapter.py`
- 变更：
  - 删除 L24–L25：`if (_SKILLS_ROOT.parent / "runtime").is_dir(): sys.path.insert(0, str(_SKILLS_ROOT.parent))`。
  - 将 L20–L21 注释更新为 `# Source-only platform entrypoints load their matching skills and kernel from the canonical source tree.`。

## 2. 验证计划

- **V-D3-1**：`unittest` 运行 `test_verify_trellis_upgrade_contract.py` 的 `test_capability_projection_distribution_matches_extension_whitelist` 及 `_run_installed_smokes` 相关用例，全部通过。
- **V-D3-2**：`unittest` 运行 `test_public_skill_examples.py`、`test_bytecode_hygiene.py`、`test_dogfood_platform_selection.py`，确认 `.pytest_cache/` 对双校验器均通过且其余目录/symlink 负例保持通过。
- **V-D3-3**：`unittest` 运行 `test_eval_adapter_diagnostics.py`（6/6），确认 `native_adapter.py` 与全部源码仓 eval staging 保持全绿。
- **V-D3-4**：经 `guru-upgrade-tools` 同步 dogfood 后，运行 `check-dogfood-overlay-drift.sh`、`validate_upstream_ownership.py`、`check-skill-packages.sh`（`--mode source` 与 `--mode installed`）及 `verify_throwaway_python_routing.py check-inventory`，并确认零 `__pycache__`/`.pyc`/`.new`/`.bak` 残留。
- **未验证边界**：不执行完整多平台 Throwaway 兼容性矩阵与 Release Gate 矩阵（按 `AGENTS.md` §6 归属专门矩阵/发布 Issue）。
