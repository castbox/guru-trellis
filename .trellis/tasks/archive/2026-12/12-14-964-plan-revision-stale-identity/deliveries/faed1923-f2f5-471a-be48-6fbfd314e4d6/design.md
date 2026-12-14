# D1：规划局部修订定向路由、精确 stale_identity 诊断与 final_plan 延续对齐设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本设计全量承接整体 Task PRD（`.trellis/tasks/12-14-964-plan-revision-stale-identity/prd.md`）与 D1 PRD（`deliveries/faed1923-f2f5-471a-be48-6fbfd314e4d6/prd.md`）中的 `REQ-1`–`REQ-5`、`D1-SC-1`–`D1-SC-5` 与 `D1-AC-1`–`D1-AC-4`，无拆分留给后续 Delivery 的遗留需求。
- **固定内容基线与分支关系**：
  - 开发基线 `B`：`main` @ `3111b6d74b2b98144bf3d06ec8d097a87ac70b27`（来源：`guru-sync-base` `synced` 实测结果，`post_sync_resolution_sha256=261344b0232c749842b8609b9883ca4d9ca28d4f330b957fb0a27c1c0c162133`）。
  - Planning `H0`：`feat/964-plan-revision-stale-identity` @ `3111b6d74b2b98144bf3d06ec8d097a87ac70b27`（与 `B` 一致）。
  - PR 合并目标：`castbox/guru-trellis` 的 `main` 分支；后续提交后独立 Review 评估完整固定区间 `B..H`。
- **适用 Architecture 权威与 `candidate_assessment` 结论**：
  - 权威：`docs/architecture/README.md`（`guru-trellis-architecture`）、`docs/architecture/00-foundation/design-constitution.md`（`guru-trellis-design-constitution-v1`）、`docs/architecture/01-current/system.md`（`ARCH-CUR-058`）、`docs/architecture/06-governance/change-contract.md`（`guru-trellis-architecture-change-contract-v1`）。
  - 独立 `candidate_assessment` 正式结论：`baseline_current` / `impact_kind=architecture_impact` / `change_path=target_native` / `adr.required=false` / `decision_refs=["ADR-022","ADR-034","ADR-035","ADR-EXPLICIT-REVIEW-OBJECT","ADR-KNOWLEDGE-NAVIGATION-ISOLATION"]`。本批已在 `docs/architecture/contributions/964-plan-revision-stale-identity.md` 落位任务隔离贡献与完整拟写目标，不在 Planning 阶段直接改写 shared current。

## 2. 当前系统、边界与目标差额

本批为全量 D1，尚无前序 Delivery 交付结果。

