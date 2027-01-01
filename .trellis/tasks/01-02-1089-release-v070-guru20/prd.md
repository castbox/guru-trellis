# 发布准备 Guru Trellis v0.7.0-guru.20 整体需求

## 1. 来源与术语

| 稳定标识 | 可解析 locator | 章节/条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| `SRC-ISSUE-1089` | `https://github.com/castbox/guru-trellis/issues/1089` | 发布目标与版本来源、阶段一：发布准备、阶段二：精确候选发布门禁、本版本专项验收、正式发布及关单、范围边界 | 要求（Direct Source） | 定义 `v0.7.0-guru.20` 阶段一准备范围（D1 可分发源码 + D2 本仓 `source_locked` 采用）、`reference_only` 约束及阶段二承接边界 |
| `SRC-RELEASE-CONTRACT` | `.agents/skills/release-guru-trellis-version/references/contract.md` | Invocation Input And Fresh Authority、Two-Stage Lifecycle、Complete Source Before Actual Adoption、Whole Preparation Completion And Reference-Only Closure | 约定设计（`design_constraint`） | 规定两阶段发版合同、D1/D2 顺序拆分、`source_locked` 采用前置及 `reference_only` 关单不关闭发版单 |
| `SRC-EXT-MANIFEST` | `trellis/guru-team-extension.json` | 顶层 `version`、`target_trellis_cli`、`public_api` | 证据 | 核实当前规范扩展版本 `0.7.0-guru.19` 与 CLI `0.7.0-castbox.6` |
| `SRC-SOURCE-LOCK` | `trellis/presets/guru-team/source/trellis-source.json` | `commit`、`cli_version`、`package_manager` | 证据 | 核实 Fork 来源锁 `93f0a8492147d572af65e51057be86bf29e51426` 与 CLI `0.7.0-castbox.6` 保持不变 |
| `SRC-INSTALLED-EXT` | `.trellis/guru-team/extension.json`、`.trellis/.version` | `extension.version`、`source`、CLI 版本 | 证据 | 核实当前本仓安装版本 `0.7.0-guru.19` 与 CLI `0.7.0-castbox.6` |

核心术语边界：
- **扩展版本（`0.7.0-guru.20`）**：`trellis/guru-team-extension.json.version` 与安装后的 `.trellis/guru-team/extension.json` 中的 `extension.version`。
- **仓库附注标签（`v0.7.0-guru.20`）**：阶段二冻结候选后创建的不可变 Git 标签与 GitHub Release 目标。
- **官方 Trellis CLI 版本（`0.7.0-castbox.6`）**：`.trellis/.version` 与来源锁记录的 CLI 版本，本次发版保持不变。
- **阶段一（本 Task）vs 阶段二（合并后发版）**：本 Task 仅承担阶段一准备（D1 可分发源码交付 + D2 本仓 `source_locked` 正式采用 + 任务归档记账），以 `reference_only` 关联 `#1089`；阶段二精确候选冻结、门禁验证、打 tag、固定标签冒烟、发布 GitHub Release、本地工作区收敛与最终关闭 `#1089` 属于合并后的独立发版流程。

## 2. 背景与问题

当前 `main@83f4f887eea69794c45d9f103c93718acd9383f8` 相对前驱正式版本 `v0.7.0-guru.19`（`89ab2408a253d0e5ffbb7ae8380748ccbca08c16`）已合入五项功能与修复变更（`#1074`、`#1077`、`#1079`、`#1081`、`#1080`），但仓库中的可分发版本面与本仓安装仍停留在 `0.7.0-guru.19`：

1. 规范扩展清单 `trellis/guru-team-extension.json` 仍为 `0.7.0-guru.19`。
2. `guru-upgrade-installation` 包的目标版本常量 `TARGET_GURU`（`runtime/owner.py`）、输出 Schema（`schemas/public-upgraded-output.schema.json`）、两处 stop consumer Schema（`trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json` 与 `trellis/skills/guru-team/packages/guru-upgrade-installation/consumers/stop/production/upgrade-installation-upgraded.schema.json`）及示例（`examples/public-upgraded-output.json`）仍为 `0.7.0-guru.19`。
3. 根目录 `README.md`、`trellis/workflows/guru-team/README.md` 与 `trellis/presets/guru-team/README.md` 中的当前版本与发布引用仍指向 `0.7.0-guru.19` / `v0.7.0-guru.19`。
4. 本仓安装产物（`.trellis/guru-team/extension.json`、受管技能包、四平台投影与工作流副本）尚未通过 `guru-upgrade-tools` 的 `dependency_mode=source_locked` 升级采用 `0.7.0-guru.20`。

## 3. 目标与非目标

