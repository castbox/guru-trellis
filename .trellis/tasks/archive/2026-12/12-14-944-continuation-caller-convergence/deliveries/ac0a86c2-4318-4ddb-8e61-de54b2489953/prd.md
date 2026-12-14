# Delivery D1：收敛标准续跑调用方的重复解析与同会话合同重复加载 需求

## 1. 整体来源与术语

- 公共 `accepted_scope`：`.trellis/tasks/12-14-944-continuation-caller-convergence/prd.md`（由 `guru-clarify-requirements:task_scope_requirements_acceptance` 发布）。
- 本批 `DeliveryKey`：`{"task_id":"944-continuation-caller-convergence","lifecycle_generation":0,"delivery_id":"ac0a86c2-4318-4ddb-8e61-de54b2489953"}`，`planning_root`：`deliveries/ac0a86c2-4318-4ddb-8e61-de54b2489953`。

| 标识 | 可解析 locator | 章节 / 条款 | 角色 | 本批用途 |
| --- | --- | --- | --- | --- |
| D1-SRC-01 | `https://github.com/castbox/guru-trellis/issues/944` | 全部章节 | 要求（Direct Source） | 定义本批全部行为、权责边界、验收与排除项 |
| D1-SRC-02 | `.trellis/tasks/12-14-944-continuation-caller-convergence/prd.md` | §1–§8 | 整体 accepted scope | 映射整体 REQ-01..05、SC-01..05 与 AC-01..03 |
| D1-SRC-03 | `trellis/workflows/guru-team/workflow.md` | `## Phase Index`（`[workflow-state:*]`）、`## Guru Continuation`（`[trellis-continuation]`）、`### Caller entry details`、`### Explicit receiving-session continuation` | 现状与设计约束 | 定位 9 个活动态面包屑、入口必读提示及显式接收会话调用顺序 |
| D1-SRC-04 | `trellis/skills/guru-team/packages/guru-bind-task-session/SKILL.md` | L63-L69 | 现状 | 定位绑定成功后仍指示旧三命令拼接的缺口 |
| D1-SRC-05 | `trellis/skills/guru-team/packages/guru-establish-task-branch-binding/references/task-carrier-recovery.md` | `## 6. Read the real continuation and report each result`（L169-L186） | 现状 | 定位载体恢复后仍指示旧三命令拼接的缺口 |
| D1-SRC-06 | `.trellis/guru-team/runtime/delivery_projection/continuation.py` | `read_continuation`（L140-L253）、`read_exact_delivery`（L82-L98） | 现状 / 兼容边界 | 实证确认 `#899` 只读入口在 `current`、`no_current_delivery`、`binding_required` 与 `mode=explicit` 下实际执行的校验集合 |
| D1-SRC-07 | `.trellis/spec/workflow/clear-technical-writing.md` | `## 加载与现有职责` | 约定设计（唯一读取规则源） | 约束同会话完整正文复用、压缩/丢失重读及子 Agent 独立读取 |
| D1-SRC-08 | `.trellis/spec/workflow/companion-scripts.md` | `## Reading Required Contracts In Full` | 约定设计（唯一读取规则源） | 约束长正文读取与上下文复用边界，及在 `clear-technical-writing.md` 之前的导航顺序 |
| D1-SRC-09 | `trellis/presets/guru-team/scripts/python/test_clear_technical_writing.py`、`trellis/skills/guru-team/tests/test_active_task_continuation_integration.py`、`trellis/skills/guru-team/tests/test_read_continuation_context.py`、`trellis/skills/guru-team/packages/guru-author-task-plan/tests/test_receiving_session.py` | 既有合同与集成测试 | 现状 / 回归约束 | 核实既有测试对导航顺序、面包屑文本及 `#899`/`#912` 接收会话前提的断言 |

术语沿用 Task 根 `prd.md` §1（同会话当前执行者、绑定恢复与显式接收会话调用方、跨负责人接手）。

## 2. 整体与本批目标、非目标

