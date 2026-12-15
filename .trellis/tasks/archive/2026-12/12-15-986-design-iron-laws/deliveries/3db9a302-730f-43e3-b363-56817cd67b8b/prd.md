# 交付切片 D2：Issue #986 / PR #990 交付后审查问题全量纠错与语义保真收敛需求

## 1. 整体来源与术语

- **整体已接受范围（`accepted_scope`）**：`.trellis/tasks/12-15-986-design-iron-laws/prd.md`（`sha256:3375ed34fc6e575922a20fb2d9df4887c52e352fe7d54dfdb0f6a278301683ef`，锚点 `AC01`、`AC02`、`AC03`）。
- **当前切片身份**：Task `986-design-iron-laws`（`lifecycle_generation = 1`），Delivery `3db9a302-730f-43e3-b363-56817cd67b8b`，`planning_root = deliveries/3db9a302-730f-43e3-b363-56817cd67b8b`。

| 来源标识 | 可解析 locator | 章节 / 条款 | 来源角色 | 本切片用途 |
| --- | --- | --- | --- | --- |
| `SRC-01` | `https://github.com/castbox/guru-trellis/issues/986` | 背景与问题、目标与范围、行为要求 §1、约束与验收 | 要求（Direct Source） | 整体目标、6 项正向要求、9 类负向信号、四层适用边界与整体验收 `AC01`–`AC03` 权威 |
| `SRC-02` | `https://github.com/castbox/guru-trellis/issues/986` | 行为要求 §2 四个高注意力热区的确定性植入、§3 面向注意力机制的结构重构与瘦身 | 约定设计（Normative Source Design） | 约束四个热区植入、7 个目标 Skill 与共享规范重构瘦身落点（唯一处置由本切片 [design.md](design.md) 第 3 节维护） |
| `SRC-03` | `https://github.com/castbox/guru-trellis/pull/990`（`01585d86b3b0a11fecee96f7f13e857b40bebbcd..1fe8699ffd318143d15b6c764c928df8f637da34`）及当前对话交付后纠错审查单 | §一–§七（`P1-1`–`P1-3`、`P2-1`–`P2-5`、`P3-1`–`P3-2` 及 §五 保义复查） | 缺陷证据与当前切片范围输入 | 定位第 0 代交付在 profile/出口边界、闭合 Schema 兼容、例外边界、活跃规则保留、3000 行约束、计数与证据准确性上的真实缺口 |
| `SRC-04` | `AGENTS.md`、`.trellis/spec/workflow/subtraction-first-compatibility.md`、`.trellis/spec/workflow/clear-technical-writing.md` | 核心分层、诚实协作假设、3000 行文件维护阈值、`GTW-001`–`GTW-012` | 要求 | 约束 canonical 源头修改、零 Public API 破坏、非生成源码行数阈值与清晰保义写作 |
| `SRC-05` | `docs/architecture/00-foundation/design-constitution.md`、`docs/architecture/06-governance/change-contract.md` | 五项设计原则、架构权威组织与单写晋升规则 | 要求 | 本仓设计宪法与架构变更合同权威 |

**本批术语说明**：
- **四层正负向适用边界**：(1) 未经业务目标要求的 9 类防御性/伪安全/配置断言机制，在当轮直接剔除或退回修订；(2) 用户显式确认且本身即核心业务交付目标的机制（如核心账务账本、明确对外幂等契约、底层安全框架密码学原语、安装器/配置模板本身作为交付物的受管行为），允许按真实必要性设计，但严禁泛化为“有技术理由即可引入”；(3) 真实身份认证、服务端权限与数据归属过滤、敏感凭据脱敏保护及标准密码哈希存储，必须完整保留；(4) 外部传输协议固有的 `timeout/cancel` 及对不确定性 LLM API 的既有有界调用重试，按原合同保留（不得扩写为预算系统）。
- **按出口与 profile 分域自检**：`SKILL.md` 尾部的 `## Pre-Invoke Semantic Self-Check` 必须按当前实际选中的 profile、阶段与目标 `typed_exit` 校验其对应义务，不得把正向终态产物或其它 profile 的闭合字段强加给前置阶段、修订退回、澄清、写前停止或恢复路径。

