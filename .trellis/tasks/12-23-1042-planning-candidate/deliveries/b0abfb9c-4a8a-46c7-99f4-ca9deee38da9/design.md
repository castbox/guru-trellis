# D1 独立候选接入设计

## 1. 设计目标、需求承接与内容基线

覆盖整体与本批 R1–R3、S1/S2、AC01–03。Sync 选定 main 的 f2256d948a7ce95a32279ed9aa87cb042785451e 为开发基线 B，规划 H0 相同。完整内容为 B 到最终提交，PR 目标是实时 main。独立 candidate_assessment 返回 architecture_impact、target_native。依据 docs/architecture 下 README、00-foundation/design-constitution.md 和 06-governance/change-contract.md 的职责隔离与必要性要求，修订一次性只读评估的边界。

## 2. 当前系统、边界与目标差额

无前序。当前只有 final_plan 对缺失选择直接校验对象。候选即使给齐定位信息也须补写选择。将同一入口扩至两种 Planning 评估。共享 DeliveryProjection.current、普通执行及非 Planning 阶段不变。

## 3. 来源设计处置（唯一）

已核对 #1042 全文和审核评论。建议实施方案标明 Advisory，无规范性来源设计。采用其中局部复用建议，理由见下节。

## 4. 模块、职责与设计取舍

- guru-maintain-architecture-baseline/runtime/invoke.py 在 Planning 专用 _planning_current 删除候选提前返回和失效补绑提示。保留已有选择冲突判断，复用 _explicit_current。直接跳过 current 会漏报冲突，全局放宽它会改变 Author 等消费方。只读调用结束后没有需要释放的选择。
- guru-review-branch/runtime/execution_facts.py 保留 selection_preflight 读取错误，写探测只属于 branch_review。只改预检无法解决正式入口拒绝。补绑会留下无后续使用者的会话状态。
- workflow 的 Phase 1.1 和接收续接直接派发两种评估。两个包的说明、命令描述、接口说明和 README 同步，保留独立 AI 的判断职责。

## 5. 接口与数据

delivery_task_impact_sync / planning 仍以 delivery_key、task_locator、planning_root 和 freshness_identity 核验对象。candidate_assessment 核 candidate 事实与约束摘要或 design_locator 字节，baseline_current 只交 Author delivery_solution_planning。final_plan 核实际设计及适用贡献，只交相邻 Approval。无新字段或出口。

## 6. 执行顺序、正常分支与结构化错误返回

预检核公开对象、阶段、会话和对应文件，候选只要求 prd.md，最终方案读 design.md。独立评估先读架构权威，再核对象与消费者。无上下文沿显式入口，未绑定或同代 Task 未选择时就地核验，匹配选择复用。其他 Task、代次或切片、终态、损坏和查询错误保留具体诊断。正式调用继续核 C4 与唯一工作树、归属、profile、非终态 planning、范围及正文、目录和候选新鲜度。失配按 stale_identity 等原错误返回。contract_incomplete、architecture_conflict、sync_required、blocked 按原出口处理，均不补写。

## 7. 真实兼容、事务衔接与切片集成

执行选择仍由 Bind 和 Selection 管理。失败或放弃后原选择不变。旧安装在同源 workflow、preset 与 Skill 一起更新前沿原合同。无数据迁移、双读或新恢复步骤。

## 8. 验证设计

V1 覆盖 AC01，先在真实临时 Git 夹具派发未绑定候选，经公开预检及正式入口比较结果、会话与文件，再补其余三态。V2 覆盖 AC02，验证冲突与过期输入的首个诊断。V3 覆盖 AC03，复用最终方案、正式审查与下游测试，补齐候选两种形态和非成功结果。确定性夹具只证明入口行为。安装对照证明投影。证据覆盖承诺后停止。

## 9. Canonical 引用、本轮差额与实际未决项

按本批 PRD §7 更新生命周期 679/694/929 的接收职责、预检与验证。docs/architecture/contributions/1042-planning-candidate.md 及同目录下的 ADR 候选明确替代范围，Architecture 在 final_integration 写回当前单元。无未决项。
