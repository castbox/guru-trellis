# D1 准备 Guru Trellis v0.7.0-guru.17 分发源码设计

## 1. 设计目标、需求承接与内容基线

- **承接需求与 AC**：本批承接 `.trellis/tasks/12-24-release-v0-7-0-guru-17/prd.md` 的 `REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`（D1 部分）、`REQ-05`（D1 引用边界）及 D1 `prd.md` 的 `AC-D1-01`–`AC-D1-04`。
- **内容基线**：development baseline `B = 0bb40c66d455f902d5c9d0a894102243a728e584`（来源 `guru-sync-base` `origin/main` 固定基线）；Planning `H0 = 0bb40c66d455f902d5c9d0a894102243a728e584`；PR 目标仓库与分支为 `castbox/guru-trellis` `main`。
- **Architecture 结论**：独立 `candidate_assessment` 返回 `baseline_current`（`baseline_identity: guru-trellis-architecture`、`constitution_identity: guru-trellis-design-constitution-v1`、`impact_kind: no_architecture_impact`、`freshness_identity: sha256:69aab070a9817a049ef42d5c07af056e802b3a8561715755558d90edcde25657`），符合 `ARCH-INT-015`。

## 2. 当前系统、边界与目标差额

本批为首次切片（D1），尚无前序 Delivery。当前系统与目标差额如下：

- **canonical 清单**：`trellis/guru-team-extension.json` 当前 `version` 为 `0.7.0-guru.16`，目标为 `0.7.0-guru.17`；`target_trellis_cli`、`requires.trellis_cli`、`tested.trellis_cli` 保持 `0.7.0-castbox.6`，`trellis/presets/guru-team/source/trellis-source.json` 保持 `313ff7a0f3a3f900d30e417d13d6675225c72c14` 不变。
- **直接版本消费者**：`trellis/skills/guru-team/packages/guru-upgrade-installation/` 下的 `runtime/owner.py`（`TARGET_GURU`）、`schemas/public-upgraded-output.schema.json`、`examples/public-upgraded-output.json`、`consumers/stop/production/upgrade-installation-upgraded.schema.json` 与共享 `trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json` 当前均为 `0.7.0-guru.16`，目标均同步为 `0.7.0-guru.17`。
- **公开 README**：`README.md`、`trellis/presets/guru-team/README.md`、`trellis/workflows/guru-team/README.md` 当前指向 `0.7.0-guru.16` / `v0.7.0-guru.16`（前驱 `v0.7.0-guru.15`），目标更新为 `0.7.0-guru.17` / `v0.7.0-guru.17`（前驱 `v0.7.0-guru.16`），保留历史版本段落与历史测试观察。
- **不改边界**：不修改 `.trellis/guru-team/` 已安装受管副本（留待 D1 合入后的 D2 通过 `guru-upgrade-tools` `source_locked` 收敛）；不修改 `.trellis/.version`、历史归档或平台私有发版合同。

## 3. 来源设计处置（唯一）

| 来源 locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `.agents/skills/release-guru-trellis-version/references/contract.md#Complete-Source-Before-Actual-Adoption` | 先在 D1 交付完整可分发源码与公开说明并验证，合入后再在 D2 用 `source_locked` 更新本仓实际安装 | `retain` | 本批 `design.md` §2/§4 与 `implement.md` §2/§5 | 避免在 D1 混改已安装受管副本导致来源与采用耦合 | D1 仅改 canonical 源码与公开 README；本仓 `.trellis/guru-team/` 留待 D2 | 无需上游变更 |
| `.agents/skills/release-guru-trellis-version/references/contract.md#Whole-Preparation-Completion-And-Reference-Only-Closure` | 阶段一准备 PR 只引用发版 Issue（`Refs #1049`），不包含关闭关键词 | `retain` | 本批 `implement.md` §5（Delivery Policy）与 Publication PR 正文 | `#1049` 由阶段二完成本地收敛后独立关单 | D1 PR 仅写 `Refs #1049` | 无需上游变更 |
| `.agents/skills/release-guru-trellis-version/references/contract.md#Forbidden-Persistence` | 禁止创建 `release-notes*.md`、PR/Release body 交接文件或动态勾选表 | `retain` | 本批 `design.md` §4 与 `implement.md` §2 | 保持 `implement.md` 为稳定计划、不制造冗余跟踪文件 | 不新增任何临时交接或状态文件 | 无需上游变更 |

## 4. 模块、职责与设计取舍

