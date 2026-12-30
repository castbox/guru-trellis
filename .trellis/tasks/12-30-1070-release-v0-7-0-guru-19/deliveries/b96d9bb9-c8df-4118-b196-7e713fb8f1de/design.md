# D1 分发源码设计

## 1. 设计目标、需求承接与内容基线

本批承接 `prd.md` 的 `S1a–S1c` 与 `AC1a–AC1c`。固定基线 `B` 为开工时同步的 `main` 提交 `7a4a83ef4c709f97d37c2b0c07fea9eda45d316c`，规划起点 `H0` 与 `B` 相同。实现后以 `B..H` 完整差异进入独立审查，PR 目标分支为 `main`。
依 `docs/architecture/README.md`（`guru-trellis-architecture`）、`00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`）及 `06-governance/change-contract.md`，独立候选评估结论为 `no_architecture_impact`，沿用既有分发与升级职责。

## 2. 当前系统、边界与目标差额

无前序 Delivery。`trellis/guru-team-extension.json` 的 `version` 与 `guru-upgrade-installation` 的 `TARGET_GURU`、公开输出 schema、两处 stop consumer schema 与示例当前仍为 `0.7.0-guru.18`；三份公开 README 仍以 `.18` 作为当前 canonical extension 与维护目标。canonical `trellis/presets/guru-team/source/trellis-source.json` 已在 PR #1068 中同步至 `castbox/Trellis@93f0a8492147d572af65e51057be86bf29e51426`（CLI `0.7.0-castbox.6`，`pnpm@10.32.1`），本批保持该来源锁不变。D1 不触碰本仓 `.trellis/guru-team/` 已安装副本，本仓 `source_locked` 采用留给 D2。

## 3. 来源设计处置（唯一）

| 来源及承诺 | 处置 | 落点、理由及影响 | 上游处置 |
| --- | --- | --- | --- |
| `#1070` 交付与验收 1 D1：更新 `trellis/guru-team-extension.json`、`guru-upgrade-installation` 目标常量与输出/两处 stop consumer schema 及示例为 `0.7.0-guru.19` | retain | 第 4、5 节成套替换，确保生产者、校验器与消费方版本一致 | 无偏离 |
| `#1070` 发布目标与版本来源：保持 `trellis-source.json` 锁定 `93f0a8492147d572af65e51057be86bf29e51426`、CLI `0.7.0-castbox.6`、`pnpm@10.32.1` 与 22 平台 pinned inventory | retain | 第 4、8 节核对来源锁并验证匹配 Fork 构建 | 消费已合入的 `castbox/Trellis#83` |
| `#1070` 交付与验收 1 D1：同步三份公开 README 及四平台源码投影、上游归属、干净临时仓四平台安装校验与三平台 `Targeted native CI` | retain | 第 5、8 节同步三份 README 的 `.19` 维护目标、前驱 `v0.7.0-guru.18`、变更摘要及非 draft/非 prerelease Release 执行条件 | 无偏离 |
| `release-guru-trellis-version/references/contract.md` Complete Source Before Actual Adoption | retain | D1 仅改可分发源码，不改本仓 `.trellis/guru-team/`；D2 待 D1 合入 `main` 后执行 `source_locked` 采用 | 无偏离 |

## 4. 模块与文件改动边界

- `trellis/guru-team-extension.json`：`version` 由 `0.7.0-guru.18` 更新为 `0.7.0-guru.19`，`target_trellis_cli`、`requires`、`tested` 与 22 平台 inventory 保持不变。
- `trellis/skills/guru-team/packages/guru-upgrade-installation/runtime/owner.py`：`TARGET_GURU` 由 `0.7.0-guru.18` 更新为 `0.7.0-guru.19`。
- `trellis/skills/guru-team/packages/guru-upgrade-installation/schemas/public-upgraded-output.schema.json`、`trellis/skills/guru-team/packages/guru-upgrade-installation/consumers/stop/production/upgrade-installation-upgraded.schema.json`、`trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json`、`trellis/skills/guru-team/packages/guru-upgrade-installation/examples/public-upgraded-output.json`：`installed_version` 常量与示例同步为 `0.7.0-guru.19`。
- `trellis/presets/guru-team/source/trellis-source.json`：保持 `93f0a8492147d572af65e51057be86bf29e51426` 不变，验证其与匹配构建一致。

## 5. 公开文档同步

同步更新三份公开说明：
- `README.md`：更新 `GURU_REF` 示例与非 draft/非 prerelease Release 前置条件至 `v0.7.0-guru.19`、当前 canonical extension 与维护目标至 `0.7.0-guru.19`、正式前驱至 `v0.7.0-guru.18`，并补充 `.19` 相对前驱的变更摘要（`#1067` / PR `#1068` 与 `castbox/Trellis#82` / PR `#83`）。
- `trellis/presets/guru-team/README.md`：更新当前 canonical extension 与 maintenance target 至 `0.7.0-guru.19` 及 `.19` 正式 Release 执行条件与变更说明，不另存 Fork SHA/CI 对照表。
- `trellis/workflows/guru-team/README.md`：同步维护目标、`.19` 正式 Release 执行条件、前驱 `v0.7.0-guru.18` 及本轮变更摘要。

## 6. 接口、路由与兼容边界

不新增或修改公共 Skill ID、typed exit、schema 版本号或 CLI 参数。`guru-upgrade-installation` 的 `upgraded` 输出与两处 stop consumer 同步识别 `0.7.0-guru.19`，已在目标或更高版本时保留原前置判断。不引入功能开关、额外配置、发布状态提交或发布账本。

## 7. 边界条件与失败处理

- 若匹配 Fork 构建未就绪或 `validate-source` 报告来源不匹配，立即停止并先完成匹配构建校验。
- 若源包、四平台源码投影、上游归属、升级合同单测、干净临时仓四平台安装或三平台 `Targeted native CI` 任一项失败，留在当前步骤修复并重验，不以跳过或放宽条件换取通过。

## 8. 验证映射

- V1 对应 `S1a`、`AC1a`：核验匹配 `93f0a849` Fork 构建，运行 `verify_trellis_compatibility_matrix.py validate-source`、`check-upstream-ownership.sh`、`check-skill-packages.sh --mode source` 及 `.agents/skills` / `.claude/skills` / `.cursor/skills` 三个平台发现根投影校验；在干净临时 Git 仓用匹配 CLI 初始化默认四平台并应用本批 workflow 与 preset，验证目标 `check-skill-packages.sh --mode installed`、清单、锁、入口、执行权限与无未解 sidecar/残留后清理临时仓。
- V2 对应 `S1b`、`S1c`、`AC1b`：运行 `guru-upgrade-installation/tests/test_contract.py` 升级合同与回归测试，验证示例通过三处 schema，内存编译检查改动 Python 文件语法，核对三份 README 链接、版本条件与 `git diff --check`。
- V3 对应 `AC1c`：建 PR 后通过 `gh pr checks` 核验 `Targeted native CI` 在 `ubuntu-24.04`、`macos-15`、`windows-2025` 全部通过。

## 9. Canonical 引用、本轮差额与实际未决项

沿用 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-014`、`ARCH-INT-015`、`ARCH-INT-060`、`ARCH-INT-063`）与 `docs/requirements/current/native-compatibility.md`、`docs/design/current/native-compatibility.md`、`docs/test/current/native-compatibility.md` 既有职责。本批仅更新发布版本参数与公开 README，无需架构贡献或 ADR。无未决项。
