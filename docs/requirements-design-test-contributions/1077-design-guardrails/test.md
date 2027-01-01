# T1077 / SC1077 入口、分发与兼容性

## 入口与引用的实际规模

从仓库根按 `trellis/skills/guru-team/packages/guru-<名称>/` 取文件。三列依次为固定基线 `59148972329ad1cb6016cc3ac91dba0dcca9284e`、本轮修订前 `e9e52a823d901a14891d02e011fdbf250c412501` 和当前版本。每格为 **SKILL.md 行数 + references 下全部 Markdown 行数 = 合计**。用 `git ls-tree -r --name-only <提交> -- <包>/references` 枚举文件，按 `git show <提交>:<路径>` 的完整文本 `splitlines()` 计数，含标题和空行。模板、示例、测试和安装副本不重复计入。

| 包 | 基线 | 修订前 | 当前 | 保留的关键职责 |
| --- | ---: | ---: | ---: | --- |
| clarify-requirements | 214+1240=1454 | 177+1258=1435 | 172+1267=1439 | 直接调用、补充协议、真实回答、创建后范围与回读 |
| create-issue | 124+0=124 | 105+0=105 | 105+0=105 | 草稿和评论审查、查重、60 秒时效、原尝试找回与回读 |
| author-task-plan | 109+566=675 | 87+569=656 | 89+621=710 | 整体范围与八个交付入口、来源处置、固定范围和恢复 |
| approve-task-plan | 135+370=505 | 113+370=483 | 113+370=483 | 八维、相邻最终架构、独立检查点和修订 |
| review-branch | 432+802=1234 | 168+869=1037 | 161+966=1127 | 先读基线、两波三视角、九维、两项结果及低频分支 |
| maintain-architecture-baseline | 140+1002=1142 | 118+1024=1142 | 112+1135=1247 | 两次规划评估、提交前整合、提交后审核和发布资格 |
| review-change-request | 163+669=832 | 149+669=818 | 149+669=818 | 就绪审核、存量和耦合核对 |
| execute-task-free-change | 99+179=278 | 83+179=262 | 83+179=262 | 核对操作边界和执行结果 |
| review-change | 135+557=692 | 135+557=692 | 140+557=697 | 独立只读审核、三视角和限定措辞审查 |

前六包入口合计 **1154 → 768 → 752** 行。计入全量引用为 **5134 → 4858 → 5111** 行。旧报告的 197 行仅指 Branch Review 在基线与修订前的差额。五份重复长清单改为职责指引，共享 Issue 方法仍须完整读取（76 → 80 行，6653 → 6112 字符）。本轮增加了分文件导航、原锚点和触发条件，完整引用成本上升。

## 高频路径首轮必读范围

按修订前与当前的入口全文加包内适用方法计算。区间含首尾，默认文件为 `references/contract.md`，Author 用 `references/authoring.md`。取首次正常调用，没有补问、异常、返工或额外提案。比较同一判断点，按各自目录读取，保留前置索引。跨包及仓库规范、实际项目材料和后续步骤另计，不由本表豁免。行数不代表模型效果或实际 token 消耗。

| 调用及判断点 | 修订前引用行 | 当前引用行 | 含入口合计 |
| --- | --- | --- | ---: |
| `standard_intake`，现有 Issue 首次目标处置 | 1–60、126–368、624–678，另读 issue-content.md 80 行 | 1–50、55–145、245–307，另读 public-handoff.md 1–20 和 issue-content.md 80 行 | 615 → 476 |
| `delivery_solution_planning`，消费候选评估 | 1–62、84–198 | 1–45、50–118，另读 planning-body.md 第 2 节（18–29） | 264 → 215 |
| `delivery_task_impact_sync`，branch_review 首轮架构判断 | 1–466、504–586、715–817，另读 adopted-mechanism-review.md 96 行 | 1–490、524–527，另读 nonplanning.md 1–30 和同一机制方法 96 行 | 866 → 732 |
| `delivery_branch_review`，第一波独立判断 | 1–161、285–404 | 1–218，含通用前置 | 449 → 379 |

