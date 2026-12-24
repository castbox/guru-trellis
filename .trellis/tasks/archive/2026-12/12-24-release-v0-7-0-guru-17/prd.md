# 准备 Guru Trellis v0.7.0-guru.17 整体需求

## 1. 来源与术语

| 标识 | 可解析位置 | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| SRC-1 | `https://github.com/castbox/guru-trellis/issues/1049` | `发布目标`、`交付与验收` | 要求 | Direct Source（`reference_only`），定义 `v0.7.0-guru.17` 阶段一准备与两阶段发版边界 |
| SRC-2 | `.agents/skills/release-guru-trellis-version/references/contract.md` | `Invocation Input And Fresh Authority`、`Two-Stage Lifecycle`、`Complete Source Before Actual Adoption` | 约定设计 | 规定六项发版输入、D1 完整源码交付后再 D2 `source_locked` 采用、以及准备 PR 只引用不关单的规则 |
| SRC-3 | `trellis/guru-team-extension.json` | 顶层 `version`、`target_trellis_cli`、`requires`、`tested` | 证据 | 核对当前 canonical 扩展版本 `0.7.0-guru.16` 与 CLI `0.7.0-castbox.6` |
| SRC-4 | `trellis/presets/guru-team/source/trellis-source.json` | 完整锁定对象 | 证据 | 核对沿用的 Fork 锁定提交 `313ff7a0f3a3f900d30e417d13d6675225c72c14` 与 CLI `0.7.0-castbox.6` |

- **阶段一（准备 Task）**：本 Task 承接 `v0.7.0-guru.17` 发布前的源码准备（D1）与合入后的本仓实际安装采用（D2），以及 `reference_only` Closure 和 Finish 归档。
- **阶段二（合入后精确候选与发布）**：在阶段一交付与归档 PR 合入 `main` 后，另由发版合同从届时最新 `main` 冻结精确候选并独立执行候选门禁、附注标签、冒烟、GitHub Release、本地收敛与关单，不属于本 Task 完成边界。

## 2. 背景与问题

当前 `main`（`0bb40c66d455f902d5c9d0a894102243a728e584`）在正式前驱 `v0.7.0-guru.16`（`e3ac7f463119518e52f45ed8015347420b5b035a`）之后已合入任务身份查重优化与大小写漏判修复（`#1036/#1037`、`#1039`）、项目保留路径处理修复（`#765/#1040`）、独立 Planning 架构候选评估显式对象只读接入及说明同步（`#1042/#1044/#1048`），以及代码 Issue 单仓交付边界与建单审改路由更新（`#1043/#1046`）。

仓库内 canonical 扩展清单、`guru-upgrade-installation` 目标版本常量与输出 schema/example，以及公开 README 仍停留在 `0.7.0-guru.16`，且本仓实际安装（`.trellis/guru-team/`）也需在完整 canonical 源码合入 `main` 后经 `guru-upgrade-tools` 的 `source_locked` 路径收敛至 `0.7.0-guru.17`。

## 3. 目标与非目标

**整体目标**：
1. 在 D1 交付完整的 `0.7.0-guru.17` canonical 扩展清单、直接版本消费者（`guru-upgrade-installation` 目标版本常量、输出 schema 与示例）及公开 README 版本说明，并验证源码、接口、四平台投影与独立安装能力。
2. 在 D1 合入 `main` 后，在 D2 从完整干净已合入源码通过 `guru-upgrade-tools`（`source_locked`）更新并验证本仓实际安装至 `0.7.0-guru.17`，保留任务、历史归档、会话与用户配置。
3. 阶段一准备与归档 PR 全部以 `Refs #1049` 引用发版 Issue，Closure 保持 `no_mutation`，不提前关闭 `#1049`。

**非目标**：
- 不在本 Task 中变更官方 Trellis CLI 版本（保持 `0.7.0-castbox.6`）或 Fork 锁定提交（保持 `313ff7a0f3a3f900d30e417d13d6675225c72c14`）。
- 不在本 Task 中执行阶段二精确候选冻结、推送附注标签 `v0.7.0-guru.17`、固定标签冒烟、发布 GitHub Release、收敛外部本地工作区或关闭 `#1049`。
- 不迁移或改写历史任务归档，不扩展为全平台累计 Release Gate 矩阵。

## 4. 真实调用方、场景与流程

- **SC-01（D1 分发源码与公开文档准备）**：
  - 调用方：发版执行者与后续 D2 / 阶段二候选验证流程。
  - 前置条件：`main` 固定基线 `0bb40c66d`，前驱标签 `v0.7.0-guru.16`。
  - 触发动作：更新 canonical 版本清单、直接消费者与公开 README 至 `0.7.0-guru.17` / `v0.7.0-guru.17`，执行源码与投影校验及临时安装验证。
  - 可观察结果：D1 提交并通过独立完整审核，以 `Refs #1049` 合入 `main`；此时本仓受管安装副本留待 D2 更新。
