# 收敛标准续跑调用方的重复解析与同会话合同重复加载 整体需求

## 1. 来源与术语

| 标识 | 可解析 locator | 章节 / 条款 | 角色 | 本 Task 用途 |
| --- | --- | --- | --- | --- |
| SRC-01 | `https://github.com/castbox/guru-trellis/issues/944` | 完整标题与正文（背景与现状核对、目标与职责归属、行为要求、验收与验证、边界与明确不引入的设计、实际未决项） | 要求（Direct Source） | 定义整体目标、职责分层、三类角色行为、验收标准与排除边界 |
| SRC-02 | `https://github.com/castbox/guru-trellis/issues/944#issuecomment-7512840539` | `guru-create-issue-review` 审核评论 | 历史 / 证据 | 确认 Issue 已核对现状并由规划阶段细化两项实证细节 |
| SRC-03 | `trellis/workflows/guru-team/workflow.md` | `## Phase Index`（`[workflow-state:*]`）、`## Guru Continuation`（`[trellis-continuation]`）、`### Explicit receiving-session continuation` | 约定设计 / 现状基线 | 核对 9 个活动态面包屑、续接首句提示与显式接收会话调用顺序 |
| SRC-04 | `trellis/skills/guru-team/packages/guru-bind-task-session/SKILL.md` | 绑定成功后的续接读取说明（L63-L69） | 现状基线 | 核对绑定后仍指示依次执行 `task.py current --json`、`delivery.py current --json`、`get_context.py --mode continuation` 的缺口 |
| SRC-05 | `trellis/skills/guru-team/packages/guru-establish-task-branch-binding/references/task-carrier-recovery.md` | `## 6. Read the real continuation and report each result`（L169-L186） | 现状基线 | 核对载体恢复后仍指示旧三命令拼接的缺口 |
| SRC-06 | `.trellis/spec/workflow/clear-technical-writing.md` | `## 加载与现有职责` | 约定设计（唯一读取规则源） | 定义首次完整读取、同会话未压缩复用、压缩/丢失重读及子 Agent 独立读取规则 |
| SRC-07 | `.trellis/spec/workflow/companion-scripts.md` | `## Reading Required Contracts In Full` | 约定设计（唯一读取规则源） | 定义长正文完整读取与上下文内已有完整正文的复用边界 |
| SRC-08 | `.trellis/spec/workflow/review-sufficiency.md` | `## Ownership and loading`、`## Review a later candidate` | 约定设计 | 定义跨负责人复用仍适用结论与工程事实的边界 |
| SRC-09 | `.trellis/spec/workflow/workflow-contract.md` | `## Candidate Applicability And Coverage`、`## Platform And Ownership Boundary` | 约定设计 | 约束上游所有权边界与跨阶段适用性复用 |
| SRC-10 | `https://github.com/castbox/guru-trellis/issues/899`、`#912`、`#929` | 已合入基线（`read-continuation-context.sh`、接收会话绑定前置、独立审查复用边界） | 历史 / 兼容约束 | 保持 `#899` 只读入口、`#912` 接收会话前提与 `#929` 隔离复用兼容 |

术语边界：
- **同会话当前执行者**：同一对话上下文内连续执行普通轮次或切换不同 Guru Skill 的当前 AI。
- **绑定恢复与显式接收会话调用方**：完成 `guru-bind-task-session` 绑定、`task-carrier-recovery` 恢复或按 `Explicit receiving-session continuation` 接手显式 Task/Delivery 的调用方。
- **跨负责人接手**：新开独立子代理或独立审查会话，上下文与父会话隔离。

## 2. 背景与问题

基于 `main@d239bc209` 核对，仓库已具备 `#899` 只读续接入口（`read-continuation-context.sh` 及 `--delivery-record -`）与共享合同的同会话复用规则（`clear-technical-writing.md`、`companion-scripts.md#reading-required-contracts-in-full`），但调用方衔接存在三处实证缺口：

