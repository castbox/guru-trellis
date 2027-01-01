# CURRENT

`guru-trellis-architecture` · `evidence_bound`。按[根入口](../README.md)选定阶段适用的完整 Git revision 和本页相对路径。原 Architecture owner 通过 [change contract](../06-governance/change-contract.md) 整合，依据限于各 `ARCH-CUR-*` 单元的 source、Test 或 Release 对象。知识生效、门禁结果和软件发布分别判断。

**按演进轴划分职责。** 需求、规划、架构评估、审批、实施与自检、分支审核、独立变更审查（`guru-review-change`）和 Task-free 各责任方均按[跨栈规范](../../../trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md)生成方案，核对十类约束与四层适用边界，以独立工具结果验证。受管规范与权威文档将通用原则和职责置顶，机械接口居中。按阶段、场景与出口加载完整适用方法并在调用前终检。沿革置底或分文件读取。

## 运行拓扑

- `ARCH-CUR-001`（`code_recovered`） [registry](../../../trellis/skills/guru-team/registry.json) 指向每个包的 interface、route 和平台。当前源码共 41 个 active Skill、227 个 external exits。39 包声明 123 条命令，两个 Issue 编排包只提供指令。按 registry 的 workflow_integration_state 区分 33 个 integrated 和 8 个 standalone_only。前者共 191 个出口。后者为 `guru-check-task`、`guru-review-change`、`guru-maintain-legacy-task`、`guru-orchestrate-issue-dag`、`guru-orchestrate-issue-sequence`、`guru-upgrade-installation`、`guru-upgrade-tools` 和 `guru-verify-extension-installation`。Sync 和 Ensure Checkout 为 deterministic，其余由 AI 承担语义判断。
- `ARCH-CUR-002`（code_recovered） [全局 workflow](../../../trellis/workflows/guru-team/workflow.md) 编排四个 Phase 与唯一出口消费者。Skill 独占单步方法、前置、校验和恢复。[领域职责](../03-domains/ownership.md)定位各写入方。源码在 `trellis/**`，本仓与用户安装的运行副本在 `.trellis/**`。Shared 和四个默认平台通过[白名单投影](../04-integrations/distribution.md)加载。
- `ARCH-CUR-003`（`code_recovered`）：RDT、Architecture Baseline、Repository Bootstrap 三个 semantic package 已 active，分别源自 #263/#264/#265。
- `ARCH-CUR-006`（`code_recovered`）：preset/overlay 管理 `.trellis/guru-team/`、Guru Skills、平台 skills 与 finish-work entries；unknown local changes 使用 `.new/.bak` 保护语义。
- `ARCH-CUR-035` 以固定上游 `AI_TOOLS` 的 22 个平台为全集，以目标 manifest/provenance 的 `selected_platforms` 为实际集合。重复 `--platform` 指定合法子集。新装无参数与本仓使用 Antigravity、Claude、Codex、Cursor，见 [ADR-ANTIGRAVITY-DEFAULT-PLATFORM](../adr/antigravity-default-platform.md)。OpenCode 可显式选择，不进本仓默认集。没有 `--all-platforms` 或额外 supported/deferred 清单。

## ARCH-CUR-055：中间 receipt 与正式 Skill exit（.82）