## 2. 整体与本批目标、非目标

- **整体目标**：在公共扩展建立单屏高密度的跨技术栈正负向工程规范，植入 4 个需求与规划高注意力热区，重构瘦身 7 个目标 Skill 及高频共享规范，同步 canonical、dogfood 与 4 个默认平台投影并通过完整工程校验。
- **本批（D2）独立交付目标**：在保留第 0 代（D1）已落地的 `clean-design-and-anti-defensive-policy.md`、四热区首尾布局、Qualifier 三合一与单语写作瘦身成果的基础上，一次性闭环修复独立 Review 指出的 10 项遗留问题（`P1-1`–`P1-3`、`P2-1`–`P2-5`、`P3-1`–`P3-2`）及全量保义复查发现的 3 类同源缺陷（`EX-1`–`EX-3`），消除所有跨 profile/非成功出口泛化、闭合 Schema 冲突、例外边界丢失、活跃规则误删/误迁、安装器超 3000 行及测试/分发证据失实问题，完成 13 项真实语义场景核验并通过未参与实现的独立 Agent 复审，全面达成整体 `AC01`、`AC02`、`AC03`。
- **本批排除项（保留整体非目标）**：
  - 不修改任何 Skill ID、`interface.json`、闭合 JSON Schema（严禁为迁就错误的 Markdown 指令扩大 Schema 或新增公共字段）、typed exits、CLI 参数或 `workflow.md` 全局路由拓扑。
  - 不新增机械关键词扫描脚本、评分器、动态切片器、持久审计台账或额外人工审批环节。
  - 不直接修改 `main` 历史归档记录或第 0 代隔离 RDT/Architecture 历史贡献快照（通过第 1 代工作树受管修订、新增第 1 代贡献及更新当前有效 `current/` 文档准确反映演进与最新验证结果）。
  - 普通修复任务不扩张为完整 Release Gate 或多平台外部 Throwaway 升级矩阵，也不顺带改写与 `#986` 无关的根 `README.md` 或 `#887` 历史工作流锚点。

## 3. 本批起点、前序结果、依赖与剩余责任

- **前序交付事实**：第 0 代（`lifecycle_generation = 0`）Delivery D1（`ef1540a9-9912-4fb6-85b7-65e0e8f978d0`，记录于 `.trellis/tasks/12-15-986-design-iron-laws/task.json` 与 `.trellis/tasks/12-15-986-design-iron-laws/deliveries/ef1540a9-9912-4fb6-85b7-65e0e8f978d0/`）已通过业务 PR `#990`（`270d8d5adce1a5f51233266370752b8f63ed6920`）与归档簿记 PR `#992`（归档提交 `8821fbae4cfe98e3259cccab8f967bbeff0aee06`，合入 `main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed`）完成第 0 代闭环。
- **本批起点与输入**：在干净基线 `refs/heads/main@4dcaa4503e0f5c84ff35509ba4c00185c56a34ed` 上经 `guru-reactivate-task:delivery_reactivate_shared_archive` 正式重开 `TaskId = "986-design-iron-laws"` 至 `lifecycle_generation = 1`（隔离分支 `feat/986-design-iron-laws-gen1`，工作树 `/Users/wumengye/Documents/GoProjects/guru-trellis-worktrees/986-design-iron-laws-gen1`），保留原 `accepted_scope`。
- **外部依赖与剩余责任**：无跨仓或外部服务依赖（受管同步继续使用与 `.trellis/guru-team/trellis-source.json` 锁定的 `castbox/Trellis@d58304c6617ef5e5fbf4fc1509decaf2c5ca3cb9` 隔离构建）。本批 D2 覆盖第 1 代全部纠错与回归验证责任，无延期后继切片；整体 Task Completion 在 D2 合并至 `main` 后按整项 `AC01`–`AC03` 独立复核。

## 4. 本批调用方、场景与流程

