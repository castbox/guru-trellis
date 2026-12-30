# D1 实施与验证计划

## 1. 输入与引用

首次交付读取 ../../prd.md §4–7、同目录 prd.md、design.md §3–9 和 #1067 实施方案。检查匹配 Fork common/task_preflight.py 与 task_store.py 的定位字段、创建签名和清理。按 .trellis/spec/workflow/quality-guidelines.md 的 Test And Validation Value 选择真实入口和样本。

## 2. 有依赖顺序的步骤与文件责任

1. I1 用 tests/benchmarks 下可重放的源端工具先测 V1 基线，固定共享任务池和引用分布。
2. I2 按设计 §4–7 修改 adapter、composition、invoke 及失去消费者的 identity、git_facts 和相关对象读取辅助，保持恢复和非创建消费者。同步受影响测试及基准说明。先跑 V2 主路径再补分支，跑 V1 对照。
3. I3 精炼 guru-create-task/SKILL.md 的动作、边界、信号和按需引用。用 guru-upgrade-tools 的 local_candidate 同步当前工作树及匹配原生模板，保留任务和会话，执行 V3。维护方整合知识后提交，独立审查完整范围，发布 PR 并查看 CI。

## 3. 验证入口、输入与预期观察

- V1 / AC02 在隔离 Git 环境使用相同脚本和数据，先用 Guru 0539aa043 与 Trellis 5bac960a，再用候选与 Trellis 93f0a849。350 个存量工作树、约 2500 分支引用、500 个任务。记录正式创建预检、获取、写入和总时间、Git 进程数及共享对象解析量，写入无全量扫描，逐树进程显著减少。报告相对 10 秒差距，不设时间门禁。复现命令与汇总放入 validation.md，原始结果放在忽略的 evidence/1067-single-preflight 下。
- V2 / AC01 指定 TRELLIS_FIXED_FORK_SOURCE 为匹配源码，用受管 Python 对 trellis/skills/guru-team 下 packages/guru-create-task/tests 和 runtime/task_lifecycle/tests 分别执行 -m unittest discover -s 目录。观察正式命令输出、Git 跟踪、控制态和文件，覆盖整体 PRD §7 全部冲突、故障、清理、绑定和恢复，保留现有有效断言。失败模拟限于规定的写入、控制态、日期和会话边界。
- V3 / AC03 用 .trellis/guru-team/scripts/bash/check-skill-packages.sh --json --mode source 及 installed、trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh、check-upstream-ownership.sh --repo . --json，核平台内容、模式、sidecar、当前会话，内存编译改动 Python，git diff --check，PR 上 gh pr checks。CI 不代替实际运行时对照。无完整发布矩阵或真实 Agent 效率结论。

## 4. 停止条件与适用回退点

每批写入前执行 check-task-checkout-boundary.sh。缺匹配依赖或身份异常时停止依赖动作，回原工具或身份 owner。范围或机制改变回澄清或架构评估。验证失败定位修复后只补受影响证据，设施反复失败重评方法并如实保留缺口。证据充分即停。仅撤回本批改动，安装恢复用原冻结计划，保留并行内容。无数据迁移与发布。

## 5. Delivery Policy（唯一）

full。D1 覆盖 AC01、AC02、AC03，无延期切片。以本仓 PR 与 CI 为业务交付边界，合并和整体 Completion 另按原生命周期处理。

## 6. Docs SSOT Plan（唯一）

delta_first。原 guru-maintain-requirements-design-test-ssot 更新 docs/design/current/runtime-location.md 的 D718 创建传参与路径，供创建和恢复实现者阅读。PRD §7 的 R657-01、D657-01、T657-03 保留初始资格，无相关要求或测试定义变更。原 guru-maintain-architecture-baseline 将隔离提案整合到 ownership.md 与对应 ADR。工程验证后、TaskCommit 前各自核目标并写入读回，提交后独立审查。