| 维度 | 当前基线 `B` 事实 | 本批目标状态 | 不改边界 |
| --- | --- | --- | --- |
| `plan_ready` 路由与合同 | `routing.md`（L946–950、L1059）、`workflow.md`（L425–426、L462、L484）、`workflow-contract.md`（L547、L561）、`guru-author-task-plan`（`SKILL.md` L76、`references/authoring.md` L121）、`guru-approve-task-plan`（`SKILL.md` L53/99/216/242、`references/contract.md` L71–75/268/293）无条件要求每次 `plan_ready` 经新一次 `final_plan` 再进 Approval | 修订路径下若当前真实持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出，且 `design.md` 原文字节（`freshness_identity`）及适用 contribution 字节未变，薄路由直接投影该既有输出至 `guru-approve-task-plan:delivery_revision_reentry`；其余情形均进 Architecture `final_plan` | 不修改 `plan_ready` public schema；不改变 Author 修订语义分流规则；不弱化 Approval 重读三份规划与架构基线/宪法/变更合同；不新增缓存、账本或逐文件 hash 持久化 |
| `stale_identity` 诊断 | `guru-approve-task-plan/runtime/check.py` L34–45 将 `task_ref`、`delivery_key`、`planning_paths`、`reviewed_content_sha256` 合并报 `field_path="artifact"`；`runtime/invoke.py` L27 将 `planning_paths` 与 `reviewed_content_sha256` 合并报 `field_path="planning_paths"` | `check.py` 按固定顺序逐项独立校验并报告精确 `field_path` 与具体修复提示；`invoke.py` 拆开 `planning_paths` 与 `reviewed_content_sha256` 校验，保留 `owner_result` 与 `architecture_assessment` | 保持错误码 `stale_identity`、退出码 `3`、错误目录结构与校验覆盖范围不变；脚本不判断受影响评审结论 |
| `workflow.md` 延续表述 | `trellis/workflows/guru-team/workflow.md` L1118 写为 `Freshly invoke original Architecture final_plan 3.0 on the current design` | 去除 `Freshly` 措辞，改为按 `guru-maintain-architecture-baseline` 既有独立延续与覆盖复用合同调用原 Architecture `final_plan` 3.0 | 不在 `workflow.md` 复制 step-local 审查者选择或覆盖复用细则 |
| 受管投影与知识单元 | dogfood 与声明平台投影需与 canonical 一致；`ARCH-CUR-058`、`change-contract.md` 及 `docs/requirements\|design\|test/current/task-delivery-lifecycle.md` 记录旧的无条件 `final_plan` 描述 | 先同步受管投影与漂移检查；实现并自检完成后，由原 Architecture 与 RDT owner 于提交前 `final_integration` 窄更新对应当前单元并读回 | 不改上游 Trellis 源码；不改共享根索引或新增 ADR；不扩展为完整多平台安装/升级/发布矩阵 |

## 3. 来源设计处置（唯一）

本节是本 Delivery 的唯一来源设计处置矩阵（PRD 与 implement 仅引用本节）。

| 来源 Locator / 条款 | 原承诺 | 处置 | 具体设计落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| Issue #964 §职责归属与角色边界 — `guru-author-task-plan` | 独占修订语义分流：实质需求/设计/机制/架构贡献变化回 `requirements_ready`；仅纯执行修复或无需求/架构语义变化的等效修订返回 `plan_ready`；不判定架构基线有效，不跳过 Approval | `retain` | `trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md`（L76）、`references/authoring.md`（L121 及修订表） | 保持语义分流单写权归 Author，避免路由越权判断修订语义 | 明确 `plan_ready` 出口由薄路由按客观标识分流，不改变 Author 分流逻辑 | 无需上游变更 |
| Issue #964 §职责归属与角色边界 — `guru-task-plan-ready-router` | 薄路由仅按既有 `final_plan` 输出自带的客观标识做薄投影；修订路径满足条件时直接投影至 Approval `delivery_revision_reentry`，其余投影至 Architecture `final_plan`；不评审语义、不改 `plan_ready` DTO、不重读基线/宪法 | `retain` | `trellis/workflows/guru-team/references/routing.md`（`#guru-task-plan-ready-router` L946–950、L1059 阶段路由表）、`trellis/workflows/guru-team/workflow.md`（L425–426、L462、L484）、`trellis/presets/guru-team/spec/workflow/workflow-contract.md`（L547、L561） | 消除无意义的 `final_plan` 重复执行，同时保持 fail-closed 与薄投影契约 | 修订纯执行内容时直接进入 `delivery_revision_reentry`；`design.md` 或 contribution 任何字节变化仍走 `final_plan` | 同步通过任务隔离贡献窄更新 `ARCH-CUR-058` 与 `change-contract.md` |
| Issue #964 §职责归属与角色边界 — `guru-maintain-architecture-baseline` | 独占架构影响、`final_plan` 绑定与独立审查者延续/覆盖复用判断；`workflow.md` 不复制其审查者选择细则 | `retain` | `trellis/workflows/guru-team/workflow.md`（L1118 路由表） | 遵守 SSOT Boundary，消除 `Freshly` 字面误读 | `workflow.md` 仅引用既有独立延续与覆盖复用合同，不复制细则 | 无需改 Architecture 包源码 |
| Issue #964 §职责归属与角色边界 — `guru-approve-task-plan` | 独占三份规划文件整体可实施性批准；始终重读当前规划、架构基线、设计宪法与变更合同；由确定性脚本精确校验和报告 `stale_identity` 失配字段；脚本不判断受影响结论，不持久化逐文件 hash | `retain` | `trellis/skills/guru-team/packages/guru-approve-task-plan/runtime/check.py`（L34–45）、`runtime/invoke.py`（L27）、`SKILL.md`（L53/99/216/242）、`references/contract.md`（L71–75/268/293） | 精确暴露机器可判定的失配字段，保留 Approval 完整重读与确定性校验门禁 | 提升 `stale_identity` 诊断精度；保留 `test_contract.py` 既有的 `adjacent upstream`、`second external`、`already completed` 契约措辞 | 无需改 schema/错误码 |
| `.trellis/spec/workflow/workflow-contract.md#ssot-boundary` 与 `#candidate-applicability-and-coverage` | 全局 workflow 只管路由/调用/边界，不复制 step-local 规则；同独立审查者可按可核验覆盖延续 | `retain` | `workflow.md`（L1118）、`workflow-contract.md`（L547、L561） | 与 `ADR-034` 及全局 SSOT 边界一致 | 消除局部措辞张力 | 同步 dogfood `.trellis/spec/workflow/workflow-contract.md` |

