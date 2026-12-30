# D1 源码实施与验证计划

## 1. 输入与引用

依整体 `prd.md` 第 5–7 节（`R1`、`R3`、`AC1`）、本批 `prd.md` 第 4–7 节与 `design.md` 第 3–8 节执行。无前序 Delivery。按 `.trellis/spec/docs/public-docs.md` 的 Version and Evidence Sources 与 `.trellis/spec/preset/installer.md` 的 Extension Version Manifest 区分版本轴。

## 2. 有依赖顺序的步骤与文件责任

1. 更新 `trellis/guru-team-extension.json`、`guru-upgrade-installation` 的 `runtime/owner.py`、`schemas/public-upgraded-output.schema.json`、包内与共享两处 `upgrade-installation-upgraded.schema.json` 及 `examples/public-upgraded-output.json` 为 `0.7.0-guru.19`，核对 `trellis/presets/guru-team/source/trellis-source.json` 保持 `93f0a8492147d572af65e51057be86bf29e51426` 与 CLI `0.7.0-castbox.6`。
2. 同步更新 `README.md`、`trellis/presets/guru-team/README.md` 与 `trellis/workflows/guru-team/README.md` 的当前版本、前驱 `v0.7.0-guru.18`、非 draft/非 prerelease Release 执行条件及 `.19` 变更摘要，不另存 Fork SHA/CI 对照表。
3. 执行 V1、V2 工程验证并确认无知识文档更新缺口，通过 `guru-create-task-commit` 提交后交独立 `guru-review-branch` 完整审查，再经 Publication 推送 PR 并执行 V3（`Targeted native CI`），确认通过后合入 `main`。不得提前创建 D2。

## 3. 验证入口、输入与预期观察

- V1（`AC1a`）：核验干净 Fork `/Users/wumengye/Documents/GoProjects/Trellis` 处于 `93f0a8492147d572af65e51057be86bf29e51426` 且已完成匹配构建；运行 `python3 -B trellis/presets/guru-team/scripts/python/verify_trellis_compatibility_matrix.py validate-source --repo-root . --fork-source /Users/wumengye/Documents/GoProjects/Trellis`、`bash trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`、`bash trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json` 以及对 `.agents/skills`、`.claude/skills`、`.cursor/skills` 的 `--platform-root` 投影校验。随后在干净临时 Git 仓用匹配 CLI `init -y --antigravity --claude --codex --cursor`、安装本批 `workflow.md` 并执行 `apply.sh --repo <tmp>`，运行目标 `check-skill-packages.sh --mode installed --json` 核对 `0.7.0-guru.19`、来源锁 `93f0a849`、四平台入口、执行权限及无 `.new`/`.bak`/字节码残留，验证后清理临时仓。
- V2（`AC1b`）：以 `python3 -B -m unittest` 运行 `trellis/skills/guru-team/packages/guru-upgrade-installation/tests/test_contract.py` 全部测试，校验示例符合三处 schema，内存编译检查 `owner.py` 语法，核对三份 README 版本条件与 `git diff --check`。
- V3（`AC1c`）：建 PR 后通过 `gh pr checks` 确认 `Targeted native CI` 在 `ubuntu-24.04`、`macos-15`、`windows-2025` 全部成功。

## 4. 停止条件与适用回退点

输入不匹配、必要检查失败或跳过时停在原步骤，查清根因修复后重验受影响部分。范围变化回 Clarify，机制变化回 Planning。仅修改本批文件，不覆盖并行工作。无业务数据写入或正式发布，无数据回滚步骤。

## 5. Delivery Policy（唯一）

`staged`。当前为 D1，固定基线 `main@7a4a83ef4` 与来源明确后进入。完整可分发源码通过本地检查、独立完整审查、PR 三系统 `Targeted native CI` 并合入 `main` 后退出。D2 才能以干净已合入提交完成本仓 `source_locked` 采用和 `AC2`。两批均满足 `R3`，整体 Completion 审核后仅 `Refs #1070` 收尾，正式发布由 `#1070` 阶段二与本地收敛门禁承接。

## 6. Docs SSOT Plan（唯一）

`no_docs_update_needed` 适用于共享 RDT 与 Architecture 基线。沿用本批 `prd.md` 第 7 节及 `design.md` 第 9 节的既有来源锁、分发与验证职责，不追改历史记录。当前版本选择由清单与来源锁单写，三份公开 README 随源码更新。提交前由原 RDT 与 Architecture 维护方核对实际差异，不预建空贡献。
