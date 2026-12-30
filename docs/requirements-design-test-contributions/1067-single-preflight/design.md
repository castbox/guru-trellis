# 创建路径设计变更

状态为 proposed。原版本 0539aa043d7f6f4750edbd6bc9da87f1f5082549，目标 docs/design/current/runtime-location.md。[来源 #1067](https://github.com/castbox/guru-trellis/issues/1067) 只替换 D718-04 的基线传递介质和 D718-05 的创建步骤。R718-07 至 11 的来源与恢复条件、T718-04/05 仍适用。AC01–03 增补单次查重、性能和投影证据。ARCH-DOM-031/033 界定写入职责。

## D718-04 创建基线

`selected_base_ref` 独立选择 Task 集成分支，作为原生写入的 `base_branch`，并限定 checkout 不能位于基线或交付目标分支。固定对象与同步来源的投影、新鲜度及交付目标保持原合同。

## D718-05 创建与消费

创建、检查和恢复复用 `normalize_creation_inputs`，核对来源、仓库与 common-dir、Task 与代际、分支绑定、位置和资源归属。新建另核关联工作树资格、上海日期、同步基线和已登记目录。计划独立调用 Fork 只读预检。正式创建用目标安装的 `task_creation` 完整查重一次，再核未解决资源并获取工作树。回调复核日期，由原生 writer 定向核对并写入任务，随后建立 C4/C5。失败恢复控制态和本次创建的资源。退出上下文后才绑定会话。结构化错误经原诊断字段传递给责任方，缺少匹配接口时提示升级。已完成结果按原恢复合同处理。
