# D2 本仓 `source_locked` 工具采用设计

## 1. 设计目标、需求承接与内容基线

本批承接 `prd.md` 的 `S2` 与 `AC2`。固定开发基线为 D1 实际交付后的分支头 `ba3ffa84c00d8456f642d2e9f218c300b3c215f3`（对应已合入 `main` 的 `537f64969523e6e584d3a2c2ef4d7e602c3fef28`）。依 `docs/architecture/README.md`、`00-foundation/design-constitution.md` 与 `06-governance/change-contract.md`，独立候选评估结论为 `no_architecture_impact`，沿用既有 `guru-upgrade-tools`（`source_locked`）职责。

## 2. 当前系统、边界与目标差额

D1（`delivery:537f64969523e6e584d3a2c2ef4d7e602c3fef28`）已通过 PR #1071 将 `0.7.0-guru.19` 可分发源码合入 `main`。本仓当前已安装 `.trellis/guru-team/extension.json` 仍为 `0.7.0-guru.18`（脏源 `446e5994`），受管包 `guru-upgrade-installation` 与原生模板哈希仍停留在前驱状态。本批通过干净检出的 D1 合入提交 `537f64969523e6e584d3a2c2ef4d7e602c3fef28` 与匹配构建的 `castbox/Trellis@93f0a8492147d572af65e51057be86bf29e51426` 运行 `guru-upgrade-tools`（`dependency_mode=source_locked`），将本仓受管安装收敛至 `0.7.0-guru.19`。

## 3. 来源设计处置（唯一）

| 来源及承诺 | 处置 | 落点、理由及影响 | 上游处置 |
| --- | --- | --- | --- |
| `#1070` 交付与验收 1 D2：从干净合入提交及匹配 `93f0a849` Fork 运行 `guru-upgrade-tools`（`source_locked`）同步 `.trellis/guru-team/`、四默认平台投影、原生 `.trellis/scripts/common/` 与 `.trellis/.template-hashes.json` | retain | 第 4、5、8 节严格按 `preview.sh -> prepare.sh -> invoke.sh` 执行，不手工编辑安装副本 | 消费 D1 合入提交 `537f64969` 与 Fork `93f0a849` |
| `#1070` 交付与验收 1 D2：保留 `.trellis/.version`（`0.7.0-castbox.6`）、活动任务、历史归档、会话与用户配置 | retain | 第 4、8 节显式核验升级前后保留项不变 | 无偏离 |
| `release-guru-trellis-version/references/contract.md`：D2 独立审查与 `Refs #1070` 交付 | retain | 第 8 节完成独立 `guru-review-branch`、PR（`Refs #1070`）与三平台 CI 后合入 | 无偏离 |

## 4. 工具升级执行与文件边界

- 从独立干净临时检出的 `537f64969523e6e584d3a2c2ef4d7e602c3fef28` 加载 `trellis/skills/guru-team/packages/guru-upgrade-tools`，以 `dependency_mode=source_locked`、`checkout=/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/1070-release-v0-7-0-guru-19`、`upstream_source` 指向已构建的 `/Users/wumengye/Documents/GoProjects/Trellis`（`93f0a8492147d572af65e51057be86bf29e51426`）执行：
  1. `scripts/preview.sh`（只读收集当前受管文件、原生模板、平台选择与保留项现状）；
  2. `scripts/prepare.sh`（冻结单次 `tools_input`、`AGENTS.md` `action=custom` 与四默认平台 `antigravity/claude/codex/cursor` 计划）；
  3. `scripts/invoke.sh`（执行受管写入与目标校验，返回 `tools_upgraded`）。
- 升级后立即移除临时干净源检出，不在本仓留下临时文件、`.new`/`.bak` 或 `__pycache__`。

## 5. 保留项与约束

- `.trellis/.version` 保持 `0.7.0-castbox.6`；
- `.trellis/tasks/`（含本任务与历史归档）、`.trellis/workspace/`、会话与 `.trellis/guru-team/config.yml` 用户配置保持不变；
- `AGENTS.md` 仅通过原渲染器更新受管区块，保留用户自定义正文。

## 6. 接口、路由与兼容边界

不新增或修改公共 Skill ID、typed exit、schema 或 CLI 参数。不绕过历史任务保护，不转换历史归档任务。

## 7. 边界条件与失败处理

- 若 `preview.sh` / `prepare.sh` / `invoke.sh` 报告来源不匹配、未完成事务、文件冲突或目标校验失败，按 `guru-upgrade-tools` 同操作恢复合同处理，不手工修补 `.trellis/guru-team/extension.json`。

## 8. 验证映射

- V1（`AC2`）：核验升级后 `.trellis/guru-team/extension.json` 为 `0.7.0-guru.19` 且 `source.commit=537f64969523e6e584d3a2c2ef4d7e602c3fef28`、`source.tree_state=clean`，`.trellis/guru-team/trellis-source.json` 锁定 `93f0a8492147d572af65e51057be86bf29e51426`，`.trellis/.version` 为 `0.7.0-castbox.6`；运行 `.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json`、`trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`、`trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh --repo .`、`git diff --check`，核对保留项及无 `.new`/`.bak`/字节码残留。
- V2（`AC2`）：运行受管 Python 行为检查与独立 `guru-review-branch`，建 PR（`Refs #1070`）并核验三平台 `Targeted native CI` 通过后合入 `main`。

## 9. Canonical 引用、本轮差额与实际未决项

沿用 `docs/architecture/04-integrations/distribution.md`（`ARCH-INT-014`、`ARCH-INT-015`、`ARCH-INT-023`、`ARCH-INT-060`、`ARCH-INT-063`）。本批无需架构贡献或 ADR，无未决项。
