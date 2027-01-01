# D1 实施与验证计划

## 1. 输入与引用

以 [整体 PRD](../../prd.md) AC01、AC02、AC03、[本批需求](prd.md) A–C 和 [设计](design.md) §3、§6 为准。首片从设计 §1 的 B 开始，无前序。读 [#1081](https://github.com/castbox/guru-trellis/issues/1081) 全文、现行共享主干和局部调度条款，按 .trellis/spec/workflow/quality-guidelines.md 的 Test And Validation Value 与 Validation Scope Ownership 选择证据。

## 2. 有依赖顺序的步骤与文件责任

- I1 实施者在 trellis/presets/guru-team/spec/workflow/issue-orchestration.md 的 Minimal Child Prompt、Overall Responsibility And Active Unblocking、Settlement And Resume、Supported Workflow Recovery And Interruption Resume 原位组织判断、原负责人动作与可复查结果。保留原有调查、恢复和等待能力。
- I2 同一实施者接入 trellis/skills/guru-team/packages/guru-orchestrate-issue-{dag,sequence} 的 SKILL.md 与 references 下各自的合同。简写选择点，保留首尾重点及标题停读。两包 tests/forward-cases.md 原位扩展 U1–U3，保留原场景。trellis/skills/guru-team/tests/test_instruction_only_packages.py 只补主干与恢复分层的结构验证，禁止锁定自然语言。
- I3 主会话组织独立合成验证，按原工具维护入口同步本工作树并执行工程自检。原维护方按 §6 完成知识整合。TaskCommit 后针对固定范围执行独立审核与发布前复查。

## 3. 验证入口、输入与预期观察

1. V1、V2 先从两包显式入口各自分轮供应 U1–U3 去敏事实，向执行者隐藏预期。先核无消费者建议与明确承诺对照，继续核有效修订、真实消费者、硬前置、局部输入、常规刷新、既有 ADR、产品或架构冲突与等待恢复。核对查证动作、同会话门禁、静默或一次请求、保位及终局事实。判据见设计 §8。仅模拟节点和外部状态，不实写外仓。
2. V3 运行 python3 -m unittest trellis/skills/guru-team/tests/test_instruction_only_packages.py。按 guru-upgrade-tools 使用匹配 Fork 和 local_candidate 预览、准备、应用到本工作树并核 reapply。分别执行 .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source 和 --mode installed，trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json 及同目录 check-dogfood-overlay-drift.sh。核无漂移、无 .new/.bak、模式正确、会话保留。补 Python 内存编译、上下文校验与 git diff --check，PR 跟进 Targeted native CI。安装和结构不证明真实外部执行。

## 4. 停止条件与适用回退点

来源或方案变化回原 Clarify 或 Author，安装冲突留在原工具入口，失败保留首次证据并定向排查。设施未就绪只暂停受影响结论，证据够用即停。修正本批源后同步投影，保留其他文件，无数据回滚。未核证不得发布。

## 5. Delivery Policy（唯一）

full。D1 覆盖整体 R1–R4 和三项验收，无后继实现。共享判断和两包调度通过对照、投影一致、知识整合与正式门禁后可发 PR。CI 属本次验收，未含发布矩阵、实机编排或环境部署。整体完成仍由合入后的 Completion 判断。

## 6. Docs SSOT Plan（唯一）

delta_first。guru-maintain-requirements-design-test-ssot 在 docs/requirements-design-test-contributions/1081-orchestration-unblocking 下拟写 docs/{requirements,design,test}/current/issue-orchestration.md。R932-01 与 R731-02..05 衔接核查条件，D932-01 与 D731-02..04 说明原阶段职责，T731-01..04 对照处置。guru-maintain-architecture-baseline 用设计 §9 的贡献更新 docs/architecture/03-domains/dag-local-dispositions.md。两包协调者、目标仓负责人和审核者消费。工程验证后各自核真实目标并在提交前整合读回，提交后独立核完整差额。保留共享索引。
