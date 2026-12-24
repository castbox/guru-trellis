# D1 实施与验证

## 1. 输入与引用

从 design.md 第 1 节 B 开始，无前序。读取 ../../prd.md、同目录 prd.md、design.md 第 3 节及第 9 节引用。遵循 workflow-contract.md 的 Interaction Budget 与 Post-Delivery Task Lifecycle 及 quality-guidelines.md 的 Test And Validation Value。

## 2. 有依赖顺序的步骤与文件责任

1. 按设计第 4 节修改 trellis/workflows/guru-team/workflow.md 和 preset 规范。核对三个技能的 SKILL.md、提交合同和直接消费方，消除旧确认指引。
2. 在 Finish 的 commands.json 和 runtime/invoke.py 移除旧参数和早退，按原阶段推进，更新两份旅程测试。保留 Cleanup 执行器。
3. 用受管安装入口同步工作流、规范、技能和平台副本。已有历史任务时用 guru-upgrade-tools 保留任务与会话。检查副本、清单和 sidecar。

## 3. 验证入口、输入与预期观察

- V1/AC1 对照本地提交技能及工作流，复核隔离条件、阻断路径与业务门禁。
- V2/AC2 在 trellis/skills/guru-team/packages 下对 guru-finish-task/tests 执行 python3 -m pytest 指向该目录。先核对一次完成的封存结果，再验证未确认不变更、外部中断后续接和已成功恢复。
- V3/AC3 同法运行 guru-create-task-commit、guru-cleanup-task-resources 的 tests 和受影响工作流测试，核对拒绝越界与失败隔离。语义交接由审核逐项检查。
- V4/AC4 运行 .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source 和 installed，执行 trellis/presets/guru-team/scripts/bash/ 下的 check-upstream-ownership.sh --repo . --json 与 check-dogfood-overlay-drift.sh。预期无漂移。无生产操作、真实收尾或发布矩阵。

## 4. 停止条件与适用回退点

来源变化回需求审核，机制变化回架构评估。验证失败定位首个差异，仅修正本批并复验。设施缺失标明未验证项，保留并行变更，安装中断由原操作恢复。证据覆盖验收后停止扩测。无数据库迁移。

## 5. Delivery Policy（唯一）

full。一次 PR 覆盖 AC1–AC4，无剩余切片。以交互合同一致、测试和安装检查通过为交付条件。合并后由 Completion 复核整体责任。

## 6. Docs SSOT Plan（唯一）

ssot_first。由工作流和技能维护者先更新设计第 2–5 节涉及的规范与执行合同，提交前回读供 Agent 及安装器消费。RDT 维护者核对现有需求、设计、测试引用，架构维护者核对 ARCH-GOV-009/010。职责、封存接口及历史结果不变，无独立共享基线迁移。提交后独立审核实际差异。
