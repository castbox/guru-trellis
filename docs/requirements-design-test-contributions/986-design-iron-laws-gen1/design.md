# #986 第 1 代（Delivery D2）交付后纠错与保义收敛设计贡献

来源：[Issue #986](https://github.com/castbox/guru-trellis/issues/986) 与 Delivery D2 批准的 `design.md`。
适用前驱：`main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`。承接 [Requirements](requirements.md) `R986-01..R986-04`（第 1 代窄修订）。

## D986-01（第 1 代窄修订）：Issue 三入口与 `issue-content.md` 封闭 Schema 对齐及语义恢复

承接 `R986-01`，整合目标：`docs/design/current/issue-content.md`。

- `issue-content.md`（65 行）在 §1–§5 完整对齐四层设计边界：在 §3 显式区分已确认 `design_constraint` 与未定案 `advisory` 候选/建议方案，并补齐“本 Issue 自身已承诺行为必须经该集成或目标/共享环境才能证明”的最小验证保留条件，同时统一跨包有界读取至 `## Validation Scope Ownership` 前停止，恢复简短完整原正文保留、单处完整规则定义、基本行为独立可理解与禁多义务硬塞单条验收规则。
- `guru-create-issue/SKILL.md`（120 行）、`guru-clarify-requirements/SKILL.md`（164 行）与 `guru-review-change-request/SKILL.md`（135 行）统一采用浓缩近距锚点与尾部 `## Pre-Invoke Semantic Self-Check`：`guru-review-change-request` 按 `issue-review-owner-2.0.schema.json`（禁止 `findings`/`scope_conclusion`/`ai_review_gate.reviewer`）、`standalone_issue_readiness`（直接 `issue_reviewed`）与完整链 profile 分层自检；`guru-create-issue` 恢复确认等待 > 60 秒补查重、同尝试共享恢复不刷 `reviewed_at` 及创建后开工复用语义；`guru-clarify-requirements` 恢复多单拓扑（Coordination/Related Work/Follow-up）与纯状态查询排除规则。

## D986-02（第 1 代窄修订）：静态受管清单拆分、有界读取统一与有效规范/计数修复

承接 `R986-02` 与 `R986-04`，整合目标：`docs/design/current/behavior-validation-method.md`。

- 提取纯声明式静态受管资产清单至 `trellis/presets/guru-team/scripts/python/preset_managed_inventory.py`（295 行），由 `apply_guru_team_trellis_preset.py`（3,032 → 2,777 行，`<= 3,000` 行）通过 `importlib.util.spec_from_file_location` 确定性加载并原名导出，同时在主文件保留 `MANAGED_ASSET_PATHS` 字面列表以兼容 `validate_upstream_ownership.py` AST 解析，并保持 `quality-guidelines.md` 单处三文件内存 `compile(` 代码块不变。
- `clean-design-and-anti-defensive-policy.md`（31 行）第 1 节集中单写四层适用边界；`quality-guidelines.md`（1,787 行）与全部跨包引用统一声明有界读取在 `## Validation Scope Ownership` 前停止，从 `quality-guidelines-historical.md`（121 → 82 行）迁回 `#250`/`#577`/`#636 & #794` 三节现行验证规则，并将 `quality-guidelines.md`、`workflow-contract.md` 对齐为 `41 active Skills / 227 exits / 122 commands` 与 `33 invokes / 191 exits`（`test_434_workflow_prose.py` 的 `setUpClass` 跟随 `<!-- guru-routing-reference:` 解析 `references/routing.md` 计数，不弱化任何断言）；`clear-technical-writing.md`（67 行）恢复 `GTW-008` `例如` 开放式脱敏示例与第 5 节副作用/权限原 owner 边界。

## D986-03..04（第 1 代窄修订）：阶段化终检、Qualifier/执行入口修复与架构权威置顶落地

承接 `R986-03..04`，整合目标：`docs/design/current/qualifier-applicability.md`。

- `guru-author-task-plan/SKILL.md`（106 行）按 `scope_requirements_ready`（仅根 `prd.md`）、`requirements_ready`（切片 `prd.md` + `candidate`）、`plan_ready`（`design.md` §3 + `Delivery Policy` + `Docs SSOT Plan` + 官方 context JSONL）与 `clarify_scope`/`blocked`（`scope_question_refs`/`missing_refs`）分层自检，并恢复仅对所选 Delivery 使用 `author_candidate_set`（2.0）、整体范围争议经 `clarify_scope` 回 Clarify。
- `guru-maintain-architecture-baseline/SKILL.md`（139 行）区分 `planning`/`branch_review` 使用 `inspect-review-execution.sh` 与 `implementation_discovery` 直接核查原生 prelude 和对象定位器，并在 `adopted-mechanism-review.md`（100 行）补齐文档充分性与跨阶段理由复用边界；`guru-approve-task-plan`（`SKILL.md` 135 行、`references/contract.md` 311 行）补齐跨仓 Direct Source、specialist 非替代、资格分类前不赋级、2.0 六字段 `architecture_assessment` 投影与 `stale_identity` 诊断边界；`guru-execute-task-free-change/SKILL.md`（99 行）统一写前/写后四层边界与 caller/selector DTO 归属。
- 在本仓 `docs/architecture/{01-current/system.md,03-domains/ownership.md,04-integrations/distribution.md,06-governance/change-contract.md}` 对应主题首部置顶跨技术栈清洁设计与注意力不变量，批次整合说明保留于文末并同步最新模块与分发边界。