## 4. 模块、职责与设计取舍

### 4.1 `guru-task-plan-ready-router` 与六处关联文档对齐

**改动文件（canonical 源）**：
1. `trellis/workflows/guru-team/references/routing.md`（`#guru-task-plan-ready-router` L946–950 及 L1056–1059 阶段表）
2. `trellis/workflows/guru-team/workflow.md`（L425–426、L462、L484、L1118）
3. `trellis/presets/guru-team/spec/workflow/workflow-contract.md`（L547、L561）
4. `trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md`（L76）与 `references/authoring.md`（L121 及修订表 L99–101）
5. `trellis/skills/guru-team/packages/guru-approve-task-plan/SKILL.md`（L53、L99–106、L216–224、L242–247）与 `references/contract.md`（L71–78、L268–273、L291–306）

**精确客观分流条件（写入 `routing.md#guru-task-plan-ready-router` 作为唯一路由定义，其余文件引用而不复制细则）**：
当 Author 返回 `plan_ready` 时，`guru-task-plan-ready-router` 仅核对调用上下文已持有的客观标识：
- **直接投影至 `guru-approve-task-plan:delivery_revision_reentry`** 当且仅当同时满足：
  1. 本次 `plan_ready` 来自三种修订 profile 之一：`delivery_approval_revision`、`delivery_content_revision` 或 `delivery_delivery_plan_revision`（绝不包括初次 `delivery_solution_planning`）；
  2. 当前调用上下文已真实持有此前产出的合法 `final_plan` `baseline_current` 输出（不得从文件、phase 或 `candidate_assessment` 合成），其字段满足：`source_profile="delivery_task_impact_sync"`、`stage="planning"`、`planning_purpose="final_plan"`、`constitution_status="current"`，且 `task_locator`、`delivery_key`、`planning_root` 与当前 Delivery 精确一致，`promotion_state` 与 `impact_kind` 一致；
  3. 该输出的 `freshness_identity` 仍等于当前 `<planning_root>/design.md` 的原文字节 SHA256；
  4. 当 `impact_kind="architecture_impact"` 时，该输出附带的 `contribution_locator` 仍指向有效常规文件且 `contribution_identity` 仍等于其当前字节 SHA256。
- **投影至 Architecture `delivery_task_impact_sync(stage=planning, planning_purpose=final_plan)`**：上述任一条件不满足（包括初次 `delivery_solution_planning`、`design.md` 或适用 contribution 发生任何字节变化、或当前缺少匹配合法 `final_plan` 输出）时，均 fail closed 进入原 Architecture `final_plan`。

