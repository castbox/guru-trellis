# D2 冷启动后的正式审查

## 1. 整体来源与术语

整体范围由 [Task PRD](../../prd.md) 和 [Issue #929](https://github.com/castbox/guru-trellis/issues/929) 定义。本切片承接 R929-01、R929-02、R929-03。冷启动表示匹配的 Python 运行时可解析，但没有本机解释器选择提示文件。

## 2. 整体与本批目标、非目标

当 reviewer 具备正式审查所需的权限时，预检通过后能调用原记录器和检查器。候选源码、测试和说明保持只读。会话、Task 和 Review 结果继续由原 owner 写入。

## 3. 起点、证据与剩余责任

D1 已由 #931 合并。独立 Architecture 对固定候选 20687d315 返回 `fitness_regression`。在未预写选择提示、提示目录不可写的代表环境中，预检可用，正式 checker 返回 `runtime_dependency_missing`。仅允许该目录写入后，checker 才到达缺 checkpoint 的预期诊断。D2 补齐这一权限差额；整个 Task 的剩余验收仍由 Completion 核定。

## 4. 调用方与场景

审查者接收固定候选和正式校验职责。从已经可读的匹配运行时启动，保留已声明的 session、Task 与 checkpoint 写入范围。运行预检后，原 Review 入口应在这个范围内写入或恢复实际结果。

## 5. 行为与约束

保留匹配运行时、固定对象、候选读取顺序与实际语义判断。原 Review recorder、checker 和 invoke 应能在缺少解释器提示且提示目录不可写时到达其正式职责。遇到实际缺少运行时依赖时，保留原诊断。采用原有公开合同和安装入口。

## 6. 验收

1. 同一个只读冷运行时下，旧 checker 因提示目录写入失败。修复后的 checker 能到达原来的缺 checkpoint 诊断。
2. 在合法的同候选审查中，原 recorder、checker 和 invoke 可依序完成。结果恢复返回同一公开结果和前驱关系，运行时提示目录无写入。
3. 受管源码和安装副本一致，按现有 owner 更新并核定使用中的 Task 与会话保持。

## 7. Canonical 引用

架构边界见 `docs/architecture/04-integrations/review-execution.md` 的“最小写集与单写”。实施方法由 Branch Review package 及 `MIGRATION-929.md` 定义。本切片落实已有最小写集和恢复规则。
