# D1077 / CON1077 分层消费

由 preset 的跨栈规范拥有完整设计规则。九个 Skill 入口均在首部给出生成动作、约束边界和可验证信号。六个核心入口负责澄清、建单、编写计划、审批计划、架构维护和分支审核。三个关联入口负责就绪审核（`guru-review-change-request`）、Task-free 执行（`guru-execute-task-free-change`）和独立变更审查（`guru-review-change`）。按 profile 选择完整适用章节。澄清、规划、架构和分支审核按执行阶段将低频流程和后置调用拆入独立文件。入口直接加载适用方法，原锚点仍能定位。独立变更审查须先完整读取跨栈规范与审查充分性规范。既有 Issue 方法、三阶段调用、独立审查和确认职责保持。Architecture 输入和结果保留五项原则，第四项接受适用宪法的完整旧对或新对。现行 Planning 示例与旧版同名示例分别登记，原版本的校验不变。见[架构贡献](../../architecture/contributions/1077-design-guardrails.md)。
