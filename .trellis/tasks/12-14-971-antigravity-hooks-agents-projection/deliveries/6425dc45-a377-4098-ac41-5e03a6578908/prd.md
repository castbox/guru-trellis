# Delivery D1 需求文档：承接上游 Antigravity 完整适配（#971）

## 1. 交付范围与来源绑定

- **整体权威**：`.trellis/tasks/12-14-971-antigravity-hooks-agents-projection/prd.md`
- **Issue 来源**：[castbox/guru-trellis#971](https://github.com/castbox/guru-trellis/issues/971)（`exact_source`）
- **上游设计约束**：[castbox/Trellis#73](https://github.com/castbox/Trellis/issues/73) / [PR #74](https://github.com/castbox/Trellis/pull/74)（`51c4adcfa9358bc0994bd42258fae6fb8a67c222`）
- **交付切片**：单一完整切片 D1，覆盖 AC1–AC4 全部需求。

## 2. 需求条目与验收映射

| 编号 | 需求描述 | 对应验收标准 |
| --- | --- | --- |
| R1 | 将 `trellis-source.json` 锁定到 `castbox/Trellis@51c4adcfa9358bc0994bd42258fae6fb8a67c222`（tree `e86530eaff4bbb9b41589c211a4aa44d80c03057`，CI `49246005963`，CLI `0.7.0-castbox.6`），使默认四平台安装与升级自动获得上游 Antigravity 原生 `.agents/hooks.json` 与 `.agents/skills/`。 | AC1、AC3 |
| R2 | 更新 Guru 侧 Antigravity 平台描述符（`config_dir: ".agents"`、`skill_root: ".agents/skills"`、`entry_path: ".agents/skills/guru-finish-work/SKILL.md"`、`entry_kind: "skill_command"`）与 pinned inventory 摘要，迁移 canonical overlay，并同步安装态/dogfood 校验器。 | AC1、AC2 |
| R3 | 补齐从 `v0.7.0-guru.14` 升级清理：provenance 校验并移除受管旧 `.agent/workflows/guru-finish-work.md` 与 `.agent/skills/guru-*`，回收空目录，保留非受管文件、本地修改 sidecar、其他平台配置及 `.agents/hooks.json` 用户自定义顶层键。 | AC3 |
| R4 | 同步本仓库 dogfood 副本，完成单元测试、真实上游 CLI 干净安装与升级迁移验证，以及真实 Antigravity 宿主 Hook 注入与 `guru-finish-work` Skill 发现验证。 | AC1–AC4 |

## 3. 非目标

1. 不在 Guru Trellis 内自建 Hook 协议适配层或修改上游 Hook 逻辑。
2. 不硬编码业务仓私有安全守卫规则。
3. 不执行正式发版（Tag / Release）。