**关键兼容性注意**：`guru-approve-task-plan/tests/test_contract.py` L78–84 断言 `guru-approve-task-plan/SKILL.md` 与 `references/contract.md` 均包含 `adjacent upstream`、`second external`、`already completed`。修订上述两份文档时，保留“消费来自相邻上游调用或当前修订路径已核验沿用的合法 `final_plan` `baseline_current` 输出”语义，并确保原有契约短语完整保留且语义准确。

### 4.2 `guru-approve-task-plan` 精确 `stale_identity` 校验设计

**`runtime/check.py`**：将当前合并判断（L34–45）：
```python
    if (
        value["task_ref"] != rel(repo, task_dir)
        or value["delivery_key"] != key
        or value["planning_paths"] != paths
        or value["reviewed_content_sha256"] != file_set(repo, paths)
    ):
        raise CommandError("stale_identity", "artifact", "Rerun planning review from current files.", 3)
```
拆分为按固定顺序执行的四项独立校验（保留后续 `typed_exit` 校验不变）：
1. `value["task_ref"] != rel(repo, task_dir)` → `CommandError("stale_identity", "task_ref", "Rerun planning review for the exact current task_ref.", 3)`
2. `value["delivery_key"] != key` → `CommandError("stale_identity", "delivery_key", "Rerun planning review for the exact current delivery_key.", 3)`
3. `value["planning_paths"] != paths` → `CommandError("stale_identity", "planning_paths", "Rerun planning review against the current Delivery planning file set.", 3)`
4. `value["reviewed_content_sha256"] != file_set(repo, paths)` → `CommandError("stale_identity", "reviewed_content_sha256", "Reread the current Delivery planning files and rerun planning review.", 3)`

**`runtime/invoke.py`**：将当前合并判断（L27）：
```python
 if owner["planning_paths"]!=paths or owner["reviewed_content_sha256"]!=file_set(repo,paths):raise CommandError("stale_identity","planning_paths","Reread the current Delivery plan and refresh only affected owners.",3)
```
拆分为两项独立校验（保留 `owner_result` 与 `architecture_assessment` 校验不变）：
1. `owner["planning_paths"] != paths` → `CommandError("stale_identity", "planning_paths", "Rerun planning review against the current Delivery planning file set.", 3)`
2. `owner["reviewed_content_sha256"] != file_set(repo, paths)` → `CommandError("stale_identity", "reviewed_content_sha256", "Reread the current Delivery plan and refresh only affected owners.", 3)`

**设计取舍**：
- 备选方案：把四项失配汇总为数组或新增多错误结构。拒绝理由：违反既有 `CommandError(code, field_path, remediation, exit_status)` 单字段定位接口与 `errors/catalog.json` 合同，属于无消费者扩张。按稳定优先级（身份 `task_ref` → `delivery_key` → 路径集 `planning_paths` → 内容摘要 `reviewed_content_sha256`）报告首个失配项最简洁、清晰且完全向后兼容错误 schema。
- 备选方案：在 `runtime/invoke.py` 中新增 contribution 字节校验。拒绝理由：`guru-approve-task-plan` 的 `public-delivery-*-input-2.0.schema.json` 中 `architecture_assessment` 不包含 `contribution_locator`/`contribution_identity`（两者属于 `final_plan` 原始 stdout，在薄路由校验，不扩 public schema），保持最小充分边界且不破坏既有 schema。

### 4.3 `workflow.md` L1118 延续表述对齐

将 `trellis/workflows/guru-team/workflow.md` L1118：
`| Final Architecture is absent or stale after current Author content | Freshly invoke original Architecture final_plan 3.0 on the current design; its result goes directly to Approval. |`
更新为：
`| Final Architecture is absent or stale after current Author content | Invoke original Architecture final_plan 3.0 on the current design under guru-maintain-architecture-baseline's existing independent continuation and coverage reuse contract; its result goes directly to Approval. |`
不复制 step-local 审查者选择或覆盖复用细则。

## 5. 接口与数据

