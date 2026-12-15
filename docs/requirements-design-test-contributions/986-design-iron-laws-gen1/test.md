# #986 第 1 代（Delivery D2）交付后纠错验证策略与实际观察

适用起点：`main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`（Task `986-design-iron-laws`, `lifecycle_generation=1`, Delivery D2 `3db9a302-730f-43e3-b363-56817cd67b8b`）。历史第 0 代记录保留于 `docs/requirements-design-test-contributions/986-design-iron-laws/test.md`。
承接 [Requirements](requirements.md) `R986-01..R986-04`（第 1 代窄修订）与 [Design](design.md) `D986-01..D986-04`（第 1 代窄修订），整合目标为 `docs/test/current/{issue-content.md,behavior-validation-method.md,qualifier-applicability.md}`。

## 1. 验证策略矩阵

| Identity / 对应 | 验证入口、覆盖范围与可观察断言 |
| --- | --- |
| `T986-01`（第 1 代）→ `R986-01 / D986-01` | 运行 `guru-create-issue`、`guru-clarify-requirements`、`guru-review-change-request` 全量包单测、`test_stage0_fixtures.py`、`test_issue_content_distribution.py`（22 声明平台真实 writer/reapply）及真实 Schema 探针（`SC05`、`SC06`、`SC09`、`SC10`、`SC12`、`SC13`），验证封闭 `issue-review-owner-2.0.schema.json` 禁止 `findings`/`scope_conclusion`/`ai_review_gate.reviewer`、`standalone_issue_readiness` 直接返回 `issue_reviewed`、`design_constraint` 与 `advisory` 角色区分及最小必要集成/环境验证保留。 |
| `T986-02`（第 1 代）→ `R986-02 / D986-02` | 运行 `test_clear_technical_writing.py`、`test_review_sufficiency_distribution.py`（`claude`/`codex`/`cursor` 三平台消费方投影 + 项目共享 `.trellis/spec/workflow/` 受管规范字节、`extension.json` 哈希、reapply、零 sidecar 与本地编辑 `.new` 冲突保护）、`test_bytecode_hygiene.py` 与**整套 18 项** `test_434_workflow_prose.py`（不筛选子集、不弱化断言），逐项核实通过与存量失败归因。 |
| `T986-03`（第 1 代）→ `R986-03 / D986-03` | 运行 `guru-author-task-plan`、`guru-approve-task-plan`、`guru-maintain-architecture-baseline`、`guru-execute-task-free-change`、`guru-review-change`、三个 `guru-qualify-*` 包、评估适配器套件、`test_planning_body_distribution.py`（22 声明平台真实 writer/reapply）与真实包装器调用探针（`SC01`–`SC04`、`SC07`–`SC11`），验证阶段化终检、Clarify 独占 `requirements_scope_set`、`implementation_discovery` 直接原生 prelude 检查及写前/写后对称四层边界。 |
| `T986-04`（第 1 代）→ `R986-04 / D986-02 / D986-04` | 验证 `apply_guru_team_trellis_preset.py`（`2,777 <= 3,000` 行）与 `preset_managed_inventory.py`（`295` 行）拆分后通过 `guru-upgrade-tools`（`install` + `local_candidate`）、`guru-upgrade-installation`（85 项）、`test_apply_guru_team_trellis_preset.py`、`test_preset_transaction_installer.py`、`test_tools_only_installer.py`、`test_upstream_ownership.py`、`runtime.validate`（`source`/`installed`）、`check-dogfood-overlay-drift.sh`、204 项上游投影校验、零 `.new`/`.bak` sidecar 及 7 阶段必读窗口行数/UTF-8 字节对照测算。 |

## 2. 实际执行观察（观察截止：提交前工程验证，隔离工作树 `feat/986-design-iron-laws-gen1`）

### 2.1 受管同步、代码行数与平台投影校验（`T986-04`）

