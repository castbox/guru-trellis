# 连续交付实施与验证

## 1. 输入与引用

从 main 的设计基线开始，无前序。读取整体 PRD §4–7、本批 prd.md 与 design.md §3、§5–7 及其中直接来源。按两个编排入口读取共享主干、相应宿主和触发附录。核对 Interaction Budget、原步骤、架构变更合同和所选上下文的验证规则。

## 2. 有依赖顺序的步骤与文件责任

1. I1 实施者在 trellis/presets/guru-team/spec/workflow 的 issue-orchestration.md 与 workflow-contract.md 原位修改，给出动作、限制和可回读信号。同步 trellis/workflows/guru-team 的 workflow.md 和 references/routing.md。
2. I2 在 trellis/skills/guru-team/packages 的两个编排入口、图链合同、示例和 forward-cases 中对齐裁剪、恢复和调度。在 design.md §6–7 九个原步骤及相应 contract.md、issue-review-comment.md 确认句薄引用。保留原事务和各自停点。
3. I3 在 trellis/skills/guru-team/tests/test_instruction_only_packages.py 扩展实际加载和分发回归。按 V1–V3 核验，受管同步后再核安装端。原文档负责人整合并回读，TaskCommit 后按固定范围独立审查。

## 3. 验证入口、输入与预期观察

- V1 / AC01 通过两个 SKILL.md 对隔离事实逐步观察处理、加单、恢复、正文评论、真实冲突、退稿重推及多切片。核对首段零弹窗、盲审后单段收尾、图独立推进与链串行。
- V2 / AC02 按 E4/S4、dry-run、提前终点、保留、初始冲突、未决选择、路径和前像变化、额外建单与部署等对照观察真实停点和去重。另核未派发段的原确认语义。
- V3 / AC03 执行 python3 -m unittest trellis/skills/guru-team/tests/test_instruction_only_packages.py，核标题多重集、宿主隔离、调度锚点及分发。运行 trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json。经同源 guru-upgrade-tools 的 preview、prepare、invoke 更新隔离工作树并验证重应用。运行 .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source 及 --mode installed、trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh、git diff --check，核受管字节、模式、零 .new/.bak 及 Targeted native CI。区分独立合成推演、安装检查与线上效果。

## 4. 停止条件与适用回退点

来源变更交 Clarify，机制变化重走架构判断。预览不符不写，工具异常沿原事务恢复，保留并行内容。失败先查实际入口和依赖，缺证据如实列出。验证充分即止。无数据或发布迁移，回退须成套恢复受管版本。

## 5. Delivery Policy（唯一）

full。R1–R4、AC01–AC03 同批交付。共享规范、原步骤、案例、基线和投影一致且本仓验证与适用 CI 通过，无延期切片。整体 Task 仍由 Completion 核实。无服务端 API 变化，不承诺跨仓实写、宿主实机或完整升级发布矩阵。

## 6. Docs SSOT Plan（唯一）

delta_first。guru-maintain-requirements-design-test-ssot 通过 docs/requirements-design-test-contributions/1079-orchestration-delegation 整合 docs/{requirements,design,test}/current/issue-orchestration.md 的 R731/883/932/965/1057 及 D/T，供编排与测试维护者使用。guru-maintain-architecture-baseline 按设计 §9 更新 docs/architecture/{03-domains,adr}/dag-local-dispositions.md 的段内职责、共享同步和 DAG 限定，供两个入口及各原步骤使用。工程验证后提交前核对目标现值、原位整合完整定义并读回。保留历史来源和稳定标识，不动根索引。提交后由独立审查核实实际差额。
