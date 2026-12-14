# Delivery D1：收敛标准续跑调用方的重复解析与同会话合同重复加载 设计

## 1. 设计目标、需求承接与内容基线

- **需求承接**：本设计全量承接 Delivery D1 `prd.md` 中的 B1–B5、SC-01–SC-05、AC-01–AC-03 以及 Task 根 `prd.md` 的 REQ-01–REQ-05。
- **固定内容基线（按 `authoring.md#fixed-delivery-range`）**：
  - Development baseline `B`：`d239bc2094e668d577930b30a72ba64fbe3942f1`（来源：`guru-sync-base:baseline_ready` 选定的 `main` 分支固定提交，亦为 `feat/944-continuation-caller-convergence` 创建起点）。
  - Planning 观察点 `H0`：`d239bc2094e668d577930b30a72ba64fbe3942f1`（尚未产生实现提交，区别于最终实现提交 `H`）。
  - PR 集成目标：`castbox/guru-trellis` 的 `main` 分支（与内容范围 `B..H` 区分）。
- **Architecture 权威与候选评估结论**：
  - Architecture Baseline：`guru-trellis-architecture`（`docs/architecture/README.md`、`00-foundation/design-constitution.md`、`03-domains/workflow-context.md`、`01-current/system.md`、`06-governance/`）。
  - Design Constitution：`guru-trellis-design-constitution-v1`（`current`）。
  - 独立 `candidate_assessment` 结论（独立评审子代理 `06531995-cb10-4cdf-9607-facdb3630f43` 第 3 轮复审）：`baseline_current`，`impact_kind=no_architecture_impact`，无需 Architecture contribution 或 ADR；已确认采纳全部前置精确性建议与修订要求（受管同步唯一经 `guru-upgrade-tools` 单写者；`no_current_task` 缺失 `task_ref` 先经 `guru-ensure-task-checkout` 再查 `continue_session` 三元组；`binding_required` 按需补齐 Ensure + Identity；`mode=explicit` 需显式 DeliveryKey 时同步校验目标 Delivery 记录、profile 与阶段）。

## 2. 当前系统、边界与目标差额

- **前序状态**：尚无前序 Delivery（全量 D1）。
- **现状与目标差额**：