1. **活动态面包屑缺少无变化续接边界**：`trellis/workflows/guru-team/workflow.md` 中 9 个活动态 `[workflow-state:*]` 块（`no_current_delivery`、`task_error`、`planning`、`implementing`、`checking`、`reviewing`、`publishing`、`delivered`、`stopped`）均无条件写为 `Load the sole continuation; resolve the exact public Task/Delivery and original owner.`，未区分“首次进入或状态变化”与“同会话状态未变轮次”。
2. **部分续接调用方未统一收敛到 `#899` 只读入口**：
   - `guru-bind-task-session/SKILL.md`（L63-L65）与 `guru-establish-task-branch-binding/references/task-carrier-recovery.md`（L174-L178）在绑定或恢复完成后仍指示依次执行 `task.py current --json`、`delivery.py current --json` 和 `get_context.py --mode continuation`。
   - `workflow.md` 的 `Explicit receiving-session continuation`（L961-L969）仍无条件要求接收会话先调用 `guru-establish-task-identity` 与 `guru-ensure-task-checkout`，再调用 `read-continuation-context.sh`。
3. **入口必读提示未呼应同会话复用规则**：`[trellis-continuation]` 首部关于 `clear-technical-writing.md` 的加载提示（L825-L827）及部分 Skill 顶部仍偏无条件“read in full”表述，易在同会话续跑或切换 Skill 时诱发重复整篇重读。

背景线索说明：`castbox/guru_ai_roleplay#574` 的历史统计仅作线索保留，不作为当前主线的根因或节省比例依据。

## 3. 目标与非目标

### 整体目标
1. 先基于当前 `main` 核查上述三类调用方路径的实际行为，仅以最小改动修复确认存在的多余解析或重复加载缺口；对核查确认已满足要求的路径，保留实证负结论，不为交付制造多余代码变更。
2. 保持共享规范正文、全局 `workflow.md`、受影响 step-local Skill 与现有只读脚本的单一职责与单向依赖，不在多层复制相同读取规则。
3. 同步受影响的 canonical、dogfood 副本、声明平台投影与受管清单，并完成定向测试与合同检查。

### 明确非目标与排除项
- 不以 `#734` 或 `#964` 的实施或完成为前置，不承接 `#734`（长任务预算与轮询治理）、`#964`（正式契约差异续接）或 Reconcile。
- 不修改上游 `castbox/Trellis` 源码、上游 hook（如 `inject-workflow-state.py`）、上游模板（`trellis-start`/`trellis-continue`）或业务仓库。
- 不新增 `read-continuation-context.sh` 状态、参数或自动冗余判定；不批量向全部 Skill 复制复用条款。
- 严格排除防御性设计：不引入并发控制、同步锁、分布式锁、幂等重放协议、已读台账或状态账本、持久缓存平台、调用次数或耗时预算守卫、日志耗时分析脚本、固定性能或节省比例阈值、基础设施失败兜底或自动重试框架。
- 不扩展为完整多平台 Throwaway installer、升级或 Release 矩阵。

### 整体完成责任
单个独立 Delivery 覆盖全部三类缺口的实证核查、最小改动、投影同步与定向验证；整体 Completion 需核实全部 AC 与负结论（如有）均具可复核证据。

## 4. 真实调用方、场景与流程

- **SC-01 同会话无变化续跑与切换 Skill**
  - 调用方：同一对话上下文中的当前执行 AI。
  - 前置条件：当前会话已处于同一 Task、Delivery 与阶段，且上下文仍完整持有未压缩的共享合同正文及有效续接定位。
  - 触发动作：上游 `UserPromptSubmit` hook 注入活动态 `[workflow-state:*]` 面包屑，或同会话切换到另一个 Guru Skill。
  - 处理行为：当前 AI 识别状态未变化且上下文正文仍完整可用，沿用现有上下文与已验证续接定位，不重复触发全套 continuation 解析，不重复整篇读取该共享合同正文。
  - 可观察结果：无多余 `read-continuation-context.sh` / `get_context.py --mode continuation` / 共享合同全文重读调用；业务逻辑继续正常推进。

- **SC-02 同会话状态变化或上下文丢失刷新**
  - 调用方：同一对话上下文中的当前执行 AI，或发生压缩/截断后的恢复执行 AI。
  - 前置条件：Task、generation、checkout、Delivery 选择、阶段或来源发生变化，或发生会话压缩/截断导致完整合同正文不可用。
  - 触发动作：继续当前任务或进入受影响阶段。
  - 处理行为：只刷新受影响的续接事实（调用 `read-continuation-context.sh` 并按需传入 `previous` 或查询 `--delivery-record -`），并对缺失/不完整正文重新完整读取。
  - 可观察结果：刷新后的续接定位与完整合同正文准确反映当前状态，完整读取底线保持不变。

