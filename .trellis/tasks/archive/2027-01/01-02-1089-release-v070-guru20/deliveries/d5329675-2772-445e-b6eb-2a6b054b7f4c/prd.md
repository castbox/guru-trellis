# D1 — 可分发源码（v0.7.0-guru.20）需求

## 1. 整体来源与术语

| 稳定标识 | 可解析 locator | 章节/条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| `SRC-TASK-PRD` | `.trellis/tasks/01-02-1089-release-v070-guru20/prd.md` | 全部章节（`REQ-01`–`REQ-04`、`AC-01`–`AC-02`） | 公共 `accepted_scope` 权威 | 承接本批 `scope_ref` 锚点 `REQ-01`、`REQ-02`、`REQ-03`、`AC-01`、`AC-02` |
| `SRC-ISSUE-1089` | `https://github.com/castbox/guru-trellis/issues/1089` | 发布目标与版本来源、阶段一：D1 — 可分发源码、范围边界 | 要求（Direct Source） | 定义 D1 精确生成动作、约束边界与可验证信号 |
| `SRC-RELEASE-CONTRACT` | `.agents/skills/release-guru-trellis-version/references/contract.md` | Complete Source Before Actual Adoption | 约定设计（`design_constraint`） | 约束 D1 必须先于 D2 独立完整交付并验证可分发源码，不提前手工改写本仓安装副本 |
| `SRC-SOURCE-LOCK` | `trellis/presets/guru-team/source/trellis-source.json` | 全部字段 | 证据 | 核实 CLI `0.7.0-castbox.6` 与 Fork 来源锁 `93f0a8492147d572af65e51057be86bf29e51426` 保持不变 |

当前交付切片 `planning_root`：`.trellis/tasks/01-02-1089-release-v070-guru20/deliveries/d5329675-2772-445e-b6eb-2a6b054b7f4c`。
关键术语边界同整体 PRD 第 1 节：区分规范扩展版本（`0.7.0-guru.20`）、仓库附注标签（`v0.7.0-guru.20`）与官方 Trellis CLI 版本（`0.7.0-castbox.6`）。

## 2. 整体与本批目标、非目标

- **整体目标**：完成 `v0.7.0-guru.20` 阶段一发布准备（D1 可分发源码 + D2 本仓 `source_locked` 正式采用 + `reference_only` 归档）。
- **本批（D1）独立交付目标**：将 `castbox/guru-trellis` 规范可分发源码与公开文档升级至 `0.7.0-guru.20` / `v0.7.0-guru.20`，核对 `#1074`、`#1077`、`#1079`、`#1081`、`#1080` 五项变更的分发完整性与版本兼容性，通过源码、四平台投影、归属、干净临时仓安装及受影响回归验证，并经独立 Branch Review 后合入 `main`。
- **本批覆盖的整体要求**：`REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`（D1 侧）及 `AC-01`、`AC-02`。
- **本批排除项**：
  - 不执行 D2 本仓 `guru-upgrade-tools` `source_locked` 正式采用（留待 D1 正式合入 `main` 后由 D2 独立完成）。
  - 不手工编辑 `.trellis/guru-team/extension.json` 或受管安装副本。
  - 不升级 CLI（保持 `0.7.0-castbox.6`）、不修改 Fork 来源锁、不修改历史 Schema/历史版本说明或私有发版 Skill 分发边界。
  - 不在 PR 中使用关闭 `#1089` 的关键字（仅使用 `Refs #1089`）。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：尚无前序 Delivery（D1 为首个切片）。
- **本批起点**：`main@83f4f887eea69794c45d9f103c93718acd9383f8`（已包含 `#1074`、`#1077`、`#1079`、`#1081`、`#1080` 五项变更；前驱版本为 `v0.7.0-guru.19` / `89ab2408a253d0e5ffbb7ae8380748ccbca08c16`）。
- **依赖**：本地已构建的干净 Fork 源码 `/Users/wumengye/Documents/GoProjects/Trellis`（已核实 `HEAD=93f0a8492147d572af65e51057be86bf29e51426`，与 `trellis/presets/guru-team/source/trellis-source.json` 一致），用于 D1 干净临时仓安装验证。
- **剩余责任与整体 Completion 关系**：D1 合入 `main` 后，整项 Task 仍余 `REQ-05`（D2 本仓 `source_locked` 正式采用）与 `REQ-06`（整项 Completion、`reference_only` Closure 与 Finish 归档），D1 合并本身不构成整项 Task 完成。

## 4. 本批调用方、场景与流程