| 表面 / 文件 | 当前状态（`main@d239bc209`） | 目标状态（D1 交付后） | 不改边界 |
| --- | --- | --- | --- |
| `trellis/workflows/guru-team/workflow.md`（9 个活动态 `[workflow-state:*]`） | 9 个块全部无条件写为 `Load the sole continuation; resolve the exact public Task/Delivery and original owner.` | 8 个常规活动态区分“同会话 Task/Delivery/phase 未变直接复用”与“首次/变化/丢失加载 sole continuation”；`task_error` 明确加载 sole continuation 交原 owner 诊断，仅同一错误上下文未变时复用已核实诊断；均保留 `Load the sole continuation` 与 `Phase or artifact presence is not a semantic pass.` | 不修改 `[workflow-state:no_task]`；不修改上游 `inject-workflow-state.py` |
| `trellis/workflows/guru-team/workflow.md`（`Phase Index`、`[trellis-continuation]`、`Caller entry details`） | `companion-scripts.md#reading-required-contracts-in-full` 已写复用，但紧随其后的 `clear-technical-writing.md` 仍偏无条件加载，未在续接入口呼应同会话共享合同（含 `review-sufficiency.md`）跨轮次与同会话切换 Skill 复用 | 明确呼应唯一共享读取规则：同会话内已完整持有未压缩的当前共享合同正文时直接复用（含同会话切换 Skill），首次、压缩/丢失/截断或新开/子会话（无完整原生注入）时完整重读；严格保持 `companion-scripts.md#reading-required-contracts-in-full` 先于 `clear-technical-writing.md` | 不复制第二套读取规则到各 Skill；不批量改动 41 个 `SKILL.md` 顶部段落 |
| `trellis/skills/guru-team/packages/guru-bind-task-session/SKILL.md`（L63-69）与 `trellis/skills/guru-team/packages/guru-establish-task-branch-binding/references/task-carrier-recovery.md`（§6） | 绑定/恢复后指示依次执行 `task.py current --json`、`delivery.py current --json`、`get_context.py --mode continuation` | 统一收敛为 `bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .`（需门禁适用性时辅以 `--delivery-record -`）；仅当当前会话尚未持有 `[trellis-continuation]` 正文时按需执行 `python3 .trellis/scripts/get_context.py --mode continuation` | 不修改 `guru-publish-task-delivery` 中的 Publication 冲突恢复读回；不改动两个 Skill 的 `interface.json` 或 runtime |
| `trellis/workflows/guru-team/workflow.md`（`Explicit receiving-session continuation`） | 派发说明未要求传入 `task_ref`；接收流程无条件先调用 `guru-establish-task-identity` 和 `guru-ensure-task-checkout`，再调用 `read-continuation-context.sh --root .` | 派发说明在 `task_ref` 已知时一并传递给接收调用方；接收流程先调用 `read-continuation-context.sh --root .`，当返回 `no_current_task` 且接收方尚未持有 `task_ref` 时，先调用 `guru-ensure-task-checkout`（仅需 `task_id` 与 `lifecycle_generation`，若返回 `binding_required`/`checkout_required`/`invalid_task_state` 则按原出口交原 Branch/carrier-recovery/checkout/identity owner；若返回 `checkout_resolved` 则取得已校验 `task_ref` 与 `checkout_path`），随后以 `--root <checkout_path>`（或当前 root）和 `continue_session` 显式 Task 三元组（`task_id`、`lifecycle_generation`、`task_ref`，不带 `delivery_id`）查询，再按实际缺口单步进入原 owner：已匹配复用；仅缺 Delivery 选择复用已校验 `task_ref` 与 `--root <checkout_path>` 直进 `delivery_selection`；`binding_required` 按是否已执行 Ensure 补齐 Ensure（C4/载体缺失则走 `task-carrier-recovery`）+ Identity（`--root <checkout_path>`）前置再进 Bind；`mode=explicit` 需显式 DeliveryKey 时同时通过 `--delivery-record -` 或 `inspect_task`（含 `delivery_id`）校验目标 Delivery 的记录、profile 与阶段 | 保留独立 Architecture `final_plan` 只读例外、冲突/终态/错误原 owner 停点；不新增 `read-continuation-context.sh` 参数或状态 |
| 受管安装与测试 | dogfood / 声明平台投影 / `extension.json` 对应旧正文；既有测试未断言新面包屑复用提示与接收会话直进路径 | 通过受管同步单写者 `guru-upgrade-tools`（`install` + `local_candidate`，保留全部 Task/session，如实记录 `unverified=[formal_fork_source_lock]`）同步 `.trellis/workflow.md`、`.trellis/guru-team/skills/packages/**`、`.agents/skills/`、`.agent/skills/`、`.claude/skills/`、`.cursor/skills/` 与 `.trellis/guru-team/extension.json`；更新/补充定向测试覆盖面包屑与 `#899` 调用方收敛 | 不手改 `extension.json` 或手写复制脚本；不跑完整多平台 Throwaway/升级/Release 矩阵；不引入任何缓存/台账/锁/预算守卫 |

## 3. 来源设计处置（唯一）