- **本批独立交付目标**：以单个全量 Delivery D1 一次性完成 Issue #944 的全部三处调用方衔接收敛（REQ-01 至 REQ-05）：
  1. 在 `trellis/workflows/guru-team/workflow.md` 中为 9 个活动态 `[workflow-state:*]` 块补齐“同会话状态未变直接沿用 vs 首次/变化/丢失加载唯一 continuation”的边界；
  2. 在 `trellis/workflows/guru-team/workflow.md` 的 `Phase Index`、`[trellis-continuation]` 与 `Caller entry details` 中使必读提示呼应同会话完整共享合同复用规则，并基于全仓 41 个 `SKILL.md` 实证核查明确不批量复制复用条款到各 `SKILL.md`；
  3. 将 `guru-bind-task-session/SKILL.md` 与 `guru-establish-task-branch-binding/references/task-carrier-recovery.md` 收敛到 `#899` 只读入口（`read-continuation-context.sh`、按需 `--delivery-record -` 与按需 `get_context.py --mode continuation`）；
  4. 将 `workflow.md` 的 `Explicit receiving-session continuation` 调整为先查 `read-continuation-context.sh`，再按已匹配、仅缺 Delivery 选择、缺会话绑定（保留 `#912` 与 `task-carrier-recovery` 前置）及其他诊断单步进入原 owner；
  5. 同步 canonical、dogfood 副本、声明平台投影与 `.trellis/guru-team/extension.json`，更新定向测试与 `delta_first` RDT 文档。
- **本批排除项**：与整体 Task `prd.md` §3 完全一致（不承接 `#734`/`#964`/Reconcile，不修改上游 `castbox/Trellis`，不新增 `read-continuation-context.sh` 状态/参数，不引入锁/缓存/台账/预算守卫/阈值，不扩展为完整多平台 Throwaway/Release 矩阵）。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：尚无前序 Delivery（本批为首个全量 Delivery D1）。
- **本批起点**：基于 `main@d239bc2094e668d577930b30a72ba64fbe3942f1`（已含 `#899`、`#912`、`#929` 及 PR #968 修复后的完整无漂移受管清单）。
- **两项规划前实证核查结论**：
  1. **各 `SKILL.md` 顶部表述核查**：已遍历 `trellis/skills/guru-team/packages/*/SKILL.md`（共 41 个活跃包），其中 28 个携带统一 `clear-technical-writing.md` 导航段、7+ 个审核类 Skill 另带 `review-sufficiency.md` 导航段。依据 Issue #944 职责表（共享规范正文独占完整读取与复用规则，不批量向全部 Skill 复制复用条款）及 `test_clear_technical_writing.py` 校验规则，收敛 `workflow.md` 的 `[workflow-state:*]`、`Phase Index`、`[trellis-continuation]` 与 `Caller entry details` 并明确覆盖同会话切换 Skill 的复用边界后，无需批量修改无关 `SKILL.md` 顶部段落；本实证结论将在 design §3 与验收报告中完整记录。
  2. **`Explicit receiving-session continuation` 与 `#912` / `task-carrier-recovery` 兼容边界核查**：经实读 `.trellis/guru-team/runtime/delivery_projection/continuation.py`（L140-L253）：
     - 当存在有效 schema-3 会话绑定时，`read-continuation-context.sh` 内部已经执行 `read_bound_checkout`（C4 分支绑定 + 注册工作树校验）与 `CurrentCheckoutPort.resolve_task_identity` + `DeliveryProjection.read_record`（Task 身份与代际校验）；因此返回 `current`（目标一致）或 `no_current_delivery`（同 Task/代际）时，其 `task.task_ref` 与 `task.checkout_path` 均已通过 Identity 与 Ensure 等价核验，可直接复用（`current` 直接继续；`no_current_delivery` 直接进入 `guru-create-delivery:delivery_selection`），无需重复调用 Identity、Ensure 或 Bind。
     - 当无会话绑定但存在 context key（`binding_required`）时，`continuation.py` L162-L166 在校验 C4/checkout/Task 身份之前即提前返回 `binding_required`；因此进入 `guru-bind-task-session:delivery_rebind_missing_session` 前，仍须严格保留 `#912` 与 `task-carrier-recovery` 的 Identity/Ensure（或载体缺失时的完整 `task-carrier-recovery`）前置，不得跨边界跳过。
     - 当无 context key（`mode=explicit`）时，`continuation.py` L167-L202 仍会执行完整的 C4/checkout/Task 身份校验并返回诊断或显式结果。
- **剩余责任与整体 Completion 条件**：D1 覆盖全部 REQ-01..05 与 AC-01..03，无计划延后切片；整体 Completion 需验证 D1 合入 `main` 且 AC-01..03 与 RDT 整合全部实证闭合。

## 4. 本批调用方、场景与流程