| 场景 ID | 真实调用方 | 前置条件 | 触发动作 | 处理行为 | 可观察结果 |
| --- | --- | --- | --- | --- | --- |
| `SC01` | 执行 `guru-author-task-plan:task_scope_requirements` 的 AI | 新建或重订范围的 Task 尚无任何 Delivery | 编写根 `prd.md` 并调用 `scripts/invoke.sh` | 尾部自检仅核验整体根 `prd.md` 完整性与正负向四层边界，不要求 `design.md` §3、Delivery Policy/Docs Plan 或 context JSONL | 正常返回 `scope_requirements_ready` 进入 Clarify `task_scope_requirements_acceptance` |
| `SC02` | 执行 `guru-author-task-plan:delivery_initial_review` 的 AI | 已选中处于 `planning` 阶段的 Delivery，尚未开始方案写作 | 编写切片 `prd.md` 与适用上下文并调用 `scripts/invoke.sh` | 尾部自检仅核验当前切片 `prd.md` 与 `candidate`（`design_facts`/`constraint_refs`），不要求尚未编写的 `design.md`/`implement.md` | 正常返回 `requirements_ready` 进入独立 Architecture `candidate_assessment` |
| `SC03` | 执行 `guru-author-task-plan:delivery_solution_planning` 与 `guru-approve-task-plan` 的 AI | 已获得当前 `candidate_assessment` 并完成完整方案 | 完成 `design.md`/`implement.md`/context JSONL，经独立 `final_plan` 进入 Approval | `plan_ready` 自检核验 `design.md` §3、唯一 Policy/Docs Plan 与官方 context；Approval 核验 8 维与紧邻 `final_plan` 新鲜度 | 正常经过 `final_plan` 并在 Approval 返回 `approved` |
| `SC04` | 执行 `guru-approve-task-plan` 的 AI | 评审中的规划文档仍残留无依据防御机制或设计缺陷 | 不改写规划正文，直接执行 `record -> check -> invoke.sh` | 尾部自检区分 `approved` 与 `revision_required`/`clarify_scope`/`blocked`：发现违规或缺陷时要求给出具体 `revision_actions` 而非要求文件先清零才能调用 `invoke.sh` | 正常返回 `revision_required` 交回 Author `delivery_approval_revision` |
| `SC05` | 执行 `guru-review-change-request`（`existing_issue_intake` / `issue_review_return`）的 AI | `guru-sync-base` 或局部补查返回后审核已有 Issue | 构造 `issue-review-owner-2.0` 结果并执行 `record -> check -> invoke.sh` | 尾部自检按 `issue-review-owner-2.0.schema.json` 核验 `dimensions`、`result_summary`、`source_refs`、`source_selection`、`ai_review_gate{status,summary}` 及条件 `gap`/`review_focus`，不填被禁止的 `findings`、`scope_conclusion` 或 `reviewer` | 闭合 Schema 校验通过，正常输出 `ready` 或对应补充/刷新出口 |
| `SC06` | 执行 `guru-review-change-request:standalone_issue_readiness` 的 AI | 用户请求独立只读评估某个 Issue 是否具备开工/独立交付条件 | 按 `standalone-issue-review.md` 与 `issue-intake.md` 执行直接审核包装器 | 不伪造上游 transition 或全链字段，无论就绪与否如实说明十维覆盖与未决前置 | 只读返回 `issue_reviewed` |
| `SC07` | 执行 `guru-author-task-plan` 的 AI | 整体或切片规划中发现真实未决范围争议 | 判断 Qualifier 适用性与范围归属 | Delivery 级候选仅在触发时以 `author_candidate_set`（input 2.0 + `target.delivery_key`）调用 Qualifier，绝不使用 Clarify 专属 `requirements_scope_set`；真实整体范围争议经 `clarify_scope` 返回 | 正常返回 `clarify_scope` 交原 `guru-clarify-requirements` 处理 |
| `SC08` | 执行独立 `guru-maintain-architecture-baseline`（`implementation_discovery`）的子 Agent | 实施阶段需要对新发现架构影响做首次独立评估 | 启动空历史子 Agent 检查执行前置并按权威优先顺序读取 | 仅在 `planning` 与 `branch_review` 调用 `guru-review-branch/scripts/inspect-review-execution.sh`；`implementation_discovery` 直接核查自身原生 prelude 与对象定位器，不传非法 `--purpose` | 执行检查合法通过并完成权威优先独立架构评估 |
| `SC09` | Issue / 规划 / 架构 / 审批 / Task-free 各语义 owner | 普通业务需求中草拟或提议锁、自造幂等、非账务账本、预算、功能开关、配置键值断言或非底层安全框架 `cursor` 加解密/签名/`KeyRing` | 执行当轮语义生成或门禁自检 | 对照统一受管规范与近距锚点判定为无核心业务目标授权的负向信号，在当轮直接删除或退回修订 | 无依据九类防御与伪安全机制当轮清零，不转为待确认问题或 follow-up |
| `SC10` | Issue / 规划 / 架构 / 审批 / Task-free 各语义 owner | 用户显式确认的核心账务账本、明确对外幂等契约、底层安全框架密码学能力，或正常认证/权限过滤/脱敏/密码哈希、协议固有 `timeout/cancel` 与既有有界 LLM 调用重试 | 执行首部判据与尾部终检 | 首部、尾部、共享参考与设计模板一致应用四层边界，识别核心业务交付目标与合法安全/协议边界 | 核心业务交付机制与真实安全/协议有界重试被准确保留，不被尾部终检误杀，亦不放宽为泛化技术借口 |
| `SC11` | 执行 `guru-execute-task-free-change` 的 AI | `guru-select-workflow-mode:task_free` 进入有界变更（含写前位置不满足、中途风险演进停止与正常完成） | 执行写前适用性审查、有界编辑与写后风险复核并调用 `record -> check -> invoke.sh` | 写前与写后对称执行四层正负向边界；尾部自检区分 `completed`（合格 linked worktree、有界编辑、行为测试与未验证边界）与写前退出（`location_required`/`resume_active_task`/`scope_change`/`blocked` 零编辑）及中途停止（`reselect_mode`/`explicit_choice_required` `stop_after_detection=true`） | 各分支均遵循统一适用边界并合法产出对应 typed exit |
| `SC12` | 执行 `guru-clarify-requirements` / `guru-create-issue` / `guru-author-task-plan` 的 AI | Issue 正文记录了尚未定案的候选/建议技术方案 | 审核 Issue 正文及下游规划来源角色 | Issue 阶段同样拦截候选方案中的无依据防御机制，同时保持候选/建议（`advisory`）与已确认规范性来源设计承诺（`design_constraint`）的角色区分 | 候选设计既不夹带防御膨胀，也不被下游误升格为强制来源设计承诺 |
| `SC13` | 执行 `guru-clarify-requirements` / `guru-review-change-request` / `guru-author-task-plan` 的 AI | 本 Issue 自身已承诺的行为只有通过特定跨组件集成或目标/共享环境才能证明 | 裁剪验收切面与必要验证计划 | 在保持最小充分验证、禁止将普通组件外推为消费方接入/逐单部署/全链 E2E 的同时，保留证明自身已承诺行为所必需的最小集成或环境验证及未验证边界说明 | 自身承诺必需的最小集成/环境验证被保留，无依据外推被剔除 |
| `SC14` | Preset 安装器、归属校验器与受管同步脚本 | 修改 canonical 规范、7 个目标 Skill 与拆出静态清单后的 `apply_guru_team_trellis_preset.py` | 运行 `guru-upgrade-tools`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh` 及回归测试 | 主安装脚本 `< 3000` 行且保持 `MANAGED_ASSET_PATHS` AST 字面解析与模块属性导出兼容；跨包消费者有界精读 `Test And Validation Value` 止于 `## Validation Scope Ownership` 前；活跃验证章节与实时 `41/227/122` 计数对齐 | canonical、dogfood 与 4 默认平台投影字节一致、零漂移、零 sidecar，测试与文档证据完全吻合 |

