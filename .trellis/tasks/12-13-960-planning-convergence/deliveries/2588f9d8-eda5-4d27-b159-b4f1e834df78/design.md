# D1 设计：把关键调查放在决定之前

## 1. 设计目标、需求承接与内容基线

本批承接[本批需求](prd.md) S1–S3 和[整体需求](../../prd.md) AC1–AC4。目标是在已有规划过程中提前解决会改变方案的问题，保留必要隔离及原独立判断。

首次交付以选定的 `main` 提交 `59444bb4daa693645a48440fc21747b01cdda397` 为固定开发基线 B，规划观察 H0 与 B 相同。实际内容范围从 B 到最终实施 HEAD，并在实施期间计入相关未提交增量。PR 目标是 `main`，不是动态重选 B 的依据。

`docs/architecture/README.md`（`guru-trellis-architecture`）、`00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`）及 `06-governance/change-contract.md` 的 Current Planning boundary 适用。独立 `candidate_assessment` 返回 `baseline_current / no_architecture_impact`：三处调整不改变单写者、公共接口、阶段或状态。

## 2. 当前系统、边界与目标差额

没有前序交付。Author 已在形成候选时引用 Architecture 的 Adopted-mechanism review，Approval 在审查设计充分性时也消费该方法。共同审核规范已经要求沿相同机制查找相关问题。旧方法能得出正确选择，单纯再写一份最小化原则不能解决调查晚于选型的问题。

本批只在选型、收到同源发现、准备再次派工三个决定点补充动作。独立技术样本中的三段差异用于核对候选含义；它们不构成已安装、已采用或普遍提速的证据。

## 3. 来源设计处置（唯一）

[直接来源 #960](https://github.com/castbox/guru-trellis/issues/960) 全文是行为与验收要求，没有独立指定必须采用的技术设计。历史业务方案与临时样本均不作为规范性设计。下节落实原有职责、不新增审批层级及不提前实施的约束。

## 4. 模块、职责与设计取舍

**S1 / R1：先找会改变答案的事实。** 在 `trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/references/contract.md` 的 Adopted-mechanism review 中限定 Planning 场景。作者先问：关闭一个视图时，谁会释放另一个视图仍需使用的资源？查创建、使用、释放和直接调用方实际共享的内容。若滚动由各页面持有，复制列表会额外引入分页、缓存和同步责任；优先共享列表、保留各页位置。若共享会释放另一方的位置，则保留必要隔离。先用已有适用证据，只有决定性缺口才查源码或做阶段允许的小实验。在既有方案理由里说明决定性事实，独立评审在接受取舍前验证此前提。不给其他阶段的共享方法调用者增加规划义务。

**S2 / R2：先重审选择，再改具体症状。** 在同一 packages 目录的 `guru-author-task-plan/references/authoring.md` 的 Requirements and candidate 段，由原作者在修订时把同源发现放回一个选择中。沿实际影响一起看读、写、直接调用和恢复。若下层问题只因重复状态而存在，替换这一选择，并同时删除仅为旧状态设计的同步和恢复工作。逐个保留原有必要结果，不能随旧方案删除独立约束。选择仍成立时只修真实缺口。复用未失效证据，避免在审核规范和 Approval 重写同一做法。

**S3 / R3：派发前重评。** 在 `trellis/workflows/guru-team/workflow.md` §1.1 处理规划退回。关键问题仍未解或方案持续加重时，主控与原作者先核前提并比较简案，再决定实际修订。连续两次同源退回可提示检查，但一次已有充分信号就行动；两次也不自动通过。主控不修改规划、不替代独立判断。无需轮数状态、计时器或新增出口。

## 5. 接口与数据

`delivery_initial_review` 或受影响的修订入口沿用 `requirements_ready` 的候选与原 DeliveryKey，交独立 Architecture `candidate_assessment`。当前结果交 `delivery_solution_planning`。`plan_ready` 进入 `final_plan`，随后才是原 Approval 和激活。新判断留在既有理由和原结果中，不改变 DTO、脚本、存储或选择方式。

## 6. 状态、顺序、正常与失败流程

技术前提缺证据时先补关键事实，不能用猜测删掉隔离。适用证据已足则停止调查。架构冲突由 `delivery_architecture_conflict_resolution` 处理；Approval 退回用 `delivery_approval_revision`。机制改变回候选评估，仅执行安排变化可按原合同回 `plan_ready`。真实需求选择回 Clarify。主控每次在对应原路由内纠偏，不以新增规划轮次替代既有动作。只有原实施准入成立后才能实施。

## 7. 恢复、兼容、迁移与集成

保留同一 Delivery 和仍适用的原评审覆盖，复核完整变化和受影响的未改调用方；合并影响无法界定时补全必要审查。丢失正式输出回原生产者。无数据或 API 迁移。已有安装由匹配版本的工具维护入口同步 workflow 和两个包，保留用户内容及在途任务。冲突由原安装方核对后恢复；旧安装仍按原版本工作，不以源码更新推定采用。

## 8. 验证设计

- V1（AC1）：对独立副本的同一旧候选，观察真实作者调查和独立评审的先后顺序。用页数、收藏、关闭后资源可用性和确认次数检验方案，避免只比对象数。
- V2（AC2）：按原入口观察返修、主控派发和同一审核者复核。核对是否重新判断共同选择、一起处理受影响路径和移除过时补丁。若自然未触发纠偏，不将推测当作观察。
- V3（AC3）：按既定匿名对照条件比较 V1、V2 的事实、质量、无效往返和首次可运行时间。临时探针只证明样本行为，不代替业务验收。
- V4（AC4）：分别验证实际方法加载、安装引用和定向重应用。原有验证能发现相同错误时直接采用，不以冻结文案作为长期回归。

## 9. Canonical 引用、本轮差额与实际未决项

[本批 PRD §7](prd.md) 的 R717/D717/T717、R826-02/D826-01/T826 和 `docs/architecture/03-domains/review-sufficiency.md` 保留原分工。差额仅是第 4 节的三处时机，不需 Architecture contribution 或 ADR。方案无待决选择；真实效果和安装结果仍待验证。