- **SC-02（D2 本仓 `source_locked` 实际安装采用）**：
  - 调用方：发版执行者与后续阶段二候选 dogfood 身份核验。
  - 前置条件：D1 已合入 `main` 并取得干净匹配源码。
  - 触发动作：通过 `guru-upgrade-tools`（`source_locked`）更新本仓 `.trellis/guru-team/` 及四平台受管投影。
  - 可观察结果：本仓 `.trellis/guru-team/extension.json` 的 `extension.version` 为 `0.7.0-guru.17`，`.trellis/.version` 保持 `0.7.0-castbox.6`，受管文件与权限、漂移检查通过，任务/归档/配置完整保留，以 `Refs #1049` 合入 `main`。

## 5. 行为要求

- **REQ-01（版本轴区分与升级）**：将 `trellis/guru-team-extension.json` 的 `version` 更新为 `0.7.0-guru.17`；保持 `target_trellis_cli`、`requires.trellis_cli`、`tested.trellis_cli` 与 `trellis/presets/guru-team/source/trellis-source.json` 为 `0.7.0-castbox.6` / `313ff7a0f3a3f900d30e417d13d6675225c72c14` 不变（来源 SRC-1、SRC-2，对应 SC-01）。
- **REQ-02（直接版本消费者同步）**：同步 `trellis/skills/guru-team/packages/guru-upgrade-installation/` 下的 `runtime/owner.py`（`TARGET_GURU`）、`schemas/public-upgraded-output.schema.json`、`examples/public-upgraded-output.json`、`consumers/stop/production/upgrade-installation-upgraded.schema.json` 以及共享 `trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json` 至 `0.7.0-guru.17`，保持既有字段、校验语义与版本不匹配拒绝路径不变（来源 SRC-2，对应 SC-01）。
- **REQ-03（公开文档版本边界）**：同步 `README.md`、`trellis/presets/guru-team/README.md`、`trellis/workflows/guru-team/README.md` 中的当前 canonical 版本为 `0.7.0-guru.17`、发布目标标签为 `v0.7.0-guru.17`、正式前驱为 `v0.7.0-guru.16`，继续声明仅当非 draft/非 prerelease Release 存在时才执行 `.17` 正式安装示例，不回写历史版本说明与历史测试观察（来源 SRC-1、SRC-2，对应 SC-01）。
- **REQ-04（完整源码先于实际采用）**：D1 仅交付可分发源码、直接消费者与公开文档，不在 D1 手工修改 `.trellis/guru-team/` 受管安装副本；D1 合入后由 D2 从干净匹配源码执行 `guru-upgrade-tools`（`source_locked`）完成本仓实际采用与校验（来源 SRC-2，对应 SC-01、SC-02）。
- **REQ-05（引用关系与收口边界）**：本 Task 以 `reference_only` 关联 `#1049`，D1、D2 及 Finish 归档 PR 均只使用 `Refs #1049`，严禁使用关闭关键词，Task Closure 返回 `no_mutation`（来源 SRC-1、SRC-2，对应 SC-01、SC-02）。

## 6. 约束与依赖

- 严格遵守 `.agents/skills/release-guru-trellis-version/references/contract.md` 的两阶段生命周期、`Complete Source Before Actual Adoption` 与 `Forbidden Persistence`（不创建 `release-notes*.md`、PR/Release body 交接文件或动态勾选表）。
- 依赖当前仓库与 `origin/main`（`0bb40c66d455f902d5c9d0a894102243a728e584`）；D2 依赖 D1 实际合入后的干净提交及本地匹配 Fork 构建（`313ff7a0f3a3f900d30e417d13d6675225c72c14`）。
- 仅更新版本声明与既有直接消费者，不引入任何新接口、新状态字段、开关或防御性机制。

## 7. 可观察验收与验证方式

- **AC-01（D1 源码、直接消费者与四平台投影）**：对应 REQ-01、REQ-02、REQ-03。运行 `check-skill-packages.sh --root . --mode source --json`、四平台根投影校验（`.agents/skills`、`.claude/skills`、`.cursor/skills`）、`check-upstream-ownership.sh --repo . --json` 及 `guru-upgrade-installation` 与 `release-guru-trellis-version` 相关测试；确认版本一致且全部通过。
- **AC-02（D1 临时安装验证）**：对应 REQ-04。基于 D1 源码验证干净临时仓库可安装完整 `0.7.0-guru.17` 扩展与受管投影，明确声明该结果仅验证来源可用性，不替代 D2 实际采用。
- **AC-03（D2 本仓 `source_locked` 实际采用与保留）**：对应 REQ-04、REQ-05。D1 合入后经 `guru-upgrade-tools`（`source_locked`）更新本仓安装，运行 `check-skill-packages.sh --root . --mode installed --json` 与漂移检查，核对 `.trellis/guru-team/extension.json` 为 `0.7.0-guru.17`、`.trellis/.version` 为 `0.7.0-castbox.6`，且任务/归档/配置未被破坏。
- **AC-04（引用边界）**：对应 REQ-05。D1、D2 及 Finish PR 正文均仅包含 `Refs #1049`，不含关闭关键词，Task Closure 返回 `no_mutation`。

## 8. 实际未决项

当前无阻塞进入规划的未决产品或范围问题。D2 所需的干净合入来源提交将在 D1 合入 `main` 后确定；阶段二精确候选与外部本地工作区收敛留待阶段一归档合入后按发版合同独立执行。