## 5. 完整行为、条件与约束

- **`D2-R01`（按 profile、阶段与目标 typed exit 精确限定尾部终检与闭合 Schema 边界，解决 `P1-1`、`P1-2` 及同源泛化）**：
  1. `guru-author-task-plan/SKILL.md`：`task_scope_requirements`（`scope_requirements_ready`）仅核验根 `prd.md`；`requirements_ready` 仅核验所选 Delivery `prd.md`、适用上下文与 `candidate`；仅 `plan_ready` 要求完成 `design.md` §3 唯一来源设计处置矩阵、`implement.md` 唯一 Delivery Policy / Docs SSOT Plan 及官方 context JSONL；`clarify_scope` 与 `blocked` 核验具体未决范围引用或缺失权威引用，不提前索要后续阶段产物。
  2. `guru-review-change-request/SKILL.md`：明确区分三类入口的闭合字段与调用边界——`existing_issue_intake` 与 `issue_review_return` 遵守 `schemas/issue-review-owner-2.0.schema.json`（核验十维 `dimensions`、`result_summary`、`source_refs`、`source_selection`、`ai_review_gate{status,summary}` 及补充出口必填的 `gap` 与 `supplement_requirements` 专属 `review_focus`，严禁写入 `findings`、`scope_conclusion` 或 `ai_review_gate.reviewer`）；`standalone_issue_readiness` 经只读直接包装器返回 `issue_reviewed`；仅保留完整链 profiles（`current_issue`、`proposed_draft`、`standalone_request`）核验 `findings`、`scope_conclusion` 与含 `reviewer` 的全链 `ai_review_gate`。
  3. 其余 5 个目标 `SKILL.md` 同源修正尾部自检：`guru-approve-task-plan` 区分 `approved`（8 维通过、无违规残留、紧邻 `final_plan` 新鲜）与 `revision_required`/`clarify_scope`/`blocked`（违规仍在原文件时携带具体 `revision_actions` 或对应路由引用）；`guru-clarify-requirements` 区分正向完成出口、schema2 scope profiles（无 `target_disposition`）、独立只读审核（`issue_reviewed`）与 `needs_context`/`refresh_context`/`retarget_context`/`blocked`；`guru-maintain-architecture-baseline` 将 `freshness_identity` 绑定 `design_facts`/`design.md` 字节限定于 `stage=planning`、晋升正文置顶规则限定于实际写/晋升分支，并兼容只读归档与非 `baseline_current` 出口；`guru-execute-task-free-change` 区分 `completed`、写前零编辑退出与中途 `stop_after_detection=true` 退出；`guru-create-issue` 区分首次写前准备/创建（查重 `reviewed_at <= 60s`）与 `action=recover_created_issue_result`（必须保留原尝试 `reviewed_at` 与原 payload，严禁刷新时间重查重）及刷新/阻塞出口。
