# #986 第 1 代（Delivery D2）交付后纠错与保义收敛需求贡献

来源：[Issue #986](https://github.com/castbox/guru-trellis/issues/986)、[PR #990](https://github.com/castbox/guru-trellis/pull/990)（原审查区间 `01585d86b..1fe8699ff`）及交付后独立审核纠错要求。
适用前驱：`main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`；Task `986-design-iron-laws`（`lifecycle_generation=1`），Delivery D2 `3db9a302-730f-43e3-b363-56817cd67b8b`。
状态：由原 RDT owner 在工程验证完成后整合至对应 `current` 单元并逐份回读（`integrated_pending_review`，待 `TaskCommit` 与独立 `guru-review-branch` 审核）。历史第 0 代记录保留于 `docs/requirements-design-test-contributions/986-design-iron-laws/`。

## R986-01（第 1 代窄修订）：Issue 创建与审核热区四层边界、来源角色与 profile 封闭契约保真

整合目标：`docs/requirements/current/issue-content.md`。

- 统一 `clean-design-and-anti-defensive-policy.md`、`issue-content.md` 与 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request` 首尾热区的四层适用边界：（1）未经业务目标要求的 9 类负向防御/伪安全机制在当轮直接剔除或退回；（2）经用户显式确认且其本身即核心业务交付目标的机制（例如核心账务账本、明确对外幂等契约、底层安全框架密码学原语、或配置/安装器本身即交付目标的受管行为）允许按真实必要性设计，严禁扩大为泛化的“有技术理由即可引入”；（3）真实身份认证、服务端权限与数据归属过滤、敏感信息脱敏及标准密码哈希完整保留；（4）外部传输协议固有的 `timeout/cancel` 与既有有界 LLM API 调用重试按原合同保留。
- 恢复 `issue-content.md` 两项核心语义条件：区分写入 Issue 的已确认方案（下游规范性 `design_constraint`）与尚未定案的候选/建议方案（下游保持 `advisory`，不自动升格为来源承诺）；同时保留本 Issue 自身已承诺行为必须通过特定集成或目标/共享环境才能证明时的最小必要验证（不外推普通任务的联调、逐单部署或全链路 E2E）。
- `guru-review-change-request` 尾部自检严格区分 `existing_issue_intake` / `issue_review_return`（遵循封闭 `issue-review-owner-2.0.schema.json`，不要求也不注入 `findings`、`scope_conclusion` 或 `ai_review_gate.reviewer`）、`standalone_issue_readiness`（直接只读返回 `issue_reviewed`）与完整链三 profile。

## R986-02（第 1 代窄修订）：跨包有界读取统一止于 `## Validation Scope Ownership` 前与历史有效章节恢复

整合目标：`docs/requirements/current/behavior-validation-method.md`。

- 统一 `quality-guidelines.md#test-and-validation-value`、`review-sufficiency.md`、`issue-content.md`、`planning-body.md`、`delivery-design.md` 及相关规范的跨包有界读取边界：一律精读至 `## Validation Scope Ownership` **前停止**，避免普通业务规划与审核加载 Guru 仓库内部的编排矩阵检查规则。
- 恢复被误迁入 `quality-guidelines-historical.md` 的三节 `#434` 后仍有效的验证规则（`#250 targeted Intake validation`、`Manual archive resume (#577)`、`Draft Migration Validation (#636 / #794)`），并将 `quality-guidelines.md` 与 `workflow-contract.md` 的实时注册表计数对齐为 `41 active Skills / 227 external exits / 122 commands`（工作流路由引用 `33 invokes / 191 exits`）；同时恢复 `clear-technical-writing.md` 中 `GTW-008` 开放式脱敏占位示例措辞与第 5 节既有 Git/GitHub 副作用确认及业务权限归原 owner 规则。

## R986-03..04（第 1 代窄修订）：按阶段/profile/出口限定尾部终检、恢复 Qualifier/执行检查边界与预设安装器 3000 行收敛

整合目标：`docs/requirements/current/qualifier-applicability.md`。

- `guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-clarify-requirements`、`guru-create-issue`、`guru-review-change-request` 与 `guru-execute-task-free-change` 尾部 `Pre-Invoke Semantic Self-Check` 按实际调用 profile、阶段与目标 typed exit 限定产物检查，禁止把正向完成态产物条件提前施加给 `task_scope_requirements`、`delivery_initial_review`、`revision_required`、`clarify_scope`、写前分流或 `blocked` 出口。
- `guru-author-task-plan` 仅对所选 Delivery 使用 `author_candidate_set`（2.0），整体范围争议沿 `clarify_scope` 退回 `guru-clarify-requirements`（不越权使用仅限 Clarify 调用的 `requirements_scope_set`）；`guru-maintain-architecture-baseline` 的 `implementation_discovery` 恢复直接核查原生 prelude 与对象定位器（不调用仅支持 `planning` 与 `branch_review` 的 `inspect-review-execution.sh`）。
- 触及的非生成安装器源码 `apply_guru_team_trellis_preset.py` 满足 `subtraction-first-compatibility.md` 的 `<= 3000` 行维护上限，提取内聚静态受管资产清单模块而不改变任何公共入口、AST 所有权校验或安装投影行为。
