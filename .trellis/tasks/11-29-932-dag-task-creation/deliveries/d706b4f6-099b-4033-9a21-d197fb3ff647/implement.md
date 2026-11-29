# Delivery D1 实施与验证计划

## 1. 输入与引用

[整体范围](../../prd.md)、[本批需求](prd.md)、[本批设计](design.md) §3，以及候选架构评估的 target_native 和 ADR-DAG-LOCAL-DISPOSITIONS。基线的共享编排方法、DAG package 合同及原 native runner 为实施输入。

## 2. 有依赖顺序的步骤与文件责任

1. 更新 canonical shared Issue Orchestration Method 的 DAG Task 创建派发和回读。需要时在 DAG 合同加薄引用。
2. 扩展 source-only 原 Agent 载体，先从公开入口派发，再观察真实 child 的预检、指令、写入与读回。保留控制场景，不在工具中实现语义判定。
3. 使用原 guru-upgrade-tools 对正式 checkout 做定向安装同步及 reapply，验证配置、Task、会话、受管文件及 sidecar。
4. 原 RDT 和 Architecture owners 整合并回读实际差额。创建固定 Delivery 候选，提交后走独立完整审查。

## 3. 验证入口、输入与预期观察

- V1/V2 用 run_native_orchestration.py 的 Task 创建和控制场景。读取实际 coordinator 与 child 轨迹及独立状态和 Git 结果。
- V3 运行 check-skill-packages.sh 的 source 和 installed 模式、定向分发测试、check-dogfood-overlay-drift.sh、reapply、sidecar 检查和 git diff --check。
- 证据适用于隔离真实 Agent、源码与当前投影，不扩展到生产 GitHub、原生 App 聊天集成或完整升级矩阵。

## 4. 停止条件与适用回退点

实际 scope 或 authority 变化回 Clarify。机制变化回 Architecture。fixture 失败先定位 carrier、模型或合同；未取得必要行为证据时不进入交付。安装原操作发生部分写入时根据原 tools owner 恢复。应用层没有数据或部署回退。

## 5. Delivery Policy

full。D1 覆盖 #932 的 AC01 和 AC02。完成需要行为证据、真实分发验证、独立审核、交付及原整体 Completion。无后继切片。

## 6. Docs SSOT Plan

delta_first。RDT owner 整合 docs/requirements/current/issue-orchestration.md、docs/design/current/issue-orchestration.md、docs/test/current/issue-orchestration.md 的本批增量。Architecture owner 整合现有 DAG 局部处置 domain 与 ADR。先在本 Delivery 的 research 保留完整拟议目标，由原 owners 在 TaskCommit 前整合和回读，独立 Review 审核实际提交。
