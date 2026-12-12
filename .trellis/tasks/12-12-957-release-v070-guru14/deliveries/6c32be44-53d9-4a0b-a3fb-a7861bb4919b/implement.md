# .14 升级入口版本同步实施计划

## 1. 输入与引用

读取 [PRD](prd.md)、[设计](design.md)、[整体需求](../../prd.md) 和 #958 合入结果。使用 Task checkout 的实际前序 head 作为固定基线。

## 2. 实施步骤

定位五处 .13 目标值。对照 .14 manifest 更新 canonical runtime、schema、consumer 和示例。在独立样本提交精确版本差额后执行预览。待本批合入后，建立下一批实际采用。

## 3. 验证

运行原安装升级和工具升级测试、源包检查、差异与 schema 校验。从干净样本使用本次锁定 Fork 对真实旧目标执行只读 preview。检查命令返回 .14 对应版本与四平台安装目标。

## 4. 停止条件

版本仍被拒绝、schema 或现有测试失败时在本批修复。真实目标采用留给已合入源码后的下一批。

## 5. Delivery Policy

`staged`。本批独立交付更正后的升级入口。下一批用已合入的干净源码执行并验证狗粮采用。其后完成准备归档。

## 6. Docs SSOT Plan

`no_docs_update_needed`。既有发布文档已说明 .14 和 source_locked。五处更改均属于当前源码版本配对。
