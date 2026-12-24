# D1 准备 Guru Trellis v0.7.0-guru.17 分发源码实施与验证计划

## 1. 输入与引用

- 整体范围：`.trellis/tasks/12-24-release-v0-7-0-guru-17/prd.md`（`REQ-01`–`REQ-05`、`AC-01`–`AC-04`）
- 本批 PRD：`.trellis/tasks/12-24-release-v0-7-0-guru-17/deliveries/2bcd8746-1489-43bc-8925-4dd12bdb9b6f/prd.md`
- 本批设计及 §3 唯一来源设计处置：`.trellis/tasks/12-24-release-v0-7-0-guru-17/deliveries/2bcd8746-1489-43bc-8925-4dd12bdb9b6f/design.md`
- 清晰技术写作与清洁设计规范：`.trellis/spec/workflow/clear-technical-writing.md`、`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md`
- 仓库发版合同：`.agents/skills/release-guru-trellis-version/references/contract.md`
- 起点：`origin/main` `0bb40c66d455f902d5c9d0a894102243a728e584`，本批为首次切片（无前序 Delivery）。

## 2. 有依赖顺序的步骤与文件责任

| 步骤 ID | 前置依赖 | 责任归属 | 实际文件 | 改动行为 | 完成观察 |
| --- | --- | --- | --- | --- | --- |
| STEP-01 | 规划批准并激活 | 扩展清单 | `trellis/guru-team-extension.json` | 将顶层 `"version"` 由 `"0.7.0-guru.16"` 更新为 `"0.7.0-guru.17"`；保持 CLI 版本与其余字段不变 | JSON 合法，`version == "0.7.0-guru.17"` |
| STEP-02 | STEP-01 | `guru-upgrade-installation` 直接消费者 | `trellis/skills/guru-team/packages/guru-upgrade-installation/runtime/owner.py`、`schemas/public-upgraded-output.schema.json`、`examples/public-upgraded-output.json`、`consumers/stop/production/upgrade-installation-upgraded.schema.json`、`trellis/skills/guru-team/consumers/stop/production/upgrade-installation-upgraded.schema.json` | 将 `TARGET_GURU`、schema `const` 与 example `installed_version` 统一更新为 `"0.7.0-guru.17"` | 5 处版本字面值一致为 `0.7.0-guru.17`，无多余改动 |
| STEP-03 | STEP-01 | 公开文档 | `README.md`、`trellis/presets/guru-team/README.md`、`trellis/workflows/guru-team/README.md` | 更新当前 canonical 版本为 `0.7.0-guru.17`、安装示例 tag 为 `v0.7.0-guru.17`（保留非 draft/非 prerelease Release 前置说明）及正式前驱为 `v0.7.0-guru.16`；保留历史版本与历史测试段落 | 三份文档版本声明与 `trellis/guru-team-extension.json` 一致 |
| STEP-04 | STEP-01–STEP-03 | 工程验证 | 无新增持久化文件 | 依次执行 VAL-01–VAL-04，核对 `git status` 与 `git diff` 未触碰 `.trellis/guru-team/` 已安装受管文件 | VAL-01–VAL-04 全部通过，残留检查为空 |

## 3. 验证入口、输入与预期观察

按 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value` 顺序执行：

1. **VAL-01（源码与公共平台根投影校验，对应 AC-D1-01）**：
   - 命令：`./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json` 及 `for root in .agents/skills .claude/skills .cursor/skills; do ./trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --platform-root "$root" --json || exit 1; done`
   - 预期：全部退出码 0，无 schema/registry/projection 错误。
2. **VAL-02（受管所有权校验，对应 AC-D1-01）**：
   - 命令：`./trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`
   - 预期：退出码 0，无所有权越界。
3. **VAL-03（直接消费者与发版合同回归，对应 AC-D1-02）**：
   - 命令：`python3 -m unittest discover -s trellis/skills/guru-team/packages/guru-upgrade-installation/tests -p "test_*.py"` 与 `python3 -m unittest .agents/skills/release-guru-trellis-version/tests/test_contract.py`
   - 预期：全部用例通过。
4. **VAL-04（干净临时仓来源安装验证，对应 AC-D1-03）**：
   - 命令：在 `/tmp` 下创建干净临时 git 仓，调用本地匹配 Fork CLI（若可用）或干净临时目录执行 `trellis/presets/guru-team/scripts/bash/apply.sh --repo <tmp>`（或按 `verify-throwaway-install.sh --mode focused --platform codex` 指向本源码）并运行 `<tmp>/.trellis/guru-team/scripts/bash/check-skill-packages.sh --root <tmp> --mode installed --json` 后清理临时目录。
   - 预期：临时仓安装为 `0.7.0-guru.17` 且 installed 校验通过。未验证边界：不替代 D2 本仓 `source_locked` 实际采用，不替代阶段二精确候选门禁与 tag 冒烟。

## 4. 停止条件与适用回退点

- 若 VAL-01–VAL-03 任一失败，停止提交并在当前工作树定位修复后重跑受影响校验。
- 若发现存在未识别的 `0.7.0-guru.16` 活跃版本消费者（非历史归档/已安装副本），按原范围归属补充并重跑校验；若触及范围变更则回原 Clarify。
- 本批为纯仓库源码与文档编辑，无数据迁移或外部发布副作用，无需额外回退协议；仅修改本批声明文件并保留无关改动。

## 5. Delivery Policy（唯一）

- **策略**：`staged`（阶段一准备分 D1、D2 两批有序交付）。
- **当前阶段（D1）**：交付 `0.7.0-guru.17` 完整可分发 canonical 源码、直接版本消费者与公开 README，完成源码/投影/回归/临时安装验证，并以 `Refs #1049` 合入 `main`。
- **退出条件**：D1 本地提交通过独立完整 Branch Review（零未解 P0–P3）、Publication 准备与发布（`Refs #1049`）并合入 `main`。
- **剩余阶段与整体 Completion 条件**：D1 合入 `main` 后，由 Completion 返回 `additional_delivery_required` 并创建 D2，从干净合入提交通过 `guru-upgrade-tools`（`source_locked`）更新并验证本仓 `.trellis/guru-team/` 实际安装；D1 与 D2 均合入后才满足本 Task 整体 Completion，随后执行 `reference_only` Closure（`no_mutation`）与 Finish 归档。

## 6. Docs SSOT Plan（唯一）

- **策略**：`no_docs_update_needed`（针对 RDT 与 Architecture Baseline SSOT）。
- **依据**：本批仅执行常规扩展版本号升级（`0.7.0-guru.16` → `0.7.0-guru.17`）及既有直接消费者与公开 README 同步，不改变任何架构边界、Skill 接口、协议语义或业务需求定义；`docs/requirements/README.md`、`docs/design/README.md`、`docs/test/README.md` 与 `docs/architecture/README.md` 均无内容差额，无需在 TaskCommit 前执行 RDT/Architecture 晋升。公开用户文档（`README.md`、`trellis/presets/guru-team/README.md`、`trellis/workflows/guru-team/README.md`）作为本批直接交付物在 STEP-03 更新。
