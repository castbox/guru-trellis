# D1 实施与验证计划

## 1. 输入与引用

从 design.md §1 的 B 开始，无前序。根 prd.md §5–7 和本批 prd.md §4–7 定义 S01/S02、R1–R4 与 AC1–AC3。设计处置仅见 design.md §3。按官方上下文中的分层规范及质量指南 Test And Validation Value 选择验证。

## 2. 有依赖顺序的步骤与文件责任

1. I1 在 trellis/skills/guru-team/runtime/task_lifecycle/git_facts.py 扩展原读取器，批量取树、复用展开结果、检测工作区差异。保持既有读取合同。
2. I2 在同目录 identity.py 集中身份解析和判定，在 composition.py 替换创建预检循环，保留查重顺序和账本。先验证空闲身份可通过两入口，再补 tests/ 中的缺口。
3. I3 执行 V1、V2。原 tools owner 用完整候选源同步当前工作树，执行 V3。仅将结果及限制写入本批 validation.md，长日志留在忽略的运行目录。

## 3. 验证入口、输入与预期观察

- V1 / AC1 通过受管 resolve-python.sh、锁定 Fork 的 TRELLIS_FIXED_FORK_SOURCE 运行 unittest discover，分别选择 runtime/task_lifecycle/tests 和 packages/guru-create-task/tests。真实 Git 验证创建和预检、共享树及跨树 Blob、大小写和精确路径、detached、暂存和未跟踪、缺失工作树、链接和坏数据。对照设计 §6 的结果及位置，保留对象读取和恢复回归。
- V2 / AC2 临时基准复用 CompositionTests 的真实创建输入，建立数百条归档、多个工作树与多分支共享历史。分别从 B 和候选调用 prepare_creation_inputs，保持同一组 Git 输入，改变引用和干净工作树数量。比较独立计时和 cProfile 中的解码与读盘，验证相同树与 Blob 不再按副本数重复处理。记录样本规模及观察，不设机器耗时门槛。
- V3 / AC3 通过 guru-upgrade-tools 的 local_candidate 在任务工作树同步，保留任务、会话和用户文件。执行 check-skill-packages.sh 的 source 和 installed 模式、trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh、实际安装入口、文件模式及 .new/.bak 检查。核对公共 Schema、接口、上游脚本无差异，执行 git diff --check。未覆盖正式来源采用、多平台安装升级矩阵和生产性能。

## 4. 停止条件与适用回退点

验收失败由对应模块修复并复测受影响范围。若设施失败，先定位依赖，不能据此判断产品通过。来源、机制或范围实质变化退回对应规划步骤。工具安装中断用同一次操作恢复，保留并行修改。无数据迁移或发布。三项证据充分后结束验证。

## 5. Delivery Policy

full。D1 覆盖 AC1、AC2、AC3，无延期项。查重、性能对照和投影均验证后进入提交和独立审核。合入 main 后由整体完成审核核对全部责任。

## 6. Docs SSOT Plan

no_docs_update_needed。docs/{requirements,design,test}/current/runtime-location.md 中 R718-09/10、创建准备和 T718-04 的调用与恢复条件未变。docs/architecture/03-domains/ownership.md 的 ARCH-DOM-031 和 #503 身份分工未变。原 RDT 与架构维护者无需晋升共享正文，后续审核消费本批测试与实测。
