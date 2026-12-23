# ADR-EXPLICIT-REVIEW-OBJECT：独立 Planning 对象接入

状态：accepted；owner为原Architecture maintenance。来源[live #694](https://github.com/castbox/guru-trellis/issues/694)，适用before为`2dbaf308e6d5137bf640cfe546a078497c1c713a`。固定前驱用于定位本决定的窄替代；实际实现/验证结论由原 Test 与正式质量结果拥有。

## 背景与决定

原R679及接收流程对有context的独立final_plan也要求Task/Delivery选择。完整对象足以定位一次性评审，持久选择没有后续执行consumer；同时普通执行仍需要自己的选择。两类对象关系必须区分。

在 `delivery_task_impact_sync / planning` 中，`candidate_assessment` 和 `final_plan` 均通过完整显式对象只读接入。[#1042](https://github.com/castbox/guru-trellis/issues/1042) 修订前态 `f2256d948` 对候选的排除条款。两者都不需要在评估会话内继续执行，因此不恢复缺失的绑定或选择，预检也不探测会话目录写权限。原TaskId/generation、C4/唯一注册checkout、公开关系/profile、非终态planning、scope/root 以及候选事实与约束摘要或设计文件字节的新鲜度保持；合法已有选择复用，其他选择、损坏绑定和真实冲突回原owner。显式对象不写成session选择，正式typed结果不代表选择已建立。

原Architecture AI仍独立决定impact/出口；authority-first与空任务历史方法不变。候选成功仅交 Author 编写方案，最终评估成功仅交相邻 Approval。Author、Approval、Activation、实施及其他 Architecture 阶段仍各自核验执行选择，保留原恢复职责。

## 替代范围与理由

本决定窄替代R679、D679及原Architecture/工作流中“所有Planning接收者一律先Bind/Selection”的两种独立评估部分；原模型、single-writer、其他stage条件及首失败/错误路由存续。ADR-024/035的身份与唯一owner分工保持。

拒绝全局current(key) fallback，因为它会改变未接受consumer；拒绝先自动写选择的wrapper，因为它不满足一次性只读目标；拒绝通用派发框架和新大DTO，因为现有输入已能确定两种评估的目标。包内限定 Planning 并复用现有校验，避免维护第二套选择规则。若评估者未来需要在同一会话接管执行，应重审该前提。

## 采用与验证边界

canonical Skill/workflow/派发及原完整RDT/Architecture单元同步收敛，再经matching preset分发。旧完整安装成套采用前保原合同，同key/root/实际义务续接；没有持久格式迁移、第二版本reader或OS协调机制。

验证沿原开发、定向package/installed/reapply、Check和独立完整Review。普通错误、真实选择冲突和无context合法入口必须保持。决定接受不代表实现、安装、交付或业务采用通过；原 final_plan 观察由[#694 Test](../../requirements-design-test-contributions/694-final-plan-object/test.md)拥有。
