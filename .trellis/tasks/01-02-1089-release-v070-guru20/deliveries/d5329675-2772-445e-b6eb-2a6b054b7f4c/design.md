# D1 — 可分发源码（v0.7.0-guru.20）设计

## 1. 设计目标、需求承接与内容基线

本设计承接整体 Task PRD（`.trellis/tasks/01-02-1089-release-v070-guru20/prd.md`）中的 `REQ-01`、`REQ-02`、`REQ-03`、`REQ-04`（D1 侧）与 `AC-01`、`AC-02`，以及 D1 PRD（`deliveries/d5329675-2772-445e-b6eb-2a6b054b7f4c/prd.md`）的 `D1-REQ-01`–`D1-REQ-03`、`D1-AC-01`–`D1-AC-02`。

- **Development baseline `B`**：`83f4f887eea69794c45d9f103c93718acd9383f8`（`main` 当前 HEAD，由 `guru-sync-base:baseline_ready` 固定并经 Task 创建绑定）。
- **Planning `H0`**：`83f4f887eea69794c45d9f103c93718acd9383f8`；**PR 目标分支**：`castbox/guru-trellis:main`。
- **Architecture 候选评估结论**：独立架构评审子代理与 `guru-maintain-architecture-baseline:delivery_task_impact_sync(planning_purpose=candidate_assessment)` 已判定为 `no_architecture_impact`（`baseline_current`，宪法 `guru-trellis-design-constitution-v2`，基线 `guru-trellis-architecture`，变更合同 `guru-trellis-architecture-change-contract-v1`）。

## 2. 当前系统、边界与目标差额

- **前序交付**：无（D1 为首个切片）。
- **当前状态（`main@83f4f887e`）**：已包含 `#1074`、`#1077`、`#1079`、`#1081`、`#1080` 五项变更；规范版本面仍指向 `0.7.0-guru.19` / `v0.7.0-guru.19`；CLI 保持 `0.7.0-castbox.6`，Fork 来源锁保持 `93f0a8492147d572af65e51057be86bf29e51426`。
- **目标状态与本批差额**：精确同步 9 处规范源码与公开 README 文件至 `0.7.0-guru.20` / `v0.7.0-guru.20`，并在两份扩展 README 的历史版本区补充 `v0.7.0-guru.19`（`89ab2408a253d0e5ffbb7ae8380748ccbca08c16`）记录。
- **不改边界**：不修改 `.trellis/guru-team/` 已安装副本（留由 D2 通过 `guru-upgrade-tools source_locked` 采用）、不修改 `.trellis/.version`、`trellis/presets/guru-team/source/trellis-source.json`、历史 Schema 或私有发版 Skill 分发边界。

## 3. 来源设计处置（唯一）

| 来源 locator 与条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| `.agents/skills/release-guru-trellis-version/references/contract.md#complete-source-before-actual-adoption` | D1 先独立交付并验证完整可分发规范源码，合入 `main` 后再由 D2 使用干净匹配源码执行 `source_locked` 本仓采用 | `retain` | 本设计第 2、4、7 节与 `implement.md` 第 2、5 节 | 保证本仓正式采用与干净临时仓验证绑定已审核且干净的规范源，避免脏树或自引用来源 | D1 不触碰 `.trellis/guru-team/` 安装副本；D2 依赖 D1 合并提交 | 无需上游变更 |
| `.agents/skills/release-guru-trellis-version/references/contract.md#whole-preparation-completion-and-reference-only-closure` | 所有准备 PR 仅使用 `Refs #1089`，不关闭发版 Issue，阶段一 Closure 返回 `no_mutation` | `retain` | 本设计第 5 节与 `implement.md` 第 5 节 | 保留阶段二精确候选门禁、打 tag、冒烟、Release 与本地收敛后的独立关单边界 | D1 PR 仅引用 `#1089` | 无需上游变更 |
| `.agents/skills/release-guru-trellis-version/references/contract.md#ownership-and-boundary` | `release-guru-trellis-version` 保持仓库私有，不进入公共注册表、清单或外部安装 | `retain` | 本设计第 2、4 节与第 8 节验证项 | 防止仓库私有发版合同泄漏至业务仓库安装 | D1 仅核查分发边界不变 | 无需上游变更 |

## 4. 模块、职责与设计取舍

本批改动仅覆盖三个职责边界清晰的规范面，不引入任何新模块、运行时脚本、配置开关或抽象层：

1. **规范扩展清单**：`trellis/guru-team-extension.json` — 将顶层 `"version"` 由 `"0.7.0-guru.19"` 更新为 `"0.7.0-guru.20"`，保持 `target_trellis_cli`、`requires`、`tested`、`public_api` 不变。
2. **安装升级包版本契约**：
   - `trellis/skills/guru-team/packages/guru-upgrade-installation/runtime/owner.py`（`TARGET_GURU = "0.7.0-guru.20"`）；
   - `trellis/skills/guru-team/packages/guru-upgrade-installation/schemas/public-upgraded-output.schema.json`（`"const": "0.7.0-guru.20"`）；
   - `trellis/skills/guru-team/packages/guru-upgrade-installation/consumers/stop/production/upgrade-installation-upgraded.schema.json`（`"const": "0.7.0-guru.20"`）；
   - `trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json`（`"const": "0.7.0-guru.20"`）；
   - `trellis/skills/guru-team/packages/guru-upgrade-installation/examples/public-upgraded-output.json`（`"installed_version": "0.7.0-guru.20"`）。