| 来源 locator / 条款 | 原承诺 | 处置 | 具体正文落点 | 理由 | 影响 | 上游处置 |
| --- | --- | --- | --- | --- | --- | --- |
| Issue #944 `## 目标与职责归属`（共享规范独占读取规则，不向各 Skill 批量复制） | 单一读取规则源在 `clear-technical-writing.md` / `review-sufficiency.md` / `companion-scripts.md#reading-required-contracts-in-full`；不批量向全部 Skill 复制复用条款 | `retain` | `workflow.md`（`Phase Index`、`[trellis-continuation]`、`Caller entry details`）与本设计 §4 | 已核查全部 41 个 `SKILL.md`；在全局续接入口统一呼应共享规则后无需批量修改无关 `SKILL.md` | 避免 40 个无关包与 4 平台投影 churn，保持 `ARCH-CUR-068` 单一正文边界 | 无偏离 |
| Issue #944 `## 行为要求` 1（9 个活动态 `[workflow-state:*]` 区分无变化与变化） | 区分同会话无变化续跑与首次/变化/丢失刷新；不改上游 hook | `retain` | `trellis/workflows/guru-team/workflow.md` L346-389 | 8 个常规活动态明确无变化直接复用 + 变化/丢失加载；`task_error` 明确加载诊断并仅在同一错误上下文未变时复用已核实诊断 | 保持 `Load the sole continuation`（兼容 `test_active_task_continuation_integration.py`）与非门禁通过语义 | 无偏离 |
| Issue #944 `## 行为要求` 2（Bind / carrier-recovery 统一收敛到 `#899`） | 替换旧 `task.py current --json` + `delivery.py current --json` 为 `read-continuation-context.sh`（按需 `--delivery-record -`）；`get_context.py --mode continuation` 仅在上下文未持有时按需加载 | `retain` | `guru-bind-task-session/SKILL.md` L63-69、`guru-establish-task-branch-binding/references/task-carrier-recovery.md` §6 | `test_read_continuation_context.py` 已证实 `--delivery-record -` 与 `delivery.py current --json` 返回等价 `key/delivery/gate_applicability` | 消除旧双命令拼接；保留无空 Delivery 与历史缺口语义 | 无偏离 |
| Issue #944 `## 行为要求` 2（`Explicit receiving-session continuation` 先读 `#899` 再按缺口单步恢复） | 先调用 `read-continuation-context.sh --root .`，已匹配复用，仅缺 Delivery 选择直进 `delivery_selection`，`binding_required` 与诊断保留原前置 | `retain` | `trellis/workflows/guru-team/workflow.md` `### Explicit receiving-session continuation` | `continuation.py` 源码证实有效绑定时已校验 C4/checkout/Identity，而 `binding_required` 在 L165 提前返回未校验 checkout/Identity | 精准衔接 `#899` 与 `#912`/`task-carrier-recovery`，且直进 `delivery_selection` 显式使用 `--root <verified-checkout_path>` | 无偏离 |
| Issue #944 `## 行为要求` 3（跨负责人新会话独立读取底线） | 新会话与子代理不假设继承父会话文本，无完整原生注入时自行完整读取；跨负责人复用既有结论与工程事实沿用 `#929` | `retain` | `workflow.md` `Phase Index`、`[trellis-continuation]`、`Explicit receiving-session continuation` | 隔离同会话复用与跨会话独立读取，避免削弱独立审查质量 | 保持新会话/子代理独立读取与 `#929` 适用性复用 | 无偏离 |
| Issue #944 `## 边界与明确不引入的设计` | 不引入锁、幂等重放、已读台账、缓存平台、预算守卫、日志分析脚本、阈值或自动重试 | `retain` | 全部改动仅限 Markdown 合同、同步投影、清单摘要、定向测试与 RDT 文档 | 保持诚实协作下的最小清晰实现 | 零 runtime 复杂度增加 | 无偏离 |
| `.trellis/spec/workflow/companion-scripts.md#reading-required-contracts-in-full` 与 `test_clear_technical_writing.py` | `Phase Index`、`[trellis-continuation]`、`Caller entry details` 中短读法导航必须出现在 `clear-technical-writing.md` 之前 | `retain` | `workflow.md` 对应三节 | 保持既有静态分布与导航顺序回归测试兼容 | `test_clear_technical_writing.py` 无回归 | 无偏离 |

## 4. 模块、职责与设计取舍

1. **全局 workflow（`trellis/workflows/guru-team/workflow.md`）**：
   - 独占 `[workflow-state:*]` 简短提醒、`[trellis-continuation]` 续接编排与 `Explicit receiving-session continuation` 跨步骤调用顺序。
   - **设计取舍**：
     - **取舍 A（各 `SKILL.md` 是否改动）**：对比“批量给 41 个 `SKILL.md` 添加同会话复用说明”与“仅在全局 `workflow.md` 入口提示呼应唯一共享读取规则（并涵盖同会话切换 Skill）”。选择后者：一方面符合 Issue #944 职责表与 `ARCH-CUR-068` 单一正文边界，避免在 41 个包重复维护同一规则；另一方面 `clear-technical-writing.md` 与 `companion-scripts.md#reading-required-contracts-in-full` 本身已定义同会话复用，AI 在同会话首次读取后即已持有该规则，`workflow.md` 入口对齐即可消除重复重读诱因。
     - **取舍 B（`[workflow-state:task_error]` 措辞）**：将 `task_error` 与 8 个常规活动态区分，确保错误态优先进入诊断且不把未修复错误当作“无变化直接略过”。
2. **受影响 step-local Skill（`guru-bind-task-session/SKILL.md`、`guru-establish-task-branch-binding/references/task-carrier-recovery.md`）**：
   - 在各自步骤末尾统一调用 `bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .`（需门禁适用性时辅以 `--delivery-record -`），并在当前会话尚未持有 `[trellis-continuation]` 正文时按需执行 `python3 .trellis/scripts/get_context.py --mode continuation`。
   - **说明**：`task-carrier-recovery.md` 第 6 节所在 checkout 已是已解析的目标 checkout（`From the resolved checkout`），`--root .` 直接定位当前已解析 checkout；若调用方在其他目录执行，传入 `--root <verified-checkout>`。