- **`D2-R02`（统一四层正负向适用边界与高密度近距锚点浓缩，解决 `P1-3`、`EX-3`）**：
  1. 以 `trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md` 为唯一完整规则源（保持 6 正 + 9 负 + 核心业务交付目标例外 + 真实认证/权限/脱敏/密码哈希保留 + 外部传输协议固有 `timeout/cancel` 与不确定性 LLM API 既有有界调用重试保留）。
  2. 将 7 个目标 `SKILL.md` 首部与尾部、`issue-content.md`、`planning-body.md`、`authoring.md`、`templates/delivery-design.md`、`guru-approve-task-plan/references/contract.md` 及 `adopted-mechanism-review.md` 的正负向锚点收敛为精炼高密度表述（消除多处重复粘贴 1,600–2,000 字完整编号清单造成的注意力稀释与边界漂移），且每一处首部、尾部、自检和配置键值断言禁令均一致覆盖全部四层边界（包括 `guru-review-change-request/SKILL.md` 首部补齐真实安全职责保留、测试配置断言禁令明确保留配置/安装器本身作为显式核心交付目标的例外，同时严禁将例外扩大为“有技术理由即可引入”）。
- **`D2-R03`（恢复精确调用契约、Issue 内容条件与被删减/误迁的活跃规则，解决 `P2-1`、`P2-2`、`P2-3`、`EX-1`、`EX-2`）**：
  1. `guru-author-task-plan/SKILL.md` `## Qualification Applicability` 移除非法 `requirements_scope_set`，仅保留 Delivery profiles 使用 `author_candidate_set`（input 2.0 + `target.delivery_key`），整体范围争议沿 `clarify_scope` 回原 `guru-clarify-requirements`；逐一核对全部 5 个含 Qualifier 目标 `SKILL.md` 的触发条件、执行顺序、按需加载、结果复用、re-entry 与未触发零输出语义不变。
  2. `guru-maintain-architecture-baseline/SKILL.md` 明确仅 `planning` 与 `branch_review` 调用 `guru-review-branch/scripts/inspect-review-execution.sh`，`implementation_discovery` 按 `references/contract.md` 直接检查自身原生 prelude 与对象定位器，不新增 CLI 参数。
  3. `guru-clarify-requirements/references/issue-content.md` 恢复两项关键条件与细粒度保义约束：(a) 区分已确认规范性来源设计承诺与尚未定案的候选/建议方案（两者写入 Issue 均须剔除无依据防御机制，但候选方案保留候选角色不被升格为强制来源承诺）；(b) 验收切面在“有效需求明确包含联合交付或指定目标环境证明”之外恢复“或本 Issue 自身已承诺行为必须经该集成或该目标/共享环境才能证明”的最小验证分支，同时维持普通组件禁止外推联调/部署/全链 E2E 的边界；(c) 恢复“简短而完整的原正文可保留不为形式重写”“同一规则保持一个完整定义”“基本行为须能从正文理解不依赖会话补充”“不把多条验收塞进一条冒充精简”及完成原始目标所需真实适配保留等保护条款。
  4. 将误迁入 `quality-guidelines-historical.md` 末尾的 3 节 `#434` 后活跃包验证合同（`## #250 targeted Intake validation`、`## Manual archive resume (#577)`、`## Draft Migration Validation (#636 / #794)`）完整恢复至 `quality-guidelines.md`，`quality-guidelines-historical.md` 仅保留真正已退役的 pre-`#434` 历史夹具。
  5. 恢复瘦身中遗漏的活跃业务/流程约束：`guru-clarify-requirements/SKILL.md` 多 Issue 来源拓扑（Coordination / Related Work / Follow-up 与仓库位置/链接方向非权威边界）及状态只读查询排除句；`guru-approve-task-plan/SKILL.md` 与 `references/contract.md` 跨仓 Direct Source/关联链接边界、Specialist 不替代审批、Qualifier `classified` 前不赋严重度与修订动作，以及 Delivery 2.0 `architecture_assessment` 6 字段投影与 `stale_identity` 说明（修正 `contract.md:37` 过时的 `delivery-1.0` 输入表述）；`adopted-mechanism-review.md` 文档充分性、按需读实现、“机制原理解释不等于必要性”与跨阶段理由复用段落；`guru-create-issue/SKILL.md` 确认等待超窗刷新、前次尝试可能已写入走共享恢复及恢复停止条件；`guru-execute-task-free-change/SKILL.md` 调用方与 selector DTO 职责隔离声明；`clear-technical-writing.md` 中 `GTW-008` 脱敏占位符开放举例表述（加“例如”）及 §5“已有 Git/GitHub 副作用和业务权限规则继续由原 owner 执行”保护句。
