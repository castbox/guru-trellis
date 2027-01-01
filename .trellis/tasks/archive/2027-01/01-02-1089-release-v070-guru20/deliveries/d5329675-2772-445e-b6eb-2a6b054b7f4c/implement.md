# D1 — 可分发源码（v0.7.0-guru.20）实施与验证计划

## 1. 输入与引用

- 整体范围权威：`.trellis/tasks/01-02-1089-release-v070-guru20/prd.md`（`REQ-01`–`REQ-04`、`AC-01`–`AC-02`）
- 本批需求与设计：`deliveries/d5329675-2772-445e-b6eb-2a6b054b7f4c/prd.md` 与 `design.md`（含第 3 节唯一来源设计处置矩阵）
- 仓库私有发版合同：`.agents/skills/release-guru-trellis-version/references/contract.md`（`Complete Source Before Actual Adoption`）
- 公共质量与写作规范：`.trellis/spec/workflow/clear-technical-writing.md`、`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`、`.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`
- 起点基线：`main@83f4f887eea69794c45d9f103c93718acd9383f8`；无前序 Delivery。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任模块 | 实际文件 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- | --- |
| `STEP-D1-01` | 无 | 扩展清单 | `trellis/guru-team-extension.json` | 将 `"version"` 更新为 `"0.7.0-guru.20"`，保持 CLI 与 `public_api` 不变 | `jq -r .version trellis/guru-team-extension.json` 输出 `0.7.0-guru.20` |
| `STEP-D1-02` | `STEP-D1-01` | 升级安装契约 | `trellis/skills/guru-team/packages/guru-upgrade-installation/{runtime/owner.py,schemas/public-upgraded-output.schema.json,consumers/stop/production/upgrade-installation-upgraded.schema.json,examples/public-upgraded-output.json}` 与 `trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json` | 同步目标版本常量、`installed_version` 常量与示例为 `0.7.0-guru.20` | 5 处文件一致指向 `0.7.0-guru.20`，`guru-upgrade-installation` 回归测试全绿 |
| `STEP-D1-03` | `STEP-D1-01` | 公开 README | `README.md`、`trellis/workflows/guru-team/README.md`、`trellis/presets/guru-team/README.md` | 更新当前维护目标与安装示例为 `0.7.0-guru.20` / `v0.7.0-guru.20`，并在历史版本区补充 `v0.7.0-guru.19`（`89ab2408`）记录 | 三份公开文档版本面一致且保留发版前置条件与历史版本说明 |
| `STEP-D1-04` | `STEP-D1-01`–`03` | 工程验证 | 无代码改动 | 执行 `VAL-D1-01`–`VAL-D1-04`，核对版本引用、投影、归属、升级单测与干净临时仓四平台安装 | 四项验证全部通过，工作区无未清理临时残留 |

未完成责任：本仓 `.trellis/guru-team/` 受管安装的 `source_locked` 升级由 D1 合并后的独立 Delivery D2 承担。

## 3. 验证入口、输入与预期观察

1. **`VAL-D1-01`（源码包与三平台投影校验）**：
   - 命令：`./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json` 及 `for root in .agents/skills .claude/skills .cursor/skills; do ./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --platform-root "$root" --json || exit 1; done`
   - 预期：全部退出码 0，状态 ok。
2. **`VAL-D1-02`（上游归属与 diff 卫生）**：
   - 命令：`./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json && git diff --check`
   - 预期：全部退出码 0，无归属冲突或格式问题。
3. **`VAL-D1-03`（升级安装回归单测）**：
   - 命令：`python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-upgrade-installation/tests -p 'test_*.py'`
   - 预期：全部用例通过。
4. **`VAL-D1-04`（匹配 Fork 构建的干净临时仓四平台安装）**：
   - 输入：`/Users/wumengye/Documents/GoProjects/Trellis`（`HEAD=93f0a8492147d572af65e51057be86bf29e51426`）与当前工作区规范源。
   - 命令：在临时目录初始化 Git 仓库，执行 Fork CLI `init -y --antigravity --claude --codex --cursor`（指向本地 workflow）与本工作区 `trellis/presets/guru-team/scripts/bash/apply.sh --repo <tmp>`，再在临时仓运行 `.trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed --json` 并核验 `.trellis/guru-team/extension.json` 版本为 `0.7.0-guru.20`、`.trellis/.version` 为 `0.7.0-castbox.6`。
   - 未验证边界：三平台 Targeted native CI 在 PR 创建后由 GitHub Actions 执行；本仓真实采用在 D2 验证；远端标签冒烟与前驱 `.19 -> .20` 升级在阶段二候选门禁验证。

## 4. 停止条件与适用回退点

- 若 `VAL-D1-01`–`VAL-D1-04` 任一失败或发现遗漏版本面，立即在 Phase 2 修复并复跑受影响检查，不带着失败项进入 TaskCommit。
- 若 `/Users/wumengye/Documents/GoProjects/Trellis` 缺失构建产物（`packages/cli/dist`），先按来源锁要求用当前 `pnpm` 在该干净 Fork 中构建后再跑 `VAL-D1-04`，不修改 Fork 源码或 `package.json`。
- 本批不涉及数据库迁移或远端标签变更；本地改动均可在隔离 worktree 中直接回退。

## 5. Delivery Policy（唯一）

- **strategy**：`staged`（阶段一准备分为有序两片：当前为第 1 阶段 D1 可分发源码；第 2 阶段 D2 本仓 `source_locked` 正式采用）。
- **当前阶段范围与退出条件**：完成 `REQ-01`–`REQ-03` 全部 9 处规范源码与公开 README 更新，通过 `VAL-D1-01`–`VAL-D1-04`、独立 Branch Review（零未关闭 P0–P3 发现）、以 `Refs #1089` 发布 PR 并合入 `main`（CI 通过）。
- **剩余阶段与整项 Task Completion 条件**：D1 合入 `main` 后，Completion 返回 `additional_delivery_required` 创建 D2，完成 `REQ-05`（本仓 `source_locked` 正式采用并合入 `main`），随后整项 Task Completion 判定 `completed`，Closure 返回 `no_mutation`（不关闭 `#1089`），Finish 归档合入 `main`。

## 6. Docs SSOT Plan（唯一）

- **strategy**：`no_docs_update_needed`
- **依据**：本批仅同步版本清单、升级目标版本常量/Schema/示例与三份公开 README（均属于本批直接交付物），不改变仓库 Requirements/Design/Test SSOT（`docs/requirements/`、`docs/design/`、`docs/test/`）或 Architecture Baseline（`docs/architecture/`）的既有语义与边界，因此无需预提交 RDT 或 Architecture 晋升。