**整体目标（阶段一准备 Task）：**
1. **D1 — 可分发源码**：更新 `0.7.0-guru.20` 的全部规范版本面（扩展清单、`guru-upgrade-installation` 目标版本常量/Schema/示例、三份公开 README），核对五项变更的分发完整性与版本兼容性，完成源码、四平台投影、上游归属、干净临时仓安装及受影响回归验证，通过独立 Branch Review 后合入 `main`。
2. **D2 — 本仓正式采用**：在 D1 正式合入 `main` 后，基于干净、已交付且匹配的源码，通过 `guru-upgrade-tools`（`dependency_mode=source_locked`）完成本仓正式采用与全部受管产物核验，保留现有 Task、历史归档、会话、工作区及用户配置，通过独立 Branch Review 后合入 `main`。
3. **整体完成与参考归档**：两个 Delivery 均合入后完成整项 Task Completion、Closure（`reference_only` 返回 `no_mutation`，不关闭 `#1089`）、Finish 归档记账与受管资源清理。

**明确非目标：**
- 不升级官方 Trellis CLI（保持 `0.7.0-castbox.6`），不修改 `castbox/Trellis` Fork 来源锁（保持 `93f0a8492147d572af65e51057be86bf29e51426`）。
- 不修改历史版本说明、历史 Schema 或私有发版 Skill 的分发边界（`release-guru-trellis-version` 不进入公共注册表或外部安装）。
- 不执行历史 Task 数据迁移或转换历史归档。
- 不在本 Task 中引入额外发布账本、动态进度文件、发布状态提交或任务内 `release-notes*.md`。
- 不在本 Task 的 PR 或 Closure 中关闭 `#1089`（所有 PR 仅使用 `Refs #1089`）。
- 不将本 Task 扩张为累计多平台 Release Gate 矩阵。

## 4. 真实调用方、场景与流程

- **SCN-01（D1 可分发源码交付）**：
  - 调用方：发布维护者与下游使用 `gh:castbox/guru-trellis/trellis` 的项目/安装器。
  - 前置条件：`main@83f4f887e` 已包含 `#1074`、`#1077`、`#1079`、`#1081`、`#1080`；CLI 与 Fork 来源锁不变。
  - 触发动作：在独立 Delivery D1 中更新扩展清单、`guru-upgrade-installation` 目标版本常量/Schema/示例及三份公开 README，并运行源码包、四平台投影、归属、干净临时仓安装与受影响回归检查。
  - 处理行为：仅修改可分发规范源码与公开文档，不提前手工改写本仓 `.trellis/guru-team/` 安装副本。
  - 可观察结果：规范源码与公开文档一致指向 `0.7.0-guru.20` / `v0.7.0-guru.20`，全部 D1 验证通过，经独立 Branch Review 后以 `Refs #1089` 合入 `main`。

- **SCN-02（D2 本仓 `source_locked` 正式采用）**：
  - 调用方：本仓日常开发者与阶段二候选门禁。
  - 前置条件：D1 已正式合入 `main`；存在干净、已交付且匹配的 D1 源码 commit。
  - 触发动作：在独立 Delivery D2 中通过 `guru-upgrade-tools`（`dependency_mode=source_locked`）预览、准备、执行并核验本仓升级。
  - 处理行为：更新本仓受管安装清单、受管运行时、四平台投影、原生模板与执行权限，完整保留现有 Task、历史归档、会话、工作区及用户配置。
  - 可观察结果：本仓 `.trellis/guru-team/extension.json` 的 `extension.version` 为 `0.7.0-guru.20`，`.trellis/.version` 保持 `0.7.0-castbox.6`，安装校验、归属与漂移检查通过，经独立 Branch Review 后以 `Refs #1089` 合入 `main`。

- **SCN-03（阶段一整项完成与 `reference_only` 归档）**：
  - 调用方：阶段一 Finish 流程与后续阶段二候选冻结流程。
  - 前置条件：D1 与 D2 均已合入 `main`。
  - 触发动作：执行整项 Task Completion、Closure、Finish 归档记账合并与资源清理。
  - 可观察结果：Completion 判定 `completed`，Closure 返回 `no_mutation`（`#1089` 保持 `OPEN`），Finish 归档合入 `main` 为阶段二提供干净冻结候选。

## 5. 行为要求

- **REQ-01（规范扩展清单更新）**：将 `trellis/guru-team-extension.json` 的 `version` 更新为 `"0.7.0-guru.20"`；`target_trellis_cli`、`requires.trellis_cli`、`tested.trellis_cli` 保持 `"0.7.0-castbox.6"`，默认安装平台与公共 API 范围不变（来源：`SRC-ISSUE-1089`、`SRC-RELEASE-CONTRACT`）。
- **REQ-02（`guru-upgrade-installation` 目标版本同步）**：同步以下 5 处文件至 `0.7.0-guru.20`：
  1. `trellis/skills/guru-team/packages/guru-upgrade-installation/runtime/owner.py`（`TARGET_GURU`）；
  2. `trellis/skills/guru-team/packages/guru-upgrade-installation/schemas/public-upgraded-output.schema.json`；
  3. `trellis/skills/guru-team/packages/guru-upgrade-installation/consumers/stop/production/upgrade-installation-upgraded.schema.json`；
  4. `trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json`；
  5. `trellis/skills/guru-team/packages/guru-upgrade-installation/examples/public-upgraded-output.json`。
  保留既有历史 Schema 与兼容断言，不修改私有发版 Skill 分发边界。