- **3000 行维护门禁与语法/所有权校验**：`wc -l` 实测 `apply_guru_team_trellis_preset.py` 为 **`2,777` 行**（`< 3,000`），新增纯声明式 `preset_managed_inventory.py` 为 **`295` 行**；内存 `compile(` 语法校验、`bash -n`、`check-upstream-ownership.sh`（22 平台描述符、41 项受管路径、`errors=[]`）与 `runtime.validate --mode source`（41 active packages、122 commands、`status=passed`）全部通过。
- **受管同步与 4 默认平台零漂移**：使用隔离构建的锁定版本 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9`（`0.7.0-castbox.6`，两共享主 checkout 零修改）执行 `guru-upgrade-tools` `preview -> prepare -> invoke`，返回 `{"exit_id":"tools_upgraded","installed_version":"0.7.0-guru.14","recovery_ref":"fdfc3c13-03d8-451b-a266-062cb4185a6a","unverified":["formal_fork_source_lock"]}`；随后 `runtime.validate --mode installed`（9,909 受管文件、`conflict_count=0`、`sidecar_count=0`、`status=passed`）、`check-dogfood-overlay-drift.sh`（`antigravity`/`claude`/`codex`/`cursor` 四默认平台与规范副本零漂移）、`verify_dogfood_platform_selection.py`（`status=ok`）、`verify_dogfood_upstream_projection.py`（204 文件、`errors=[]`、`status=ok`）及 `.new`/`.bak` 递归扫描（`0` 个）全部通过。

### 2.2 13 项真实语义场景核验（`SC01`–`SC13`）

- `SC01`（无 Delivery 整体 Task PRD）：真实 `PlanningChainTest` 执行 `task_scope_requirements -> scope_requirements_ready -> guru-clarify-requirements:task_scope_requirements_acceptance -> guru-create-delivery`，零提前要求 `design.md`/`implement.md`/context JSONL，**通过**。
- `SC02`（首轮 Delivery 需求）：`delivery_initial_review -> requirements_ready -> guru-maintain-architecture-baseline:candidate_assessment` 返回 `baseline_current`，`design.md` 保持未改写种子字节，**通过**。
- `SC03` & `SC04`（完整方案进入 `final_plan` 与 Approval 返修/批准闭环）：`delivery_solution_planning -> plan_ready -> final_plan -> Approval` 先对无依据游标 HMAC 签名返回 `revision_required`（含具体 `revision_actions`），经 `delivery_approval_revision` 修订后返回 `approved`，**通过**。
- `SC05` & `SC06`（已有 Issue Intake 与独立就绪审核）：封闭 `schemas/issue-review-owner-2.0.schema.json` 校验合法 `existing_issue_intake` `ready` 对象通过，且显式拒绝注入 `findings`、`scope_conclusion` 或 `ai_review_gate.reviewer`；`standalone_issue_readiness` 输入与 `issue_reviewed` 输出 Schema 及直接只读边界校验**通过**。
- `SC07`（Author 范围争议路由与 Qualifier caller 边界）：Author `clarify_scope`（携带 `scope_question_refs`）正常通过包装器返回 Clarify；三个 `guru-qualify-*` 包的 `public-requirements-scope-set-input.schema.json` 均拒绝 `caller="guru-author-task-plan"`，同时 `public-author-candidate-set-input-2.0.schema.json` 验证 `caller="guru-author-task-plan"` + `target.delivery_key` **通过**。
- `SC08`（`implementation_discovery` 合法执行检查）：实测 `inspect-review-execution.sh --purpose implementation_discovery` 被 CLI 非零拒绝，`delivery_task_impact_sync` 4.0 输入校验 `stage="implementation_discovery"` 通过且 `SKILL.md` 恢复直接核查原生 prelude 与对象定位器，**通过**。
- `SC09`–`SC13`（正负向四层边界、Task-free 写前/写后对称、候选设计角色区分与最小必要集成/环境验证）：跨 `clean-design-and-anti-defensive-policy.md`、7 个 `SKILL.md` 首尾热区、`issue-content.md`、`planning-body.md`、`delivery-design.md`、`adopted-mechanism-review.md` 与 `quality-guidelines.md` 全文核对，确认 9 类无依据机制当轮剔除、用户显式确认核心业务交付物例外（不泛化为技术理由）、真实认证/权限/脱敏/标准密码哈希及协议 `timeout/cancel` + 既有有界 LLM 重试完整保留、Task-free 写前写后一致、`advisory` 候选不升格为 `design_constraint`、自身承诺必需的最小集成/环境验证完整保留，**全部通过**。

### 2.3 全量回归套件结果与失败精确归因

1. **零失败通过套件**：
   - 10 个相关 Skill 包单测：`guru-create-issue`（18/18 `OK`, 0.036s）、`guru-clarify-requirements`（39/39 `OK`, 36.463s）、`guru-review-change-request`（27/27 `OK`, 1.670s）、`guru-author-task-plan`（22/22 `OK`, 28.636s）、`guru-maintain-architecture-baseline`（57/57 `OK`, 285.516s）、`guru-execute-task-free-change`（11/11 `OK`, 1.684s）、`guru-review-change`（16/16 `OK`, 26.219s）、`guru-qualify-normal-scenario`（26/26 `OK`, 2.717s）、`guru-qualify-solution-mechanism`（26/26 `OK`, 3.152s）、`guru-qualify-root-cause`（13/13 `OK`, 20.445s）、`guru-maintain-requirements-design-test-ssot`（11/11 `OK`, 11.789s）、`guru-upgrade-tools/tests/test_contract.py`（9/9 `OK`, 0.573s）、`guru-upgrade-installation`（85 项 `OK`, `skipped=27` 可选外部夹具, 38.002s）。
   - 受管规范与平台分发真实 writer/reapply：`test_review_sufficiency_distribution.py`（1/1 `OK`, 77.395s，实际覆盖 **`claude`、`codex`、`cursor` 三平台消费方投影** + 项目共享 `.trellis/spec/workflow/{review-sufficiency,quality-guidelines,clean-design-and-anti-defensive-policy,quality-guidelines-historical}.md` 字节一致性、`extension.json` 受管哈希、reapply、零 sidecar 与本地修改 `.new` 冲突保护）、`test_clear_technical_writing.py`（1/1 `OK`, 158.334s）、`test_issue_content_distribution.py`（1/1 `OK`, 170.145s，覆盖 **22 个声明平台**真实 writer/reapply）、`test_planning_body_distribution.py`（1/1 `OK`, 151.852s，覆盖 **22 个声明平台**真实 writer/reapply）。
   - 安装器与评估适配器：`test_tools_only_installer.py`（3/3 `OK`, 0.683s）、`test_upstream_ownership.py`（15/15 `OK`, 28.776s）、`test_stage0_fixtures.py`（10/10 `OK`, 148.439s）、`test_planning_authoring.py`（2/2 `OK`, 34.805s）、`test_architecture_authoring.py`（13/13 `OK`, 380.979s）、`test_task_free_authoring.py`（3/3 `OK`, 84.027s）、`test_delivery_contract_graph.py`（4/4 `OK`, 0.695s）。
2. **包含无关历史存量失败的套件（未弱化断言、未触碰无关文件，逐项归因）**：
   - **`test_434_workflow_prose.py`（整套 18 项：11 通过、3 失败、4 错误）**：与 `#986` 直接相关的 `test_quality_guide_selects_current_graph_and_pins_old_counts`（原 PR `#990` 因 `quality-guidelines.md` 仍写 `38/187/114` 与 `36/180` 且测试未跟踪 `<!-- guru-routing-reference:` 而失败）、`test_current_installer_and_quality_guidance_exclude_retired_entries`、`test_installed_workflow_contract_selects_current_graph` 现**全部 3/3 通过**，且 `test_project_spec_index_routes_to_current_lifecycle` 的 `41 active packages, 227 package exits` 计数断言已通过；剩余 7 项失败/错误均为 `#986` 之前的无关历史演进残留（`test_project_spec_index_routes_to_current_lifecycle` 第 156 行检查 `#794/#900` 前旧字符串 `` `guru-publish-task-delivery:delivery_prepare_publication` ``；`test_created_issue_reenters_discovery_as_live_issue`、`test_projected_archive_reenters_original_finish_not_reactivate`、`test_issue_refresh_returns_to_draft_without_created_issue`、`test_normally_finished_original_task_reactivates_before_new_intake` 4 项源于 `#887` 精简 `workflow.md` `[workflow-state:no_task]` 并将路由表外迁至 `references/routing.md`；`test_root_readme_*` 2 项源于 `README.md` 章节标题变更）。
   - **`guru-approve-task-plan`（33/34 通过、1 失败）**：唯一失败 `test_planning_requires_current_architecture_stage_result` 断言 `baseline_incomplete` 字面出现在 `workflow.md`，源于 `#953` 将出口表迁入 `references/routing.md` 的存量差异。
   - **`test_bytecode_hygiene.py`（3/4 通过、1 错误）**：包含 `quality-guidelines.md` 单处内存 `compile(` 代码块校验在内的 3 项全部通过；唯一错误 `test_complete_verify_on_real_installed_projections` 源于 Antigravity 加入默认平台后测试夹具先拷贝 `.agents/skills/guru-finish-work/SKILL.md` 再执行无 `dirs_exist_ok=True` 的 `shutil.copytree` 存量冲突。
   - **`test_preset_transaction_installer.py`（15/16 通过、1 失败，646.279s）**：受管规范新装与重应用全部通过；唯一失败 `test_installs_only_declared_runtime_kernel_files` 为 `manifest-6.0` 与历史 `production-current-5.0` 的 `#811` 存量差异。
   - **`test_apply_guru_team_trellis_preset.py`（96/102 通过、6 失败，1188.530s）**：`preset_managed_inventory.py` 拆分与所有受管投影测试全部通过；6 项失败均为既有历史测试未随 `#850`（退役 2 个 wording 脚本使 `18 -> 20`）、`guru-finish-task` 6 出口、评估适配器 `--python` 参数及 `manage-python.sh` 字节码环境变量迁移更新所致。
   - **`test_skill_packages.py`（17/20 通过、1 失败、2 错误，169.893s）**：3 项非通过分别为旧 `.codex/skills/` 路径（已迁至共享 `.agents/skills`）、`manifest-6.0` `authoring_profiles` 键名及 `guru-finish-task` 历史 consumer schema 路径的既有存量问题。
   - **`test_semantic_retrieval_contract.py`（2 失败，其余全部通过）**：`#986` 触及的 `guru-clarify-requirements` 与 `guru-review-change-request` 归属断言全部通过；2 项失败为 `#794/#850` 后 `guru-check-task` 退为历史恢复入口及 `guru-review-change` 加入检索 owner 列表的既有存量问题。