Clarify 在判断是否需要提问前仍须完整读 146–244，累计 575 行。修订前，Author 在写作前读取共享正文。现在，消费候选评估前就要读其中 12 行。普通方案写作前仍须完整读取共享正文 64 行（含首轮已计的 12 行）、方案和策略（原 199–279，现 126–174）及两份模板（39、37 行），另按条件读固定基线等方法。Branch 的旧图漏读 210–220，补齐同等职责为 460 行。第二波在架构判断后执行，审查结论、记录与出口仍须逐步完成。原脚本、Schema、确认、失败停止与恢复按实际入口核对。

## 拆分清单

下列文件均位于对应包的 `references/`。进入所选路径后完整读取该步骤适用的正文。

- [Clarify](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/SKILL.md) 分出 `qualification-confirmation.md`、`recorder-authoring.md`、`public-handoff.md`。
- [Author](../../../trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md) 分出 `task-scope-requirements.md`、`delivery-revisions.md`、`planning-gate.md`。
- [Architecture](../../../trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/SKILL.md) 分出 `planning.md`、`final-integration.md`、`archived-sources.md`、`assessment-continuation.md`、`nonplanning.md`、`owner-result.md`。
- [Branch Review](../../../trellis/skills/guru-team/packages/guru-review-branch/SKILL.md) 分出 `archived-review.md`、`base-continuity.md`、`promotion-reference-alignment.md`、`planning-rollback.md`、`scope-revision.md`、`review-reentry.md`、`recorder-and-exits.md`。

## 本地验证与远端证据

- **版本边界**。按 `interface.json` 分别读取同名 1.0 历史示例和 `delivery_planning_current_input`。两者均用 `delivery-1.0` 载荷。旧示例通过原索引，新示例通过现行索引且被原索引拒绝。当前 Planning 输入由 Delivery 4.0 校验，结果为 Delivery 1.0。按固定基线逐字节比较 21 份历史 Schema 和 20 份历史示例，含原复审的 13+11 份。
- **本地**。运行 `python -m unittest discover -s <包>/tests -p 'test*.py' -v`，分别覆盖上表九包。架构测试恢复五项结构守卫，检查 12 份现行定义的名称错配、缺项、重复、乱序和 21 份旧定义拒绝新对。通过 `scripts/invoke.sh` 实跑 Planning、Delivery、整体验收及 bootstrap，双向混拼返回 `schema_mismatch`，同身份新输入和旧结果返回 `3 / stale_identity / owner_result.constitution`。在 `trellis/presets/guru-team/scripts/python` 下用同一命令的 `-s` 和 `-p` 按文件运行 `test_issue_content_distribution.py`、`test_review_sufficiency_distribution.py`、`test_planning_body_distribution.py` 和 `test_clear_technical_writing.py`。在 `trellis/skills/guru-team/adapters/eval` 中运行 `test_architecture_authoring.py` 和 `test_planning_authoring.py`。安装与重应用覆盖拆分文件、入口、链接与标题。在 `trellis/skills/guru-team/runtime/tests` 中运行 `test_intake_projection.py`，按上述拆分清单核对评测入口实际提供的 19 份正文。工具证据包含原始退出码和失败边界。
- **远端**。[原生工作流](../../../.github/workflows/targeted-ci.yml) 的 PR 作业在 Ubuntu、macOS、Windows 各跑 CI 驱动测试、默认 `test_guru_platform_inventory.py`、原生兼容与诊断、锁定 Fork 构建、Codex 干净安装、安装验证和 wrapper、换行测试、更新与工作流预览及应用、工具维护和重应用。默认作业没有运行本地九包全套或全部分发测试。用 `gh pr checks 1078 -R castbox/guru-trellis` 和 `gh run view <运行编号> -R castbox/guru-trellis --json headSha,jobs,conclusion` 对照 [PR #1078](https://github.com/castbox/guru-trellis/pull/1078) 的实际提交。运行链接与最终结果以该提交的检查记录为准。