- **REQ-03（三份公开 README 同步）**：同步 `README.md`、`trellis/workflows/guru-team/README.md`、`trellis/presets/guru-team/README.md` 中当前规范扩展版本、维护目标及固定标签安装示例至 `0.7.0-guru.20` / `v0.7.0-guru.20`，保留历史版本说明与发版前置说明。
- **REQ-04（D1/D2 严格顺序拆分）**：D1 必须独立完成源码、四平台投影、归属、干净临时仓安装与受影响回归验证并合入 `main`；仅在 D1 正式 `delivered` 后，由 Completion 返回 `additional_delivery_required` 创建 D2，禁止提前创建 D2 或手工覆盖本仓安装副本。
- **REQ-05（D2 本仓 `source_locked` 正式采用）**：D2 基于已合入的干净匹配源码调用 `guru-upgrade-tools`（`dependency_mode=source_locked`）升级本仓，核验安装清单、受管运行时、四平台投影、原生模板、来源锁、执行权限与入口，保留现有 Task、历史归档、会话、工作区与用户配置。
- **REQ-06（`reference_only` 关单与归档）**：所有准备 PR 仅使用 `Refs #1089`，严禁出现自动关单关键字；Stage 1 Closure 必须返回 `no_mutation`，Finish 完成归档记账合入 `main`。

## 6. 约束与依赖

- **流程与架构约束**：严格遵循 `release-guru-trellis-version` 私有发版合同（`SRC-RELEASE-CONTRACT`）与现行 Guru Team 工作流；每个 Delivery 独立完成 Planning、实施、工程自检、TaskCommit、独立 Branch Review、Publication、Merge。
- **工具与环境依赖**：
  - 干净且已构建的 `castbox/Trellis@93f0a8492147d572af65e51057be86bf29e51426` 本地 Fork 源码（用于 D1 临时仓安装验证与 D2 `source_locked` 升级）；若本地尚未存在该 commit 的构建副本，需按来源锁定位或准备。
  - GitHub CLI (`gh`) 已认证并绑定 `castbox/guru-trellis`。
- **数据/迁移不适用说明**：无业务数据库或历史 Task 数据迁移；`.trellis/.version` 保持 `0.7.0-castbox.6` 不变。

## 7. 可观察验收与验证方式

- **AC-01（D1 版本面与分发完整性）**：对应 `REQ-01`–`REQ-03`。在 D1 工作区运行 `check-skill-packages.sh --root . --mode source --json`、三处公开平台投影根检查（`.agents/skills`、`.claude/skills`、`.cursor/skills`）及 `check-upstream-ownership.sh --repo . --json` 全部通过；规范源码与三份 README 一致指向 `0.7.0-guru.20` / `v0.7.0-guru.20`。
- **AC-02（D1 临时仓安装与回归）**：对应 `REQ-01`–`REQ-03`、`REQ-04`。使用匹配 Fork 构建运行干净临时仓安装验证及受影响的 `guru-upgrade-installation` / 包契约回归测试全部通过；独立 Branch Review 零未关闭 P0–P3 发现并合入 `main`（PR 正文仅 `Refs #1089`）。
- **AC-03（D2 本仓正式采用）**：对应 `REQ-04`、`REQ-05`。D1 合入后，D2 通过 `guru-upgrade-tools`（`dependency_mode=source_locked`）升级本仓，`.trellis/guru-team/extension.json` 显示 `version=0.7.0-guru.20` 且来源可证、`.trellis/.version` 保持 `0.7.0-castbox.6`，`check-skill-packages.sh --mode installed`、归属与 `check-dogfood-overlay-drift.sh` 通过，既有 Task/归档/配置完整保留；独立 Branch Review 通过并合入 `main`（PR 正文仅 `Refs #1089`）。
- **AC-04（阶段一完成与归档）**：对应 `REQ-06`。整项 Task Completion 判定 `completed`，Closure 返回 `no_mutation`（`#1089` 仍为 `OPEN`），Finish 归档记账合入 `main`，受管临时资源清理完成。

## 8. 实际未决项

当前无阻塞进入范围验收与 D1 规划的未决需求问题。本地 `castbox/Trellis@93f0a8492147d572af65e51057be86bf29e51426` Fork 构建路径将在 D1 规划与实施阶段核实定位。