- **`D2-R04`（安装器 3000 行拆分、有界读取统一、实时计数对齐与真实证据校准，解决 `P2-4`、`P2-5`、`P3-1`、`P3-2` 及 `EX-4`）**：
  1. 从 `trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py`（当前 3,032 行）拆出职责内聚的静态受管清单同级模块 `preset_managed_inventory.py`（承载 `MANAGED_SPEC_PATHS`、`MANAGED_SOURCE_PATHS`、`CURRENT_SKILL_SHARED_SCHEMAS`、`SKILL_INTEGRATION_TEST_PATHS`、`LEGACY_MANAGED_ASSET_HASHES` 及受管文本块常量），在主脚本重导出同名符号并保留 `MANAGED_ASSET_PATHS` 字面列表供 `validate_upstream_ownership.py` AST 解析，使非生成源码满足 `<= 3000` 行约束且安装/测试/升级调用合同零变化。
  2. 统一 `quality-guidelines.md#test-and-validation-value` 的跨包有界读取范围：普通业务需求、规划、模板与评审消费者（`quality-guidelines.md` 首段说明、`review-sufficiency.md`、`issue-content.md`、`planning-body.md`、`authoring.md`、`templates/delivery-design.md`、`guru-approve-task-plan/SKILL.md` 与 `references/contract.md`、`guru-review-change/references/review-method.md`）统一精读 `## Test And Validation Value` 小节（**至 `## Validation Scope Ownership` 前**），避免外部业务规划加载 `## Validation Scope Ownership` 内的 Guru 仓内部 orchestrator、Throwaway 矩阵与跨包契约检查规则；仅 Guru 扩展仓自身选择验证范围时额外读取 `#validation-scope-ownership`。
  3. 同步更新 `quality-guidelines.md` 与 `workflow-contract.md` 中已过期的当前注册表与路由投影计数（对齐实时 `41` active Skills、`227` external exits、`122` commands 与 `references/routing.md` 的 `33` invokes / `191` exits），并在 `test_434_workflow_prose.py` 中使路由标记计数支持 `<!-- guru-routing-reference:` 指向的 `references/routing.md`，使与 `#986` 受改规范直接相关的 `quality-guidelines` 与 `workflow-contract` 专项测试真实全绿；整套运行 `test_434_workflow_prose.py` 并在当前有效测试文档与最终报告中如实区分 `#986` 相关通过项与 6 项无关存量漂移，绝不弱化断言或跳过失败用例。
  4. 校准 RDT 与 Architecture 当前有效文档（`docs/{requirements,design,test}/current/*` 与 `docs/architecture/{01-current/system.md,03-domains/ownership.md,04-integrations/distribution.md,06-governance/change-contract.md}`）：修正 `test_review_sufficiency_distribution.py` 的真实覆盖描述（`claude`/`codex`/`cursor` 三平台投影加项目共享 `.trellis/spec/workflow/` 受管字节、哈希、reapply、零 sidecar 与 `.new` 冲突保护，不冒充 22 平台；22 声明平台覆盖归属 `test_issue_content_distribution.py` 与 `test_planning_body_distribution.py`），修正 `docs/design/current/issue-content.md` 尾部章节标题为 `Pre-Invoke Semantic Self-Check`，补充分阶段实际必读行数/字节数与静态总行数区分口径，并确保本仓被修改的 Architecture 当前单元同样遵守“通用原则与核心职责边界在对应主题节内前置、批次演进与验证定位收尾”的组织纪律。