- **Public Schema / DTO**：无新增、删除或修改的 public schema、typed exit 或持久化字段。`plan_ready` public output schema（`public-plan-ready-output-2.0.schema.json`）与 `guru-approve-task-plan` 全部 input/output schemas 保持原样。
- **Workflow 路由接口**：`guru-author-task-plan`（`plan_ready`）→ `guru-task-plan-ready-router` →
  - 满足修订路径四项客观条件：直接投影既有 `final_plan` 输出至 `guru-approve-task-plan:delivery_revision_reentry`；
  - 其余情形：投影至 `guru-maintain-architecture-baseline:delivery_task_impact_sync(stage=planning, planning_purpose=final_plan)` → `guru-approve-task-plan`。
- **`stale_identity` 错误输出合同（`errors/catalog.json` 不变，`code="stale_identity"`, `exit_status=3`, `locator="field_path"`）**：
  - `check.py`：`field_path ∈ {"task_ref", "delivery_key", "planning_paths", "reviewed_content_sha256", "typed_exit"}`；
  - `invoke.py`：`field_path ∈ {"owner_result", "architecture_assessment", "planning_paths", "reviewed_content_sha256"}`。

## 6. 状态、顺序、正常与失败流程

1. **规划修订薄路由顺序**：
   - Author 完成修订语义判断 → 若触及需求/设计/机制/贡献返回 `requirements_ready`（回 `candidate_assessment`）；仅纯执行或无语义变化等效修订返回 `plan_ready`。
   - `guru-task-plan-ready-router` 按序核对：（a）来源是否为三种修订 profile 之一 →（b）是否持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出 →（c）`freshness_identity` 是否等于当前 `design.md` 字节 SHA256 →（d）若 `impact_kind=architecture_impact`，`contribution_locator`/`contribution_identity` 是否与当前文件一致。
   - 全部通过 → 投影至 `guru-approve-task-plan:delivery_revision_reentry`；任一不通过 → 投影至 Architecture `final_plan`。
2. **`check.py` 校验顺序**：读取并按 schema 校验检查点 → 按序比对 `task_ref` → `delivery_key` → `planning_paths` → `reviewed_content_sha256` → 可选 `require_exit`（`typed_exit`）。任一失配立即返回退出码 `3` 与精确 `field_path`。
3. **`invoke.py` 校验顺序**：加载并按 schema 校验 `public_input` 与 `owner_result` → 比对 `owner_result`（`task_ref`/`mode`/`delivery_key`）→ 比对 `architecture_assessment`（`design.md` 字节 SHA256）→ 比对 `planning_paths` → 比对 `reviewed_content_sha256` → 产出 typed exit 并退休 checkpoint。任一失配保留 checkpoint 供同 owner 修复并返回退出码 `3` 与精确 `field_path`。

## 7. 恢复、兼容、迁移与集成

