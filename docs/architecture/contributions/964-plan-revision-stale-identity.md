# 规划局部修订薄路由复用既有合法 final_plan 候选贡献

Identity：`architecture-contribution-964-plan-revision-stale-identity`。状态：`proposed`。归属 Task `964-plan-revision-stale-identity`（`lifecycle_generation=0`）与 Delivery `faed1923-f2f5-471a-be48-6fbfd314e4d6`。

固定 before 为 `3111b6d74b2b98144bf3d06ec8d097a87ac70b27` 的 `docs/architecture/`（`guru-trellis-architecture`、`guru-trellis-design-constitution-v1`、`guru-trellis-architecture-change-contract-v1`）。独立 `candidate_assessment` 结论为 `architecture_impact`、`change_path=target_native`、`adr.required=false`，适用 `ADR-022`、`ADR-034`、`ADR-035`、`ADR-EXPLICIT-REVIEW-OBJECT` 与 `ADR-KNOWLEDGE-NAVIGATION-ISOLATION`。

## 完整拟写目标（Proposed Targets）

在规划批准、实现与定向工程验证完成后，由原 Architecture 维护 owner 通过 `delivery_promotion(stage=final_integration)` 窄更新以下两处当前单元，不修改共享根索引，不新增 ADR：

1. **`docs/architecture/01-current/system.md`（`ARCH-CUR-058`）**：
   - 在现有 `candidate_assessment` / `final_plan` 路由说明中补充修订路径薄路由边界：初次 `delivery_solution_planning`、以及 `design.md` 或适用 contribution 发生任何字节变化、或当前缺少匹配合法 `final_plan` 输出时，`plan_ready` 继续进入 Architecture `final_plan`；仅当 `plan_ready` 来自三种修订 profile（`delivery_approval_revision`、`delivery_content_revision`、`delivery_delivery_plan_revision`），且当前调用上下文真实持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出（`source_profile=delivery_task_impact_sync`、`stage=planning`、`planning_purpose=final_plan`、`constitution_status=current`、`planning_root` 匹配、`promotion_state` 与 `impact_kind` 一致），且 `freshness_identity`（以及 `impact_kind=architecture_impact` 时的 `contribution_locator`/`contribution_identity`）仍与当前文件字节一致时，`guru-task-plan-ready-router` 直接将该既有输出投影至 `guru-approve-task-plan:delivery_revision_reentry`。
   - 保持 Author 独占修订语义分流、Approval 重读全部规划文件与架构权威、不修改 `plan_ready` public schema、不新增持久化逐文件 hash/账本/缓存。
2. **`docs/architecture/06-governance/change-contract.md`（`Current Planning boundary`）**：
   - 在 `Current Planning boundary` 中明确上述修订路径 `plan_ready` 条件薄投影边界，并写明任一客观前置缺失或失配时 fail closed 回到原 Architecture `final_plan`；同时确认 `workflow.md` 局部路由引用 Architecture 既有独立延续与覆盖复用合同而不复制 step-local 细则，`guru-approve-task-plan` 确定性脚本仅细化 `stale_identity` 精确 `field_path` 诊断而不承担语义判断。

本 Delivery 的完整设计见 [D1 design.md](../../../.trellis/tasks/12-14-964-plan-revision-stale-identity/deliveries/faed1923-f2f5-471a-be48-6fbfd314e4d6/design.md)。原 Architecture owner 在实现与工程自检完成后于提交前整合上述两处完整目标并读回（`integrated_pending_review`），再经 TaskCommit 与固定 `B..H` 一次独立提交后 Review 判定 `reviewed_promoted`。

## 项目检查九关注点（Required Concerns）

| 关注点 | 本批判断（`applicable` / `not_applicable` 与依据） |
| --- | --- |
| `authority-binding` | `applicable`：Planning 绑定 `guru-maintain-architecture-baseline:planning:3.0`（`candidate_assessment` 与 `final_plan`），绑定固定基线 `guru-trellis-architecture`（`3111b6d74b2b98144bf3d06ec8d097a87ac70b27`）与 `guru-trellis-architecture-change-contract-v1`。 |
| `constitution-binding` | `applicable`：绑定 `guru-trellis-design-constitution-v1`（`current`）；薄路由直接消费既有 `final_plan` 客观标识，避免重复评审且不增加新状态、缓存或旁路，符合五原则。 |
| `boundary-and-decision` | `applicable`：采用 `target_native`；遵循 `ADR-022`、`ADR-034`、`ADR-035`、`ADR-EXPLICIT-REVIEW-OBJECT` 与 `ADR-KNOWLEDGE-NAVIGATION-ISOLATION`，无新决策冲突，无需新增 ADR。 |
| `owner-and-single-writer` | `applicable`：四角色单写边界严格保持——Author 独占修订语义分流，`guru-task-plan-ready-router` 仅做客观标识薄投影，Architecture 独占影响评估/审查者延续与 shared current 晋升单写，Approval 独占三份规划批准与精确 `stale_identity` 脚本校验。 |
| `compatibility-and-exit` | `applicable`：`target_native` 不引入 dual-read 或兼容层；`plan_ready` public schema 不变；`guru-approve-task-plan` 保持 `stale_identity` 错误码与退出码 `3`，仅将合并的 `field_path`（`artifact` / `planning_paths`）细化为精确字段名并同步受影响测试与受管投影。 |
| `gap-and-deviation` | `not_applicable`：本批不新增、恶化或关闭任何架构 GAP，不引入临时偏移。 |
| `parallel-scope` | `applicable`：Planning 与实施阶段仅修改本任务隔离贡献、canonical 工作流/Skill 合同、`guru-approve-task-plan` runtime/测试与受管投影；shared current（`system.md`、`change-contract.md`）仅在提交前由原 single-writer 整合。 |
| `evidence-and-freshness` | `applicable`：绑定本 Delivery `design.md` 原文字节 SHA256 与本贡献文件字节 SHA256，以及提交前 `guru-approve-task-plan` 单元测试与漂移检查结果。 |
| `review-and-promotion` | `applicable`：本贡献在 `final_plan` 阶段接受独立复审，于实现后经 `final_integration` 写入并读回（`integrated_pending_review`），随 TaskCommit 进入完整 `B..H` 独立 committed Review 后方可成为 `reviewed_promoted`。 |