- **SC-03 绑定成功与载体恢复后的续接读取**
  - 调用方：执行完成 `guru-bind-task-session` 成功绑定，或完成 `task-carrier-recovery` 载体恢复的当前 AI。
  - 前置条件：目标 checkout 已恢复且当前会话绑定已建立（或进入 `explicit_task_mode`）。
  - 触发动作：需要读取当前真实续接状态与阶段义务。
  - 处理行为：统一调用 `read-continuation-context.sh`（需要门禁适用性时辅以 `--delivery-record -`），替代旧的 `task.py current --json` 与 `delivery.py current --json` 两次查询；仅在当前会话尚未持有 `[trellis-continuation]` 正文时按需加载 `get_context.py --mode continuation`。
  - 可观察结果：单次只读入口即获得已校验的 Task/checkout/Delivery 定位与必要门禁适用性，保留原有历史缺口与非门禁语义。

- **SC-04 显式接收会话按实际缺口单步恢复**
  - 调用方：接收显式 TaskId/generation（及可选 DeliveryKey）的会话执行 AI（含派发子代理、替换执行者、交还主会话）。
  - 前置条件：调用方收到显式目标对象与接收 Skill/profile。
  - 触发动作：进入 `Explicit receiving-session continuation` 校验接收会话前提。
  - 处理行为：先调用 `read-continuation-context.sh --root .`（无当前 Task 且需区分绑定缺口与无 context key 时，沿用 `continue_session` 显式 Task 三元组查询，不带 `delivery_id`）核对当前会话事实，再按实际缺口单步进入对应 owner：
    1. **已匹配**（`current` 且 Task、generation、Delivery 一致）：直接复用已验证事实，不调用 Identity、Ensure、Bind 或 Selection；
    2. **仅缺 Delivery 选择**（同 Task、generation 已绑定且为 `no_current_delivery`）：直接复用已验证的 `task_ref` 与 `checkout_path` 进入 `guru-create-delivery:delivery_selection`，不重复调用 Identity、Ensure 或 Bind；
    3. **缺会话绑定**（`binding_required`）或存在身份、checkout、载体恢复诊断：按原 Bind、carrier recovery、Identity 或 Ensure 合同恢复对应缺口，不跨边界跳过必要恢复前置；
    4. **无 context key、冲突/不同 Task、终态或错误**：保持原显式模式、原冲突/终态/错误停点与原 owner，不覆盖有效选择或把错误归类为 `no_current_task`。
  - 可观察结果：已匹配或仅缺 Delivery 选择场景不再出现冗余 Identity/Ensure 前置解析；缺绑定或载体/身份缺口仍严格按原 `#912` 与 `task-carrier-recovery` 前置恢复。

- **SC-05 跨负责人接手（新开独立子代理或独立审查会话）**
  - 调用方：新启动的独立子代理或独立审查会话 AI。
  - 前置条件：新会话上下文与父会话隔离，无完整且未截断的平台原生注入。
  - 触发动作：接手独立架构评估、代码审查或子任务执行。
  - 处理行为：不假设继承父会话文本，自行完整读取自身所需的必读合同正文；跨负责人仅复用经适用性判断仍有效的既有结论与工程事实（沿用 `workflow-contract.md#candidate-applicability-and-coverage`、`review-sufficiency.md` 与 `#929`）。
  - 可观察结果：新会话独立读取底线未被削弱。

## 5. 行为要求

- **REQ-01 活动态 `[workflow-state:*]` 面包屑区分无变化与变化续接**（对应 SC-01、SC-02，来源 SRC-01、SRC-03）
  - 9 个活动态 `[workflow-state:*]` 块保留简短提醒定位，同时明确区分：当同会话 Task、Delivery 与阶段未变且上下文仍持有有效续接定位时直接沿用，不重复加载全套 continuation；首次进入、状态变化或上下文丢失时加载唯一 `[trellis-continuation]` 并解析精确 public Task/Delivery 与原 owner。
  - 保留 `Phase or artifact presence is not a semantic pass.` 底线，不弱化 fail-closed 语义，不修改 `[workflow-state:no_task]` 的既有路由语义。