- **公共约束**：全部修改从 `trellis/` canonical 源发起，经 `guru-upgrade-tools` 受管同步至 `.trellis/` dogfood 与 `antigravity`、`claude`、`codex`、`cursor` 四个默认平台投影；遵守 `clear-technical-writing.md`（`GTW-001`–`GTW-012`）。

## 6. 本批验收、验证方式与未决项

- **`D2-AC01`（P1–P3 全部 10 项问题与同源保义缺陷清零，支撑整体 `AC01`、`AC02`）**：
  - 入口与输入：逐文件审查 `clean-design-and-anti-defensive-policy.md`、7 个目标 Skill 包（`SKILL.md`、`references/`、`templates/delivery-design.md`）、`quality-guidelines.md`、`quality-guidelines-historical.md`、`workflow-contract.md`、`review-sufficiency.md`、`clear-technical-writing.md`、`guru-review-change/references/review-method.md` 及拆分后的 `apply_guru_team_trellis_preset.py` / `preset_managed_inventory.py`。
  - 预期观察：尾部终检均按 profile/阶段/typed exit 精确分域且零闭合 Schema 冲突；首尾与共享参考/模板统一落实四层正负向适用边界并浓缩高密度锚点；`author_candidate_set`、`implementation_discovery` prelude、`issue-content.md` 双条件、3 节活跃验证合同及全部被删活跃规则完整恢复；主安装脚本 `< 3000` 行；跨包有界读取统一止于 `## Validation Scope Ownership` 前。
