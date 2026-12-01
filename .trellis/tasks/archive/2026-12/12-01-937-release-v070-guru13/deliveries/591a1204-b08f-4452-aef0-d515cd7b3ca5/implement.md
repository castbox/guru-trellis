# D1 实施与验证计划

## 1. 输入与引用

读取整体 PRD、D1 PRD、design 第3节、发布合同 Stage 1、公开文档规则及本树 source lock。B 为 `f02d1338e23d5c87b71eb3245a8288d685da211e`。本批无前序。

## 2. 步骤与文件责任

1. 更新根、preset 和 workflow README 中的正式安装条件和前驱身份。核对 `.12` 前驱的 peeled commit。
2. 更新 canonical extension manifest，以及原 `guru-upgrade-installation` 版本常量、公开输出 schema、例子和现有 consumer schema。
3. 运行源码和声明平台检查。以锁定 Fork 对当前源码做定向临时安装，确保宣称的已安装行为可观察。
4. 执行 TaskCommit 和固定 B..H。Branch Review 通过后发布并合并准备 PR，正文含 `Refs #937`。Completion 随后判断已合并源码与待执行采用。

## 3. 验证入口、输入与预期观察

- V1：执行 `trellis/workflows/guru-team/scripts/bash/check-skill-packages.sh --root . --mode source --json`。分别使用 `--platform-root` 验证 `.agents/skills`、`.claude/skills` 和 `.cursor/skills`。运行 `trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json`。
- V2：运行 `python3 -B -m pytest -q trellis/skills/guru-team/packages/guru-upgrade-installation/tests/test_contract.py`。该组验证覆盖 upgraded 生产者与匹配 schema，并检查实际来源判定。检查变更 Python 语法、受影响 JSON、公开链接和 `git diff --check`。
- V3：确认候选的 `trellis/index.json` 与 `trellis/workflows/guru-team/workflow.md` 等于固定 B。令 `TRELLIS_FORK_SOURCE` 指向实际 clean build，`TRELLIS_WORKFLOW_SOURCE=gh:castbox/guru-trellis/trellis#f02d1338e23d5c87b71eb3245a8288d685da211e`，运行 `trellis/presets/guru-team/scripts/bash/verify-throwaway-install.sh --mode focused --platform codex`。观察实际候选 preset、锁、更新、入口和 sidecar。该临时目标的验证用于 D1。

## 4. 停止与恢复

版本、来源、安装入口、声明投影或 native 检查不一致时，调查原命令并修订候选后刷新受影响证据。若 marketplace 字节与固定 B 不同，先修订验证路径。完整矩阵与正式候选使用发布阶段明示的范围。

## 5. Delivery Policy

`staged`。D1 交付 AC01，出口为完整来源独立验证及合并。D2 完成 AC02 的实际 source_locked 采用。D1 与 D2 均交付后由 Completion、Closure 和 Finish 履行 AC03。

## 6. Docs SSOT Plan

`no_docs_update_needed`。版本与安装引用由本批的公开 README 更新，独立 Review 核对。现行 RDT native compatibility 与 Architecture ARCH-INT-009、014、015 定义的职责、能力和验证边界在本批继续适用。