`ARCH-CUR-055`　commands 1.1 显式声明 intermediate_receipt/single_typed_exit；dispatcher 仅包装中间成功 CLI stdout，固定 projection 服务真实当前 callers。正式 wrapper、public DTO、semantic/deterministic owner、内部 checkpoint/digest 与 atomic/recovery 保持。共享 [companion spec](../../../trellis/presets/guru-team/spec/workflow/companion-scripts.md#intermediate-command-stdout-10) 单写 transport 规则；[唯一 Test](../../requirements-design-test-contributions/453-formal-skill-exit-boundary/test.md) 分开承接 schema/consumer 与真实 native 声明/动作。无新 ADR/GAP/长期双读。

Readiness 的已有 Issue、补充返回和独立就绪读[局部方法](../../../trellis/skills/guru-team/packages/guru-review-change-request/references/issue-intake.md)。前两者用来源 `kind=issue`，独立只读直接调用。2.0 和全链 4.0 将 record 的 `result` 交给 owner_result，仅把 check 的 `result.validation_receipt` 交最终 invoke，只有正式出口可接续。具体来源与十维审核仍归原包。

## 运行来源与证据

- `ARCH-CUR-024`　[唯一来源锁](../../../trellis/presets/guru-team/source/trellis-source.json) 固定 Fork、CLI/core 与包管理器。正常安装构建后直接调用 Fork Node CLI。成功构建 HEAD 标记只检查 stale dist。主 session 和普通 CLI 不猜唯一会话，child 仅显式选择 fallback，不改变其他会话。验证夹具调用真实 installed owner，full/focused 共用 Python matrix。原 npm 获取路径与不可达 shell 已退出，#388/#389 的前置修复保留。

- `ARCH-CUR-026`　official generated runtime 与 Guru 消费 task metadata、Git/worktree 事实、ignored runtime 映射与显式调用方 authority。developer identity、旧 workspace journal/index、agent trace、session recording 和 `--mine` 不再进入当前消费图。原路径、模式和字节保留。

- `ARCH-CUR-028`　独立请求按 [Manual Git/GitHub Operations](../../../trellis/workflows/guru-team/workflow.md#manual-gitgithub-operations) 执行，自动异常停止，手动结果不产生 Guru lifecycle 完成状态。同一会话通过 TaskId/generation 解析，见 ARCH-CUR-042。

- `ARCH-CUR-013`（`source_confirmed` + `reviewed`）：`guru-sync-base` 的实际同步 operation=sync 先按 explicit、config scalar、ordered exact refs、remote default 选择 base，再绑定同一 common-dir 中 exact、clean、branch/HEAD/ref 一致的 authority checkout；detached session 仅承载调用，fetch、`merge --ff-only`、三向 equality 与 public repository locator 均由 authority checkout 独占，下游按 source 和完整 candidates exact revalidate。独立 Git 对象只读来源及其 consumer 由 [ARCH-RUNTIME-LOCATION](./runtime-location.md) 承接，不继承此同步前置。

- `ARCH-CUR-009`（`verified`）：compatibility verifier 以 HEAD + tracked/untracked candidate
  bytes/modes + candidate tree 绑定 source state；capability-loss gate 只比较 `workflow`、
  `task_data`、`docs_authority`。live registry/interface/manifest/ownership 派生的 active ids、
  interfaces、schemas、exits、commands、consumers、routes、Skill package/ordinary managed
  asset/overlay executable modes、template hashes、sidecars 与 extension identity/version binding
  由独立 consistency/installation gate 验证，任一漂移仍阻塞，但其变化本身不构成
  capability loss。

- `ARCH-CUR-015`（`source_confirmed` + `reviewed`）：standalone verifier 在 temporary cleanup 前保留
  bounded structured failure stage/cell/command/exit/safe-tail 与 postcheck classification；该 evidence
  保持 verifier-private，不交生命周期消费者。

- `ARCH-CUR-017`　私有 `release-guru-trellis-version` 仅服务 `castbox/guru-trellis`。它复用标准流程与对应交付 owner，准备合入后重新冻结 exact candidate。不进入公共 registry、marketplace、preset、overlay 或业务安装，不产生公共 I/O、typed exit、运行状态机或 Task 内发布正文权威。

`ARCH-CUR-074`（#630 reviewed source）：shared runtime采用本机Path与标准file URI转换，bootstrap fixture通过验证后的原生Bash/POSIX路径/UTF8 stdin进入原公开wrapper；TaskCommit按UTF8候选bytes写入、读回及最终commit验证，原真实hook/index保持。installer按[ADR-032](../adr/032-managed-text-lf.md)维护限定LF和精确恢复，raw校验及用户编辑保护保持。固定Fork来源选择及精确CLI/Core配对由canonical source lock单写；源码实现和本地工程验证不证明最终native candidate、Windows实际Agent或正式发布。职责与采用边界见ARCH-DOM-057/ARCH-INT-060，#630的`.5`实际观察由[#630唯一Test](../../requirements-design-test-contributions/630-native-compatibility/test.md)保留；#687 当时固定来源采用与 installed 停止回归的观察由[#687 Test](../../requirements-design-test-contributions/687-adopt-castbox6/test.md)拥有。

## 身份与资源

`ARCH-CUR-036`　共享 lifecycle runtime 不依赖具体包。TaskId 不可变，TaskRef 可变。区分 lifecycle generation、封闭来源联合、可移植 Delivery 目标、本地 schema loader 与最小结果构造。固定内容与整合条件见 ARCH-CUR-065。

`ARCH-CUR-037`　四个调用局部 checkout DTO 承接实时 Git common-dir/worktree、封闭 candidate/resolution/selection、adopt/provision 事务、有界回退与只读恢复。

`ARCH-CUR-038`（`source_confirmed` + `reviewed`）　C3 只为
transaction-created linked worktree 增加 closed owner-private Git-admin marker。Output-loss recovery同时验证
fresh live facts与exact marker，same-path/same-branch/same-HEAD及different-path replacement均fail closed，
caller-created resource不会继承Guru cleanup ownership。Direct handoff在consumer invocation前retire marker；
existing-checkout reuse不写marker，recovery保持只读。该marker不成为task/session/branch/workspace/resource
authority，不改变注册或生产图。

`ARCH-CUR-039`　C4 负责本仓 TaskBranchBinding、建立分支和两条封闭 rebind 路由。持久绑定仅有 schema version、TaskId、generation、revision、branch name。本机路径、HEAD、会话和所有权载荷仅随调用传递。建立时核实 binding/ownership 四种组合，保留仍在的一侧。两侧均丢失时从 revision 0 建立。rebind 递增 revision 并校验已审 expected HEAD，不以候选标签代替实际内容。

`ARCH-CUR-040`　C5 通过[无路径适配器](../../../trellis/skills/guru-team/runtime/task_lifecycle/session_adapter.py)调用官方会话存储，后者独占会话写入。Task 2.0 使用 [schema 3 会话绑定](../../../.trellis/delivery-contract.md#session-and-continuation)，包含 TaskId、generation 和可空的 `delivery_id`。绑定新 Task 时不选择 Delivery，重绑同一身份时保留既有选择。缺 context key 返回 `explicit_task_mode`，会话写入失败不回滚已完成的生命周期操作。
Ledger 以 TaskId/generation 保存 portable resource
incarnations 与 branch/revision，C4 只经既有 `OwnershipPort` 消费。唯一合法 candidate 自动选择，
零/多个候选由用户选择，用户也可指定未发现 target；所有选择走同一 live validator。有效 current
binding/ownership/incarnation 必须一致，但不把该检查升格为 strict selector。Active control loss
保守恢复 caller-owned；terminal loss 进入人工 Cleanup selection；Finish seal 与普通 Cleanup 只处理
其拥有的待清理资源。同一 remote incarnation 可随正常 Publication HEAD 单调推进，equal-HEAD retry
只读，rebind seal 最新可验证 HEAD。

`ARCH-CUR-041`　创建组合保留封闭输入、两种 acquisition 的五类 ownership 投影、初始 C4 绑定、C5 资源与会话组合，创建结果丢失由同一 owner 只读恢复。Activation 经公共 Delivery API 记录所选规划。

`ARCH-CUR-042`　`guru-bind-task-session` 将 TaskId/generation、live binding/checkout 与官方 session adapter 对齐。保留五个成功出口，缺 context key 用 `explicit_task_mode`，blocked 使用 ReasonDTO。resume、rebind、switch、reactivate rebind 与 manual recovery 的判断仍由该 owner 承担。

`ARCH-CUR-045`　TaskId 完整接受 `[A-Za-z0-9][A-Za-z0-9._-]*`；Git-ref-invalid 的合法 TaskId 只由
私有确定性 handoff ref 投影处理，不收窄身份域。official create/rename/archive 保持
immutable TaskId 与结构化 source，不再写入或消费退休的 task branch metadata。
Guru dogfood writer 与五字段 session reader 同固定 Fork；已安装 Guru Team 缺失
TaskBranchBinding 时，official continuation reader 返回 `binding_required`，不回退到旧 checkout。

本机 terminal ledger 丢失时，Cleanup 根据精确 Finish 结果和实时 Git 事实给出本次可选对象。仅在 Finish 分支已不存在时可确认空选择。已成立的共享 Finish 不以本机 seal、binding 退出、Cleanup 或 cleaned receipt 为前置。见 [ADR-PORTABLE-SHARED-LIFECYCLE](../adr/portable-shared-lifecycle.md)。

`ARCH-CUR-046`（`source_confirmed` + `reviewed`）：#467 将新 TaskId 创建预检收敛到
提议身份。注册 checkout 中无关旧 active/archive 重复、历史分支的无关坏 JSON、其它
TaskId 的旧 ledger 不再阻断新任务；提议 TaskId/TaskRef 和目标 ledger 冲突仍阻断。

`ARCH-CUR-047`　任务及创建接口不再使用 creator/assignee/user/developer 身份。Guru 不在严格官方 task.json 中写额外 delivery target；
reviewed target 只在调用局部使用。当前 schema 的任务与归档保留 #454 的
TaskId/generation、session/branch binding 和资源归属；旧格式保留 TaskId 防复用和受限只读 unsupported-legacy 诊断。指定正式 schema1 已完成归档由原 Reactivate 处理，人工归档见 ARCH-CUR-071。

`ARCH-CUR-048`（`source_confirmed` + `reviewed`）：#490 在既有 C6 正式创建合同中接受 exact_source/reference_only，source 原值通过 official writer、恢复和 identity reader 保留；no_issue/exact_source、TaskId/generation/session/branch/resource/Closure 不变。

## #503 身份职责后继（.76）

`ARCH-CUR-049` 的 #503 successor：创建前 reservation 只消费合法 id/ref 与冲突事实，selected 唯一定位后严格校验完整 current schema/source/generation；新建目标 gen0/planning/source/base 严格不变。inventory/migration 保留完整分类，不把 reservation 当生命周期 authority。无 consumer bool wrapper 已删除，create 同 stop 只增加最小 diagnostic。

## ARCH-CUR-057：隔离修改与无 Task caller continuation（.84）

`ARCH-CUR-057`　task-free 的原 execution owner 在首次写入和续接前读取 live topology、branch/HEAD、完整 dirty 差额与当前 binding，在 linked/non-base 位置执行；位置需要不升级 mode 或创建 Task。Guru 单一 workflow caller 消费实际 upstream `no_current_task`，fresh 核对范围/位置/绑定后回原 selector/execution owner。C6 creation preparation 拒绝 primary adoption，共享 acquisition/resolver 与旧 primary created-result recovery 不扩大禁令。无 Issue Review 的来源 profile 和 mode 独立，真实 workflow transition 被接受并保留三方 equality。

实际原生 caller/partial expansion、runtime 和一个代表性安装的不同证据层由[唯一 Test](../../requirements-design-test-contributions/521-checkout-isolation/test.md)拥有；standard 接管到独立创建/承接边界，不认领未执行 Task/binding/carryover。原 owners、公共 exits、软件轴和 GAP lifecycle 保持，无 Task-free store、mapping 或授权状态。

## 安装与人工恢复

`ARCH-CUR-049`（reviewed migration and exact-source acceptance）：standalone `guru-upgrade-installation` 覆盖全部 `v0.6.x-guru.*` 与 `v0.7.0-guru.*` 正常安装；G1..G8 是实际合同代表，非来源白名单。Fork 写 core/task，Guru 管理受管资产并复用现行 owner。合法 current task/control/session 保留字节与模式，已知 legacy/deferred 不作为当前门禁。

`ARCH-CUR-064`（#566 reviewed source）：单 checkout tools 与所选 legacy Task 维护独立，旧完整 Plan2 与普通 current-only 保持；目标 native/下一实际 owner 与业务完成分离。 责任见[贡献](../contributions/566-single-checkout-upgrade.md)与 ADR-027，实际结果和边界见[唯一 Test](../../requirements-design-test-contributions/566-single-checkout-upgrade/test.md)。不表示正式依赖/业务采用、软件发布或 Task Closure。

`ARCH-CUR-071`（#577）：原 source-loaded `guru-maintain-legacy-task` 在独立 `archive_resume` profile 内承接人工旧归档，普通 current lifecycle 不增加旧格式 reader。公共 Trellis 独占数据投影、archive/active 关系、generation、session/binding 与 operation 恢复；Guru 消费真实 `resumed_task`，原私有 owners 核验历史、读取归档来源并处置自己精确 controls。当前 Identity/Bind 复用目标 installed active resolver；初始 C4 前沿公共 parser 和 active 占用检查进入原 binding owner，创建/历史 reservation 继续保留。未完成 Closure/Finish/Finalizer 回原事务，正式 Finish 及合法人工 Cleanup 回 Reactivate；恢复不制造新 Task、空 Delivery、门禁或业务完成。原 upgrade owner 仅对 receipt 明确记录 dirty 的真实 provenance commit 保留逐路径历史候选资格，原路径 bytes 检查与未知 preimage 显式处置不变。职责及退出读 [贡献](../contributions/577-manual-archive-resume.md)、ADR-024/027；实际结果与未验证边界由 [唯一 Test](../../requirements-design-test-contributions/577-manual-archive-resume/test.md) 拥有。

## 来源、规划与工程判断

`ARCH-CUR-031`　活动 Task 只按 workflow 的唯一 continuation 接续。相邻公共 DTO 直接交唯一消费者。确定性结果丢失由原 producer 正式恢复。语义结果丢失回原 owner 重新判断。精确对象的恢复边界见 ARCH-CUR-058。

`ARCH-CUR-011`　标准 Task 在 Planning、符合条件的 implementation discovery、实施与整合、提交后的完整区间 Review、Publication 和 Acceptance/Finish 按阶段重读基线、宪法与项目变更合同。只消费稳定 typed route。Planning 用双目的 3.0，非 Planning impact/promotion 用 6.0（Delivery 4.0），bootstrap/repair 保留 2.0。

`ARCH-CUR-012`　`guru-trellis-design-constitution-v2`、`guru-trellis-architecture-change-contract-v1` 和 `guru-trellis-architecture-convergence@1` 约束 Task 隔离贡献、必要 ADR 与按 expected-current 单写的整合。独立审核时机见 ARCH-CUR-070。

## ARCH-CUR-050：无投机机制与低耦合

`ARCH-CUR-050`　[设计宪法](../00-foundation/design-constitution.md)解释 `non-speculative-low-coupling` 与 C466-01..06。Architecture、Check 和 Branch Review 按[变更合同](../06-governance/change-contract.md)核对必要性与独立演进边界，保留原修订路径。[架构包](../../../trellis/skills/guru-team/packages/guru-maintain-architecture-baseline/SKILL.md)按[适用版本](../adr/independent-evolution.md)接受完整原则对，保持五项结构与出口。兼容范围限于现行 8 份输入和 4 份结果 Schema。Planning 的两种用途均由 Delivery 4.0 输入分支校验 `delivery-1.0` 载荷。现行示例使用 `delivery_planning_current_input`。历史 `delivery_task_impact_sync_input` 的示例、独立定义和旧索引仍按 1.0 配套校验。验证范围见 [T1077](../../test/current/behavior-validation-method.md)。

- `ARCH-CUR-019`（`source_confirmed` + `reviewed`）：#240 / PR #346 建立独立
  `guru-qualify-solution-mechanism` semantic owner；它与 normal-scenario qualification 分离，禁止
  OS/kernel/process/descriptor primitive 承接业务 authority，普通文件/目录仅作为 state/artifact。见 [ADR-008](../adr/008-solution-mechanism-qualification.md)，原决定在 `.44` 晋升。

## #382 根因候选资格增量（.79）

`ARCH-CUR-052`　canonical `guru-qualify-root-cause` 独占目标感知因果候选准入，十类 lifecycle 及已有 Author profile、七 classifications 与四 exits 按各原 owner 的短适用条件加载/调用并返回原 owner。root 承接 caller 当前场景/authority-placement 判断与真正触发的上游结果，未触发不造结果；条件调用决定见 [ADR-CONDITIONAL-QUALIFICATION](../adr/conditional-qualification.md)。诊断与合格缓解诚实保留未知根因；实质机制变化重审，caller/stage 变化不重复同资格且不替代当前阶段判断。共同完成语义归 ARCH-CUR-053。共享 `qualification_facts.py` 只提取确定性 Git/planning/path 事实，既有两 qualification API 保持。原 #382 的结果和观察截止由其[唯一 Test](../../requirements-design-test-contributions/382-root-cause-qualification/test.md)拥有；条件调用的本轮观察见 [#793 Test](../../requirements-design-test-contributions/793-conditional-qualifiers/test.md)。CURRENT 不复制认知正文。

## #383 因果完成语义增量（.80）

`ARCH-CUR-053`　单一 canonical causal-completion-semantics.md 拥有共用 evidence/disposition 语义，七个现有 qualification/Planning/Check/Branch/Delivery/Completion/Reconcile owner 读取 installed projection，各自保留本阶段判断。诊断、缓解、修复按 accepted goal 承接；Delivery merge 不推出 whole-task Completion。各阶段无规则引擎或长期 causal store。实际证据见 [原 Test](../../requirements-design-test-contributions/383-causal-completion-semantics/test.md)。

## ARCH-CUR-077：Discovery authoring 结构诊断与恢复边界

`ARCH-CUR-077`（reviewed #795 source）：Git-object `guru-discover-change-context` 的公开 record 路径先校验 AI-authored owner-result 4.0 结构，再读取 reviewed Git evidence、生成 canonical query/history preview/result identity。结构失败使用现有 `schema_mismatch`、`field_path` 和 `remediation`；不新增 `source_kind` 别名、默认值、错误框架或成功门禁。合法输入继续执行既有 evidence、candidate、freshness 和 identity 校验，共享 dispatcher 的 `internal_error/runtime` 只为真实未知异常保留。

当前 Git-object authoring 组合为 pre_task 4.0、context_request 2.0、owner-result 4.0 和 context_ready 5.0；同步来源 owner-result 3.0 保留为明确兼容资产。普通同范围 authoring 错误保留首次失败，原 owner 重读同一来源、上游 public output 和仍适用的语义审查后，可用完整正确输入重跑原 record/check/invoke；该普通纠正不要求重复无副作用确认。真实内部故障仍交包维护 owner。

本条不增加 public DTO、wrapper、缓存、授权状态或第二 owner。实际 source/installed/Agent 结果由原 #795 的 Check 与完整 Review 分别判断，不由本文或知识晋升推定。

## ARCH-CUR-056：唯一 Phase 0 Intake 与来源回程（.83）

`ARCH-CUR-056`　Clarify 负责 Intake 语义。standard/reviewed 全链按 Sync → Discovery → Clarify，四类 context request 保留原 profile/target/continuation 与必要 caller identity。两 qualifier confirmation 各回原 owner。最小来源 locator/section/role 经 Readiness 交 Planning 重新读取，只在 design.md 处置来源设计。具名 profile selector 只投影 schema，不缓存来源或提前要求 Author。直接建单、独立只读与已有单开工按 [Issue 审核与开工](../03-domains/issue-review-intake.md) 区分。

`ARCH-CUR-068`（#599 reviewed source）：清晰写作规范由 canonical preset 的单一 managed-spec 正文维护，现有 workflow、Guru Skill 和平台入口引用安装正文。Agent 的完整读取与输出前自检归其原职责；既有审核 owner 只审原范围，脚本只验证分发与机械事实。具体规则和加载合同由[唯一正文](../../../trellis/presets/guru-team/spec/workflow/clear-technical-writing.md)单写；[已晋升贡献](../contributions/599-clear-technical-writing.md)承接责任，[唯一 Test](../../requirements-design-test-contributions/599-clear-technical-writing/test.md)区分源码、投影、实际行为及未验证边界。无新语言审核阶段、公共 I/O、runtime state 或 hook。

`ARCH-CUR-073`（#153，#850 窄替代）：原 Clarify package 单写共同 Issue 内容规范及去敏过程示例。当前内容写作与审核仍由 Clarify、Readiness、Create Issue 三个内容 owner 在各自原职责内承担；共同正文、清晰写作规范与必要来源的读取义务保持原边界。创建及完善形成最终完整正文，修订分别保持完整内容审核和本轮语言范围。独立 Wording 及其专属证明依赖、固定 title/body scan 不再作为默认当前门禁。原 Author 来源规则、Readiness 十维判断、创建及正文修改回读，以及未被 #850 明确替代的原 typed exits 保持；当前 API 变化和局部返回按 [MIGRATION-850](../../../trellis/presets/guru-team/MIGRATION-850.md) 成套承接。内容充分性归 AI，分发检查不替代行为证据。[#153 贡献](../contributions/153-issue-content-ssot.md) 及其 [唯一 Test](../../requirements-design-test-contributions/153-issue-content-ssot/test.md) 保留原观察截止，不改写为 #850 证据。#850 的替代决定与实际观察分别见 [ADR-850-DEFAULT-WORDING-RETIREMENT](../adr/850-default-wording-retirement.md) 和 [#850 Test](../../requirements-design-test-contributions/850-wording-retirement/test.md)。

`ARCH-CUR-072`（#154）：原 Author package 单写共享规划正文合同、Task PRD 与 Delivery PRD/design/implement 四类薄模板及完整去敏过程示例。scope-only、本批 requirements 与 solution 接受边界分别检查当前必要正文；原 consumers 在各自职责实际读取同源合同、正文与必要关联条件。内容充分性由 AI 判断，seed、目录、标题与分发检查不能替代。详细规则由 [canonical Author](../../../trellis/skills/guru-team/packages/guru-author-task-plan/SKILL.md) 单写，责任由 [贡献](../contributions/154-planning-body-contract.md) 承接，实际 Agent、确定性与安装结果由 [唯一 Test](../../requirements-design-test-contributions/154-planning-body-contract/test.md) 分列。

## ARCH-CUR-058：唯一 Planning writer 与当前 scope／continuation

原Author独占Task整体scope-only PRD，以及当前声明的delivery_ profiles的选定Delivery三正文和context。workflow显式调用原owner；upstream brainstorm只提供讨论方法，不成为第二writer。整体范围先经Clarify source/scope判断，再由task_scope_requirements写根PRD；只有原Clarify task_scope_requirements_acceptance审查实际AuthorityRef并accept_scope。pre-Author scope_ready2.0无task_key，post-acceptance结果含实际task_key；后者才按当前义务进入原stage rework/withdrawal、显式Creation或Completion。无current Delivery不造空切片；两次结果不能互换。

Clarify 的三个 [Schema2 范围入口](../../../trellis/skills/guru-team/packages/guru-clarify-requirements/references/scope-continuation.md) 在 Task 工作树仓库根直接调用 invoke，以工作目录定位检出。两种写作前判断不带 authority，成功验收才以根 PRD 路径及原始字节修订绑定范围，blocked 可省略。

同一Architecture owner的planning3.0 candidate_assessment消费真实候选并回Author solution_planning；final_plan消费实际当前方案及真实贡献/必要ADR，只回相邻Approval。两种独立 Planning 评估的完整显式对象经原 Architecture 本地入口只读校验，无绑定或同 Task/generation 无选择时不先写 session；匹配选择复用，其他选择、terminal、error 和真实失配回原 owner。TaskId/generation、C4/唯一checkout、公开关系/profile、planning/scope/root 及候选或设计内容的新鲜度 都保持。该对象不授予执行选择，Author 和 Approval 仍各自核对合法选择；其他目的和 stage 保原恢复。决定见 ADR-EXPLICIT-REVIEW-OBJECT。原内容/Approval及Delivery修订经薄projection回唯一Author，实际批准仍交原Delivery Activation记录公共Planning。TaskId/generation、公共模型和各原writer保持。Author按当前source/candidate前置写作，Approval保留planning_scenario_set；bound planning Discovery recovery仍归原context owner，sync purpose只在当前调用承接。无第二Architecture/Approval writer、旧planning dual reader、长期规划cache或授权存储。

初始Task Creation及其原操作恢复保留精确created准入。既有活动Task通过当前TaskId/generation、合法common-dir binding、唯一checkout和实际阶段owner继续写入，不要求原机created/runtime，不放宽初始恢复validator。Delivery Creation/Selection的created wire保持；其唯一consumer重读同key的current selection/phase和root，planning中真实尚需初始requirements且符合Author前置才进initial Author；其余均走唯一continuation的实际未完成义务，包括已有planning的适用Author/Architecture/Approval或当前approved到Activation。缺失/过期输出回原producer，phase不重启初始Author。选择和恢复保留key、phase、规划和适用结果，phase不产生gate pass。

本条与[ADR-035](../adr/035-current-continuation-scope-routing.md)窄替代ADR-011/023/024命中的旧恢复和scope路由，保留原producer恢复、唯一continuation、官方API、独立语义门禁和终态责任。current执行细节由canonical workflow/packages单写，matching切换见[MIGRATION-657](../../../trellis/presets/guru-team/MIGRATION-657.md)。[本批Test](../../requirements-design-test-contributions/657-workflow-continuation-conflicts/test.md)分别拥有source、installed/native、Agent及未验证结果；知识接受不证明业务采用、Task完成或Release。

在 `guru-task-plan-ready-router` 薄路由中，仅当 Author `plan_ready` 来自三种修订 profile（`delivery_approval_revision`、`delivery_content_revision`、`delivery_delivery_plan_revision`），且当前调用上下文真实持有同 `task_ref + delivery_key` 的合法 `final_plan` `baseline_current` 输出（`source_profile=delivery_task_impact_sync`、`stage=planning`、`planning_purpose=final_plan`、`constitution_status=current`、`planning_root` 匹配、`promotion_state` 与 `impact_kind` 一致），且 `freshness_identity`（以及 `impact_kind=architecture_impact` 时的 `contribution_locator`/`contribution_identity`）仍与当前文件字节一致时，直接将该既有输出投影至 `guru-approve-task-plan:delivery_revision_reentry`；初次 `delivery_solution_planning`、`design.md` 或适用 contribution 任何字节变化、或缺少匹配合法 `final_plan` 输出时，仍 fail closed 进入原 Architecture `final_plan`。Author 独占修订语义分流、Approval 重读三份规划与架构基线/宪法/变更合同、不改 `plan_ready` public schema 且不引入逐文件 hash 持久化/缓存/账本的边界均保持。

`ARCH-CUR-060`（#531 reviewed candidate promotion）：Task 保留身份、来源、整体 accepted scope 与 Completion；公共上游 Task2/Delivery API1/Plan2 唯一拥有执行模型和转换。全部 Delivery（含D1）在首次 Planning 前取得公共identity，原Guru语义owners通过薄projection记录自身阶段，旧Task status/首次激活/后续resume分叉退出新schema2流程。

`ARCH-CUR-062`（#548）：原 DeliveryProjection 承接无 context 的明确 DeliveryKey，只用原 C4 与官方公共事实；有 context 保持官方 current/select。原 Creation 保留恢复输入至匹配 Author 消费后由 producer 退休，原 UUID/Task/gen/Planning 保留；详细行为与唯一证据见[已晋升贡献](../contributions/548-creation-recovery.md)。

## #986 跨技术栈正负向工程规范与注意力收敛（关联 `ARCH-CUR-068` / `ARCH-CUR-072` / `ARCH-CUR-073`）

以下保留 #986 当时的观察。#1077 在此基础上增加第十类职责耦合限制，现行规则见本页首部与 ARCH-CUR-050。

- 新增跨技术栈工程设计与反防御受管工作流规范 [clean-design-and-anti-defensive-policy.md](../../../trellis/presets/guru-team/spec/workflow/clean-design-and-anti-defensive-policy.md) 与历史验证参考 [quality-guidelines-historical.md](../../../trellis/presets/guru-team/spec/workflow/quality-guidelines-historical.md)，在声明式清单模块 `preset_managed_inventory.py` 的 `MANAGED_SPEC_PATHS` 中注册并经安装器分发至目标仓库 `.trellis/spec/workflow/`，在不复制本仓 `design-constitution.md` 五原则正文的前提下为目标仓库单写六项正向设计要求、9 类负向信号与四层适用边界。
- `clear-technical-writing.md` 收敛为中文主正文加必要的已核对 ASD-STE100 Issue 9 英文专有来源术语与采用边界（100% 保留 `GTW-001`–`GTW-012` 语义、开放式脱敏占位示例及副作用/权限原 owner 边界）；`Adopted-mechanism review` 提取为独立短参考 `guru-maintain-architecture-baseline/references/adopted-mechanism-review.md`；`quality-guidelines.md#test-and-validation-value` 统一跨包有界读取至 `## Validation Scope Ownership` 前停止并保留 `#250`/`#577`/`#636 & #794` 现行验证规则；7 个需求/规划/架构/Task-free Skill 按“核心语义置顶、机械接口居中、按阶段/profile/出口限定的 `Pre-Invoke Semantic Self-Check` 置尾”收敛，合并三段重复 `Qualification Applicability` 为单段（严格保留各 caller 原 profile 与直接 prelude 检查边界）并将历史 `MIGRATION / Retired / pinned-old` 说明移入按需 `references/historical-migrations.md`。该批次的公共 Skill API、封闭 JSON Schema、typed exits 与路由图保持不变；实际验证与未验证边界由 [#986 Test（第 0 代）](../../requirements-design-test-contributions/986-design-iron-laws/test.md) 与 [#986 Test（第 1 代）](../../requirements-design-test-contributions/986-design-iron-laws-gen1/test.md) 拥有。

## 整合与审核

`ARCH-CUR-070`：原 Architecture/RDT owners 在提交前 final_integration 读取完整 proposed、实际 target和必要关系，保有效条件，写入/readback并核实际适用性；前置是批准 Planning、完整实施和真实工程结果，无独立 candidate Check/implementation Architecture pass。Architecture 只记录 integrated_pending_review。TaskCommit 纳入所有after，implementation 用固定B/H构造完整committed candidate。新独立 reviewer 在同次完整Review先作Architecture before/after，再九维/full-diff，真实通过才顺序写check/full_review；实际整合且该独立判断通过才 reviewed_promoted。Ready/Finish不接受pending，no_change无空贡献/ADR/commit。原single-writer、expected-current、before authority与partial/output-loss同intent恢复保持；当前时机由 [ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md)窄替代，原#638结果仍保历史意义。

## ARCH-CUR-059：已提交候选的正式接续

TaskCommit 仅提交精确选定的 dirty 内容，保留真实 hook、clean同提交重入和原输出恢复。当前 pre-review profiles 不要求先验 Check，通过当前 Planning、真实工程/必要知识整合及精确内容的 semantic gate 后形成待审 H。clean reentry 不stage或重复commit；结果只交implementation固定完整 B/H Candidate/begin_check，再由新独立 Review。提交事实不产生质量 pass。

Reconcile 仍判断实际 base归属、冲突和组合影响，caller不缩 B..H；正常后继和同提交恢复保原对象。新remote动作只在独立完整Review及原readiness通过后发生。旧#530/#636 profiles不静默改义，准确迁移、已执行事实恢复与pending处置见 MIGRATION-794；原历史来源和结果保留。

implementation 在 Task 工作树根用同一 DeliveryKey、固定 B 与 `branch_review_commit` H 构造完整 Candidate。干净树也传 H 和至少一个已审内容文件，含删除、排除目录和 Task/会话/私有元数据。按 [Candidate 操作](../../../trellis/skills/guru-team/packages/guru-author-task-plan/references/delivery-candidate-operations.md) 把结果纳入 `begin_check` 操作，进入 `checking` 后再审。

## ARCH-CUR-065：固定内容对象与实际阻塞整合（.92）

#567 沿原 Task/Delivery 和阶段 owners 分离开发基线、固定完整内容候选与 PR target。实际实现 HEAD 可以演进；每次 Check/full_review 仍绑定本人真实审查的当前候选。后续 Delivery 从真实已交付事实确定范围，保留完整差额而不重复前序交付。默认 mandatory pair guard、无消费者同步状态及 latest-target 祖先资格退出；仅 behind、共享 ref 或无关整体 CURRENT 前进不构成重做门禁的理由。

实际冲突、具体集成失败、原 Merge 已确认的既有服务端更新要求、明确依赖/需求或主动同步仍由原 Reconcile/阶段 owner 处理。整合操作固定目标，普通/resolved/committed/continuity/同操作恢复保持；必要差额及依赖由原 Check/full_review owner 实际判断并记录新结果，不用旧 pass 换标签。Merge 继续验证实际资格、expected task HEAD、真实 merge identity/parents/reachability；Completion 核验全部 scope 与真实 Delivery，Finish 保留精确 bookkeeping 事务与终态恢复。

阶段适用 authority 由原语义 owner 选择；shared-current promotion 自身保持写前 expected-current。责任与窄 supersession 由[贡献](../contributions/567-fixed-development-baseline.md)和 [ADR-028](../adr/028-fixed-content-baseline.md)定义，机制由[唯一 Design](../../requirements-design-test-contributions/567-fixed-development-baseline/design.md)单写。实际验证与未覆盖边界仅由[唯一 Test](../../requirements-design-test-contributions/567-fixed-development-baseline/test.md)拥有。本文不证明 author checkout 已迁移、真实 GitHub 策略效果、业务采用或软件发布。

## ARCH-CUR-051：独立评估执行与下游 eligibility

Architecture 保留 Planning candidate_assessment/final_plan 和实质边界扩张后的 implementation discovery。实现后独立判断在提交后的同一次完整 Review 完成，不再执行普通独立 Phase2 assessment。新的 reviewer 未参与当前实现，按[独立审核分工](../04-integrations/review-execution.md)先读固定 B 的 constitution/baseline/change contract，再读完整 committed before/after、实际 decisions/consumers及必要约束，形成判断后才核Task解释。其后在同次承担九维和 full Branch Review，不用实现者自批或Planning结果代替。

合规 reviewer 仍独立时可接续后继，读可核验覆盖、完整差额和受影响依赖；影响不明或覆盖丢失时补足完整判断。工程命令事实按真实定义/输入/环境等采用，当前 project checks仍亲自判断。publication/acceptance_finish 原 owner核实际 authority/candidate/review/integration状态，只消费 no_change 或 reviewed_promoted；caller或阶段变化不重做同实施评估。

职责与代价见 [ADR-POSTCOMMIT-INDEPENDENT-REVIEW](../adr/postcommit-independent-review.md)；ADR-028/034 的固定范围和覆盖采用保留。Planning、原维护单写、Publication readiness/execute 和终态不变，无 reviewer ledger、授权存储或第二质量状态机。

`ARCH-CUR-067`（#578 reviewed source）：原 Architecture/Check/BranchReview 保持当前完整独立判断，按真实依赖适用性采用合法可核查工程事实；当前 project-check/freshness 仍新绑定，变化/未知/缺失只补受影响检查。ADR-029、[已晋升贡献](../contributions/578-cross-owner-validation-facts.md)与唯一 Design/Test 承接机制与边界；不新增 owner、public DTO、store 或脚本语义分类。

## ARCH-CUR-076：当前候选适用性与完整覆盖

#637 在唯一 workflow-contract 小节统一工程执行事实、当前语义判断和 Git/PR 事实。七个原阶段 owner 消费可核验原覆盖、全部实际差额、冲突双方/组合语义与受影响未改 consumers，形成精确当前完整结果。首次完整独立审核保留；finding 闭合与最终覆盖可由同合规 reviewer 完成，但两个判断及原正式绑定都必须真实发生。

原 passed full_review 可定位范围/plan/outcome；初次 implementation_required 没有 passed 覆盖，finding refs 和已建立的理解不补造权威。合法公开结果/调用对象、Git/当前正文与原始命令结果不足时补真实工作；不跨读私有状态、不重建退休 checkpoint、不增公共覆盖字段或账本。Publication/Merge 核自身 payload、Issue、候选及 live 事实；真实 authority/scope/依赖变化回最早 owner。

ADR-034 与 [MIGRATION-637](../../../trellis/presets/guru-team/MIGRATION-637.md)拥有精确替代及完整 matching 在途切换；fresh_final_review wire 保留但不再强制换人。ADR-028 固定 B、ADR-034 覆盖适用性及真实两槽 predecessor 保留；ADR-030/033 的命中时机由 ADR-POSTCOMMIT-INDEPENDENT-REVIEW 窄替代。这里承接已审目标与源码职责；安装、实际 Agent、分阶段耗时、GitHub 和未验证边界只由 [#637 Test](../../requirements-design-test-contributions/637-candidate-review-reuse/test.md)记录，不以本文或知识晋升证明全部已采用、Task 完成或 Release。

## ARCH-CUR-075：审核前远端 Draft 路径退出

当前链在提交后一次独立完整 Review、适用的发布 Architecture 资格与 Publication readiness 通过后展示准确预览。确认后由 Publication 执行对应远端动作。原 TaskCommit 仅产生待审本地提交，保留精确路径、敏感检查、实际 hook 和同提交恢复。Publication 负责同一 PR 的载荷、Ready 与事务恢复。

旧#636 Draft已有push/PR/绑定/metadata事实保留，由固定完整provider准确恢复，不重复副作用、不变成最终通过；尚未执行的远端动作先回当前独立Review/readiness再按同PR原事务接续。MIGRATION-794定义逐状态边界，窄替代ADR-033审核前远端资格。原#636来源、结果和未知范围保留历史，不制造current fallback或新审核pass。

## 交付与终态

`ARCH-CUR-044`　旧归档按来源 Issue 验证唯一终态 TaskId。同一 active TaskId 可以顺序交付多次。每次由 Merge 交出 Delivery 结果，Completion 独立判断剩余范围。整体 completed 后按 Closure、Finish、Cleanup 接续。Finish 的 bookkeeping PR 不算业务 Delivery，Cleanup 从保留检出执行。Reactivate 隔离新的 generation 与历史结果。旧在途 Task 仅走固定旧版或逐项人工处置，禁止投影旧 DTO。

`ARCH-CUR-063`（#557 reviewed source）：已发布正式 Delivery 的普通手动合入事实由原 Merge 承接，actual candidate 与旧 gate/Publication 分离，整体 scope 与证据仍归原 Completion；[已晋升贡献](../contributions/557-manual-merged-delivery-recovery.md)与 ADR-026 拥有责任决定，[唯一 Test](../../requirements-design-test-contributions/557-manual-merged-delivery-recovery/test.md)拥有实际观察及边界。

`ARCH-CUR-043`　Completion 根据当前范围、已合并 Delivery 和证据判断。Closure 冻结动作集，同事务恢复。Finish 核每个 Issue 的要求、bookkeeping merge 和 archive 后态。原资源 owner 处理本代封存和绑定退出。非快进合入时清理资源核 PR head，目标 merge SHA 只验证归档。Cleanup normal/manual/machine-handoff 按本机责任或显式选择重验，不从旧映射或回执推断 ownership。Reactivate 保留 TaskId，另建新代控制态。

`ARCH-CUR-061`（#547）：Closure 在原 action set 增补 retain_open，保留 exact_source 身份与当前 scope，观察 OPEN 而不 close；Finish 消费原 snapshot 校验每个动作的 OPEN/CLOSED。aggregate terminal 与公共 exact source fact 分开，原 refs/exits、恢复及 Completion/Cleanup gates 不变。[贡献](../contributions/547-retain-source-open.md)与 ADR-025 承接决定，[唯一 Test](../../requirements-design-test-contributions/547-retain-source-open/test.md)拥有受控匹配安装/调用链证据及真实外部未验证边界。

`ARCH-CUR-066`（#569 reviewed source）：原history owner自动准备一次B1所需完整历史；result3.0显式cutoff，原AI consumer独占适用性及有界补证。责任、迁移和边界由[已晋升贡献](../contributions/569-fixed-cutoff-history-query.md)、唯一Design/Test承接；无新owner、store或ADR，知识晋升不表示软件发布。

`ARCH-CUR-069`（#589 D7 reviewed source）：manual recovery/history query2 直接消费固定 Fork 的公开 `GitCandidateContent`，上游 `delivery_store` 保留摘要算法与序列化。Guru `CandidateObjects` 及临时 snapshot 生产路径退出；原 caller 保留对象准备、Task/Delivery/PR/ancestor/expected/cutoff 与恢复校验。操作内 context 在 actual-root 变化前关闭重建，退出释放；不新增持久缓存或公共 DTO。责任与晋升范围见[已晋升贡献](../contributions/589-git-object-performance.md)，实际结果和未验证边界由[唯一 Test](../../requirements-design-test-contributions/589-git-object-performance/test.md)拥有。

## 历史与后继

| 身份与别名 | 截止、状态和后继 |
| --- | --- |
| [ARCH-CUR-001、ARCH-CUR-002、ARCH-CUR-035、EVD-033](./system-history.md#inventory) | historical · .44、#452、#994 及原主文计数，后继为 [运行拓扑](#运行拓扑) |
| [ARCH-CUR-004、ARCH-CUR-005、ARCH-CUR-008、ARCH-CUR-016、ARCH-CUR-018、ARCH-CUR-022、ARCH-CUR-025、ARCH-CUR-029](./system-history.md#release) | historical · #267/#332/#392/#410 各自发布准备与知识观察，实时来源见 ARCH-CUR-024 |
| [ARCH-CUR-024、ARCH-CUR-026、ARCH-CUR-028、ARCH-CUR-046、ARCH-CUR-047、ARCH-CUR-048、ARCH-CUR-049](./system-history.md#release) | superseded · 旧固定 pin、计数和双端 mapping。后继为来源锁与 ARCH-CUR-042。R408-01..08 → D408-01..05 → T408-01..08、EVD-027、EVD-034、EVD-047、EVD-049、EVD-050、EVD-051 均限原观察 |
| [ARCH-CUR-007、ARCH-CUR-010、ARCH-CUR-014、ARCH-CUR-017、ARCH-CUR-020、ARCH-CUR-021、ARCH-CUR-023、ARCH-CUR-030](./system-history.md#finalizer) | superseded · Finalizer、guru-restore-archived-task 与旧审核链。后继 ARCH-CUR-044、ARCH-CUR-065。ADR-010、ARCH-INT-018、EVD-028 仅说明原复审 |
| [ARCH-CUR-009、ARCH-CUR-011、ARCH-CUR-012、ARCH-CUR-031、ARCH-CUR-032](./system-history.md#finalizer) | historical · 旧 gate、 #419/#435 接续观察，含 guru-review-task-delivery。ADR-011、ARCH-DOM-016、ARCH-INT-019、EVD-029 → ARCH-CUR-058。ADR-012、ARCH-DOM-017、ARCH-INT-020、ARCH-GAP-009、ARCH-GOV-011、EVD-030 → ARCH-CUR-044 |
| [ARCH-CUR-033、ARCH-CUR-034、ARCH-CUR-036、ARCH-CUR-037、ARCH-CUR-038、ARCH-CUR-039、ARCH-CUR-040、ARCH-CUR-041、ARCH-CUR-042、ARCH-CUR-043、ARCH-CUR-044、ARCH-CUR-045](./system-history.md#lifecycle) | historical · #436/#443/#454 切片与 #434 激活。ADR-013、ADR-014、EVD-031、EVD-032、ARCH-GAP-011 → ADR-016、ARCH-DOM-029、ARCH-INT-032、EVD-042。现行以 ARCH-CUR-060 和共享终态为准 |

### ARCH-CUR-054：Direct Source 与活动重规划执行承接（.81）

[ARCH-CUR-054、ARCH-CUR-058、ARCH-CUR-060](./system-history.md#planning) · superseded 仅限 #468 的 guru-activate-task、resume_execution/recover_execution、#292 旧规划与 #531 计数。Direct Source 及重开职责仍归原阶段，现行见 [ARCH-CUR-058](#arch-cur-058唯一-planning-writer-与当前-scopecontinuation)。

[各次整合截止](./system-history.md#observations) · historical · ARCH-CUR-050（EVD-053）、ARCH-CUR-052、ARCH-CUR-053、ARCH-CUR-055、ARCH-CUR-056、ARCH-CUR-057、ARCH-CUR-058、ARCH-CUR-061、ARCH-CUR-073 和 #986 只保留本次观察，后续门禁按原公开结果判断。