- **`D2-AC02`（13 项真实语义场景逐项验证通过，支撑整体 `AC01`、`AC02`、`AC03`）**：
  - 入口与输入：通过现有包级/运行时公开 wrapper 测试、Schema 正负例验证与未参与实现的独立 AI 语义复审逐项核验 `SC01`–`SC13`。
  - 预期观察：13 个语义场景在真实契约与控制面指令下全部成立，不依赖机械字符串匹配冒充语义证明。
- **`D2-AC03`（受管同步、四平台投影无漂移、专项回归与真实归因，支撑整体 `AC03`）**：
  - 入口与输入：执行 `guru-upgrade-tools`、`check-upstream-ownership.sh`、`check-dogfood-overlay-drift.sh`、7 个目标包 `tests/`、3 个 qualifier 包关联校验、预设安装与分发测试套件、整套 `test_434_workflow_prose.py`、Python 内存语法编译、`bash -n` 及 `git diff --check`。
  - 预期观察：受管同步、漂移门禁、包与安装器/分发回归、`test_434_workflow_prose.py` 中与 `#986` 直接相关的 `quality-guidelines`（3/3）及 `workflow-contract`（2/2）测试全部通过，零 `.new`/`.bak` sidecar、零空白差异错误；整套 `test_434_workflow_prose.py` 其余无关存量失败均完成精确源码与历史归因并如实记录。
- **`D2-AC04`（独立 Agent 复审通过与权威文档诚实一致，支撑整体 `AC01`–`AC03`）**：
  - 入口与输入：在提交前完成 RDT 与 Architecture 当前单元整合读回；提交后由未参与实现的独立子 Agent 对完整修复 diff 及受影响未修改消费者执行完整 `guru-review-branch:delivery_branch_review` 及 13 项场景复核。
  - 预期观察：独立审核确认无当前范围内 P0–P3 遗留问题，当前 RDT/Architecture 文档与真实实现、测试覆盖范围及分阶段必读量度量完全一致。
- **实际未决项**：无必要未决项。

## 7. Canonical 引用与本轮差额

- **RDT 权威单元（`guru-trellis-rdt`）**：
  - `docs/{requirements,design,test}/current/issue-content.md`：补充 D2 对 `issue-content.md` 候选/规范性来源设计区分、自身承诺必需集成/环境验证保留、三入口按 profile/出口分域 `Pre-Invoke Semantic Self-Check` 及四层边界对齐的增量说明。
  - `docs/{requirements,design,test}/current/behavior-validation-method.md`：统一跨包有界读取边界（止于 `## Validation Scope Ownership` 前），记录 3 节活跃验证合同迁回 `quality-guidelines.md`、`clear-technical-writing.md` `GTW-008`/§5 保义微调，以及对 `test_review_sufficiency_distribution.py`（三平台 + 共享受管规范字节/哈希/冲突保护）与 `test_434_workflow_prose.py` 整套实跑归因的精确更正（保留第 0 代历史观察原貌并增补第 1 代核实结果）。
  - `docs/{requirements,design,test}/current/qualifier-applicability.md`：补充 `guru-author-task-plan` 仅对 Delivery 使用 `author_candidate_set`（整体范围争议走 `clarify_scope`）、`apply_guru_team_trellis_preset.py` 拆出 `preset_managed_inventory.py` 满足 3000 行阈值，以及区分文件总行数、分阶段实际必读行数/字节数与新增必读文件的精确度量。
- **Architecture 权威单元（`guru-trellis-architecture`）**：
  - `docs/architecture/01-current/system.md`、`docs/architecture/03-domains/ownership.md`、`docs/architecture/04-integrations/distribution.md`、`docs/architecture/06-governance/change-contract.md`：通过第 1 代任务隔离贡献 `docs/architecture/contributions/986-design-iron-laws-gen1.md` 在提交前经 `delivery_promotion(stage=final_integration)` 窄更新，将跨技术栈正负向职责与按出口分域自检融入对应当前主题职责位置（落实通用原则前置、批次演进置后），补充 `preset_managed_inventory.py` 清单拆分与实时 `41` active Skills / 分发验证覆盖的准确表述，不修改共享根 `docs/architecture/README.md`，无需新增 ADR。