1. **扩展清单（`trellis/guru-team-extension.json`）**：唯一 canonical 扩展版本真值，直接将 `version` 由 `0.7.0-guru.16` 改为 `0.7.0-guru.17`。
2. **安装升级直接消费者（`trellis/skills/guru-team/packages/guru-upgrade-installation/**` 与共享 `trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json`）**：保持 `TARGET_GURU` 与 output/consumer schema 及示例同源同步为 `0.7.0-guru.17`，维持既有版本不匹配拒绝路径。
3. **公开文档（`README.md`、`trellis/presets/guru-team/README.md`、`trellis/workflows/guru-team/README.md`）**：更新当前 canonical 版本、目标安装示例 tag（声明非 draft/非 prerelease Release 前置条件）与正式前驱 `v0.7.0-guru.16`，不回写历史版本说明。
4. **设计取舍**：采用最短直接原位更新路径，不新增抽象、脚本、开关、版本兼容双读或额外校验层，严格遵守清洁设计与反防御规范。

## 5. 接口与数据

无新增 API、Schema 字段或数据迁移。既有公共输出契约 `guru-upgrade-installation-public-upgraded-output-1.0` 与 `guru-upgrade-installation-stop-upgraded-1.0` 的 `installed_version.const` 值随常规版本发布同步更新为 `0.7.0-guru.17`，字段集合与不匹配拒绝行为保持不变。

## 6. 执行顺序、正常分支与结构化错误返回

线性直接执行顺序：
1. 更新 `trellis/guru-team-extension.json` 版本号。
2. 同步更新 `guru-upgrade-installation` 的 `runtime/owner.py`、schema、example 及共享 stop consumer schema。
3. 同步更新三份公开 README 的当前版本、目标标签与前驱声明。
4. 依次运行源码/平台根投影校验、所有权校验、相关单测与干净临时仓库安装校验；任一步骤失败即停止并按原 owner 修复。

本批不引入任何中间协调状态、并发锁、幂等回执、流水账本、配额预算、兜底 fallback 或伪安全机制。

## 7. 真实兼容、事务衔接与切片集成（按需）

- **切片衔接（D1 → D2）**：D1 合入 `main` 后产生干净可寻址的 canonical 源码提交，作为 D2 通过 `guru-upgrade-tools`（`source_locked`）更新本仓 `.trellis/guru-team/` 的唯一输入来源。D1 自身不依赖 D2，也不包含任何兼容层或迁移开关。

## 8. 验证设计

| 验证 ID | 对应需求 / AC | 测试层 | 入口与输入 | 预期观察 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-01 | REQ-01, REQ-02 / AC-D1-01 | 静态与包契约校验 | `./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json` 及对 `.agents/skills`、`.claude/skills`、`.cursor/skills` 逐一执行 `--mode source --platform-root <root> --json` | 全部退出码 0，报告 `version=0.7.0-guru.17` 且零 schema/投影不一致 | 验证 canonical 源码与公共平台投影结构，不替代本仓 D2 已安装验证 |
| VAL-02 | REQ-01 / AC-D1-01 | 所有权校验 | `./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json` | 退出码 0，无所有权冲突 | 验证受管路径边界 |
| VAL-03 | REQ-02, REQ-03 / AC-D1-02 | 单元与合同回归 | `python3 -m unittest` 运行 `guru-upgrade-installation` 测试与 `.agents/skills/release-guru-trellis-version/tests/test_contract.py` | 全部用例通过，证明 `TARGET_GURU=0.7.0-guru.17` 与发版合同一致 | 仅验证本批触及包与发版合同，不替代阶段二精确候选门禁 |
| VAL-04 | REQ-04 / AC-D1-03 | 干净临时安装 | 在临时目录执行 `trellis/presets/guru-team/scripts/bash/apply.sh --repo <tmp>`（基于干净初始化的临时仓）并执行 `<tmp>/.trellis/guru-team/scripts/bash/check-skill-packages.sh --root <tmp> --mode installed --json` | 安装成功且已安装版本为 `0.7.0-guru.17`，无未解 sidecar | 仅证明 D1 源码可干净安装，不替代 D2 本仓 `source_locked` 采用或阶段二 tag 冒烟 |

证据充分后的停止条件：VAL-01–VAL-04 全部通过且 `git diff` 仅包含本批规划文件与上述 9 份源码/文档文件时，验证充分并进入本地提交与独立完整 Branch Review。

## 9. Canonical 引用、本轮差额与实际未决项

- Architecture authority：`docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`、`docs/architecture/04-integrations/distribution.md`（`ARCH-INT-015`）；本轮无架构影响（`no_architecture_impact`），无需 task-owned contribution 或 ADR 候选。
- RDT authority：`docs/requirements/README.md`、`docs/design/README.md`、`docs/test/README.md`；本轮无新业务需求或设计结构变化，无需晋升 RDT 文档。
- 实际未决项：无。
