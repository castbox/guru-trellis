# 需求文档：承接上游 Antigravity 完整适配（#971）

## 1. 背景与来源权威

- **需求来源**：[castbox/guru-trellis#971](https://github.com/castbox/guru-trellis/issues/971)（`exact_source`）
- **上游依赖与约束**：[castbox/Trellis#73](https://github.com/castbox/Trellis/issues/73) / [PR #74](https://github.com/castbox/Trellis/pull/74)（已合入 `51c4adcfa9358bc0994bd42258fae6fb8a67c222`，CI `49246005963` 通过）
- **前置基线**：#956、#957（`v0.7.0-guru.14`）、#724（`.agents/skills` 投影约定）

`v0.7.0-guru.14` 虽已将 Antigravity 纳入默认四平台，但仍停留在旧版平台定义：缺少 `.agents/hooks.json` 生命周期 Hooks；收口入口投影在废弃的 `.agent/workflows/guru-finish-work.md`；Skill 投影在 `.agent/skills/`，与 `.agents/skills/` 重复。上游 `castbox/Trellis#73` 已完成原生能力改造，本 Task 负责 Guru Trellis 侧下游承接。

## 2. 整体范围与职责边界

### 2.1 本 Task 承担
1. **锁定上游 Fork 提交**：将 `trellis/presets/guru-team/source/trellis-source.json` 锁定到合入 `castbox/Trellis#73` 的提交 `51c4adcfa9358bc0994bd42258fae6fb8a67c222`（tree `e86530eaff4bbb9b41589c211a4aa44d80c03057`、CI `49246005963`、`cli_version: 0.7.0-castbox.6`），使默认四平台安装与升级自动获得 Antigravity 原生 `.agents/hooks.json`（`"trellis"` 块）与 `.agents/skills/`。
2. **更新 Guru 侧 Antigravity 平台定义、投影与安装态校验**：
   - 更新 pinned inventory 来源至 `castbox/Trellis@51c4adcfa9358bc0994bd42258fae6fb8a67c222:packages/cli/src/types/ai-tools.ts#AI_TOOLS` 及对应 `inventory_sha256`、`inventory_version`；
   - 将 `antigravity` 描述符更新为：`config_dir: ".agents"`、`skill_root: ".agents/skills"`、`entry_path: ".agents/skills/guru-finish-work/SKILL.md"`、`entry_kind: "skill_command"`；
   - 迁移 canonical overlay：移除 `trellis/presets/guru-team/overlays/.agent/workflows/guru-finish-work.md`，新增 `trellis/presets/guru-team/overlays/.agents/skills/guru-finish-work/SKILL.md`；
   - 更新 `trellis/guru-team-extension.json`、`trellis/presets/guru-team/ownership/upstream-ownership.json`、`guru_platform_inventory.py`、`platform_projection_contract.py` 及 dogfood / 上游投影校验器（`.agents/hooks.json` 加入可编辑平台配置列表，`.agents/skills/guru-finish-work/SKILL.md` 与共享 Skill 投影共存校验无冲突）。
3. **补齐从 `v0.7.0-guru.14` 升级迁移路径**：
   - 扩展 `apply_guru_team_trellis_preset.py` 对受管旧投影 `.agent/skills/guru-*` 与 `.agent/workflows/guru-finish-work.md` 的 provenance 识别、安全清理与空目录回收（未修改的受管旧文件自动移除，本地有修改时按既有 sidecar 规则保守保留并报冲突）；
   - 完整保留其他平台（Claude / Codex / Cursor）配置及业务仓 `.agents/hooks.json` 中的自定义顶层 hook 键；
   - 同步本仓库 dogfood 安装副本并消除漂移。

### 2.2 本 Task 不承担
1. 不在 Guru Trellis 内自建 Hook 协议适配层或修改上游 Hook 逻辑（统一由 `castbox/Trellis#73` 承担）。
2. 不硬编码业务仓私有安全守卫规则；业务仓直接在 `.agents/hooks.json` 中以独立顶层键扩展。
3. 不包含正式发版（Tag / Release）动作本身。

## 3. 验收标准

1. **干净四平台默认安装**：样本仓执行默认安装后，`.agents/skills/` 包含全部 Guru Skill 及 `guru-finish-work/SKILL.md`，`.agents/hooks.json` 包含 Antigravity 原生 `"trellis"` Hook 块，不再生成 `.agent/workflows/` 或 `.agent/skills/`，安装态校验通过。
2. **非 Antigravity 平台组合校验**：未选择 `antigravity` 安装时，不生成 `antigravity` 专属的 `.agents/skills/guru-finish-work/SKILL.md` 投影，不干扰其他平台校验。
3. **从 `v0.7.0-guru.14` 升级迁移**：旧仓升级后自动移除受管的 `.agent/workflows/guru-finish-work.md` 与 `.agent/skills/guru-*`，写入新 `.agents/skills/guru-finish-work/SKILL.md` 与 `.agents/hooks.json`，完整保留 Claude / Codex / Cursor 配置及用户自定义顶层 hook 键。
4. **真实 Antigravity 宿主验证**：在已绑定活跃 Guru Task 的 Antigravity 会话中验证：
   - 新会话启动与每轮首调准确注入当前活跃 Guru Task 状态；
   - `guru-finish-work` 作为 Skill 可被正常发现与调用。
