# Delivery D1 实施计划（#971）

## 1. 变更清单

1. **上游锁点与元数据**：
   - `trellis/presets/guru-team/source/trellis-source.json`
   - `trellis/presets/guru-team/scripts/python/guru_platform_inventory.py`
   - `trellis/presets/guru-team/scripts/python/platform_projection_contract.py`
   - `trellis/presets/guru-team/ownership/upstream-ownership.json`
   - `trellis/guru-team-extension.json`
2. **Canonical Overlay 迁移**：
   - 删除 `trellis/presets/guru-team/overlays/.agent/workflows/guru-finish-work.md`
   - 新增 `trellis/presets/guru-team/overlays/.agents/skills/guru-finish-work/SKILL.md`
3. **安装器升级迁移与校验器**：
   - `trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py`
   - `trellis/presets/guru-team/scripts/python/verify_dogfood_platform_selection.py`
   - `trellis/presets/guru-team/scripts/python/verify_dogfood_upstream_projection.py`
4. **文档同步**（按实际引用最小更新）：
   - `trellis/presets/guru-team/README.md`、`trellis/workflows/guru-team/README.md`（若提及上游锁点或 Antigravity 路径）
5. **测试更新与新增**：
   - 更新 `test_guru_platform_inventory.py`、`test_upstream_ownership.py`、`test_dogfood_platform_selection.py`、`test_apply_guru_team_trellis_preset.py`、`test_verify_dogfood_upstream_projection.py`、`test_verify_native_platform_load.py` 等受影响测试；
   - 新增覆盖 AC1/AC2/AC3 的定向单测（干净默认四平台、无 `antigravity` 组合、从 `v0.7.0-guru.14` 升级清理与冲突保护、`.agents/hooks.json` 自定义键保留）。
6. **Dogfood 同步**：
   - 使用锁定提交 `castbox/Trellis@51c4adcfa9358bc0994bd42258fae6fb8a67c222` 同步本 worktree 官方上游投影（含 `.agents/hooks.json` 与 `.agents/hooks/*.py` 及旧 `.agent/` 上游文件清理）；
   - 通过 `trellis/presets/guru-team/scripts/bash/apply.sh --repo .`（或 `guru-upgrade-tools`）同步 Guru dogfood 副本，移除受管旧 `.agent/` 投影并写入 `.agents/skills/guru-finish-work/SKILL.md`。

## 2. 验证计划

1. **单元测试与契约校验**：
   - `trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`
   - `verify_dogfood_upstream_projection.py --repo-root . --fork-source <built-castbox-Trellis@51c4adcf> --json`
   - 定向运行 `unittest` 覆盖平台 inventory、ownership、preset apply、upgrade migration、dogfood selection、native platform load、upstream projection 等全部相关测试套件。
2. **代表性 Throwaway 端到端验证（AC1/AC2/AC3）**：
   - 使用真实构建的 `castbox/Trellis@51c4adcfa9358bc0994bd42258fae6fb8a67c222` CLI 在临时仓验证：
     - 干净四平台默认安装（AC1）；
     - 非 Antigravity 平台组合（`claude`/`codex`/`cursor`）安装（AC2）；
     - 从 `v0.7.0-guru.14`（旧 CLI + 旧 preset + 自定义 `.agents/hooks.json` 顶层键）升级至新版本（AC3）。
3. **真实 Antigravity 宿主验证（AC4）**：
   - 在当前绑定活跃 Guru Task 的 Antigravity 会话环境中，直接对安装的 `.agents/hooks/session-start.py`、`inject-workflow-state.py`、`inject-subagent-context.py` 传入真实 `conversationId` 验证输出，并核实 `.agents/skills/guru-finish-work/SKILL.md` 的原生 Skill 发现格式与加载。