- **REQ-02 入口必读提示呼应唯一共享读取规则**（对应 SC-01、SC-02、SC-05，来源 SRC-01、SRC-03、SRC-06、SRC-07）
  - `[trellis-continuation]` 中 `clear-technical-writing.md` 的加载提示呼应同会话完整正文复用规则（上下文仍完整持有当前正文时直接复用；首次、上下文丢失、截断或版本不确定时重新完整读取），且继续位于 `companion-scripts.md#reading-required-contracts-in-full` 导航之后以保持既有引用顺序测试兼容。
  - 在 Delivery 规划阶段基于当前主线实证核查单个 `SKILL.md` 顶部表述是否仍会诱发同会话重复读取：若收敛 `workflow.md` 后仍存在明确诱发，则仅做最小引用调整且不复制第二套读取规则；若不再诱发，则不改动无关 `SKILL.md` 并记录实证结论。

- **REQ-03 绑定恢复与载体恢复统一收敛到 `#899` 只读入口**（对应 SC-03，来源 SRC-01、SRC-04、SRC-05）
  - `guru-bind-task-session/SKILL.md` 绑定成功后续接说明与 `guru-establish-task-branch-binding/references/task-carrier-recovery.md` 第 6 节统一改为通过 `read-continuation-context.sh`（需门禁适用性时辅以 `--delivery-record -`）读取当前续接事实，替代旧的 `task.py current --json` + `delivery.py current --json` 两次查询。
  - 仅在当前会话尚未持有 `[trellis-continuation]` 正文时按需加载 `get_context.py --mode continuation`。
  - 保留原有 `no_current_delivery` 不分配空 Delivery、保留历史缺口、绑定不等于门禁通过等全部既有语义与边界。

- **REQ-04 `Explicit receiving-session continuation` 先查 `#899` 再按实际缺口单步恢复**（对应 SC-04、SC-05，来源 SRC-01、SRC-03、SRC-10）
  - 将 `workflow.md` 中 `Explicit receiving-session continuation` 从“无条件先调 `guru-establish-task-identity` 与 `guru-ensure-task-checkout` 再调 `read-continuation-context.sh`”调整为“先通过 `read-continuation-context.sh --root .`（以及必要时 `continue_session` 显式 Task 三元组只读查询）核对当前会话事实，再按实际缺口单步进入对应 owner”。
  - 明确区分四类分支：已匹配直接复用；仅缺 Delivery 选择直接复用已验证 `task_ref` 与 `checkout_path` 进入 `guru-create-delivery:delivery_selection`；缺会话绑定（`binding_required`）或存在身份/checkout/载体恢复诊断按原 Bind、carrier recovery、Identity 或 Ensure 合同恢复；其他冲突/终态/错误保持原 owner 停点。
  - 保留独立 Architecture `final_plan` 只读入口例外，保留 `#912` 接收会话前提与 `task-carrier-recovery` 前置兼容边界。

- **REQ-05 单一职责与无新增防御性机制约束**（来源 SRC-01、SRC-06、SRC-07、SRC-09）
  - 复用既有 `read-continuation-context.sh` 公开接口，不新增脚本状态、参数或自动冗余判定。
  - 所有改动均落于 canonical 源，并同步 dogfood 副本、声明平台投影与 `.trellis/guru-team/extension.json` 受管清单。

## 6. 约束与依赖

- **规范与接口约束**：
  - 必须保持 `test_clear_technical_writing.py` 中“短读取方法 `companion-scripts.md#reading-required-contracts-in-full` 位于 `clear-technical-writing.md` 之前”的导航顺序。
  - 必须核对并保持 `test_active_task_continuation_integration.py`、`test_read_continuation_context.py`、`test_receiving_session.py`、Bind/Branch 合同测试与真实上游 `inject-workflow-state.py` / `get_context.py` 提取协议兼容。
  - 必须保持 `clear-technical-writing.md` 语言规则（GTW-001 至 GTW-012）与既有双语源码分工（公共 workflow/Skill 源码保持英文）。
