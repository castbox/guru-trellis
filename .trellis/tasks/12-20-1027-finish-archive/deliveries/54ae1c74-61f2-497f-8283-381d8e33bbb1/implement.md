# D1 实施与验证

## 1. 输入与引用
首批依据整体 PRD 第5至7节、本批 prd.md 第4至7节和 design.md 第3节的来源处置。读取 design.md 第1节架构依据和第9节终态规则，按 quality-guidelines.md 的 Test And Validation Value 选择行为证据。

## 2. 有依赖顺序的步骤与文件责任
1. 原工作流和两个 Finish Skill 写清手动合并、未完成与恢复条件。保留正式投影后首次发布。
2. Finish runtime/invoke.py 先阻断本地缺件。Reactivate runtime/shared_finish.py 和 invoke.py 分开处理历史错误与多个缺件。用两个包的 tests 扩充真实入口回归。
3. 由 guru-upgrade-tools 对当前 checkout 预览、准备并同步 workflow、包和平台。核对源、安装、平台副本与 sidecar。整合当前知识后再提交。

## 3. 验证入口、输入与预期观察
V2、V3 在仓库根对 trellis/skills/guru-team/packages 下 guru-finish-task/tests 和 guru-reactivate-task/tests 用 python3 -m pytest 分包执行。先跑完整归档回读与正式续办，再按设计第8节对缺件和错误历史验证路径、HEAD、远端、PR 及活动记录。保留可重复回归，临时定位只用于解释异常。
V1 审查两处工作流和双入口的分流，运行 check-dogfood-overlay-drift.sh、安装包检查及会话回读。区分契约审查、真实 Git 与模拟 GitHub。无完整多平台安装矩阵或生产验证。

## 4. 停止条件与适用回退点
来源变化回 Clarify，机制变化回候选评估，验收失败修复受影响路径并复核。环境失败先定位依赖，不以未运行代替通过。覆盖三项即停止扩展。同步失败按原计划恢复，只回退本批改动，无数据迁移。

## 5. Delivery Policy
full。D1 独立覆盖 R1–R4，无延期。AC01–AC03 均满足且交付合并后，由 Completion 核对全部责任，Closure 与 Finish 分别处置源单和终态。

## 6. Docs SSOT Plan
delta_first。guru-maintain-requirements-design-test-ssot 在 TaskCommit 前整合并回读 docs/requirements/current/completion-closure.md 的 Finish 与 Reactivate 条件、docs/design/current/completion-closure.md 的发布和诊断顺序、docs/test/current/completion-closure.md 的恢复与双入口用例，供后续执行和审查。docs/architecture/03-domains/ownership.md 职责不变。