本批完整承接 Task 根 `prd.md` §4 的全部五个场景（SC-01 至 SC-05）：
- **SC-01 同会话无变化续跑与切换 Skill**：每轮活动态 `[workflow-state:*]` 注入或同会话切换 Skill 时，若 Task、Delivery、阶段未变且上下文仍持有完整共享合同正文与有效续接定位，直接沿用，不重复加载全套 continuation 或整篇重读共享合同。
- **SC-02 同会话状态变化或上下文丢失刷新**：当 Task、generation、checkout、Delivery 选择、阶段或来源变化，或上下文压缩/截断导致正文不完整时，通过 `read-continuation-context.sh`（可带 `previous` 或辅以 `--delivery-record -`）刷新受影响事实，并完整重读缺失正文。
- **SC-03 绑定成功与载体恢复后的续接读取**：`guru-bind-task-session` 成功及 `task-carrier-recovery` 第 6 节统一调用 `read-continuation-context.sh`（需门禁适用性时辅以 `--delivery-record -`），仅在当前会话尚未持有 `[trellis-continuation]` 正文时按需加载 `get_context.py --mode continuation`。
- **SC-04 显式接收会话按实际缺口单步恢复**：先查 `read-continuation-context.sh --root .`（无当前 Task 且需区分 `binding_required` 与 `mode=explicit` 时以 `continue_session` 显式 Task 三元组查询、不带 `delivery_id`），再按已匹配复用、仅缺 Delivery 选择直进 `delivery_selection`、`binding_required` 保留 Identity/Ensure/carrier-recovery 前置后进 Bind、无 context key 走显式投影、冲突/终态/错误保持原 owner 停点单步执行。
- **SC-05 跨负责人接手（新开独立子代理或独立审查会话）**：保持新会话上下文隔离与独立完整读取底线，跨负责人仅复用适用结论与工程事实（沿用 `workflow-contract.md#candidate-applicability-and-coverage`、`review-sufficiency.md` 与 `#929`）。

## 5. 完整行为、条件与约束

- **B1（对应 REQ-01 / SC-01、SC-02）**：更新 `trellis/workflows/guru-team/workflow.md` 中 9 个活动态 `[workflow-state:*]` 块：
  - 8 个常规活动态（`no_current_delivery`、`planning`、`implementing`、`checking`、`reviewing`、`publishing`、`delivered`、`stopped`）明确：同会话内 Task、Delivery 与阶段未变且续接上下文仍有效时直接复用；首次进入、状态变化或上下文丢失时加载唯一 continuation 并解析精确 public Task/Delivery 与原 owner。保留 `Load the sole continuation` 句首表述与 `Phase or artifact presence is not a semantic pass.`。
  - `task_error` 块明确：加载唯一 continuation 交原 owner 诊断当前 Task 错误，仅在同会话同一错误上下文未变时复用已核实诊断事实，保留 `Phase or artifact presence is not a semantic pass.`。
  - `[workflow-state:no_task]` 保持不变。
- **B2（对应 REQ-02 / SC-01、SC-02、SC-05）**：更新 `workflow.md` 中 `Phase Index`、`[trellis-continuation]` 与 `Caller entry details` 的共享合同加载提示，明确同一会话内已完整持有未压缩的当前共享合同正文（`companion-scripts.md#reading-required-contracts-in-full`、`clear-technical-writing.md`、`review-sufficiency.md`）时，在普通续跑与同会话切换 Skill 期间直接复用；首次进入、上下文丢失/压缩/截断、版本不确定或新开/子 Agent 会话（无完整未截断原生注入）时完整读取。严格保持 `companion-scripts.md#reading-required-contracts-in-full` 导航在 `clear-technical-writing.md` 之前。
- **B3（对应 REQ-03 / SC-03）**：更新 `trellis/skills/guru-team/packages/guru-bind-task-session/SKILL.md`（L63-L69）与 `trellis/skills/guru-team/packages/guru-establish-task-branch-binding/references/task-carrier-recovery.md`（§6），移除 `task.py current --json` + `delivery.py current --json` 旧双命令拼接，统一改为 `bash .trellis/guru-team/scripts/bash/read-continuation-context.sh --root .`（需门禁适用性时辅以 `--delivery-record -`），并注明仅在当前会话尚未持有 `[trellis-continuation]` 正文时执行 `python3 .trellis/scripts/get_context.py --mode continuation`。保留原有非门禁通过、不创建空 Delivery、保留历史缺口等全部承诺。
- **B4（对应 REQ-04 / SC-04）**：更新 `workflow.md` 的 `Explicit receiving-session continuation`（L961-L997），改为先执行 `read-continuation-context.sh --root .`（必要时辅以 `continue_session` 显式 Task 三元组查询、不带 `delivery_id`），随后按实际缺口单步进入对应 owner：
  - `current` 匹配：直接复用已验证 `task_ref`/`checkout_path`/Delivery，不调用 Identity/Ensure/Bind/Selection；
  - 同 Task/代际且 `no_current_delivery` + 显式非终态 DeliveryKey：直接复用已验证 `task_ref`/`checkout_path` 调用 `guru-create-delivery:delivery_selection`，不调用 Identity/Ensure/Bind；
  - `binding_required`：先满足原 Identity/Ensure（或载体缺失时的 `task-carrier-recovery`）前置，再调用 `guru-bind-task-session:delivery_rebind_missing_session` 并重读；
  - 独立 Architecture `final_plan` 只读入口例外、无 context key 显式模式、不同 Task/Delivery/终态/错误停点全部保留原合同。
