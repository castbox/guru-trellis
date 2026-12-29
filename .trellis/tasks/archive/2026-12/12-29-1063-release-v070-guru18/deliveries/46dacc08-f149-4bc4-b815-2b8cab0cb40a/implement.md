# D1 源码实施与验证计划

## 1. 输入与引用

依整体 prd.md 第 5–7 节 R1、R3、AC1，本批 prd.md 第 4–7 节和 design.md 第 3 节执行。无前序。按 .trellis/spec/docs/public-docs.md 的 Version and Evidence Sources 和 .trellis/spec/preset/installer.md 的 Extension Version Manifest 区分版本。使用 preset README 的「构建所选 Fork」和实际匹配源码。

## 2. 有依赖顺序的步骤与文件责任

1. 实现者同步 design.md 第 4、5 节列出的清单、目标常量、三处 schema、示例与 Fork 锁。核对 CLI/Core、平台清单和依赖来源。
2. 修改 README.md、trellis/presets/guru-team/README.md 和 trellis/workflows/guru-team/README.md 的当前版本、前驱、正式安装条件与本轮变化。保留历史说明，不另存来源表。
3. 执行 V1、V2，评估实际知识差额后提交。独立完整审查通过后准备引用 PR，由发布流程推送并运行 V3。不得提前创建 D2。

## 3. 验证入口、输入与预期观察

- V1（AC1a）用当前 pnpm 在干净 Fork 运行 install --frozen-lockfile 和 build，成功后写构建标记。运行 trellis/presets/guru-team/scripts/python/verify_trellis_compatibility_matrix.py validate-source --repo-root . --fork-source 指向该构建。执行 check-upstream-ownership.sh --repo . --json 和源 check-skill-packages.sh --root . --mode source --json，另用 --platform-root 分别检查 .agents/skills、.claude/skills、.cursor/skills。应正确识别来源和投影。
- V1 安装样本在临时 Git 仓运行匹配的 node packages/cli/bin/trellis.js init -y --antigravity --claude --codex --cursor，按 preset 本地样本安装本批 workflow.md，执行 apply.sh --repo 指向临时仓。运行目标 check-skill-packages.sh 的 installed 模式，核对清单、锁、默认四平台实际入口、字节与权限，检查 .new/.bak 和字节码残留，清理本次临时仓。保留本地源真实状态，不能宣称正式采用。
- V2（AC1b）用受管 Python -B 执行升级包 tests/test_contract.py 的 MigrationContractTests.test_delivery_upgraded_result_matches_source_and_public_consumer 和适用回归，验证示例通过三处 schema。按 quality-guidelines.md 的 Python Syntax Check 内存编译，检查三份说明的有效链接、版本条件和 shell 语法，执行 git diff --check。核对设计第 6 节的既有路由。
- V3（AC1c）按 .github/workflows/targeted-ci.yml，以 gh pr checks 在 castbox/guru-trellis 查对应 PR，核对本批提交上的 ubuntu-24.04、macos-15、windows-2025 全部成功。此项仅在建 PR 后可验证。

## 4. 停止条件与适用回退点

输入不匹配、必要检查失败或跳过时停在原步骤，区分环境和产品问题，查清原因后重验受影响部分。依赖不变且无新诊断目的时不重复失败实验。范围变化回澄清，机制变化回规划。只修订本批文件，不覆盖并行工作。无业务数据写入或正式发布，无数据回滚步骤。

## 5. Delivery Policy（唯一）

staged。当前为 D1，固定基线与来源明确后进入。完整源码通过本地检查、独立审查、PR 三系统 CI 并合入 main 后退出。D2 才能以干净已交付来源完成本仓 source_locked 采用和 AC2。双方均须满足 R3，整体 Completion 审核后仅引用收尾，正式发布另由 #1063 承接。

## 6. Docs SSOT Plan（唯一）

no_docs_update_needed 适用于共享 RDT 和 Architecture。沿用本批 prd.md 第 7 节及 design.md 第 9 节的来源锁、分发和验证职责，前驱历史不追改。当前版本选择由清单和锁单写，三份公开 README 由实现者随源码更新，供安装者与 D2 维护者使用。提交前由原 RDT、Architecture 维护方核对实际差异，若出现规范变化，回原规划并在提交前完成必要整合与读回，不预建空贡献。