- **SCN-D1-01（规范版本面同步与分发一致性）**：
  - 调用方：下游安装器、`guru-upgrade-installation`、以及阅读公开 README 的维护者/用户。
  - 前置条件：`main@83f4f887e` 当前规范版本为 `0.7.0-guru.19`。
  - 触发动作：更新 `trellis/guru-team-extension.json`、`guru-upgrade-installation` 目标版本常量/Schema/两处 stop consumer Schema/示例，以及三份公开 README（保留 `v0.7.0-guru.19` 前驱记录与历史版本条目）。
  - 处理行为：保持 CLI `0.7.0-castbox.6`、Fork 来源锁与四平台默认安装范围不变；确保 `trellis/skills/guru-team/` 下源码包与三处公开平台投影根校验通过。
  - 可观察结果：所有规范版本面一致指向 `0.7.0-guru.20` / `v0.7.0-guru.20`，历史版本信息完整保留，无多余修改。

- **SCN-D1-02（临时仓安装与回归验证）**：
  - 调用方：D1 实施者与独立 Branch Reviewer。
  - 前置条件：D1 规范源码修改完成，本地匹配 Fork 构建就绪。
  - 触发动作：运行源码包校验、三处公开平台投影根校验、上游归属校验、`guru-upgrade-installation` 回归测试及干净临时仓安装验证。
  - 处理行为：使用真实匹配 Fork 构建在临时仓执行干净安装并检查受管内容与版本。
  - 可观察结果：全部确定性检查与临时仓安装验证通过，可进入 TaskCommit 与独立 Branch Review。

## 5. 完整行为、条件与约束

- **D1-REQ-01（对应 `REQ-01`）**：更新 `trellis/guru-team-extension.json` 顶层 `"version"` 为 `"0.7.0-guru.20"`；其余字段（`target_trellis_cli`、`requires.trellis_cli`、`tested.trellis_cli`、`public_api`）保持不变。
- **D1-REQ-02（对应 `REQ-02`）**：同步 `guru-upgrade-installation` 包以下 5 处版本字面值至 `0.7.0-guru.20`：
  - `trellis/skills/guru-team/packages/guru-upgrade-installation/runtime/owner.py`（`TARGET_GURU = "0.7.0-guru.20"`）；
  - `trellis/skills/guru-team/packages/guru-upgrade-installation/schemas/public-upgraded-output.schema.json`（`"const": "0.7.0-guru.20"`）；
  - `trellis/skills/guru-team/packages/guru-upgrade-installation/consumers/stop/production/upgrade-installation-upgraded.schema.json`（`"const": "0.7.0-guru.20"`）；
  - `trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json`（`"const": "0.7.0-guru.20"`）；
  - `trellis/skills/guru-team/packages/guru-upgrade-installation/examples/public-upgraded-output.json`（`"installed_version": "0.7.0-guru.20"`）。
- **D1-REQ-03（对应 `REQ-03`）**：同步三份公开 README：
  - `README.md`：更新当前 canonical extension 与维护目标为 `0.7.0-guru.20`、安装示例 `GURU_REF=v0.7.0-guru.20` 及前驱/变更摘要（前驱为 `v0.7.0-guru.19`，概述 `.20` 的五项变更）；
  - `trellis/workflows/guru-team/README.md`：在历史版本区补充 `v0.7.0-guru.19`（peeled commit `89ab2408a253d0e5ffbb7ae8380748ccbca08c16`），并将当前 canonical extension 与 maintenance target 更新为 `0.7.0-guru.20` / `v0.7.0-guru.20`；
  - `trellis/presets/guru-team/README.md`：在历史版本区补充 `v0.7.0-guru.19`（peeled commit `89ab2408a253d0e5ffbb7ae8380748ccbca08c16`），并将当前 canonical extension 与 maintenance target 更新为 `0.7.0-guru.20` / `v0.7.0-guru.20`。
- **来源设计承诺**：`SRC-RELEASE-CONTRACT` 的完整源先于本仓采用约束在本批设计第 3 节给出唯一处置与落点。

## 6. 本批验收、验证方式与未决项

- **D1-AC-01（对应 `AC-01`）**：执行 `./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`、三处平台根 `--platform-root` 检查（`.agents/skills`、`.claude/skills`、`.cursor/skills`）及 `./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`，全部返回通过且版本面一致为 `0.7.0-guru.20`。
- **D1-AC-02（对应 `AC-02`）**：执行 `guru-upgrade-installation` 包回归测试与匹配 Fork 构建的干净临时仓安装验证（`TRELLIS_FORK_SOURCE=/Users/wumengye/Documents/GoProjects/Trellis`），全部通过；独立 Branch Review 无未关闭 P0–P3 发现并合入 `main`。
- **未决项**：无阻塞进入架构候选评估与方案设计的未决项。

## 7. Canonical 引用与本轮差额

- `docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`：本批仅执行版本面与公开 README 同步，不新增模块、不改变依赖方向或公共接口契约，预期为 `no_architecture_impact`（具体结论以独立 Architecture `candidate_assessment` 与 `final_plan` 评估为准）。
- `.trellis/spec/docs/public-docs.md`：规范公开 README 的版本面与发版前置条件表达；本批按其约定更新三份公开 README。
