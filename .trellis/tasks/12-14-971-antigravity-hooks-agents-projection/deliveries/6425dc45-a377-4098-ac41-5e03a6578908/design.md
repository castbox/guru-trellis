# Delivery D1 设计文档：承接上游 Antigravity 完整适配（#971）

## 1. 架构影响与职责边界

本次变更属于 Guru Team 平台投影契约与安装器的受控演进，不新增公共 Skill、不改变全局 workflow 阶段或 typed exits、不触及上游 Hook 协议实现：

- **上游职责（`castbox/Trellis@51c4adcfa9358bc0994bd42258fae6fb8a67c222`）**：拥有 `AI_TOOLS.antigravity` 原生定义、`.agents/hooks.json`（`"trellis"` 顶层键）、`.agents/hooks/*.py`、`active_task.py` 会话键统一及上游模板旧 `.agent/` 清理。
- **Guru 侧职责（本仓库）**：锁定上游提交、对齐 Guru 平台描述符与 `guru-finish-work` overlay 至 `.agents/skills/`、扩展安装器对受管旧 `.agent/` 投影的 provenance 迁移清理、同步 dogfood 与安装态校验。

## 2. 关键设计决策

### 2.1 上游锁点与 Pinned Inventory 对齐
- `trellis/presets/guru-team/source/trellis-source.json`：更新 `commit`、`parents`、`tree`、`ci_run_id` 至 `51c4adcfa9358bc0994bd42258fae6fb8a67c222` / `49246005963`，保持 `cli_version: "0.7.0-castbox.6"`。
- `guru_platform_inventory.py`、`platform_projection_contract.py`、`upstream-ownership.json`、`trellis/guru-team-extension.json`：
  - `inventory_source`：`castbox/Trellis@51c4adcfa9358bc0994bd42258fae6fb8a67c222:packages/cli/src/types/ai-tools.ts#AI_TOOLS`
  - `inventory_version`：`trellis-ai-tools-2026-12-14`
  - `inventory_sha256`：`d33f33b949eb3fbedf439428d3f9eac4064e681b39fd48f0a3f97eccdb71c564`
  - `antigravity`：`config_dir=".agents"`、`skill_root=".agents/skills"`、`entry_path=".agents/skills/guru-finish-work/SKILL.md"`、`entry_kind="skill_command"`。
  - `managed_paths` 由 `managed_path_claims()` 派生，移除 `.agent/skills/guru-*/` 与 `.agent/workflows/guru-finish-work.md`，新增 `.agents/skills/guru-finish-work/SKILL.md`。

### 2.2 Overlay 与共享 Skill 目录解耦
- 新增 `trellis/presets/guru-team/overlays/.agents/skills/guru-finish-work/SKILL.md`（与 `.dsh`/`.kiro` 一致的 `skill_command` YAML frontmatter + `<!-- guru-team-overlay: v1 -->` 正文），删除 `trellis/presets/guru-team/overlays/.agent/workflows/guru-finish-work.md`。
- `PLATFORM_OVERLAY_PREFIXES["antigravity"]` 自然派生为 `(Path(".agents"),)`；其余 21 个平台均无 `.agents/` 下 overlay，因此：
  - 选择 `antigravity` 时安装 `.agents/skills/guru-finish-work/SKILL.md`；
  - 未选择 `antigravity` 时不安装该文件（AC2）；
  - 取消选择 `antigravity` 时仅清理该文件及空的 `guru-finish-work/` 子目录，不触碰共享 `.agents/skills/guru-*` 包。
- `verify_dogfood_platform_selection.py` 复用 `verify_native_platform_load.py` 的解耦规则：在对比 `relative_root` 下的 `registry.json` Skill 投影时，排除该 `relative_root` 下已单独按 overlay 逐字节校验的 `skill_command` 目录（`guru-finish-work`），并增加对残留 `.agent/skills/guru-*` 与 `.agent/workflows/guru-finish-work.md` 的显式阻断检查。
- `verify_dogfood_upstream_projection.py` 将 `.agents/hooks.json` 加入 `EDITABLE_PLATFORM_CONFIG_PATHS`，与 `.codex/hooks.json`、`.cursor/hooks.json` 对齐。

### 2.3 `v0.7.0-guru.14` 升级迁移（无 hack 的通用旧路径清理）
在 `apply_guru_team_trellis_preset.py` 中复用既有 provenance 清理机制，不引入特判 hack：
1. **旧 Skill 根目录**：将 `LEGACY_CODEX_SKILL_ROOT = Path(".codex/skills")` 扩展为 `LEGACY_SKILL_ROOTS = (LEGACY_CODEX_SKILL_ROOT, LEGACY_ANTIGRAVITY_SKILL_ROOT)`（其中 `LEGACY_ANTIGRAVITY_SKILL_ROOT = Path(".agent/skills")`），统一提供 `legacy_skill_root()` / `legacy_skill_path()` / `legacy_skill_files()` / `legacy_skill_directories()`（保留原有 `legacy_codex_*` 导出函数以兼容测试）。受管且未修改的 `.agent/skills/guru-*` 在新投影就绪后自动删除，空目录逐级回收（直至空的 `.agent/skills` 与 `.agent`）；本地修改或无 provenance 时按原规则生成 `.new` sidecar 并报冲突，绝不静默覆盖或删除非受管用户文件。
2. **旧 Overlay 路径**：定义 `LEGACY_OVERLAY_ENTRY_PATHS = frozenset({".agent/workflows/guru-finish-work.md"})` 与 `LEGACY_OVERLAY_PREFIXES = (Path(".agent"),)`。在 `previous_overlay_hashes()` 与 `remove_stale_overlay_path()` 中允许该旧路径通过 provenance 校验并执行受管删除；在 `prune_empty_overlay_parents()` 中对 `LEGACY_OVERLAY_PREFIXES` 回收空的 `.agent/workflows` 与 `.agent` 目录。

## 3. Docs SSOT 计划

- 本次变更更新 canonical 平台定义、安装器、校验器、测试与 dogfood 副本，以及相关 README/升级说明中对 Antigravity 旧路径或上游提交锁点的引用。
- 无需修改 `.trellis/workflow.md` 全局流程合同。