### 2.4 分阶段实际必读内容净减重新评估（区分文件总行数、新增必读文件与有界读取窗口）

- **静态文件维度**：原 18 个常规文件由 Base（`01585d86b`）`7,218` 行 / `502,868` B → D1（`4dcaa4503`）`5,886` 行 / `402,200` B → D2（恢复全部被误删条件并浓缩重复清单后）`6,017` 行 / `414,137` B；计入 2 个新增必读短文件（`clean-design-and-anti-defensive-policy.md` 31 行 / `7,336` B + `adopted-mechanism-review.md` 100 行 / `6,759` B）后 20 文件静态总计为 `6,148` 行 / `428,232` B（较 Base 净减 `-1,070` 行 / `-74,636` B）。
- **各业务阶段实际必读窗口维度**（Base 时 `quality-guidelines.md` 无有界停止点需读全文 `2,070` 行 / `135,211` B，且 `Author`/`Approve` 在 Base 按原引用计入 `guru-maintain-architecture-baseline/references/contract.md` 内 `### Adopted-mechanism review` 小节 `127` 行 / `8,507` B；D2 统一在 `## Validation Scope Ownership` 前停止，Mode 1 精确小节为 `471` 行 / `30,504` B，Mode 2 从第 1 行读至停止点为 `635` 行 / `40,921` B，全部 7 阶段均全额计入 `clean-design-and-anti-defensive-policy.md` `31` 行 / `7,336` B，且 `Author`、`Approve`、`Architecture` 三阶段同时全额计入 `adopted-mechanism-review.md` `100` 行 / `6,759` B）：
  - **Create Issue**：Base `2,524L / 195,238B` → D2 Mode 1 `754L / 69,737B`（**`-64.3%`** 字节）、Mode 2 `918L / 80,154B`（**`-58.9%`** 字节）。
  - **Clarify Requirements**：Base `3,783L / 275,194B` → D2 Mode 1 `1,799L / 136,009B`（**`-50.6%`** 字节）、Mode 2 `1,963L / 146,426B`（**`-46.8%`** 字节）。
  - **Readiness Review**：Base `3,224L / 237,959B` → D2 Mode 1 `1,421L / 109,574B`（**`-54.0%`** 字节）、Mode 2 `1,585L / 119,991B`（**`-49.6%`** 字节）。
  - **Author Task Plan**：Base `3,050L / 230,668B`（若 Base 不单独计原 `Adopted-mechanism review` 小节则为 `2,923L / 222,161B`） → D2 Mode 1 `1,333L / 114,428B`（同口径 **`-50.4%`** 字节；保守不含 Base 原小节为 `-48.5%`）、Mode 2 `1,497L / 124,845B`（同口径 **`-45.9%`** 字节；保守不含 Base 原小节为 `-43.8%`）。
  - **Approve Task Plan**：Base `3,246L / 237,031B`（若 Base 不单独计原 `Adopted-mechanism review` 小节则为 `3,119L / 228,524B`） → D2 Mode 1 `1,345L / 106,851B`（同口径 **`-54.9%`** 字节；保守不含 Base 原小节为 `-53.2%`）、Mode 2 `1,509L / 117,268B`（同口径 **`-50.5%`** 字节；保守不含 Base 原小节为 `-48.7%`）。
  - **Architecture Assessment**：Base `3,703L / 260,765B` → D2 Mode 1 `1,822L / 130,856B`（**`-49.8%`** 字节）、Mode 2 `1,986L / 141,273B`（**`-45.8%`** 字节）。
  - **Task-Free Execution**：Base `2,394L / 176,371B` → D2 Mode 1 `668L / 56,178B`（**`-68.1%`** 字节）、Mode 2 `832L / 66,595B`（**`-62.2%`** 字节）。

## 3. 未验证边界

- 本轮以工作树未提交 canonical 候选运行 `guru-upgrade-tools`（`local_candidate`），按合同保留 `unverified: ["formal_fork_source_lock"]`。
- 普通纠错交付不扩大为完整多平台 Throwaway 升级/Release 矩阵，亦不自动声称跨真实业务仓库在线会话的统计级模型效果提升。
- 提交前工程验证与知识整合（`integrated_pending_review`）不替代 `TaskCommit` 后的独立 `guru-review-branch` 完整范围审核、远端 CI 或整任务 `Task Completion`。