- **分发与抗漂移约束**：
  - 修改 canonical `trellis/workflows/guru-team/workflow.md` 及 `trellis/skills/guru-team/packages/**` 后，必须同步 `.trellis/workflow.md`、`.trellis/guru-team/skills/packages/**`、声明平台投影（`.agents/skills/`、`.agent/skills/`、`.claude/skills/`、`.cursor/skills/`）及 `.trellis/guru-team/extension.json` 对应文件与包摘要，并通过 `check-skill-packages.sh --mode source`、`check-skill-packages.sh --mode installed` 与 `check-dogfood-overlay-drift.sh`。
- **数据/迁移约束**：无持久化 schema、Task/Delivery 元数据或数据库字段变更，不涉及数据迁移。
- **上游依赖**：依赖已合入 `main` 的 `#899`、`#912`、`#929` 与 `.trellis/spec/workflow/` 共享规范；不依赖 `#734`、`#964` 或未合入上游改动。

## 7. 可观察验收与验证方式

- **AC-01 同会话续跑与变化刷新**（对应 REQ-01、REQ-02、SC-01、SC-02、SC-05）
  - 入口与输入：固定材料与标准续跑入口（`inject-workflow-state.py` 注入的活动态面包屑、`get_context.py --mode continuation` 提取的 `[trellis-continuation]` 及对应合同正文）。
  - 预期可观察结果：
    1. 同会话无变化续跑与同会话切换 Skill 的指导合同明确不重复触发全套 continuation 解析、不重复整篇读取上下文中仍完整可用的共享合同正文；
    2. Delivery、阶段变化或新开会话、上下文丢失时，明确刷新受影响续接事实并重新完整读取缺失正文，未破坏新会话与子代理独立读取底线；
    3. 给出针对 `SKILL.md` 顶部表述的实证核查结论与最小改动依据。

- **AC-02 调用方统一衔接 `#899` 只读入口**（对应 REQ-03、REQ-04、SC-03、SC-04）
  - 入口与输入：检查更新后的 `guru-bind-task-session/SKILL.md`、`task-carrier-recovery.md`、`workflow.md`（`Explicit receiving-session continuation`）及在真实临时 Git 仓库中通过 `read-continuation-context.sh` 运行的续接/接收会话定向测试（覆盖已匹配复用、仅缺 Delivery 选择直接进 `delivery_selection`、`binding_required` 与冲突/终态/错误诊断路径）。
  - 预期可观察结果：绑定恢复与载体恢复不再出现旧 `task.py current --json` + `delivery.py current --json` 双命令拼接，统一衔接 `read-continuation-context.sh`（及按需 `--delivery-record -` / `get_context.py --mode continuation`）；显式接收会话先查 `read-continuation-context.sh`，在已匹配与仅缺 Delivery 选择时不再要求前置 Identity/Ensure，同时完整保留 `#912` 与 `task-carrier-recovery` 恢复前置。

- **AC-03 定向分发与合同检查**（对应 REQ-05）
  - 入口与输入：运行 `check-skill-packages.sh --json --mode source`、`check-skill-packages.sh --json --mode installed`、`check-upstream-ownership.sh --repo . --json`、`check-dogfood-overlay-drift.sh`，以及受影响包与合同引用定向测试（`test_read_continuation_context.py`、`test_active_task_continuation_integration.py`、`test_clear_technical_writing.py`、Bind/Branch/Author 接收会话相关测试）。
  - 预期可观察结果：全部定向检查与测试通过，canonical、dogfood 与声明平台投影字节一致且无 `.new`/`.bak` 残留；不扩展为完整多平台 Throwaway 安装、升级或 Release 矩阵。

## 8. 实际未决项

当前无阻塞范围接受的产品需求未决项。Issue #944 正文列出的两项技术实证细节将在 D1 规划阶段基于当前 `main` 源码与受影响测试完成核查并定案：
1. 收敛 `workflow.md` 的 `[workflow-state:*]` 与 `[trellis-continuation]` 提示后，单个 `SKILL.md` 顶部既有表述是否仍会在同会话切换时触发重复读取（交由 D1 Author + Architecture 实证判断最小改动面）。
2. `Explicit receiving-session continuation` 改为先读 `read-continuation-context.sh` 后，与 `#912` 既有接收会话约定及 `task-carrier-recovery` 前置的精确兼容边界（交由 D1 Author + Architecture 实证确认）。