- **B5（对应 REQ-05）**：规范性来源约束与兼容边界由本批 `design.md` §3 给出唯一处置矩阵；不新增脚本状态、参数、缓存、台账或防御性机制；同步全部受影响的 dogfood 副本、声明平台投影与 `.trellis/guru-team/extension.json`。

## 6. 本批验收、验证方式与未决项

- **AC-01（对应 B1、B2 / SC-01、SC-02、SC-05）**：通过 `inject-workflow-state.py` 注入活动态面包屑、`get_context.py --mode continuation` 提取 `[trellis-continuation]` 与 `test_clear_technical_writing.py` 合同分发校验，验证同会话无变化复用、状态变化/丢失刷新、子 Agent 独立读取底线与短读法导航顺序均满足要求，并记录 41 个 `SKILL.md` 实证核查结论。
- **AC-02（对应 B3、B4 / SC-03、SC-04）**：通过检查更新后的 Bind/carrier-recovery/`workflow.md` 正文，并在真实临时 Git 仓库中执行 `test_read_continuation_context.py` 与补充的接收会话/绑定后续接定向回归，验证已匹配直接复用、仅缺 Delivery 选择直进 `delivery_selection`、`binding_required` 保留 `#912` 前置与旧双命令拼接消除。
- **AC-03（对应 B5）**：执行 `check-skill-packages.sh --json --mode source`、`check-skill-packages.sh --json --mode installed`、`check-upstream-ownership.sh --repo . --json`、`check-dogfood-overlay-drift.sh` 及受影响包定向测试（`test_read_continuation_context.py`、`test_active_task_continuation_integration.py`、`test_clear_technical_writing.py`、Bind/Branch/Author 接收会话测试），验证零漂移与全部通过；明确记录未验证边界（不扩展完整多平台 Throwaway/升级/Release 矩阵）。
- **未决项**：两项规划前实证项已在 §3 完成源码级实证确认，无剩余阻塞项；最终方案细节将在 `candidate_assessment` 后写入 D1 `design.md` 与 `implement.md`。

## 7. Canonical 引用与本轮差额

| Canonical 位置 | 命中的章节 / 规则 | 本轮差额或无影响依据 |
| --- | --- | --- |
| `docs/requirements/current/task-delivery-lifecycle.md` | `## R899 标准续接上下文`、`## R912 正式步骤跨会话交接`、`## R929：独立审查执行与同候选恢复` | 需通过 `delta_first` 新增 `## R944` 记录调用方统一收敛到 `#899` 只读入口及同会话续接/合同复用边界，不削弱 R899/R912/R929 |
| `docs/design/current/task-delivery-lifecycle.md` | `## D899`、`## D912`、`## D929` | 需通过 `delta_first` 新增 `## D944` 记录 `workflow.md`、Bind/carrier-recovery 与 `Explicit receiving-session continuation` 的单向职责与兼容边界 |
| `docs/test/current/task-delivery-lifecycle.md` | `## T899 续接行为验证`、`## T912 正式交接验证`、`## T929` | 需通过 `delta_first` 新增 `## T944` 记录本项定向验证、实证核查结论与未验证边界 |
| `docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/01-current/system.md`、`docs/architecture/06-governance/` | 全局分层边界（Markdown 流程判断 vs 脚本确定性执行）、现有续接与 Skill 包所有权 | 无影响：不新增 Skill、public API、schema、脚本参数、持久状态或跨层所有权变化；由独立 Architecture `candidate_assessment` 与 `final_plan` 核验确认 |
