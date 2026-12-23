# D1 实施与验证计划

## 1. 输入与引用

首次全量交付。读取整体 PRD §5–7、本批 prd.md §4–7、design.md §3–8 的来源处置和验证边界、#1042 验收与独立候选结论。依赖现有 Planning 3.0、Delivery 选择和公开 API。

## 2. 有依赖顺序的步骤与文件责任

1. Architecture 包修改 invoke.py 和 test_contract.py，Review 包同步 execution_facts.py、test_execution_facts.py、commands.json、interface.json。先验证无绑定候选，再覆盖其余状态。
2. Author 包 test_receiving_session.py 分离执行和评估期望。同步两个受影响包的 Skill 与合同、workflow.md、受影响 README 和 spec。
3. 使用 guru-upgrade-tools 同步本仓受管副本，核实无漂移、无遗留冲突，工程自检后由原文档维护方整合当前定义。

## 3. 验证入口、输入与预期观察

- V1/AC01 在 trellis/skills/guru-team/packages 下分别对 Architecture 和 Review 使用 python3 -m unittest discover -s 对应 tests 目录和 -p test_contract.py 或 test_execution_facts.py。workflow、standalone 下合法候选抵达正式出口，含 --probe-writes 的预检也无会话写目标。对比调用前后选择和文件。
- V2/AC02 同批执行身份、工作树、阶段、范围、目录、候选过期及会话错误样本，观察明确诊断和状态保留。
- V3/AC03 运行 Author 的 test_receiving_session.py、test_planning_chain.py 和 Approval 相关用例。核两类候选、四种非成功出口、最终方案、执行绑定及正式审查写集。运行 check-skill-packages.sh 和 check-dogfood-overlay-drift.sh，核文档与实际受管文件。独立评估与脚本证据分开，无业务环境部署或发行矩阵。

## 4. 停止条件与适用回退点

范围变化回 Clarify，机制变化回候选评估，验证失败定位首个偏差后只重验受影响部分。设施问题改用等价入口，无法证明时记录缺口并停止交付。证据充分即停止追加。仅回退本批受影响代码与配套副本，无持久格式变化。

## 5. Delivery Policy（唯一）

full。D1 包含整体 AC01、AC02、AC03。预检、评估、消费隔离和安装一致性全部成立才可交付，无延期功能。合入 main 后另行判断整体完成。

## 6. Docs SSOT Plan（唯一）

delta_first。guru-maintain-requirements-design-test-ssot 更新 docs/{requirements,design,test}/current/task-delivery-lifecycle.md 的 679、694、929 边界和候选证据。guru-maintain-architecture-baseline 按贡献更新 ADR、系统、职责、上下文、审查执行条件和变更合同。两者在 TaskCommit 前整合并读回，供提交后独立 Review 和维护者核对。历史观察保留。