- **恢复边界**：`check.py` 与 `invoke.py` 失配时均保留私有 checkpoint 且不改公共 Task/Delivery 状态，原 owner 根据精确 `field_path` 修复后重跑即可；没有引入新的持久化状态或恢复协议。
- **兼容与无迁移理由**：本批不改变任何 JSON schema、checkpoint 格式、CLI 参数或公共 DTO，因此无需数据迁移脚本或兼容层；现有测试仅检查 `code == "stale_identity"`（`test_contract.py` L611–612），细化 `field_path` 完全兼容且增强可观测性。
- **受管投影同步**：改动 canonical 源后，通过本仓原工具同步职责方（`guru-upgrade-tools` / `apply.sh` 视当前 checkout 适用边界，本 worktree 已有活动 Task，按 AGENTS.md §7 核对适用入口，使用 `guru-upgrade-tools` 保留 Task/session 状态完成受管副本与四平台投影同步），并运行 `check-dogfood-overlay-drift.sh` 验证零漂移。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`，每项测试直接验证真实行为与故障检出，不做无消费的自证锁定：

| 验证 ID | 对应 AC / 场景 | 测试层与入口 | 输入与动作 | 预期观察与独立断言 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-1 | D1-AC-1 / D1-SC-1、D1-SC-2 | `guru-approve-task-plan/tests/test_contract.py` 自动化单元测试 | 场景 A：构造 `delivery_revision_reentry` 输入，沿用原 `final_plan` 的 `architecture_assessment`，仅修改 `implement.md`（`design.md` 不变），重新 `record` 后执行 `check` + `invoke`；场景 B：修改 `design.md` 后沿用旧 `final_plan` 输出调用 `invoke` | 场景 A：`check` 与 `invoke` 均退出 `0`，产出新的 `planning_result_id`（与修订前不同）并退休 checkpoint；场景 B：`invoke` 退出 `3`，`code="stale_identity"`、`field_path="architecture_assessment"` 且保留 checkpoint | 确定性脚本与接口行为证明；六份合同文档一致性通过逐文件审核与定向契约检查核对 |
| VAL-2 | D1-AC-2 / D1-SC-3、D1-SC-4 | `guru-approve-task-plan/tests/test_contract.py` 自动化单元测试 | 分别篡改测试夹具中 checkpoint 的 `task_ref`、`delivery_key`、`planning_paths`、或修改规划文件内容使 `reviewed_content_sha256` 失配，触发 `check.py` 四类失配；分别在 `invoke.py` 触发 `planning_paths` 与 `reviewed_content_sha256` 失配 | 六种失配均返回退出码 `3`、`code="stale_identity"`，且 `field_path` 分别精确等于 `task_ref`、`delivery_key`、`planning_paths`、`reviewed_content_sha256`（`check.py`）与 `planning_paths`、`reviewed_content_sha256`（`invoke.py`），每项含非空明确 `remediation` | 确定性单元测试证明（属于测试夹具内正常边界构造，不引入生产防篡改机制） |
| VAL-3 | D1-AC-1、D1-AC-3 / D1-SC-5 | 定向合同与包回归测试 | 运行 `guru-approve-task-plan`、`guru-author-task-plan` 与 `trellis/skills/guru-team/runtime/tests/` 全部测试；核对 `workflow.md`（canonical 与 dogfood）与六份合同文档 | 全部测试通过；`workflow.md` 已移除 `Freshly` 且未复制 step-local 细则；`routing.md` / `workflow.md` / `workflow-contract.md` / Author / Approval 合同一致 | 源码与受影响包定向回归 |
| VAL-4 | D1-AC-4 / REQ-5 | 受管同步与漂移验证 | 同步 dogfood 与声明平台投影后执行 `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh` 及 `bash .trellis/guru-team/scripts/bash/check-skill-packages.sh --root . --mode installed`（如适用） | 漂移检查与受管包校验均退出 `0` | 定向分发验证；明确未覆盖完整多平台 Throwaway 安装/升级/发布矩阵（本 Issue 非矩阵单） |

## 9. Canonical 引用、本轮差额与实际未决项

- **Architecture 权威与任务隔离贡献**：命中 `docs/architecture/01-current/system.md`（`ARCH-CUR-058`）与 `docs/architecture/06-governance/change-contract.md`（`Current Planning boundary`）。已落位任务隔离贡献 `docs/architecture/contributions/964-plan-revision-stale-identity.md`（`proposed`），在实施完成并工程自检后由原 `guru-maintain-architecture-baseline:delivery_promotion(stage=final_integration)` 窄更新并读回，经 TaskCommit 与提交后独立 Review 成为 `reviewed_promoted`。
- **RDT 权威与本轮差额（`delta_first`）**：命中 `docs/requirements/current/task-delivery-lifecycle.md`（L38、L245）、`docs/design/current/task-delivery-lifecycle.md`（L217 `D850-03`）与 `docs/test/current/task-delivery-lifecycle.md`；计划于实现与测试完成后、TaskCommit 前由原 `guru-maintain-requirements-design-test-ssot` 窄同步修订路径 `plan_ready` 复用既有合法 `final_plan` 与精确 `stale_identity` 诊断规则及验证条目，并读回确认。
- **实际未决项**：无。