3. **现有只读脚本（`read-continuation-context.sh` / `continuation.py`）**：
   - 完全保持只读与既有公开 I/O 合同不变，不新增参数、状态或脚本级冗余判断。
4. **受管同步与投影（单写者 `guru-upgrade-tools`）**：
   - 严格遵循 `AGENTS.md` §7、`ARCH-DOM-005`、`ARCH-DOM-047` 与 `guru-upgrade-tools/references/contract.md`：普通 `apply.sh` 因 `.trellis/tasks/archive/` 历史归档受 current-only 门禁阻塞，不得手写复制脚本或手工改写 `.trellis/guru-team/extension.json`。
   - 改由受管工具维护单写者 `guru-upgrade-tools`（从本工作树 canonical 源加载，执行 `preview.sh` → `prepare.sh` → `invoke.sh`，选用 `install` + `local_candidate` 并指向本地已构建的 `@mindfoldhq/trellis@0.7.0-castbox.6` 维护包，保留全部 Task/session 状态，如实记录 `unverified=[formal_fork_source_lock]`）统一生成 dogfood、4 平台投影与 `.trellis/guru-team/extension.json`，随后通过 `check-skill-packages.sh --mode source/installed`、`check-upstream-ownership.sh` 与 `check-dogfood-overlay-drift.sh` 验证全量一致且零漂移。
5. **Architecture 影响与 RDT 维护**：
   - Architecture：`no_architecture_impact`，不写 Architecture contribution 或 ADR。
   - RDT：在 Phase 2 本地提交前通过 `guru-maintain-requirements-design-test-ssot`（`delta_first`）向 `docs/{requirements,design,test}/current/task-delivery-lifecycle.md` 整合 `R944`、`D944`、`T944`（及对应 `docs/requirements-design-test-contributions/944-continuation-caller-convergence/traceability.md` 如有需要或直接记录来源）。

## 5. 接口与数据

本批不新增或修改任何 public API、Skill Interface、JSON Schema、CLI 参数、环境变量或持久化数据格式。既有公开调用链承接关系如下：

- **普通续跑入口**：`inject-workflow-state.py`（上游只读注入 `[workflow-state:*]`）→ 当前 AI 判定同会话未变直接沿用，或首次/变化/丢失加载 `[trellis-continuation]` → `bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .`（同会话复用传 `previous`，精确记录查 `--delivery-record -`）→ 原阶段 owner。
- **绑定 / 载体恢复后续接入口**：`guru-bind-task-session` 成功出口 / `task-carrier-recovery` 第 5 步完成 → `bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .`（按需 `--delivery-record -`）→ 仅上下文缺 `[trellis-continuation]` 时执行 `python3 .trellis/scripts/get_context.py --mode continuation` → 原阶段 owner。
- **显式接收会话入口**：派发方在 `task_ref` 已知时随 `TaskId/generation` 与 registered checkout 一并传递给接收调用方。接收调用方先执行 `bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .`；若返回 `no_current_task` 且当前尚未持有 `task_ref`，先调用 `guru-ensure-task-checkout`（`delivery_active_task`，仅需 `task_id` 与 `lifecycle_generation`）：若返回 `binding_required`、`checkout_required` 或 `invalid_task_state`，按原出口交原 Branch（含 `task-carrier-recovery`）/ checkout / identity owner；若返回 `checkout_resolved`，取得已校验的 `task_ref` 与 `checkout_path`。随后以 `--root <verified-checkout>`（已持有 `task_ref` 时用当前 root）和 `{"schema_version":"1.0","intent":"continue_session","task":{"task_id":...,"lifecycle_generation":...,"task_ref":...}}`（不含 `delivery_id`）执行第二次只读查询，按单步分支表分派：
  - `current`（匹配）→ 直接复用 `task` 与 `delivery`，进入接收 Skill（需记录/门禁适用性时查 `--delivery-record -`）；
  - `no_current_delivery`（同 Task/代际，且目标需非终态 Delivery）→ 直接以已校验 `task.task_ref` 与 `--root <task.checkout_path>` 调用 `guru-create-delivery:delivery_selection`，随后重读 `read-continuation-context.sh`；
  - `binding_required` → 若前一步尚未执行 `guru-ensure-task-checkout`（`task_ref` 由派发方直接传入），先执行 `guru-ensure-task-checkout` 确认唯一注册 checkout（C4 或载体缺失时走 `task-carrier-recovery`），再以 `--root <checkout_path>` 执行 `guru-establish-task-identity`；若前一步已获 `checkout_resolved`，复用该已校验 `checkout_path` 与 `task_ref` 补执行 `guru-establish-task-identity`（`--root <checkout_path>`）；随后调用 `guru-bind-task-session:delivery_rebind_missing_session` 并重读 `read-continuation-context.sh`（若仍 `no_current_delivery` 且需 Delivery 选择再进 `delivery_selection`）；
  - `mode=explicit`（无 context key）→ 消费已校验的显式投影且不写会话；当接收步骤需要显式 `DeliveryKey` 时，同时通过 `--delivery-record -` 或 `inspect_task`（传入显式 `delivery_id`）校验目标 Delivery 的记录、profile 与阶段；
  - `error` / 不同 Task / 不同 Delivery / `terminal_delivery` → 保留首错与原 owner 停点。

