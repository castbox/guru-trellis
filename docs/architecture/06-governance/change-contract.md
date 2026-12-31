# Architecture Change Contract

Identity：`guru-trellis-architecture-change-contract-v1`；状态：`current`；required concern set：`guru-trellis-architecture-change-concerns-v1`。本文件是本仓库 task-local Architecture change contract 与 project-check protocol 的项目 authority；Guru Team public package只定义可复用 shape 和 routes。

架构基线、领域权威与变更合同在主题首部写明通用原则、核心不变量与绝对职责边界。批次沿革、退役规则与具名过渡说明只放文末或独立历史文件。Planning、独立 Architecture 评估、Approval 和提交后完整 Review 均执行 [清洁设计规范](../../../trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md) 的四层边界和 [Test And Validation Value](../../../trellis/presets/guru-team/spec/workflow/quality-guidelines.md#test-and-validation-value)（至 `## Validation Scope Ownership` 前停止）。当轮剔除无依据的九类机制。例外限于用户明确确认的核心业务交付目标本身。保留真实认证、服务端权限与归属过滤、脱敏、标准密码哈希、外部协议固有的 `timeout/cancel` 和既有有界 LLM 调用重试。

## Change paths and lifecycle

- `target_native`：新能力直接进入 target boundary，不新增 legacy authority 或 compatibility layer。
- `legacy_boundary_convergence`：仅在旧边界仍有真实依赖时保留局部 compatibility，并明确 remaining debt、owner、退出和删除条件。
- `dedicated_refactor_slice`：在行为/API/规则不变前提下，以单一主写的小切片收敛旧实现，要求可验证、可观测、可回滚和明确删除条件。
- `no_architecture_impact`：只记录 current baseline/constitution、task/stage 与可审核理由，不创建 contribution、ADR 或 project-check burden。

1. Planning 先做 candidate_assessment，Author 完成方案，再做 final_plan，交 Approval 和 Activation。
2. 实施者完成实现、隔离拟写与工程自检。原维护方执行 final_integration 并读回。此时只达 integrated_pending_review，不得进入 readiness、Publication 或 Finish。
3. TaskCommit 提交全部实际内容。实施者构造完整 committed candidate 并执行 begin_check。[首次独立主审](../04-integrations/review-execution.md) 新开且未参与实现。冻结 B/H，不写候选。在同一次审核中先判断 Architecture before/after，再审九维和完整区间。修复由原 owner 创建后继提交，适用性按 ADR-034 判断。
4. 发布前核 Architecture 资格。只有真实 no_change 或 reviewed_promoted 才进入原下游判断。Publication 判断 readiness、展示预览、确认后执行。Merge 和整体终态各归原 owner。

## Required concerns

| Concern | Required current meaning |
| --- | --- |
| `authority-binding` | Planning 绑定 `guru-maintain-architecture-baseline:planning:3.0` 与明确的 `candidate_assessment` 或 `final_plan`；非 Planning impact/promotion 绑定 `guru-maintain-architecture-baseline:6.0`（Delivery4.0）；bootstrap/repair 保留原2.0合同；同时绑定明确阶段适用的 baseline 与本 change-contract identity |
| `constitution-binding` | 绑定 current constitution locator、status、version/content identity 与实际命中的原则 refs |
| `boundary-and-decision` | 记录 requirement/behavior authority、current/target boundary、decision/GAP refs 与唯一 change path |
| `owner-and-single-writer` | 明确 current/target semantic owner、task writer 与 shared-current promotion single-writer |
| `compatibility-and-exit` | legacy/adapter 适用性、owner、可验证退出与旧实现删除条件；`target_native` 不保留 dual-read |
| `gap-and-deviation` | 区分计划关闭、保留、新增和恶化的 GAP/偏移，并为每项保留 owner 与 closure condition |
| `parallel-scope` | 列出允许的 task-isolated scope 与禁止竞争的 shared current/GAP/owner 范围 |
| `evidence-and-freshness` | 绑定 design responsibility、before/after、test/runtime/external evidence 与当前 invocation freshness |
| `review-and-promotion` | 绑定 contribution、必要 ADR、完整候选与晋升前 authority、全部拟写内容、expected-current 与 promotion state；Branch Review 阶段另绑定精确 committed range |

每项必须显式判定 `applicable|not_applicable` 并给出理由；architecture impact 不得以空值代替判断。范围、风险、authority、持久化、SDK、外部、owner 或架构边界扩大时，旧结果 stale 并重新进入 Architecture owner。

## Current project-check descriptor

- descriptor identity：`guru-trellis-architecture-convergence:repository:1`。
- check id/version：`guru-trellis-architecture-convergence` / `1`。
- entrypoint：`docs/architecture/06-governance/change-contract.md`；这是 AI 语义检查协议，不是替代判断的脚本。
- applicable scope：stage invocation、authority binding、path exclusivity、required concern completeness、before/after regression、single-writer、parallel stale、contribution/ADR review 与 promotion freshness。
- rule refs：`ARCH-GOV-006..009`；decision refs：`ADR-005`、`ADR-009`；gap refs：`ARCH-GAP-006`、`ARCH-GAP-008`。
- result contract：`guru-project-architecture-check-result-2.0`；freshness source 是当前 task candidate 或 exact committed range。

| 触发条件 | 唯一失败路由 |
| --- | --- |
| 缺适用合同、宪法或检查事实 | `contract_incomplete` |
| 与现行 authority 冲突 | `architecture_conflict` |
| 新增或恶化偏移、owner 扩张、无退出双写或已关闭 GAP 重现 | `fitness_regression` |
| 本阶段适用的 baseline、constitution、contribution 或 candidate 过期，或本次整合写前 expected-current 错配 | `sync_required` |

无关版本或 ref 前进不触发同步。AI 依据适用性及真实 Task 依赖决定 `blocking`。runtime 仅核对 descriptor 与 result 的一一对应、locator、freshness 和路由一致性。

## Stage-applicable authority（ADR-028）

每次读取 live authority 后，原语义 owner 判断本阶段实际适用的基线、规则与候选；无关整体 CURRENT、安装版本或共享 ref 前进不自动使在途结论 stale。真实 scope、规划假设、实现、依赖或明确立即适用规则改变时仍回对应原 owner，旧快照不能遮蔽这些变化。内容候选与 integration target 分离；不以 latest-target ancestry 代替完整内容审查或当前 PR 资格。

每次整合单独绑定写前 live expected-current。错配仅由原维护 owner 按差额处理。内容基线按 [ADR-028](../adr/028-fixed-content-baseline.md) 固定，整合和独立复审时机按 [ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md) 执行。

## Constitution applicability consumption

在原 Architecture、Planning 与独立完整 Review 职责内，按唯一 current constitution 的完整五原则及其架构准入与基线纠错要求，判断本次采用的机制及直接影响，包含没有实现 diff 的复用；不单独提高其中一条的地位。具体必要性、作用范围、代价、替代与证据方法读取原 `guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`（由 `references/contract.md` 链接）；同一方法用于判断所沿用基线决定及 reviewer 提出的修复，不以设计、代码、测试和基线相符代替合理性判断。保护提出方责任沿原 `guru-qualify-root-cause` 的 Protection 合同消费，完整知识与存量处置沿原 `guru-maintain-requirements-design-test-ssot/references/current-knowledge.md` 消费，不在项目另写第二套方法。

九项关注点和项目检查通过既有 reason、evidence、before/after 及实际贡献承接判断。原 Architecture owner 准备规范性投影的隔离完整拟写，RDT owner 只维护自身三层。Planning 和 Completion 仍负责存量义务，基线晋升或拆分 Delivery 不免除责任。分别说明决定生效、新需求交付、存量迁移和环境切换。无影响时不创建空贡献、ADR、逐能力字段、原则评分或永久台账。

当前 Requirement 必要而 mechanism 多余时，由当前阶段 qualification owner 经既有 `mechanism_revision_required` consumer 返回设计/实现 remove/replace，保留 accepted scope。Requirement-authority 本身冲突由 Architecture `architecture_conflict` -> `guru-architecture-baseline-planning-router` 返回 Planning，需修订 source scope 时进入既有澄清并取得新 current 后重审。缺适用证据使用 `contract_incomplete`，真实选择/依赖使用已有澄清/blocked。合并 Review 的实际 Planning 修订、当前 implementation finding 和真实 scope choice 分别回原 Author、implementation 与 Clarify；精确当前 exits 由原 Review Interface 和唯一 router 拥有，旧 planning_stale/已回退输出只按 matching 迁移合同恢复。Project-check 在现有九 concern 和 before/after 中判断这一消费，不新增 descriptor、exit 或脚本语义判定。

## Current Planning boundary

`guru-author-task-plan` 独占 Task 整体 PRD、每个 Delivery 的 PRD/design/implement 及相应修订。Clarify 判断来源和范围，Architecture 独立评估，Approval 批准。各内容与审核 owner 在原职责范围判断表述、保义和条件完整性，无独立 Wording 或专属 scanner/receipt 前置。

`candidate_assessment` 评估真实候选但不要求尚未产生的 contribution，不输出 promotion_state；其 current consumer 是 Author solution_planning。`final_plan` 评估原 Author 当前实际 design 与真实 contribution/必要 ADR，保留 reviewed_candidate 或合法 reviewed_promoted 约束，current consumer 只为相邻 Approval。前置结果不能替代最终结果。两目的属于同一 Architecture owner/stage，保持原项目检查描述与 2.0 结果合同。

两种独立 Planning 评估使用完整显式对象的只读入口；无绑定或同Task/generation无选择不先写执行选择。原 Task/C4/唯一checkout、public关系/profile、非终态planning、scope/root 及候选或设计的新鲜度及不同选择/实际error拒绝保持。空历史 reviewer 在authority后核对象，再读设计/consumers，最后解释归属。该入口不改生命周期/session/资源/规划/shared baseline，成功后按目的交 Author 或 Approval，接收者各自核验执行选择；其他目的/stages及普通恢复writers不变。窄替代及理由见[ADR-EXPLICIT-REVIEW-OBJECT](../adr/explicit-review-object.md)。

Clarify 先判断 Task/Delivery 范围，返回不含 `task_key` 的 pre-Author scope_ready2.0。clear-router 交 Author 的 `task_scope_requirements` 写实际根 PRD。`scope_requirements_ready` 连同原 selection 交 Clarify 的 `task_scope_requirements_acceptance`。只有验收入口核实际 AuthorityRef 并执行 `accept_scope`，输出带 `task_key` 的 post-acceptance scope_ready。之后才按实际义务进入原阶段的合法 rework/stop、显式 Creation 或 Completion。三种 scope_action 均循此序。不得用前一次结果发布范围，也不得用后一次结果重写根 PRD。没有当前 Delivery 时不建空切片。

真实 content change refs、Approval revision actions与Delivery/Completion修订经显式projection回唯一writer。Author 的 delivery_content_revision 读取实际变化，语义未变只刷新直接依赖，实质变化回原受影响 owner；不将旧 Wording pass 或 content_changed 标签冒充当前判断。公共 created wire、初始 Creation validator、原 producer 恢复与唯一 continuation 按 MIGRATION-657 保持。既有 Task 按当前 identity、binding、checkout 和实际阶段门禁续接。Delivery created 的消费者重读公共 phase 和真实剩余义务。仅实际 initial requirements 符合入口时进入 initial Author。已有规划回适用 Author、Architecture 或 Approval。已批准则进入 Activation。输出缺失或过期回原 producer。见 [ADR-035](../adr/035-current-continuation-scope-routing.md)。

`guru-task-plan-ready-router` 在三种修订 profile（`delivery_approval_revision`、`delivery_content_revision`、`delivery_delivery_plan_revision`）下仅当调用上下文真实持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出，且其 `freshness_identity`（以及 `impact_kind=architecture_impact` 时的 `contribution_locator`/`contribution_identity`）仍与当前文件字节一致时，直接投影至 `guru-approve-task-plan:delivery_revision_reentry`；任一客观前置缺失、失配或初次 `delivery_solution_planning` 均 fail closed 回到原 Architecture `final_plan`。`workflow.md` 仅引用 Architecture 既有独立延续与覆盖复用合同而不复制 step-local 细则，`guru-approve-task-plan` 确定性脚本仅精确报告 `stale_identity` 失配 `field_path` 而不承担语义判断。

按 [MIGRATION-850](../../../trellis/presets/guru-team/MIGRATION-850.md)，已开始的操作在固定完整 provider 上完成或恢复后再更新。沿同一对象和实际未完成义务续接，复用仍适用的覆盖，不重建 Task/Delivery、不清空合法选择或有效规划、不制造 Wording pass。显式 Issue/draft 由原 Clarify 有界只读承接，选定 Markdown 全文由原 review-change 的 explicit_files/wording_only 承接。两者均无 Task/session 前置、无对象写入或隐含 ready。Task-only Completion/Finish 使用 task_impact_sync，Task 与 Delivery 结果不可互换。

## 当前候选、晋升与恢复输入

非 Planning `6.0` / Delivery `4.0` input 显式绑定 `before_authority` 与完整 `candidate`。前者定位固定 Git authority 的 baseline、constitution 和 change-contract，后者绑定当前 head/content identity。Branch Review 的 before Git revision 等于精确 committed range 的 base。 before authority 也须如实表示该固定 revision 中尚不存在的既有 locator；显式缺失集合只覆盖原 baseline、constitution 和 change-contract 三路径，省略仍要求全部存在。原 validator 逐项核 Git tree，当前 authority、完整候选和 B..H 的独立审核保持。具体公共表示由原 Architecture package 单写；决定见 [ADR-CONTRACT-CONTINUITY](../adr/contract-continuity.md)。新 CURRENT 必须作为受审差额比较，不能以其自身证明符合旧约束。Planning purpose `3.0`、bootstrap/repair、九 concerns、descriptor/check/result identities 与原 owners 保持。

promotion 在 final_integration 绑定批准 Planning、完整实现、真实工程结果、贡献及完整 proposed targets，不要求尚未发生的 committed_range 或独立 candidate Check/implementation Architecture pass。原 owner 写前重读 live expected-current 和各 target；整合仍有效条件后写完整内容并读回全部实际 targets，判断语义、依赖和验证义务是否保持。baseline_current/promotion_state=integrated_pending_review 只表示真实整合；其 candidate 直接供 implementation 形成包含真实 after 的待审提交及 committed candidate，before_authority 供 Review 保持原比较来源。TaskCommit 不跨读维护 private 状态，也不消费独立审核 pass。实际额外变更或适用性变化回原 owner；committed Review 真实判断 before/after 后才可 reviewed_promoted。

部分晋升写入由原 owner 按同一个唯一 intent 区分 completed、pending、conflict；只补未冲突的 pending 内容。冲突或 intent 不明确时停止。完成后输出丢失，只从仍匹配的实际文件和原 intent 恢复同一结果，不创建新 successor 或长期账本。不可重新推导的恢复内容仅在有直接 consumer 时进入 owner-private 短期运行状态，消费后删除；授权信息不写入任何状态。

## 候选适用性与独立职责（ADR-034）

Architecture 原 owner 保留首次独立读取顺序及当前 project-check 判断。后继读取合法原覆盖、Hr..Hi 全部真实差额、冲突双方/组合语义及受影响未改 consumers，分别确定保留、失效和补充；原覆盖不足补审，影响无法界定完整评估。同合规独立 reviewer 可以接续并依次完成 Architecture 与 Branch Review，各 matching stage 的判断和 formal result 仍实际发生。新架构事实回原评估；HEAD、阶段或身份变化本身不要求重建。

工程事实按定义/版本、输入/依赖、环境/工具链/参数/期望采用或补命中项，计划 ref 不证明执行，同树不证明环境。原公开结果/调用对象、精确 Git/正文与原命令为合法依据；初次 implementation_required 无 passed full_review，refs 只定位缺陷。缺来源补真实工作，不跨读或重建退休 private，不加账本、覆盖 DTO 或 digest 链。同一次真实审查的 check/full_review 及 predecessor 绑定、finding ancestry、当前 payload/Issue/live 判断保留。

唯一执行定义由 [workflow-contract](../../../trellis/presets/guru-team/spec/workflow/workflow-contract.md#candidate-applicability-and-coverage) 单写。本合同只承接项目职责、concern 和 project-check。安装沿 [MIGRATION-794](../../../trellis/presets/guru-team/MIGRATION-794.md) 固定或由原 owner 成套切换，同 key 原阶段恢复。旧安装仍须满足其适用的门禁。

原 Author/Architecture 从实际入口追踪新生产者输出、持久完成状态与真实消费者的使用前提，核对复用参数的对象、存在阶段、状态和顺序；同次提交后独立完整 Review 核对消费者可用性。测试声明边界、正式路径条件和合法 fixture 的方法只读取 [Test And Validation Value](../../../trellis/presets/guru-team/spec/workflow/quality-guidelines.md#test-and-validation-value)。入口、默认路径或启用范围扩大后，原 owner 明确保留、失效和补证范围，不用生产者成功、局部绿色或历史 pass 代替当前充分性。项目九 concerns/project-check 消费该方法与真实证据，不复制业务领域定义、不新增阶段或证明台账。Delivery 判断继续区分公共源码、dogfood、目标正式采用与业务效果；项目指导的必要差额仍由所属 authority owner 承接。

## 当前知识和通用源的项目读取关系

按本阶段实际问题选择完整知识单元与必要关系，不以历史增量回放替代当前定义。RDT 和 Architecture 各由原维护方拥有正文与晋升，导航只定位。Architecture 的 FOUNDATION/CURRENT/TARGET/GAP/PLAN/ADR/EVIDENCE 仍分工；本文件不把 accepted target、推断或验证缺口提升为实现事实。

本项目采用 [ADR-KNOWLEDGE-NAVIGATION-ISOLATION](../adr/knowledge-navigation-isolation.md) 的独立导航写入边界。Architecture 根只声明体系、职责目录、发现方法和历史/未迁移范围；各完整单元自身保留稳定 identity/alias、原 owner、状态、适用来源、晋升依据及必要关系。日常独立主题不得向根或任一共享列表登记，也不向 system/ownership 或 ADR index 转移登记。查找时在阶段适用的职责目录内限定检索，完整读取命中正文并核来源和晋升状态；现有目录名、文件存在或搜索命中不产生 current。

RDT 与 Architecture 的原维护方分别维护自身正文；新增、修改、改名、替换或删除时，同步真实受影响的稳定引用和必要关系。需要旧引用转换时只保留定位说明或准确 Git 来源，不保留第二活动正文。共同修改同一能力或有效关系属于真实重叠，原 owner 必须整合仍有效条件；路径不同或文本自动合并不能豁免该判断。这里不新增 project-check descriptor、runtime registry 或脚本语义判断。

[迁移合同](../../../trellis/presets/guru-team/MIGRATION-711.md)区分安装匹配规则与项目文档切换。未达完整性、关系和适用验证条件时保原 authority，候选保持 proposed，并明确未迁移范围；达条件后新任务停止旧共享索引写入。旧 Task 仍可读其阶段版本，但 final integration 命中已迁移单元时由原 owner 重读真实目标并写当前完整定义，不继续旧索引双写。切换前失败保原入口；切换后通过原 repair 或受审 successor 修正，历史快照和原始证据不改。

[技术基线选择](../00-foundation/stack-selection.md)定位本项目选定的公共技术栈源、准确版本、项目约束和差异。Architecture owner 在本项目范围维护投影，源维护方在公共源范围维护完整定义。源或引用缺失、范围冲突、迁移未完成时，明确受影响结论并进入原 repair/澄清，保留原 authority。源版本推进不自动替换已选版本或要求旧 Task 重写。当前组织候选的迁移与普通读取退出由 [MIGRATION-331](../../../trellis/presets/guru-team/MIGRATION-331.md)定位，最终状态由原 owner 晋升和真实 Test/EVIDENCE 决定。

## 稳定知识身份与真实目标

Architecture authority identity为guru-trellis-architecture，RDT为guru-trellis-rdt。完整单元保留既有identity，精确来源用完整Git revision与repo-relative locator；普通promotion允许同authority identity，不强制总README target、global successor或逐Issue摘要。独立主题的定位由单元自身及真实受影响引用维护；共享入口只在其自身身份、scope/status、位置、发现合同或必要跨体系关系实际变化时更新，不将每个单元定位变化变成共享登记。真实public API/schema版本独立保留，bootstrap仍保留distinct successor合同。目标branch/commit、bytes与恢复intent只在原owner调用或有直接consumer的短期private状态；无全仓hash清单、第二current或授权记录。

## 审查前远端路径退出与原事务恢复（ADR-033 的窄替代）

独立完整 Review 通过前禁止新增 push 或 PR。Publication 在现有架构资格下判断 readiness、载荷、剩余责任和证据边界，展示精确预览后只执行本次确认的动作。

旧 Draft 已发生 push、PR、metadata 或绑定事实由原完整 provider 准确恢复，不重复外部动作、不把 Draft 变最终通过。尚未发生的远端动作停止，交 MIGRATION-794 原迁移 owner 接回当前独立 Review/readiness后，按同 PR 和原事务资格接续。既有 PR/remote HEAD 保留；没有 current fallback、旧 pass 转换、第二状态 authority 或扩大的发布权限。

## 历史定位

| 原身份与别名 | 替代范围与后继 |
| --- | --- |
| [#292、#531、ADR-024、planning2.0](./change-contract-history.md#planning) | superseded 部分由 ADR-035 和 ADR-850-DEFAULT-WORDING-RETIREMENT 接续，见 [Planning](#current-planning-boundary) |
| [ADR-005、ADR-030、ADR-033、ADR-KNOWLEDGE-FINAL-INTEGRATION](./change-contract-history.md#review) | superseded 仅限整合与审核时机、early Draft 新发布，后继 ADR-POSTCOMMIT-INDEPENDENT-REVIEW。覆盖复用见 ADR-034 |
| [#964、#986](./change-contract-history.md#integration) | historical 整合截止。现行修订条件见 [Planning](#current-planning-boundary)，置顶规则见本文开头 |
