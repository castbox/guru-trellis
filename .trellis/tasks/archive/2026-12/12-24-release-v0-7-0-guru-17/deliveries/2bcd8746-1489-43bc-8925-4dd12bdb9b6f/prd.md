# D1 准备 Guru Trellis v0.7.0-guru.17 分发源码需求

## 1. 整体来源与术语

- 公共 `accepted_scope`：`.trellis/tasks/12-24-release-v0-7-0-guru-17/prd.md`（`sha256:a3097b22566d8f9c0652828de65ffa05f6701fdcdbb5ca27db2ee5e96c7215ce`）
- 本批 `planning_root`：`.trellis/tasks/12-24-release-v0-7-0-guru-17/deliveries/2bcd8746-1489-43bc-8925-4dd12bdb9b6f`

| 标识 | 可解析位置 | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| SRC-1 | `https://github.com/castbox/guru-trellis/issues/1049` | `发布目标`、`交付与验收` | 要求 | 定义 `0.7.0-guru.17` 版本目标与阶段一 D1 准备义务 |
| SRC-2 | `.agents/skills/release-guru-trellis-version/references/contract.md` | `Complete Source Before Actual Adoption`、`Forbidden Persistence` | 约定设计 | 规定 D1 先交付完整可分发源码与公开说明，D2 再从合入提交执行 `source_locked` 采用 |
| SRC-3 | `.trellis/tasks/12-24-release-v0-7-0-guru-17/prd.md` | `REQ-01`–`REQ-05`、`AC-01`、`AC-02`、`AC-04` | 要求 | 本 Task 整体范围权威 |

## 2. 整体与本批目标、非目标

- **本批独立交付目标**：将 `castbox/guru-trellis` 的 canonical 扩展清单、`guru-upgrade-installation` 直接版本消费者及公开 README 版本说明升级至 `0.7.0-guru.17` / `v0.7.0-guru.17`（前驱 `v0.7.0-guru.16`，沿用 CLI `0.7.0-castbox.6` 与 Fork `313ff7a0`），通过源码校验、四平台投影校验、相关单测与临时仓库安装验证，以 `Refs #1049` 合入 `main`。
- **覆盖的整体要求**：`REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`（D1 源码先于采用部分）、`REQ-05`（D1 PR 引用边界）。
- **本批排除项**：不在 D1 修改 `.trellis/guru-team/` 下的本仓受管安装副本（留待 D1 合入后由 D2 通过 `guru-upgrade-tools` 的 `source_locked` 路径收敛）；不变更 CLI/Fork lock；不执行阶段二 tag、冒烟、GitHub Release 或关闭 `#1049`。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序事实**：本批为首次切片（D1），尚无前序 Delivery。
- **起点与基线**：`origin/main` 固定提交 `0bb40c66d455f902d5c9d0a894102243a728e584`；当前 canonical 清单与公开文档均为 `0.7.0-guru.16`。
- **剩余责任与整体 Completion 关系**：D1 合入后，本仓实际安装采用（`AC-03`）由独立切片 D2 承接；D1 与 D2 全部合入且通过验证后，整体 Task 才可进入 Completion、reference-only Closure（`no_mutation`）与 Finish 归档。

## 4. 本批调用方、场景与流程

- **SC-D1-01（源码与直接消费者版本同步）**：发版执行者与安装/升级校验器读取 `trellis/guru-team-extension.json` 与 `trellis/skills/guru-team/packages/guru-upgrade-installation/`；触发源码更新后，清单版本、`TARGET_GURU`、输出 schema/example 及共享 stop consumer schema 均一致为 `0.7.0-guru.17`，且版本不匹配拒绝逻辑保持原行为。
- **SC-D1-02（公开文档版本说明更新）**：新装或维护用户读取 `README.md`、`trellis/presets/guru-team/README.md` 与 `trellis/workflows/guru-team/README.md`；文档显示当前 canonical 版本为 `0.7.0-guru.17`、目标 tag 为 `v0.7.0-guru.17`、前驱为 `v0.7.0-guru.16`，并明确仅当对应非 draft/非 prerelease Release 存在时才执行 `.17` 正式安装示例。

## 5. 完整行为、条件与约束

- 更新 `trellis/guru-team-extension.json` 的 `version` 为 `0.7.0-guru.17`；`target_trellis_cli`、`requires.trellis_cli`、`tested.trellis_cli` 保持 `0.7.0-castbox.6`。
- 更新 `trellis/skills/guru-team/packages/guru-upgrade-installation/runtime/owner.py`（`TARGET_GURU = "0.7.0-guru.17"`）、`schemas/public-upgraded-output.schema.json`、`examples/public-upgraded-output.json`、`consumers/stop/production/upgrade-installation-upgraded.schema.json` 及 `trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json` 至 `0.7.0-guru.17`。
- 更新 `README.md`、`trellis/presets/guru-team/README.md` 与 `trellis/workflows/guru-team/README.md` 中的当前版本、安装示例 tag 与前驱声明；历史版本段落和历史测试观察保持原样。
- 约定设计来源（SRC-2）的唯一处置见本批 `design.md` 第 3 节；本批不触碰 `.trellis/guru-team/` 已安装受管文件，不在 PR 中使用关闭关键词。

## 6. 本批验收、验证方式与未决项

- **AC-D1-01**：运行 `./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`、三组公共平台根（`.agents/skills`、`.claude/skills`、`.cursor/skills`）source 校验及 `./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`，全部通过且版本一致。
- **AC-D1-02**：运行 `guru-upgrade-installation` 相关单测与 `.agents/skills/release-guru-trellis-version/tests/test_contract.py`，确认版本消费者与发版合同回归通过。
- **AC-D1-03**：在干净临时目录验证 D1 源码可完整安装 `0.7.0-guru.17` 扩展与四平台受管投影（声明仅证明来源可用性，不替代 D2 实际采用）。
- **AC-D1-04**：D1 PR 标题与正文为中文、真实陈述验证与未验证边界，并仅使用 `Refs #1049`。
- **未决项**：无阻塞当前规划的未决项。

## 7. Canonical 引用与本轮差额

- Architecture authority：`docs/architecture/README.md`（`guru-trellis-architecture`）及 `docs/architecture/00-foundation/`、`docs/architecture/06-governance/`；本批仅做常规版本迭代与直接消费者同步，无架构边界、Skill 接口或状态机变更（`no_architecture_impact`）。
- RDT authority：`docs/requirements/README.md`、`docs/design/README.md`、`docs/test/README.md`（`guru-trellis-rdt`）；本批不引入新功能或契约变化，无需新增或修改 RDT 权威单元。