## 6. 状态、顺序、正常与失败流程

本批不引入新状态机；执行顺序如下：

```mermaid
flowchart TD
    A["Explicit receiving-session entry"] --> B["Run read-continuation-context.sh --root ."]
    B -->|"current matching Task/gen/Delivery"| C["Reuse verified task/delivery directly (no Identity/Ensure/Bind/Selection)"]
    B -->|"no_current_delivery matching Task/gen + explicit nonterminal DeliveryKey"| D["Invoke guru-create-delivery:delivery_selection with --root verified checkout_path, then reread"]
    B -->|"no_current_task"| E0{"task_ref already held?"}
    E0 -->|"No"| E1["Invoke guru-ensure-task-checkout (task_id + lifecycle_generation)"]
    E1 -->|"binding_required / checkout_required / invalid_task_state"| H
    E1 -->|"checkout_resolved (task_ref + checkout_path)"| E["Rerun read-continuation-context.sh with continue_session explicit Task triple (no delivery_id)"]
    E0 -->|"Yes"| E
    E -->|"binding_required"| F["Ensure checkout if not yet run (or task-carrier-recovery if C4/carrier missing) -> Identity (--root checkout_path) -> Bind rebind -> reread"]
    E -->|"mode=explicit (no context key)"| G["Use verified explicit-task projection without session write (plus --delivery-record or inspect_task if DeliveryKey required)"]
    B -->|"different Task/key, terminal_delivery, or error"| H["Stop at original owner; never overwrite or treat error as no_current_task"]
    E -->|"error / identity or checkout diagnostic"| H
```

异常与失败路径：
- `read-continuation-context.sh` 返回 `error`（含 `diagnostic.owner` 为 `guru-establish-task-identity`、`guru-establish-task-branch-binding`、`guru-ensure-task-checkout`、`guru-maintain-legacy-task` 或 `guru-upgrade-tools`）：原样保留首错与 `diagnostic.owner` 停点，不归类为 `no_current_task`，不跨过必要前置。
- `clear-technical-writing.md` 或 `review-sufficiency.md` 在当前上下文中丢失、截断、被压缩或处于新开/子代理会话且无完整原生注入：必须重新完整读取安装路径；文件缺失时报告具体路径并暂停依赖该规范的实质正文。

## 7. 恢复、兼容、迁移与集成

- **重试与恢复**：`read-continuation-context.sh` 保持纯只读无副作用，任意重试安全；Bind/Selection/carrier-recovery 的既有输出丢失恢复路径保持不变。
- **已发布 consumer 兼容**：
  - 保留 `Load the sole continuation` 字面，兼容 `test_active_task_continuation_integration.py`；
  - 保留 `companion-scripts.md#reading-required-contracts-in-full` 在 `clear-technical-writing.md` 之前的顺序，兼容 `test_clear_technical_writing.py`；
  - 保留 `#912` 的 `binding_required` 前置与独立 Architecture `final_plan` 只读例外，兼容 `test_receiving_session.py`。
- **迁移说明**：无 Task schema、Delivery API、Skill Interface 或持久化格式变化，不需数据迁移或新建 `MIGRATION-*.md`；已有项目按常规 `guru-upgrade-tools` 成套更新即可采用新 Markdown 合同。
- **前后 Delivery 集成**：本批为全量 D1，无跨 Delivery 接口拆分。

## 8. 验证设计