3. **公开安装与版本指南**：
   - `README.md`：同步当前版本 `0.7.0-guru.20`、`GURU_REF=v0.7.0-guru.20`、前驱 `v0.7.0-guru.19` 及 `.20` 的五项变更说明；
   - `trellis/workflows/guru-team/README.md`：在历史版本区补充 `v0.7.0-guru.19`（`89ab2408a253d0e5ffbb7ae8380748ccbca08c16`），将当前 canonical extension 与 maintenance target 更新为 `0.7.0-guru.20` / `v0.7.0-guru.20`；
   - `trellis/presets/guru-team/README.md`：同上，在历史版本区补充 `v0.7.0-guru.19` 并更新当前维护目标为 `0.7.0-guru.20` / `v0.7.0-guru.20`。

设计取舍：严格维持原位字面值更新，不修改公共 Schema 版本号或历史兼容分支，确保最小变更面与零架构扰动。

## 5. 接口与数据

- 无新增或破坏性变更的 Skill Interface、typed exit 或公共数据格式。
- `guru-upgrade-installation` 的 `upgraded` 公开输出与两处 stop consumer Schema 的 `installed_version` 常量按既有发版惯例由 `"0.7.0-guru.19"` 同步为 `"0.7.0-guru.20"`，与其 `TARGET_GURU` 及 `trellis/guru-team-extension.json` 保持单源一致。
- PR 提交与发布接口沿用既有 `pull_request` profile，PR 正文仅使用 `Refs #1089`。

## 6. 执行顺序、正常分支与结构化错误返回

按依赖顺序执行：
1. 更新 `trellis/guru-team-extension.json`；
2. 同步 `guru-upgrade-installation` 的 5 处目标版本常量、Schema 与示例；
3. 同步三份公开 README；
4. 依次运行源码包与三平台发现根投影校验、上游归属校验、`guru-upgrade-installation` 回归测试及匹配 Fork 构建的干净临时仓安装验证。
任一校验失败则留在 Phase 2 修复并复跑受影响验证，不跳过门禁或带着缺陷提交。

## 7. 真实兼容、事务衔接与切片集成（按需）

- **切片衔接（D1 → D2）**：D1 合入 `main` 后产生干净、已交付且包含 `0.7.0-guru.20` 规范源码的提交；D2 读取该真实交付提交与 `/Users/wumengye/Documents/GoProjects/Trellis`（`93f0a8492147d572af65e51057be86bf29e51426`），通过 `guru-upgrade-tools`（`dependency_mode=source_locked`）完成本仓正式采用。
- **兼容性边界**：保留所有历史版本说明、`v0.7.0-guru.19` 前驱记录、历史 Schema 与既有升级回归兼容逻辑，不引入额外迁移层或开关。

## 8. 验证设计

| 验证 ID | 对应要求/AC | 测试层 | 入口与输入 | 预期可观察结果 | 证据限制 |
| --- | --- | --- | --- | --- | --- |
| `VAL-D1-01` | `D1-REQ-01`–`03` / `D1-AC-01` | 确定性源码与投影校验 | `./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json` 及 `.agents/skills`、`.claude/skills`、`.cursor/skills` 三处 `--platform-root` 检查 | 全部退出码 0，无 schema/registry/projection 错误 | 证明规范源码与投影合同一致，不替代临时仓真实安装 |
| `VAL-D1-02` | `D1-REQ-01` / `D1-AC-01` | 上游归属与卫生检查 | `./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json` 与 `git diff --check` | 退出码 0，无越界受管路径或空白格式错误 | 仅检查静态归属与 diff 卫生 |
| `VAL-D1-03` | `D1-REQ-02` / `D1-AC-02` | 包回归单测 | `python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-upgrade-installation/tests -p 'test_*.py'` | 全部测试通过，确认 `0.7.0-guru.20` 常量/Schema/示例与历史兼容逻辑一致 | 覆盖升级包逻辑与契约 |
| `VAL-D1-04` | `D1-REQ-01`–`03` / `D1-AC-02` | 干净临时仓真实安装 | 使用 `/Users/wumengye/Documents/GoProjects/Trellis`（`93f0a849`）构建的 CLI，对干净临时仓执行四平台 init + 本工作区 `apply.sh` 与 `check-skill-packages.sh --mode installed` | 临时仓成功安装 `0.7.0-guru.20` 与 `0.7.0-castbox.6`，四平台投影与 installed 校验通过 | 证明可分发源码可干净安装，不替代 D2 本仓 `source_locked` 采用与阶段二远端标签冒烟 |

证据充分后停止条件：上述四项全部通过且 `git grep "0\.7\.0-guru\.19"` 仅余历史记录与未采用的安装副本（`.trellis/guru-team/`，属 D2 范围）即可进入 TaskCommit 与独立 Branch Review。

## 9. Canonical 引用、本轮差额与实际未决项

- `docs/architecture/README.md`、`docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md`：本批无架构变更，不创建 Architecture contribution 或 ADR。
- `.trellis/spec/docs/public-docs.md`：三份公开 README 按其版本面与发版前置条件规范同步。
- 实际未决项：无。