遵循 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`，优先复用已有真实入口测试，仅针对新增/收敛行为补足具备独立缺陷检出价值的定向断言：

| 验证 ID | 对应要求 / AC | 测试层 | 入口与输入 | 预期观察 | 证据边界 |
| --- | --- | --- | --- | --- | --- |
| VAL-01 | REQ-01、REQ-02 / AC-01 | 集成测试（真实上游 `inject-workflow-state.py` 与 `get_context.py`） | `trellis/skills/guru-team/tests/test_active_task_continuation_integration.py`（补充断言：活动态注入包含同会话无变化复用提示与 `Load the sole continuation`；`[trellis-continuation]` 包含同会话完整共享合同复用与丢失/新会话重读提示；`task_error` 指向诊断） | 原有用例与新增行为断言全通过 | 证明原生 hook/extractor 输出文本与合同结构，不替代真实多轮宿主统计 |
| VAL-02 | REQ-02 / AC-01、AC-03 | 安装分发与合同引用测试 | `trellis/presets/guru-team/scripts/python/test_clear_technical_writing.py`（在隔离临时仓安装全平台投影并校验 `Phase Index`、`[trellis-continuation]`、`Caller entry details`、`AGENTS.md` 与所有活跃 `SKILL.md`） | 短读法位于 `clear-technical-writing.md` 之前，41 个活跃 Skill 引用均解析有效，重复 reapply 零 sidecar | 证明分发与引用顺序，不替代真实 Agent 行为 |
| VAL-03 | REQ-03、REQ-04 / AC-02 | 真实 Git 工作树与已安装 Delivery API 测试 | `trellis/skills/guru-team/tests/test_read_continuation_context.py` + `trellis/skills/guru-team/packages/guru-author-task-plan/tests/test_receiving_session.py` + `guru-bind-task-session/tests/` + `guru-establish-task-branch-binding/tests/`（补充定向验证：在已绑定 `no_current_delivery` 下，`read-continuation-context.sh` 返回的 `task_ref`/`checkout_path` 可直接驱动 `guru-create-delivery:delivery_selection` 选中同一 Delivery，随后 `read-continuation-context.sh` 返回 `current` 且与 `--delivery-record -` 一致，全程无需 Identity/Ensure/Bind；`binding_required` 仍需完整 Bind 前置；同时校验 Bind `SKILL.md` 与 `task-carrier-recovery.md` 不再包含旧 `task.py current --json` / `delivery.py current --json` 拼接） | 全部用例通过，且不破坏 `#912` 既有接收会话测试与 carrier recovery 合同测试 | 证明 `#899` + `#912` 实际组件链与调用方合同衔接，不扩展为全链多代理审查流水线 |
| VAL-04 | REQ-05 / AC-03 | 仓库包、所有权与漂移校验 | `check-skill-packages.sh --json --mode source`、`check-skill-packages.sh --json --mode installed`、`check-upstream-ownership.sh --repo . --json`、`check-dogfood-overlay-drift.sh`、`git diff --check` | 全部 `status: passed/ok`，`errors: []`，canonical/dogfood/4 平台投影字节一致，无 `.new`/`.bak` | 定向分发门禁；明确不执行完整多平台 Throwaway installer、升级或 Release 矩阵 |

停止条件：VAL-01 至 VAL-04 全部通过且无未解释失败或新增缺口即可进入本地提交与独立 committed Branch Review；不追加固定次数回归或无关全仓矩阵。

## 9. Canonical 引用、本轮差额与实际未决项

- **命中的 Canonical RDT 引用**：
  - `docs/requirements/current/task-delivery-lifecycle.md`（`## R899`、`## R912`、`## R929`）→ 差额：本地提交前经 `guru-maintain-requirements-design-test-ssot`（`delta_first`）新增 `## R944`。
  - `docs/design/current/task-delivery-lifecycle.md`（`## D899`、`## D912`、`## D929`）→ 差额：同次整合新增 `## D944`。
  - `docs/test/current/task-delivery-lifecycle.md`（`## T899`、`## T912`、`## T929`）→ 差额：同次整合新增 `## T944`。
- **命中的 Architecture Baseline 引用**：
  - `docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/03-domains/workflow-context.md`（`ARCH-CONTEXT-001`、`#899`/`#912`）、`docs/architecture/01-current/system.md`（`ARCH-CUR-068`）→ 无规范性差额（`no_architecture_impact`），不创建 Architecture contribution 或 ADR。
- **实际未决项**：无阻塞未决项。
